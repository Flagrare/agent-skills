from __future__ import annotations
import json
import os
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
import unittest
from pathlib import Path
from unittest import mock

LIB = Path(__file__).resolve().parents[1]
HOOKS = LIB.parents[1] / "hooks"
sys.path.insert(0, str(LIB))
import backup  # noqa: E402

CAREER = ".claude/skills/flagrare/career"
CONFIG = ".claude/skills/flagrare/config.json"
OWN = "https://github.com/acme/app/pull/7"
HELP = "https://chat.example.com/thread/42"
LOG = (f"- 2026-10-01 | {OWN} | Shipped the export page so teams stop asking for CSVs | behavior: ownership\n"
       f"- 2026-10-02 | {HELP} | -Unblocked the data team on a schema question | behavior: influence\n")
# The fake export pads its JSON past a pipe buffer; through a pipe it is cut the way Resumancer cuts it.
EXPORT_FILLER = 80
EXPORTED_ENTRIES = EXPORT_FILLER + 1
PIPE_CUT_BYTES = 64 * 1024
FAKE_CLI = """#!/usr/bin/env python3
import json, os, stat, sys, time
home = os.environ["HOME"]
def flag(name):
    return os.path.exists(os.path.join(home, name))
def record(call):
    with open(os.path.join(home, "cli-calls"), "a") as f:
        f.write(json.dumps(call) + "\\n")
def stored():
    path = os.path.join(home, "store")
    return [json.loads(line) for line in open(path)] if os.path.exists(path) else []
def store(rows):
    with open(os.path.join(home, "store"), "w") as f:
        f.writelines(json.dumps(row) + "\\n" for row in rows)
if sys.argv[1:2] == ["export"]:
    text = json.dumps([{"content": "from the fake"}] + [{"content": "x" * 1000}] * EXPORT_FILLER)
    text += "\\n  Update available: 1 -> 2\\n"
    if stat.S_ISFIFO(os.fstat(1).st_mode):
        text = text[:PIPE_CUT_BYTES]
    sys.stdout.write(text)
    sys.exit(0)
if sys.argv[1:2] == ["mcp"]:
    if flag("no-mcp"):
        sys.exit(1)
    for line in sys.stdin:
        msg = json.loads(line)
        if "id" not in msg:
            continue
        answer = None
        if msg["method"] == "tools/call" and msg["params"]["name"] == "list_branches":
            path = os.path.join(home, "branches")
            answer = [{"name": name} for name in (open(path).read().split() if os.path.exists(path) else [])] + [{"name": "main"}]
        elif msg["method"] == "tools/call" and msg["params"]["name"] == "search_entries":
            query = msg["params"]["arguments"]["query"]
            answer = [row for row in stored() if query in row["content"]]
        elif msg["method"] == "tools/call" and msg["params"]["name"] == "delete_entry":
            gone = msg["params"]["arguments"]["id"]
            store([row for row in stored() if str(row["id"]) != gone])
            answer = {"success": True, "entry_number": gone}
        elif msg["method"] == "tools/call":
            args = msg["params"]["arguments"]
            refused = os.path.join(home, "mcp-refuses")
            if os.path.exists(refused) and open(refused).read() in args["content"]:
                answer = {"error": "refused"}
            else:
                record({"via": "mcp", **args})
                rows = stored()
                store(rows + [{"id": len(rows) + 1000, "content": args["content"]}])
                answer = {"id": "u1", "entry_number": 1}
                if flag("mcp-hangs"):
                    time.sleep(60)
        if answer is None:
            result = {"serverInfo": {"name": "fake"}}
        else:
            result = {"content": [{"type": "text", "text": json.dumps(answer)}]}
            if flag("mcp-is-error"):
                result["isError"] = True
        sys.stdout.write("starting up\\n" + json.dumps({"jsonrpc": "2.0", "id": msg["id"], "result": result}) + "\\n")
        sys.stdout.flush()
    sys.exit(0)
if sys.argv[1:3] == ["branch", "create"]:
    record({"via": "cli", "argv": sys.argv[1:]})
    with open(os.path.join(home, "branches"), "a") as f:
        f.write(sys.argv[3] + "\\n")
    sys.exit(0)
if flag("cli-fails"):
    sys.exit(1)
record({"via": "cli", "argv": sys.argv[1:]})
""".replace("EXPORT_FILLER", str(EXPORT_FILLER)).replace("PIPE_CUT_BYTES", str(PIPE_CUT_BYTES))
FAKE_CLAUDE = """#!/usr/bin/env python3
import json, os, sys
root = ROOT
def flag(name):
    return os.path.exists(os.path.join(root, name))
prompt = sys.stdin.read()
with open(os.path.join(root, "writer-calls"), "a") as f:
    f.write(json.dumps({"argv": sys.argv[1:], "env": os.environ.get("FLAGRARE_CAREER_WRITER"), "prompt": prompt}) + "\\n")
if flag("writer-fails"):
    sys.exit(1)
label = "" if "broke the rules" in prompt or not flag("writer-labels") else " This was amplification."
facts = [json.loads(line) for line in prompt.splitlines() if line.startswith('{"id"')]
print("Here they are:")
retype = open(os.path.join(root, "writer-retypes")).read().strip() if flag("writer-retypes") else None
print(json.dumps({fact["id"]: {"type": retype or fact["type"], "entry": fact["fact"] + " (rewritten)" + label}
                  for fact in facts}))
"""
PLAIN_PATH = "/usr/bin:/bin"


