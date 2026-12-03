#!/usr/bin/env python3
"""Back up the career files to a private git repo, and copy career entries into Resumancer.

Both are optional and set in ~/.claude/skills/flagrare/config.json:

  "skills": { "career": {
      "backup": { "repo_dir": "~/career-data" },
      "resumancer": { "enabled": true } } }

Commands:
  status                 what is set up, as JSON
  check-repo <dir>       whether <dir> is a git clone with a private remote, as JSON
  mirror-plan            the Resumancer entries not sent yet, as JSON
  preview [--count N]    the first N of them as the entry writer rewrites them, as JSON
  mirror [--mark-only]   send them (or only record them as sent, to skip a backfill)
  rewrite [--type T]     take back the entries the mirror sent and send them again in date order;
                         --type T also has the writer write that type again
  hook                   the Stop hook: returns at once, then mirrors and syncs in the background
  sync                   mirror and sync now, in the foreground
  restore                copy career files from the backup that are missing here (never overwrites)

This script writes its files itself, since the Stop hook has no skill to apply a plan.
"""
from __future__ import annotations

import argparse
import calendar
import hashlib
import json
import os
import queue
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from datetime import date, datetime
from pathlib import Path

import career_state

SENT_FILE = "resumancer-sent.json"
TEXT_FILE = "resumancer-text.json"
HISTORY_FILE = "history.json"
WRITER_PROMPT = Path(__file__).resolve().parent / "resumancer-writer.md"
# Set for the writer's own session, so its Stop hook does not start another mirror.
WRITER_ENV = "FLAGRARE_CAREER_WRITER"
WRITER_MODEL = "sonnet"
WRITER_BATCH = 15
WRITER_TIMEOUT_SECONDS = 300
PREVIEW_COUNT = 3
# Things the writer is told to leave out but sometimes keeps; an entry with one is written once more.
BROKEN_RULES = re.compile(r"\bamplification\b|\b(?:Skill|Impact):|https?://|\b[A-Z]{2,}-\d+\b|\u2014"
                          r"|\b(?:he|she|him|his|her|hers|himself|herself)\b", re.IGNORECASE)
RETRY_NOTE = ("\n\nAn earlier answer for these facts broke the rules above: it labelled the kind of work, "
              "kept a link, a ticket id or an em dash, or called someone he or she. Write them again without any of that.")
MIRROR_LOCK_DIR = ".resumancer-mirror.lock"
LOCK_DIR = ".sync.lock"
LOG_FILE = ".sync.log"
STALE_LOCK_SECONDS = 600
CLI_TIMEOUT_SECONDS = 30
MCP_TIMEOUT_SECONDS = 30
MCP_CLOSE_TIMEOUT_SECONDS = 5
MCP_PROTOCOL = "2025-06-18"
MCP_CLIENT = {"name": "flagrare-career", "version": "1"}
# Noon UTC keeps the entry on its own calendar day in every time zone from UTC-11 to UTC+11.
BACKDATE_HOUR_UTC = 12
SECONDS_PER_HOUR = 3600
MS_PER_SECOND = 1000
ISO_DATE_LENGTH = len("2026-01-31")
GIT_TIMEOUT_SECONDS = 120
GH_TIMEOUT_SECONDS = 30
RESULT_STAGES = ("after", "past")
TAG = "career"
BUILD, IMPACT, GOAL, REFLECTION = "build", "impact", "goal", "reflection"
ENTRY_TYPES = (BUILD, IMPACT, GOAL, REFLECTION)
# The writer judges each fact's type from what it says; the source's type is only a first guess.
WRITER_TYPES = ENTRY_TYPES
# Part of every saved key in resumancer-sent.json: changing it makes the next mirror send everything again.
DIGEST_LENGTH = 16
# "senior-scan" is the old name of the career config block; older configs keep the board there.
BOARD_CONFIG_KEYS = ("career", "senior-scan")
BACKED_UP_FOLDERS = ("career", "board", "resumancer")


def run(command: list[str], timeout: int, **options) -> subprocess.CompletedProcess:
    return subprocess.run(command, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=timeout, **options)


def git_env() -> dict:
    # The hook runs with no terminal: a credential prompt would hang until the timeout instead of failing.
    return {**os.environ, "GIT_TERMINAL_PROMPT": "0"}


def expand(path: str, home: str) -> Path:
    return Path(home + path[1:] if path.startswith("~") else path)