class CareerHome:
    def __init__(self, root: Path):
        self.root = root
        self.career = root / CAREER
        self.career.mkdir(parents=True)

    def write(self, rel: str, value) -> None:
        path = self.career / rel
        path.write_text(value if isinstance(value, str) else json.dumps(value), encoding="utf-8")

    def config(self, career: dict, **skills) -> None:
        (self.root / CONFIG).write_text(json.dumps({"skills": {"career": career, **skills}}), encoding="utf-8")

    def install_cli(self) -> None:
        cli = self.root / ".resumancer" / "bin" / "resumancer"
        cli.parent.mkdir(parents=True)
        cli.write_text(FAKE_CLI)
        cli.chmod(0o755)
        self.install_writer()

    def install_writer(self) -> None:
        writer = self.root / ".local" / "bin" / "claude"
        writer.parent.mkdir(parents=True, exist_ok=True)
        writer.write_text(FAKE_CLAUDE.replace("ROOT", repr(str(self.root))))
        writer.chmod(0o755)

    def writer_calls(self) -> list[dict]:
        path = self.root / "writer-calls"
        return [json.loads(line) for line in path.read_text().splitlines()] if path.is_file() else []

    def flag(self, name: str, text: str = "") -> None:
        (self.root / name).write_text(text)

    def unflag(self, name: str) -> None:
        (self.root / name).unlink()

    def stored(self) -> list[str]:
        path = self.root / "store"
        return [json.loads(line)["content"] for line in path.read_text().splitlines()] if path.is_file() else []

    def calls(self) -> list[dict]:
        path = self.root / "cli-calls"
        if not path.is_file():
            return []
        return [json.loads(line) for line in path.read_text().splitlines()]

    def full(self) -> None:
        self.write("contributions.log.md", LOG)
        self.write("own-work.json", {"streams": [{"id": "export", "log_links": [OWN]}]})
        self.write("measurements.json", [
            {"id": "export-page", "stage": "after", "work": {"title": "Export page", "link": OWN},
             "result": {"sentence": "CSV requests fell from 12 to 2 a week"}},
            {"id": "tiny-fix", "stage": "skipped", "result": {"sentence": ""}}])
        self.write("initiatives.json", [
            {"id": "faster-ci", "title": "Faster CI", "status": "active", "proposal": {"metric": "median CI minutes"}},
            {"id": "maybe", "title": "Maybe later", "status": "candidate"}])
        self.write("promotion-map.json", {"target": {"target_level": {"value": "Senior Engineer"}}})


class Base(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.home = CareerHome(Path(self._tmp.name) / "home")
        patcher = mock.patch.dict(os.environ, {"PATH": PLAIN_PATH})
        patcher.start()
        self.addCleanup(patcher.stop)

    def remote_and_clone(self) -> Path:
        base = Path(self._tmp.name)
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(base / "remote.git")], check=True)
        clone = base / "backup"
        subprocess.run(["git", "clone", "-q", str(base / "remote.git"), str(clone)], check=True, capture_output=True)
        for key, value in (("user.name", "Test"), ("user.email", "test@example.com"), ("commit.gpgsign", "false")):
            subprocess.run(["git", "-C", str(clone), "config", key, value], check=True)
        return clone

    def remote_files(self) -> list[str]:
        out = subprocess.run(["git", "--git-dir", str(Path(self._tmp.name) / "remote.git"), "ls-tree", "-r",
                              "--name-only", "main"], capture_output=True, text=True)
        return sorted(out.stdout.split())

    def commits(self) -> int:
        out = subprocess.run(["git", "--git-dir", str(Path(self._tmp.name) / "remote.git"), "rev-list", "--count",
                              "main"], capture_output=True, text=True)
        return int(out.stdout.strip() or 0)


class ResumancerEntries(Base):
    def test_given_career_files_when_planned_then_each_fact_maps_to_one_entry_type(self):
        self.home.full()
        by_type, dates = {}, {}
        for entry in backup.pending(str(self.home.root)):
            by_type.setdefault(entry["type"], []).append(entry["content"])
            dates[entry["content"]] = entry["date"]
        self.assertEqual(len(by_type["build"]), 1)
        self.assertIn("Shipped the export page", by_type["build"][0])
        self.assertEqual(dates[by_type["build"][0]], "2026-10-01")
        self.assertEqual(len(by_type["impact"]), 2)
        self.assertTrue(any("CSV requests fell" in c for c in by_type["impact"]))
        self.assertTrue(any("Unblocked the data team" in c for c in by_type["impact"]))
        self.assertEqual(sorted(by_type["goal"]), ["Own Faster CI. Measured by: median CI minutes",
                                                   "Reach Senior Engineer"])

    def test_given_entries_sent_when_mirrored_again_then_nothing_is_sent_twice(self):
        self.home.full()
        self.home.install_cli()
        first = backup.mirror(str(self.home.root))
        second = backup.mirror(str(self.home.root))
        self.assertEqual((first["sent"], second["sent"]), (5, 0))
        self.assertEqual(len(self.home.calls()), 5)

    def test_given_resumancer_with_an_mcp_server_when_mirrored_then_entries_keep_their_real_date_and_stay_private(self):
        self.home.full()
        self.home.install_cli()
        backup.mirror(str(self.home.root))
        built = [c for c in self.home.calls() if c["type"] == "build"][0]
        self.assertEqual(built["via"], "mcp")
        noon_utc = datetime(2026, 10, 1, 12, tzinfo=timezone.utc)
        self.assertEqual(built["created_at"], int(noon_utc.timestamp() * 1000))
        self.assertEqual(built["tags"], [backup.TAG])
        self.assertTrue(all(not c.get("public") for c in self.home.calls()))

    def test_given_an_older_resumancer_without_mcp_when_mirrored_then_the_cli_gets_the_date_in_the_text(self):
        self.home.full()
        self.home.install_cli()
        self.home.flag("no-mcp")
        result = backup.mirror(str(self.home.root))
        self.assertEqual((result["sent"], result["via"]), (5, "cli"))
        dashed = [c["argv"] for c in self.home.calls() if "Unblocked" in c["argv"][-1]][0]
        self.assertEqual(dashed[:4], ["impact", "-t", "career", "--"])
        self.assertTrue(dashed[-1].startswith("2026-10-02: -Unblocked"))
        self.assertNotIn("--public", sum((c["argv"] for c in self.home.calls()), []))

    def test_given_resumancer_refuses_the_entries_when_mirrored_then_they_stay_pending(self):
        self.home.full()
        self.home.install_cli()
        self.home.flag("mcp-refuses")
        result = backup.mirror(str(self.home.root))
        self.assertEqual((result["sent"], result["failed"]), (0, 5))
        self.assertEqual(len(backup.pending(str(self.home.root))), 5)

    def test_given_resumancer_flags_its_answers_as_errors_when_mirrored_then_the_entries_stay_pending(self):
        self.home.full()
        self.home.install_cli()
        self.home.flag("mcp-is-error")
        self.assertEqual(backup.mirror(str(self.home.root))["sent"], 0)
        self.assertEqual(len(backup.pending(str(self.home.root))), 5)

    def test_given_one_entry_refused_when_mirrored_twice_then_only_that_one_is_sent_again(self):
        self.home.full()
        self.home.install_cli()
        self.home.flag("mcp-refuses", "Unblocked")
        first = backup.mirror(str(self.home.root))
        self.home.unflag("mcp-refuses")
        second = backup.mirror(str(self.home.root))
        self.assertEqual((first["sent"], first["failed"], second["sent"]), (4, 1, 1))
        self.assertEqual(len(self.home.stored()), 5)

    def test_given_an_older_resumancer_whose_cli_fails_when_mirrored_then_the_entries_stay_pending(self):
        self.home.full()
        self.home.install_cli()
        self.home.flag("no-mcp")
        self.home.flag("cli-fails")
        result = backup.mirror(str(self.home.root))
        self.assertEqual((result["sent"], result["failed"], result["via"]), (0, 5, "cli"))
        self.assertEqual(len(backup.pending(str(self.home.root))), 5)

    def test_given_resumancer_saves_an_entry_but_never_answers_when_mirrored_twice_then_nothing_is_saved_twice(self):
        self.home.full()
        self.home.install_cli()
        self.home.flag("mcp-hangs")
        with mock.patch.object(backup, "MCP_TIMEOUT_SECONDS", 1), \
                mock.patch.object(backup, "MCP_CLOSE_TIMEOUT_SECONDS", 1):
            started = time.monotonic()
            first = backup.mirror(str(self.home.root))
            took = time.monotonic() - started
        self.home.unflag("mcp-hangs")
        second = backup.mirror(str(self.home.root))
        self.assertEqual((first["sent"], first["failed"], "error" in first), (0, 5, True))
        self.assertLess(took, 10)
        self.assertEqual(second["sent"], 5)
        self.assertEqual(sorted(self.home.stored()), sorted(set(self.home.stored())))
        self.assertEqual(len(self.home.stored()), 5)

    def test_given_entries_without_a_usable_date_when_mirrored_then_they_are_sent_without_a_backdate(self):
        self.home.write("contributions.log.md", f"- 2026-02-31 | {OWN} | Fixed the flaky build | behavior: ownership\n")
        self.home.write("promotion-map.json", {"target": {"target_level": {"value": "Senior Engineer"}}})
        self.home.install_cli()
        backup.mirror(str(self.home.root))
        by_type = {call["type"]: call for call in self.home.calls()}
        self.assertNotIn("created_at", by_type["goal"])
        self.assertEqual(by_type["goal"]["content"], "Reach Senior Engineer (rewritten)")
        self.assertNotIn("created_at", by_type["impact"])
        self.assertTrue(by_type["impact"]["content"].startswith("2026-02-31: Fixed the flaky build"))

    def test_given_a_result_measured_weeks_before_its_last_edit_when_mirrored_then_it_keeps_the_measured_date(self):
        self.home.write("measurements.json", [
            {"id": "export-page", "stage": "after", "work": {"title": "Export page", "link": OWN},
             "checks": [{"done_at": "2026-10-20"}, {"done_at": None}],
             "result": {"sentence": "CSV requests fell from 12 to 2 a week"}, "updated_at": "2026-11-30"}])
        self.home.install_cli()
        backup.mirror(str(self.home.root))
        measured = datetime(2026, 10, 20, 12, tzinfo=timezone.utc)
        self.assertEqual(self.home.calls()[0]["created_at"], int(measured.timestamp() * 1000))

    def test_given_mark_only_when_mirrored_then_entries_are_recorded_without_calling_the_cli(self):
        self.home.full()
        self.home.install_cli()
        backup.mirror(str(self.home.root), mark_only=True)
        self.assertEqual(self.home.calls(), [])
        self.assertEqual(backup.pending(str(self.home.root)), [])

    def test_given_another_mirror_is_running_when_mirrored_then_nothing_is_sent_twice(self):
        self.home.full()
        self.home.install_cli()
        (self.home.career / backup.MIRROR_LOCK_DIR).mkdir()
        self.assertEqual(backup.mirror(str(self.home.root))["sent"], 0)
        self.assertEqual(self.home.calls(), [])

    def test_given_nothing_to_send_when_mirrored_then_the_first_mirror_still_counts_as_done(self):
        self.home.install_cli()
        backup.mirror(str(self.home.root))
        self.assertTrue(backup.status(str(self.home.root))["resumancer"]["first_mirror_done"])

    def test_given_a_new_log_line_after_a_mirror_when_mirrored_then_only_it_is_sent(self):
        self.home.full()
        self.home.install_cli()
        backup.mirror(str(self.home.root), mark_only=True)
        self.home.write("contributions.log.md", LOG + f"- 2026-10-05 | {HELP}#2 | Reviewed the cache design | behavior: influence\n")
        backup.mirror(str(self.home.root))
        self.assertEqual([c["type"] for c in self.home.calls()], ["impact"])