def load_config(home: str) -> dict:
    try:
        config = json.loads(Path(career_state.paths(home)["config"]).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return config if isinstance(config, dict) else {}


def block(config: dict, *keys: str) -> dict:
    """The nested dict at keys, or {} when any level is missing or not a dict."""
    current = config
    for key in keys:
        current = current.get(key) if isinstance(current, dict) else None
    return current if isinstance(current, dict) else {}


def repo_dir(config: dict, home: str) -> Path | None:
    path = block(config, "skills", "career", "backup").get("repo_dir")
    return expand(str(path), home) if path else None


def resumancer_on(config: dict) -> bool:
    return block(config, "skills", "career", "resumancer").get("enabled") is True


def board_dir(config: dict, home: str) -> Path | None:
    for name in BOARD_CONFIG_KEYS:
        path = block(config, "skills", name, "board").get("dir")
        if path:
            return expand(str(path), home)
    return None


def resumancer_bin(home: str) -> str | None:
    found = shutil.which("resumancer")
    if found:
        return found
    default = Path(home) / ".resumancer" / "bin" / "resumancer"
    return str(default) if default.is_file() and os.access(default, os.X_OK) else None


def read_json(path: str, default):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def digest(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:DIGEST_LENGTH]


def entry(key: str, kind: str, content: str, day: str | None = None) -> dict:
    return {"key": key, "type": kind, "content": content, "date": day}


def created_at_ms(day: str | None) -> int | None:
    try:
        parsed = date.fromisoformat(day[:ISO_DATE_LENGTH])
    except (TypeError, ValueError):
        return None
    return (calendar.timegm(parsed.timetuple()) + BACKDATE_HOUR_UTC * SECONDS_PER_HOUR) * MS_PER_SECOND


def dated_content(planned: dict) -> str:
    return f"{planned['date']}: {planned['content']}" if planned.get("date") else planned["content"]


def log_entries(home: str, paths: dict) -> list[dict]:
    streams = read_json(paths["own_work"], {}).get("streams") or []
    own_links = {link for stream in streams if isinstance(stream, dict) for link in (stream.get("log_links") or [])}
    entries = []
    for line in career_state.read_contributions(home):
        match = career_state.LOG_LINE.match(line)
        if not match:
            continue
        day, link, sentence = match.group(1), match.group(2), match.group(3)
        entries.append(entry("log:" + digest(line), BUILD if link in own_links else IMPACT, f"{sentence} {link}", day))
    return entries


def history_entries(home: str) -> list[dict]:
    """Facts from before the career log existed, backfilled once: [{"date", "type", "note", "links"}]."""
    entries = []
    for fact in read_json(str(Path(career_state.paths(home)["career_dir"]) / HISTORY_FILE), []) or []:
        if not isinstance(fact, dict) or fact.get("type") not in ENTRY_TYPES or not str(fact.get("note", "")).strip():
            continue
        note = " ".join([str(fact["note"]).strip()] + [str(link) for link in fact.get("links") or []])
        entries.append(entry("history:" + digest(f"{fact.get('date')}|{fact['note']}"), fact["type"], note,
                             fact.get("date")))
    return entries


def measured_on(measurement: dict) -> str | None:
    # updated_at moves with every later edit, so it is the last choice.
    checked = [check.get("done_at") for check in measurement.get("checks") or []
               if isinstance(check, dict) and check.get("done_at")]
    run_at = (measurement.get("source") or {}).get("run_at")
    return max(checked, default=None) or run_at or measurement.get("updated_at") or measurement.get("created_at")


def measurement_entries(paths: dict) -> list[dict]:
    entries = []
    for measurement in read_json(paths["measurements"], []) or []:
        if not isinstance(measurement, dict) or measurement.get("stage") not in RESULT_STAGES:
            continue
        sentence = ((measurement.get("result") or {}).get("sentence") or "").strip()
        if not sentence:
            continue
        work = measurement.get("work") or {}
        text = f"{work.get('title', measurement.get('id'))}: {sentence} {work.get('link', '')}".strip()
        entries.append(entry(f"measure:{measurement.get('id')}:{digest(sentence)}", IMPACT, text,
                             measured_on(measurement)))
    return entries


# A goal is read alone too, so it carries what it is for, where it stands and how it will be judged.
INITIATIVE_DETAILS = (("metric", "Measured by"), ("problem", "Problem"), ("hypothesis", "Bet"),
                      ("baseline", "Starting point"), ("target", "Target"), ("by", "Deadline"),
                      ("lever", "My part"), ("owner_check", "How it became mine"))
PROMOTION_DETAILS = (("current_level", "Current level"), ("cycle", "Promotion cycle"), ("why", "Why I want it"),
                     ("more_of", "Work I want more of"), ("less_of", "Work I want less of"))


def plain(value) -> str:
    if isinstance(value, dict):
        value = value.get("value")
    if isinstance(value, list):
        value = "; ".join(str(item) for item in value if item)
    return str(value).strip() if value not in (None, "") else ""


def with_details(head: str, source: dict, details: tuple) -> str:
    parts = [f"{label}: {plain(source.get(field))}" for field, label in details if plain(source.get(field))]
    return ". ".join([head] + parts)


def goal_entries(paths: dict) -> list[dict]:
    entries = []
    for initiative in read_json(paths["initiatives"], []) or []:
        if not isinstance(initiative, dict) or initiative.get("status") != "active":
            continue
        text = with_details(f"Own {initiative.get('title', initiative.get('id'))}",
                            initiative.get("proposal") or {}, INITIATIVE_DETAILS)
        entries.append(entry(f"initiative:{initiative.get('id')}", GOAL, text, initiative.get("active_at")))
    target_block = block(read_json(paths["map_json"], {}), "target")
    target = plain(target_block.get("target_level"))
    if target:
        text = with_details(f"Reach {target}", target_block, PROMOTION_DETAILS)
        day = (target_block.get("target_level") or {}).get("checked_at") \
            if isinstance(target_block.get("target_level"), dict) else None
        entries.append(entry("promotion:" + digest(target), GOAL, text, day))
    return entries


def planned_entries(home: str) -> list[dict]:
    paths = career_state.paths(home)
    entries = log_entries(home, paths) + history_entries(home) + measurement_entries(paths) + goal_entries(paths)
    # An empty message makes the Resumancer CLI open an editor and wait, which would hang the hook.
    return [planned for planned in entries if planned["content"].strip()]


def sent_path(home: str) -> Path:
    return Path(career_state.paths(home)["career_dir"]) / SENT_FILE


def load_sent(home: str) -> set[str]:
    sent_file = read_json(str(sent_path(home)), {})
    return set(sent_file.get("sent") or []) if isinstance(sent_file, dict) else set()


def save_sent(home: str, sent: set[str]) -> None:
    save_json(sent_path(home), {"sent": sorted(sent)})


def text_path(home: str) -> Path:
    return Path(career_state.paths(home)["career_dir"]) / TEXT_FILE


class EntryWriter:
    """Rewrites raw career notes as entries that stand alone, through a headless Claude session."""

    def __init__(self, home: str, config: dict):
        self.home = home
        self.settings = block(config, "skills", "career", "resumancer")
        self.saved = read_json(str(text_path(home)), {})
        if not isinstance(self.saved, dict):
            self.saved = {}

    def text_of(self, key: str) -> str:
        saved = self.saved.get(key)
        return str(saved.get("text") or "") if isinstance(saved, dict) else str(saved or "")

    def forget(self, key: str) -> None:
        if self.saved.pop(key, None) is not None:
            save_json(text_path(self.home), self.saved)

    def command(self) -> list[str] | None:
        custom = self.settings.get("writer")
        if isinstance(custom, list) and custom:
            return [str(part) for part in custom]
        claude = shutil.which("claude") or str(Path(self.home) / ".local" / "bin" / "claude")
        if not os.access(claude, os.X_OK):
            return None
        return [claude, "-p", "--model", str(self.settings.get("model") or WRITER_MODEL), "--tools", "",
                "--no-session-persistence", "--settings", json.dumps({"disableAllHooks": True})]

    def texts(self, planned: list[dict]) -> dict[str, dict]:
        """{key: {"type", "text"}}: the entry, and the type the writer judged it to be (a goal stays a goal)."""
        missing = [item for item in planned if not self.text_of(item["key"])]
        command = self.command() if missing else None
        for start in range(0, len(missing) if command else 0, WRITER_BATCH):
            batch = missing[start:start + WRITER_BATCH]
            written = self.write(command, batch)
            broken = [item for item in batch if BROKEN_RULES.search(written.get(item["key"], {}).get("text", ""))]
            if broken:
                written.update(self.write(command, broken, RETRY_NOTE))
            self.saved.update(written)
            save_json(text_path(self.home), self.saved)
        out = {}
        for item in planned:
            saved = self.saved.get(item["key"])
            kind = saved.get("type") if isinstance(saved, dict) else None
            if item["type"] == GOAL or kind not in WRITER_TYPES:
                kind = item["type"]
            if self.text_of(item["key"]):
                out[item["key"]] = {"type": kind, "text": self.text_of(item["key"])}
        return out

    def write(self, command: list[str], batch: list[dict], note: str = "") -> dict[str, dict]:
        facts = "\n".join(json.dumps({"id": item["key"], "type": item["type"], "fact": item["content"]},
                                     ensure_ascii=False) for item in batch)
        prompt = WRITER_PROMPT.read_text(encoding="utf-8").replace(
            "{about}", str(self.settings.get("about") or "Not given.")).replace("{facts}", facts) + note
        try:
            completed = subprocess.run(command, input=prompt, capture_output=True, text=True,
                                       timeout=WRITER_TIMEOUT_SECONDS, cwd=tempfile.gettempdir(),
                                       env={**os.environ, WRITER_ENV: "1"})
        except (OSError, subprocess.TimeoutExpired):
            return {}
        if completed.returncode != 0 or "{" not in completed.stdout:
            return {}
        try:
            answer, _ = json.JSONDecoder().raw_decode(completed.stdout[completed.stdout.index("{"):])
        except ValueError:
            return {}
        wanted = {item["key"]: item["type"] for item in batch}
        out = {}
        for key, value in (answer.items() if isinstance(answer, dict) else []):
            text, kind = (value.get("entry"), value.get("type")) if isinstance(value, dict) else (value, None)
            if key in wanted and isinstance(text, str) and text.strip():
                out[key] = {"type": kind if kind in WRITER_TYPES else wanted[key], "text": text.strip()}
        return out


def save_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def pending(home: str) -> list[dict]:
    sent = load_sent(home)
    todo = [planned for planned in planned_entries(home) if planned["key"] not in sent]
    # Resumancer lists entries by entry number, so send the oldest first and the undated last.
    return sorted(todo, key=lambda planned: created_at_ms(planned.get("date")) or float("inf"))


class McpBroken(Exception):
    """Resumancer stopped answering, so the rest of the run stays pending."""


class McpSession:
    name = "mcp"

    def __init__(self, process: subprocess.Popen):
        self.process = process
        self.next_id = 0
        self.lines: queue.Queue[str | None] = queue.Queue()
        # A reader thread, not select() on the pipe: select can't see lines already pulled into Python's buffer.
        self.reader = threading.Thread(target=self.read_lines, daemon=True)
        self.reader.start()

    @classmethod
    def open(cls, binary: str, home: str) -> McpSession | None:
        try:
            process = subprocess.Popen([binary, "mcp"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                       stderr=subprocess.DEVNULL, text=True, env={**os.environ, "HOME": home})
        except OSError:
            return None
        session = cls(process)
        try:
            session.request("initialize", {"protocolVersion": MCP_PROTOCOL, "capabilities": {},
                                           "clientInfo": MCP_CLIENT})
            session.send({"jsonrpc": "2.0", "method": "notifications/initialized"})
        except (McpBroken, RuntimeError):
            session.close()
            return None
        return session

    def read_lines(self) -> None:
        for line in self.process.stdout:
            self.lines.put(line)
        self.lines.put(None)

    def send(self, message: dict) -> None:
        try:
            self.process.stdin.write(json.dumps(message) + "\n")
            self.process.stdin.flush()
        except OSError as error:
            raise McpBroken(str(error)) from error

    def request(self, method: str, params: dict) -> dict:
        self.next_id += 1
        self.send({"jsonrpc": "2.0", "id": self.next_id, "method": method, "params": params})
        reply = self.reply_to(self.next_id)
        if "error" in reply:
            raise RuntimeError(str(reply["error"]))
        return reply.get("result") or {}

    def reply_to(self, request_id: int) -> dict:
        deadline = time.monotonic() + MCP_TIMEOUT_SECONDS
        while True:
            try:
                line = self.lines.get(timeout=max(0.0, deadline - time.monotonic()))
            except queue.Empty:
                raise McpBroken("no answer from resumancer mcp") from None
            if line is None:
                raise McpBroken("resumancer mcp exited")
            try:
                reply = json.loads(line)
            except ValueError:
                continue
            if isinstance(reply, dict) and reply.get("id") == request_id:
                return reply

    def call_tool(self, tool: str, arguments: dict):
        try:
            tool_result = self.request("tools/call", {"name": tool, "arguments": arguments})
        except RuntimeError:
            return None
        if tool_result.get("isError"):
            return None
        reply_text = "".join(part.get("text", "") for part in tool_result.get("content") or []
                             if isinstance(part, dict))
        try:
            return json.loads(reply_text)
        except ValueError:
            return None

    def already_has(self, content: str) -> bool:
        # An entry whose answer timed out may still have been saved: look before sending it again.
        return bool(self.find(content))

    def find(self, content: str) -> list[dict]:
        found = self.call_tool("search_entries", {"query": content})
        return [row for row in found if isinstance(row, dict) and row.get("content") == content] \
            if isinstance(found, list) else []

    branch: str | None = None

    def has_branch(self, name: str) -> bool:
        found = self.call_tool("list_branches", {})
        return isinstance(found, list) and any(isinstance(row, dict) and str(row.get("name", "")).lower() == name.lower()
                                               for row in found)

    def delete(self, entry_id: str) -> bool:
        reply = self.call_tool("delete_entry", {"id": entry_id})
        return isinstance(reply, dict) and reply.get("success") is True

    def add(self, planned: dict) -> bool:
        when = created_at_ms(planned.get("date"))
        content = (planned["content"] if when is not None else dated_content(planned)).strip()
        if self.already_has(content):
            return True
        # Never send "public": true. Entries stay private.
        arguments = {"content": content, "type": planned["type"], "tags": [TAG]}
        if self.branch:
            arguments["branch"] = self.branch
        if when is not None:
            arguments["created_at"] = when
        # The tool reports a refused entry as {"error": ...} inside a normal result, not as an MCP error.
        reply = self.call_tool("add_entry", arguments)
        return isinstance(reply, dict) and "error" not in reply and "id" in reply

    def close(self) -> None:
        try:
            self.process.stdin.close()
            self.process.wait(timeout=MCP_CLOSE_TIMEOUT_SECONDS)
        except (OSError, subprocess.TimeoutExpired):
            self.process.kill()
            self.process.wait()
        self.reader.join(timeout=MCP_CLOSE_TIMEOUT_SECONDS)
        self.process.stdout.close()


class CliSender:
    """For Resumancer versions without an MCP server. The CLI can't backdate an entry."""
    name = "cli"

    branch: str | None = None

    def __init__(self, binary: str, home: str):
        self.binary, self.home = binary, home

    def add(self, planned: dict) -> bool:
        # "--" keeps a message that starts with "-" from being read as a flag. Never pass --public.
        branch = ["-b", self.branch] if self.branch else []
        command = [self.binary, planned["type"], "-t", TAG, *branch, "--", dated_content(planned)]
        try:
            completed = run(command, CLI_TIMEOUT_SECONDS, env={**os.environ, "HOME": self.home})
        except (OSError, subprocess.TimeoutExpired):
            return False
        return completed.returncode == 0

    def close(self) -> None:
        pass


class MarkOnly:
    name = None

    def add(self, planned: dict) -> bool:
        return True

    def close(self) -> None:
        pass


def open_sender(binary: str | None, home: str, mark_only: bool):
    if mark_only:
        return MarkOnly()
    sender = McpSession.open(binary, home) or CliSender(binary, home)
    sender.branch = career_branch(binary, home, sender)
    return sender


def career_branch(binary: str, home: str, sender) -> str | None:
    """The Resumancer branch career entries go to (`skills.career.resumancer.branch`), created private when missing.

    Resumancer creates a branch it doesn't know as public, so it is created here first, with --private."""
    name = str(block(load_config(home), "skills", "career", "resumancer").get("branch") or "").strip()
    if not name or (isinstance(sender, McpSession) and sender.has_branch(name)):
        return name or None
    try:
        run([binary, "branch", "create", name, "--private"], CLI_TIMEOUT_SECONDS, env={**os.environ, "HOME": home})
    except (OSError, subprocess.TimeoutExpired):
        return None
    return name


def mirror(home: str, mark_only: bool = False) -> dict:
    lock = sent_path(home).parent / MIRROR_LOCK_DIR
    lock.parent.mkdir(parents=True, exist_ok=True)
    # Two syncs from back-to-back turns would both send the same pending entries, and Resumancer keeps duplicates.
    try:
        if not take_lock(lock):
            return {"sent": 0, "failed": 0, "skipped": "another mirror is running"}
    except PermissionError:
        return {"sent": 0, "failed": 0, "error": f"can't write {lock.parent}: run this outside the sandbox"}
    try:
        return mirror_unlocked(home, mark_only, lock)
    finally:
        release_lock(lock)


def mirror_unlocked(home: str, mark_only: bool, lock: Path) -> dict:
    sent = load_sent(home)
    todo = pending(home)
    binary = None if mark_only else resumancer_bin(home)
    if not mark_only and not binary:
        return {"sent": 0, "failed": len(todo), "error": "resumancer not found"}
    # The file marks the first mirror as done, even with nothing to send: the hook mirrors only after that.
    save_sent(home, sent)
    if not todo:
        return {"sent": 0, "failed": 0, "marked_only": mark_only, "via": None}
    # Raw notes never go to Resumancer: an entry with no rewritten text waits for the writer.
    written = {} if mark_only else EntryWriter(home, load_config(home)).texts(todo)
    sender = open_sender(binary, home, mark_only)
    report = {"sent": 0, "failed": 0, "marked_only": mark_only, "via": sender.name}
    try:
        for index, planned in enumerate(todo):
            if not mark_only and planned["key"] not in written:
                report["failed"] += 1
                report["error"] = "the entry writer gave no text for some entries; they stay pending"
                continue
            try:
                delivered = sender.add(planned if mark_only else {**planned, "type": written[planned["key"]]["type"],
                                                                   "content": written[planned["key"]]["text"]})
            except McpBroken as broken:
                report["failed"] += len(todo) - index
                report["error"] = str(broken)
                break
            if delivered:
                sent.add(planned["key"])
                save_sent(home, sent)
                report["sent"] += 1
            else:
                report["failed"] += 1
            # A long first mirror outlives STALE_LOCK_SECONDS: a fresh lock keeps a second mirror from taking over.
            os.utime(lock)
    finally:
        sender.close()
    return report


def rewrite(home: str, types: set[str] | None = None) -> dict:
    """Takes back entries the mirror sent and sends them again, in date order.

    Text the writer already wrote is reused; with types, those types are written again."""
    lock = sent_path(home).parent / MIRROR_LOCK_DIR
    binary = resumancer_bin(home)
    if not binary:
        return {"taken_back": 0, "error": "resumancer not found"}
    try:
        if not take_lock(lock):
            return {"taken_back": 0, "skipped": "another mirror is running"}
    except PermissionError:
        return {"taken_back": 0, "error": f"can't write {lock.parent}: run this outside the sandbox"}
    try:
        session = McpSession.open(binary, home)
        if not session:
            return {"taken_back": 0, "error": "this Resumancer has no MCP server"}
        sent, taken_back = load_sent(home), 0
        writer = EntryWriter(home, load_config(home))
        try:
            for planned in planned_entries(home):
                if planned["key"] not in sent or (types and planned["type"] not in types):
                    continue
                # Only an exact copy of what the mirror sent is deleted: an entry the user edited stays.
                ours = {planned["content"].strip(), dated_content(planned).strip(), writer.text_of(planned["key"])}
                found = [row for text in ours if text for row in session.find(text)]
                if found and all(session.delete(str(row.get("id"))) for row in found):
                    sent.discard(planned["key"])
                    save_sent(home, sent)
                    if types:
                        writer.forget(planned["key"])
                    taken_back += 1
        except McpBroken as broken:
            return {"taken_back": taken_back, "error": str(broken)}
        finally:
            session.close()
    finally:
        release_lock(lock)
    return {"taken_back": taken_back, "then": mirror(home)}


def preview(home: str, count: int = PREVIEW_COUNT) -> dict:
    todo = pending(home)[:count]
    written = EntryWriter(home, load_config(home)).texts(todo)
    return {"entries": [{"type": (written.get(item["key"]) or {}).get("type", item["type"]), "note": item["content"],
                         "entry": (written.get(item["key"]) or {}).get("text")} for item in todo],
            "writer": "ok" if len(written) == len(todo) else "no text from the entry writer"}


def export_json(home: str) -> str | None:
    binary = resumancer_bin(home)
    if not binary:
        return None
    # Into a file, not a pipe: some Resumancer versions exit before a pipe drains and cut the JSON at 64 KB.
    with tempfile.TemporaryFile("w+", encoding="utf-8") as out:
        try:
            completed = subprocess.run([binary, "export", "--json"], stdin=subprocess.DEVNULL, stdout=out,
                                       stderr=subprocess.DEVNULL, timeout=CLI_TIMEOUT_SECONDS,
                                       env={**os.environ, "HOME": home})
        except (OSError, subprocess.TimeoutExpired):
            return None
        if completed.returncode != 0:
            return None
        out.seek(0)
        text = out.read()
    # The CLI can print an update notice after the JSON, so read only the first JSON value.
    try:
        exported, _ = json.JSONDecoder().raw_decode(text.lstrip())
    except ValueError:
        return None
    return json.dumps(exported, indent=2, ensure_ascii=False) + "\n"


def git(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return run(["git", "-C", str(repo), *args], GIT_TIMEOUT_SECONDS, env=git_env())


def check_repo(path: Path) -> dict:
    report = {"path": str(path), "is_git": False, "remote": None, "private": None}
    if not (path / ".git").exists():
        return report
    report["is_git"] = True
    remote = git(path, "remote", "get-url", "origin")
    if remote.returncode != 0:
        return report
    report["remote"] = remote.stdout.strip()
    if shutil.which("gh"):
        try:
            view = run(["gh", "repo", "view", "--json", "isPrivate"], GH_TIMEOUT_SECONDS, cwd=path)
            if view.returncode == 0:
                report["private"] = bool(json.loads(view.stdout).get("isPrivate"))
        except (OSError, ValueError, subprocess.TimeoutExpired):
            pass
    return report


def copy_files(source: Path, target: Path, overwrite: bool = True) -> int:
    """Never deletes: a file missing from source (a half-restored laptop, say) must not vanish from target."""
    copied = 0
    for path in source.rglob("*"):
        if not path.is_file() or path.suffix == ".tmp":
            continue
        dest = target / path.relative_to(source)
        if dest.is_file() and (not overwrite or dest.read_bytes() == path.read_bytes()):
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, dest)
        copied += 1
    return copied


def write_if_changed(path: Path, text: str) -> None:
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def log(repo: Path, message: str) -> None:
    try:
        with open(repo / LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"{datetime.now().isoformat(timespec='seconds')} {message}\n")
    except OSError:
        pass


def take_lock(lock: Path) -> bool:
    try:
        lock.mkdir()
        return True
    except FileExistsError:
        try:
            # A sync that crashed leaves its lock behind; without this, no backup would ever run again.
            if time.time() - lock.stat().st_mtime > STALE_LOCK_SECONDS:
                lock.rmdir()
                lock.mkdir()
                return True
        except OSError:
            pass
        return False
    except PermissionError:
        raise
    except OSError:
        return False


def release_lock(lock: Path) -> None:
    try:
        lock.rmdir()
    except OSError:
        pass


def copy_into_repo(config: dict, home: str, repo: Path) -> None:
    career = Path(career_state.paths(home)["career_dir"])
    if career.is_dir():
        copy_files(career, repo / "career")
    board = board_dir(config, home)
    if board and (board / "data.json").is_file():
        (repo / "board").mkdir(exist_ok=True)
        shutil.copy2(board / "data.json", repo / "board" / "data.json")
    if resumancer_on(config):
        exported = export_json(home)
        if exported:
            write_if_changed(repo / "resumancer" / "entries.json", exported)


def commit_and_push(repo: Path) -> str:
    # Only these folders: the log and lock files next to them must never be committed.
    folders = [name for name in BACKED_UP_FOLDERS if (repo / name).exists()]
    if folders:
        git(repo, "add", "-A", "--", *folders)
    if git(repo, "diff", "--cached", "--quiet").returncode == 0:
        return "no changes"
    commit = git(repo, "commit", "-q", "-m", f"sync {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    if commit.returncode != 0:
        log(repo, "commit failed: " + (commit.stderr or commit.stdout).strip())
        return "commit failed"
    push = git(repo, "push", "-q")
    if push.returncode != 0 and git(repo, "pull", "-q", "--rebase").returncode == 0:
        # The backup was pushed from another machine too; replay this commit on top and try once more.
        push = git(repo, "push", "-q")
    if push.returncode != 0:
        log(repo, "push failed: " + push.stderr.strip())
        return "committed, push failed"
    return "pushed"


def backup(config: dict, home: str, repo: Path) -> str:
    if not (repo / ".git").exists():
        return "not a git clone"
    if git(repo, "remote", "get-url", "origin").returncode != 0:
        return "no origin remote"
    try:
        if not take_lock(repo / LOCK_DIR):
            return "another sync is running"
    except PermissionError:
        return "can't write the backup folder"
    try:
        copy_into_repo(config, home, repo)
        return commit_and_push(repo)
    except (OSError, subprocess.TimeoutExpired) as error:
        log(repo, f"sync failed: {error}")
        return "failed"
    finally:
        release_lock(repo / LOCK_DIR)


def restore(home: str) -> dict:
    repo = repo_dir(load_config(home), home)
    if not repo or not (repo / "career").is_dir():
        return {"restored": 0, "error": "no backup with a career folder is set up"}
    career = Path(career_state.paths(home)["career_dir"])
    return {"restored": copy_files(repo / "career", career, overwrite=False), "into": str(career)}


def sync(home: str) -> dict:
    config = load_config(home)
    report: dict = {}
    # Until the user picks "all now" or "only new ones", the hook sends nothing, so it never backfills by surprise.
    if resumancer_on(config) and resumancer_bin(home) and sent_path(home).is_file():
        report["mirror"] = mirror(home)
    repo = repo_dir(config, home)
    if repo:
        report["backup"] = backup(config, home, repo)
    return report


def hook(home: str) -> None:
    if os.environ.get(WRITER_ENV):
        return
    config = load_config(home)
    if not repo_dir(config, home) and not resumancer_on(config):
        return
    subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "--home", home, "sync"],
                     stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                     start_new_session=True)


def status(home: str) -> dict:
    config = load_config(home)
    repo = repo_dir(config, home)
    last_commit = None
    if repo and (repo / ".git").exists():
        last_commit = git(repo, "log", "-1", "--format=%cI %s").stdout.strip() or None
    board = board_dir(config, home)
    return {
        "backup": {"repo_dir": str(repo) if repo else None, "last_commit": last_commit},
        "resumancer": {"installed": bool(resumancer_bin(home)), "enabled": resumancer_on(config),
                       "first_mirror_done": sent_path(home).is_file(), "pending": len(pending(home))},
        "board_dir": str(board) if board else None,
    }


def mirror_plan(home: str) -> dict:
    todo = pending(home)
    by_type = {kind: sum(1 for entry in todo if entry["type"] == kind) for kind in ENTRY_TYPES}
    return {"count": len(todo), "by_type": by_type, "entries": todo}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--home", default=os.path.expanduser("~"))
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("status")
    check = commands.add_parser("check-repo")
    check.add_argument("dir")
    commands.add_parser("mirror-plan")
    preview_cmd = commands.add_parser("preview")
    preview_cmd.add_argument("--count", type=int, default=PREVIEW_COUNT)
    rewrite_cmd = commands.add_parser("rewrite")
    rewrite_cmd.add_argument("--type", action="append", choices=ENTRY_TYPES, dest="types")
    mirror_cmd = commands.add_parser("mirror")
    mirror_cmd.add_argument("--mark-only", action="store_true")
    commands.add_parser("hook")
    commands.add_parser("sync")
    commands.add_parser("restore")
    args = parser.parse_args(argv)

    if args.command == "hook":
        try:
            hook(args.home)
        except Exception:  # a broken backup must never break a session
            pass
        return 0
    if args.command == "status":
        output = status(args.home)
    elif args.command == "check-repo":
        output = check_repo(Path(os.path.expanduser(args.dir)))
    elif args.command == "mirror-plan":
        output = mirror_plan(args.home)
    elif args.command == "preview":
        output = preview(args.home, args.count)
    elif args.command == "mirror":
        output = mirror(args.home, args.mark_only)
    elif args.command == "rewrite":
        output = rewrite(args.home, set(args.types) if args.types else None)
    elif args.command == "restore":
        output = restore(args.home)
    else:
        output = sync(args.home)
    print(json.dumps(output, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