class EntryWriting(Base):
    def test_given_career_notes_when_mirrored_then_resumancer_gets_the_rewritten_entries_never_the_raw_notes(self):
        self.home.full()
        self.home.install_cli()
        backup.mirror(str(self.home.root))
        contents = [call["content"] for call in self.home.calls()]
        self.assertEqual(len(contents), 5)
        self.assertTrue(all(content.endswith("(rewritten)") for content in contents))

    def test_given_the_writer_fails_when_mirrored_then_nothing_is_sent_and_every_entry_stays_pending(self):
        self.home.full()
        self.home.install_cli()
        self.home.flag("writer-fails")
        report = backup.mirror(str(self.home.root))
        self.assertEqual((report["sent"], report["failed"]), (0, 5))
        self.assertIn("writer", report["error"])
        self.assertEqual(self.home.calls(), [])
        self.assertEqual(len(backup.pending(str(self.home.root))), 5)

    def test_given_no_writer_installed_when_mirrored_then_nothing_is_sent(self):
        self.home.full()
        self.home.install_cli()
        (self.home.root / ".local" / "bin" / "claude").unlink()
        self.assertEqual(backup.mirror(str(self.home.root))["sent"], 0)
        self.assertEqual(self.home.calls(), [])

    def test_given_entries_written_for_a_preview_when_mirrored_then_only_the_others_are_written(self):
        self.home.full()
        self.home.install_cli()
        shown = backup.preview(str(self.home.root))
        backup.mirror(str(self.home.root))
        last_prompt = self.home.writer_calls()[-1]["prompt"]
        self.assertEqual(last_prompt.count('{"id"'), 5 - len(shown["entries"]))

    def test_given_an_about_line_when_entries_are_written_then_the_writer_runs_alone_with_that_context(self):
        self.home.full()
        self.home.install_cli()
        self.home.config({"resumancer": {"about": "I build food ordering for a fitness app."}})
        backup.mirror(str(self.home.root))
        call = self.home.writer_calls()[0]
        self.assertIn("I build food ordering for a fitness app.", call["prompt"])
        self.assertEqual(call["env"], "1")
        self.assertIn(json.dumps({"disableAllHooks": True}), call["argv"])
        self.assertEqual(call["argv"][call["argv"].index("--model") + 1], "sonnet")

    def test_given_pending_entries_when_previewed_then_it_shows_the_rewrites_and_sends_nothing(self):
        self.home.full()
        self.home.install_cli()
        shown = backup.preview(str(self.home.root))
        self.assertEqual(len(shown["entries"]), backup.PREVIEW_COUNT)
        self.assertTrue(all(item["entry"].endswith("(rewritten)") for item in shown["entries"]))
        self.assertEqual(self.home.calls(), [])
        self.assertEqual(len(backup.pending(str(self.home.root))), 5)

    def test_given_entries_sent_as_raw_notes_when_rewritten_then_they_are_replaced_and_edited_ones_stay(self):
        self.home.full()
        self.home.install_cli()
        raw = [planned["content"] for planned in backup.pending(str(self.home.root))]
        rows = [{"id": number, "content": content} for number, content in enumerate(raw + ["My own edited entry"])]
        (self.home.root / "store").write_text("".join(json.dumps(row) + "\n" for row in rows))
        backup.mirror(str(self.home.root), mark_only=True)
        report = backup.rewrite(str(self.home.root))
        self.assertEqual((report["taken_back"], report["then"]["sent"]), (5, 5))
        left = self.home.stored()
        self.assertEqual(len(left), 6)
        self.assertIn("My own edited entry", left)
        self.assertFalse(set(raw) & set(left))


class EntryOrderAndGoals(Base):
    def test_given_facts_from_different_days_when_mirrored_then_they_are_sent_oldest_first_and_undated_last(self):
        self.home.write("contributions.log.md", f"- 2026-10-05 | {HELP} | Late review | behavior: influence\n"
                                                f"- 2026-09-01 | {OWN} | Early build | behavior: ownership\n")
        self.home.write("promotion-map.json", {"target": {"target_level": {"value": "Senior Engineer"}}})
        self.home.install_cli()
        backup.mirror(str(self.home.root))
        order = [call["content"] for call in self.home.calls()]
        self.assertEqual([content.split(" ")[:2] for content in order],
                         [["Early", "build"], ["Late", "review"], ["Reach", "Senior"]])

    def test_given_a_promotion_target_with_context_when_planned_then_the_goal_note_carries_it(self):
        self.home.write("promotion-map.json", {"target": {
            "target_level": {"value": "Senior Engineer", "checked_at": "2026-09-30"},
            "current_level": {"value": "Engineer III"}, "cycle": {"value": "January 2027 cycle"},
            "why": "More say in what gets built", "more_of": ["leading product work end to end"],
            "level_is_terminal": {"value": True}}})
        goal = next(p for p in backup.planned_entries(str(self.home.root)) if p["type"] == "goal")
        for detail in ("Reach Senior Engineer", "Current level: Engineer III", "January 2027 cycle",
                       "More say in what gets built", "leading product work end to end"):
            self.assertIn(detail, goal["content"])
        self.assertNotIn("last promotion", goal["content"])
        self.assertEqual(goal["date"], "2026-09-30")

    def test_given_an_initiative_with_a_proposal_when_planned_then_the_goal_note_carries_problem_baseline_and_deadline(self):
        self.home.write("initiatives.json", [{"id": "ci", "title": "Faster CI", "status": "active", "proposal": {
            "metric": "median CI minutes", "problem": "CI takes 40 minutes", "baseline": "40 minutes",
            "by": "2026-11-04", "lever": "I own the build config"}}])
        goal = next(p for p in backup.planned_entries(str(self.home.root)) if p["type"] == "goal")
        for detail in ("Own Faster CI", "Measured by: median CI minutes", "Problem: CI takes 40 minutes",
                       "Starting point: 40 minutes", "Deadline: 2026-11-04", "My part: I own the build config"):
            self.assertIn(detail, goal["content"])

    def test_given_rewritten_goals_already_sent_when_rewritten_by_type_then_only_goals_are_written_again(self):
        self.home.full()
        self.home.install_cli()
        backup.mirror(str(self.home.root))
        before = len(self.home.writer_calls())
        report = backup.rewrite(str(self.home.root), {"goal"})
        self.assertEqual((report["taken_back"], report["then"]["sent"]), (2, 2))
        self.assertEqual(self.home.writer_calls()[before]["prompt"].count('{"id"'), 2)
        self.assertEqual(len(self.home.stored()), 5)


    def test_given_entries_already_rewritten_when_rewritten_without_a_type_then_they_are_resent_without_new_writing(self):
        self.home.full()
        self.home.install_cli()
        backup.mirror(str(self.home.root))
        before, texts = len(self.home.writer_calls()), sorted(self.home.stored())
        report = backup.rewrite(str(self.home.root))
        self.assertEqual((report["taken_back"], report["then"]["sent"]), (5, 5))
        self.assertEqual(len(self.home.writer_calls()), before)
        self.assertEqual(sorted(self.home.stored()), texts)


class WriterRuleCheck(Base):
    def test_given_the_writer_labels_an_entry_when_mirrored_then_it_is_written_again_without_the_label(self):
        self.home.full()
        self.home.install_cli()
        self.home.flag("writer-labels")
        backup.mirror(str(self.home.root))
        contents = [call["content"] for call in self.home.calls()]
        self.assertEqual(len(contents), 5)
        self.assertFalse(any("amplification" in content for content in contents))
        self.assertEqual(len(self.home.writer_calls()), 2)


class WriterTypes(Base):
    def test_given_the_writer_judges_a_different_type_when_mirrored_then_the_entry_goes_with_that_type_and_goals_stay_goals(self):
        self.home.full()
        self.home.install_cli()
        (self.home.root / "writer-retypes").write_text("reflection")
        backup.mirror(str(self.home.root))
        self.assertEqual(sorted(call["type"] for call in self.home.calls()),
                         ["goal", "goal", "reflection", "reflection", "reflection"])

    def test_given_text_saved_before_types_were_judged_when_mirrored_then_the_note_type_is_kept_and_nothing_is_rewritten(self):
        self.home.full()
        self.home.install_cli()
        self.home.write("resumancer-text.json", {item["key"]: f"Old text {n}" for n, item in enumerate(backup.pending(str(self.home.root)))})
        backup.mirror(str(self.home.root))
        self.assertEqual(self.home.writer_calls(), [])
        self.assertEqual(sorted(call["type"] for call in self.home.calls()), ["build", "goal", "goal", "impact", "impact"])


class CareerBranch(Base):
    def test_given_a_career_branch_when_mirrored_then_it_is_created_private_once_and_every_entry_goes_to_it(self):
        self.home.full()
        self.home.install_cli()
        self.home.config({"resumancer": {"enabled": True, "branch": "acme"}})
        backup.mirror(str(self.home.root))
        self.home.write("contributions.log.md", LOG + f"- 2026-10-05 | {HELP}#2 | Reviewed the cache design | behavior: influence\n")
        backup.mirror(str(self.home.root))
        calls = self.home.calls()
        creates = [call["argv"] for call in calls if call.get("argv", [])[:2] == ["branch", "create"]]
        self.assertEqual(creates, [["branch", "create", "acme", "--private"]])
        entries = [call for call in calls if call["via"] == "mcp"]
        self.assertEqual(len(entries), 6)
        self.assertTrue(all(call["branch"] == "acme" for call in entries))

    def test_given_no_career_branch_when_mirrored_then_entries_go_to_the_default_branch(self):
        self.home.full()
        self.home.install_cli()
        backup.mirror(str(self.home.root))
        self.assertTrue(all("branch" not in call for call in self.home.calls()))


class HistoryBackfill(Base):
    def test_given_backfilled_history_when_mirrored_then_each_fact_goes_over_once_with_its_date_in_order(self):
        self.home.write("contributions.log.md", f"- 2026-10-01 | {OWN} | Shipped the export page | behavior: ownership\n")
        self.home.write("history.json", [
            {"date": "2025-11-03", "type": "build", "note": "Led the checkout redesign", "links": ["https://x/pr/1"]},
            {"date": "2025-09-20", "type": "impact", "note": "Unblocked the data team", "links": []},
            {"date": "2025-10-01", "type": "nonsense", "note": "Ignored"},
            {"date": "2025-10-02", "type": "build", "note": "  "}])
        self.home.install_cli()
        backup.mirror(str(self.home.root))
        calls = self.home.calls()
        self.assertEqual([call["content"].split(" ")[0] for call in calls], ["Unblocked", "Led", "Shipped"])
        self.assertIn("https://x/pr/1", calls[1]["content"])
        self.assertEqual(calls[0]["created_at"], backup.created_at_ms("2025-09-20"))
        self.assertEqual(backup.mirror(str(self.home.root))["sent"], 0)


class BackupSync(Base):
    def test_given_a_backup_repo_when_synced_then_career_board_and_resumancer_reach_the_remote(self):
        self.home.full()
        self.home.install_cli()
        clone = self.remote_and_clone()
        board = Path(self._tmp.name) / "board"
        board.mkdir()
        (board / "data.json").write_text('{"items": []}')
        self.home.config({"backup": {"repo_dir": str(clone)}, "resumancer": {"enabled": True},
                          "board": {"dir": str(board)}})
        report = backup.sync(str(self.home.root))
        self.assertEqual(report["backup"], "pushed")
        files = self.remote_files()
        self.assertIn("career/contributions.log.md", files)
        self.assertIn("board/data.json", files)
        self.assertIn("resumancer/entries.json", files)
        exported = json.loads((clone / "resumancer" / "entries.json").read_text())
        self.assertEqual((len(exported), exported[0]), (EXPORTED_ENTRIES, {"content": "from the fake"}))

    def test_given_resumancer_on_but_no_first_mirror_when_synced_then_nothing_is_backfilled(self):
        self.home.full()
        self.home.install_cli()
        self.home.config({"resumancer": {"enabled": True}})
        backup.sync(str(self.home.root))
        self.assertEqual(self.home.calls(), [])

    def test_given_resumancer_on_after_a_first_mirror_when_a_win_is_logged_then_sync_sends_it(self):
        self.home.full()
        self.home.install_cli()
        self.home.config({"resumancer": {"enabled": True}})
        backup.mirror(str(self.home.root), mark_only=True)
        self.home.write("contributions.log.md", LOG + f"- 2026-10-05 | {OWN} | Shipped the export filters | behavior: ownership\n")
        backup.sync(str(self.home.root))
        self.assertEqual([c["type"] for c in self.home.calls()], ["build"])

    def test_given_nothing_changed_when_synced_again_then_no_new_commit(self):
        self.home.full()
        clone = self.remote_and_clone()
        self.home.config({"backup": {"repo_dir": str(clone)}})
        backup.sync(str(self.home.root))
        before = self.commits()
        self.assertEqual(backup.sync(str(self.home.root))["backup"], "no changes")
        self.assertEqual(self.commits(), before)

    def test_given_an_emptied_career_folder_when_synced_then_the_backup_keeps_every_file(self):
        self.home.full()
        clone = self.remote_and_clone()
        self.home.config({"backup": {"repo_dir": str(clone)}})
        backup.sync(str(self.home.root))
        for path in self.home.career.iterdir():
            path.unlink()
        backup.sync(str(self.home.root))
        self.assertIn("career/contributions.log.md", self.remote_files())

    def test_given_a_half_restored_career_folder_when_synced_then_the_backup_keeps_the_missing_files(self):
        self.home.full()
        clone = self.remote_and_clone()
        self.home.config({"backup": {"repo_dir": str(clone)}})
        backup.sync(str(self.home.root))
        (self.home.career / "initiatives.json").unlink()
        backup.sync(str(self.home.root))
        self.assertIn("career/initiatives.json", self.remote_files())

    def test_given_a_crashed_sync_left_an_old_lock_when_synced_then_it_takes_over_and_releases_it(self):
        self.home.full()
        clone = self.remote_and_clone()
        self.home.config({"backup": {"repo_dir": str(clone)}})
        lock = clone / backup.LOCK_DIR
        lock.mkdir()
        old = time.time() - backup.STALE_LOCK_SECONDS - 60
        os.utime(lock, (old, old))
        self.assertEqual(backup.sync(str(self.home.root))["backup"], "pushed")
        self.assertFalse(lock.exists())

    def test_given_a_commit_that_fails_when_synced_then_the_error_goes_to_the_log_file(self):
        self.home.full()
        clone = self.remote_and_clone()
        hook = clone / ".git" / "hooks" / "pre-commit"
        hook.write_text("#!/bin/sh\necho refused >&2\nexit 1\n")
        hook.chmod(0o755)
        self.home.config({"backup": {"repo_dir": str(clone)}})
        self.assertEqual(backup.sync(str(self.home.root))["backup"], "commit failed")
        self.assertIn("refused", (clone / backup.LOG_FILE).read_text())

    def test_given_a_folder_that_is_not_a_clone_when_synced_then_it_says_so_and_writes_nothing(self):
        self.home.full()
        folder = Path(self._tmp.name) / "typo"
        folder.mkdir()
        self.home.config({"backup": {"repo_dir": str(folder)}})
        self.assertEqual(backup.sync(str(self.home.root))["backup"], "not a git clone")
        self.assertEqual(list(folder.iterdir()), [])

    def test_given_a_clone_without_a_remote_when_synced_then_it_says_so(self):
        self.home.full()
        clone = self.remote_and_clone()
        subprocess.run(["git", "-C", str(clone), "remote", "remove", "origin"], check=True)
        self.home.config({"backup": {"repo_dir": str(clone)}})
        self.assertEqual(backup.sync(str(self.home.root))["backup"], "no origin remote")

    def test_given_the_backup_was_pushed_from_another_machine_when_synced_then_it_rebases_and_pushes(self):
        self.home.full()
        clone = self.remote_and_clone()
        self.home.config({"backup": {"repo_dir": str(clone)}})
        backup.sync(str(self.home.root))
        other = Path(self._tmp.name) / "other"
        subprocess.run(["git", "clone", "-q", str(Path(self._tmp.name) / "remote.git"), str(other)], check=True,
                       capture_output=True)
        (other / "career" / "voice.md").write_text("from the other laptop")
        for args in (["add", "-A"], ["-c", "user.name=T", "-c", "user.email=t@example.com", "commit", "-qm", "x"],
                     ["push", "-q"]):
            subprocess.run(["git", "-C", str(other), *args], check=True, capture_output=True)
        self.home.write("contributions.log.md", LOG + f"- 2026-10-06 | {HELP}#3 | Paired on a flaky test | behavior: influence\n")
        self.assertEqual(backup.sync(str(self.home.root))["backup"], "pushed")
        self.assertIn("career/voice.md", self.remote_files())

    def test_given_the_export_fails_after_a_good_backup_when_synced_then_the_saved_export_stays(self):
        self.home.full()
        self.home.install_cli()
        clone = self.remote_and_clone()
        self.home.config({"backup": {"repo_dir": str(clone)}, "resumancer": {"enabled": True}})
        backup.sync(str(self.home.root))
        cli = self.home.root / ".resumancer" / "bin" / "resumancer"
        cli.write_text("#!/bin/sh\nexit 1\n")
        backup.sync(str(self.home.root))
        self.assertEqual(len(json.loads((clone / "resumancer" / "entries.json").read_text())), EXPORTED_ENTRIES)

    def test_given_the_board_set_under_the_old_config_name_when_synced_then_it_is_still_backed_up(self):
        self.home.full()
        clone = self.remote_and_clone()
        board = Path(self._tmp.name) / "board"
        board.mkdir()
        (board / "data.json").write_text("{}")
        self.home.config({"backup": {"repo_dir": str(clone)}}, **{"senior-scan": {"board": {"dir": str(board)}}})
        backup.sync(str(self.home.root))
        self.assertIn("board/data.json", self.remote_files())

    def test_given_another_sync_holds_the_lock_when_synced_then_it_skips(self):
        self.home.full()
        clone = self.remote_and_clone()
        self.home.config({"backup": {"repo_dir": str(clone)}})
        (clone / backup.LOCK_DIR).mkdir()
        self.assertEqual(backup.sync(str(self.home.root))["backup"], "another sync is running")
        self.assertEqual(self.remote_files(), [])

    def test_given_a_push_that_fails_when_synced_then_the_error_goes_to_the_log_file(self):
        self.home.full()
        clone = self.remote_and_clone()
        subprocess.run(["git", "-C", str(clone), "remote", "set-url", "origin", str(Path(self._tmp.name) / "gone.git")],
                       check=True)
        self.home.config({"backup": {"repo_dir": str(clone)}})
        self.assertEqual(backup.sync(str(self.home.root))["backup"], "committed, push failed")
        self.assertIn("push failed", (clone / backup.LOG_FILE).read_text())


class StopHook(Base):
    def run_hook(self) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(LIB / "backup.py"), "--home", str(self.home.root), "hook"],
                              capture_output=True, text=True, timeout=10)

    def test_given_nothing_configured_when_the_hook_runs_then_it_exits_quietly_and_touches_nothing(self):
        self.home.full()
        self.home.install_cli()
        out = self.run_hook()
        self.assertEqual((out.returncode, out.stdout, out.stderr), (0, "", ""))
        self.assertEqual(self.home.calls(), [])
        self.assertFalse((self.home.career / backup.SENT_FILE).exists())

    def test_given_a_backup_set_up_when_the_hook_runs_then_the_career_files_reach_the_remote(self):
        self.home.full()
        clone = self.remote_and_clone()
        self.home.config({"backup": {"repo_dir": str(clone)}})
        started = time.time()
        out = self.run_hook()
        self.assertEqual((out.returncode, out.stdout), (0, ""))
        self.assertLess(time.time() - started, 5)
        deadline = time.time() + 30
        while "career/contributions.log.md" not in self.remote_files() and time.time() < deadline:
            time.sleep(0.2)
        self.assertIn("career/contributions.log.md", self.remote_files())

    def test_given_nothing_configured_when_the_hook_runs_then_no_background_sync_starts(self):
        with mock.patch.object(backup.subprocess, "Popen") as popen:
            backup.hook(str(self.home.root))
        popen.assert_not_called()

    def test_given_the_hook_runs_inside_the_entry_writer_when_called_then_no_sync_starts(self):
        self.home.config({"backup": {"repo_dir": str(self.remote_and_clone())}})
        with mock.patch.dict(os.environ, {backup.WRITER_ENV: "1"}), mock.patch("subprocess.Popen") as popen:
            backup.hook(str(self.home.root))
        popen.assert_not_called()

    def test_given_a_broken_config_when_the_hook_runs_then_it_still_exits_quietly(self):
        (self.home.root / CONFIG).write_text("{not json")
        out = self.run_hook()
        self.assertEqual((out.returncode, out.stdout, out.stderr), (0, "", ""))

    def test_given_the_plugin_hooks_file_when_read_then_the_stop_hook_runs_the_backup(self):
        config = json.loads((HOOKS / "hooks.json").read_text())
        commands = [hook["command"] for group in config["hooks"].get("Stop", []) for hook in group.get("hooks", [])]
        self.assertTrue(any(c.endswith("lib/career/backup.py hook") for c in commands))


class CommandLine(Base):
    def cli(self, *args: str) -> dict:
        out = subprocess.run([sys.executable, str(LIB / "backup.py"), "--home", str(self.home.root), *args],
                             capture_output=True, text=True, timeout=30, check=True)
        return json.loads(out.stdout)

    def test_given_career_files_when_mirror_plan_runs_then_it_counts_entries_by_type(self):
        self.home.full()
        plan = self.cli("mirror-plan")
        self.assertEqual((plan["count"], plan["by_type"]), (5, {"build": 1, "impact": 2, "goal": 2, "reflection": 0}))

    def test_given_resumancer_installed_when_mirror_runs_from_the_command_line_then_entries_arrive_with_their_dates(self):
        self.home.full()
        self.home.install_cli()
        report = self.cli("mirror")
        self.assertEqual((report["sent"], report["via"]), (5, "mcp"))
        self.assertEqual(sum("created_at" in call for call in self.home.calls()), 2)
        self.assertEqual(self.cli("status")["resumancer"]["pending"], 0)

    def test_given_mark_only_on_the_command_line_when_run_then_status_shows_nothing_pending(self):
        self.home.full()
        self.home.install_cli()
        self.cli("mirror", "--mark-only")
        self.assertEqual(self.cli("status")["resumancer"], {"installed": True, "enabled": False,
                                                            "first_mirror_done": True, "pending": 0})
        self.assertEqual(self.home.calls(), [])


class Restore(Base):
    def test_given_a_new_laptop_when_restored_then_missing_files_come_back_and_existing_ones_stay(self):
        self.home.full()
        clone = self.remote_and_clone()
        self.home.config({"backup": {"repo_dir": str(clone)}})
        backup.sync(str(self.home.root))
        (self.home.career / "initiatives.json").unlink()
        self.home.write("voice.md", "written on the new laptop")
        (clone / "career" / "voice.md").write_text("old voice")
        result = backup.restore(str(self.home.root))
        self.assertEqual(result["restored"], 1)
        self.assertTrue((self.home.career / "initiatives.json").is_file())
        self.assertEqual((self.home.career / "voice.md").read_text(), "written on the new laptop")


class RepoCheck(Base):
    def fake_gh(self, private: bool) -> None:
        bin_dir = Path(self._tmp.name) / "bin"
        bin_dir.mkdir(exist_ok=True)
        gh = bin_dir / "gh"
        gh.write_text(f"#!/bin/sh\necho '{{\"isPrivate\": {str(private).lower()}}}'\n")
        gh.chmod(0o755)
        os.environ["PATH"] = f"{bin_dir}:{PLAIN_PATH}"

    def test_given_a_private_repo_when_checked_then_it_says_private(self):
        clone = self.remote_and_clone()
        self.fake_gh(True)
        self.assertIs(backup.check_repo(clone)["private"], True)

    def test_given_a_public_repo_when_checked_then_it_says_not_private(self):
        clone = self.remote_and_clone()
        self.fake_gh(False)
        self.assertIs(backup.check_repo(clone)["private"], False)

    def test_given_no_gh_when_checked_then_privacy_is_unknown(self):
        self.assertIsNone(backup.check_repo(self.remote_and_clone())["private"])

    def test_given_a_clone_without_a_remote_when_checked_then_the_remote_is_missing(self):
        clone = self.remote_and_clone()
        subprocess.run(["git", "-C", str(clone), "remote", "remove", "origin"], check=True)
        self.assertIsNone(backup.check_repo(clone)["remote"])

    def test_given_a_folder_that_is_not_a_clone_when_checked_then_it_says_so(self):
        self.assertFalse(backup.check_repo(Path(self._tmp.name))["is_git"])

    def test_given_a_clone_when_checked_then_its_remote_is_reported(self):
        clone = self.remote_and_clone()
        self.assertTrue(backup.check_repo(clone)["remote"].endswith("remote.git"))


if __name__ == "__main__":
    unittest.main()
