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
  mirror [--mark-only]   send them (or only record them as sent, to skip a backfill)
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
import shutil
import select
import subprocess
import sys
import tempfile
import time
from datetime import date, datetime
from pathlib import Path

import career_state

SENT_FILE = "resumancer-sent.json"
MIRROR_LOCK_DIR = ".resumancer-mirror.lock"
LOCK_DIR = ".sync.lock"
LOG_FILE = ".sync.log"
STALE_LOCK_SECONDS = 600
CLI_TIMEOUT_SECONDS = 30
MCP_TIMEOUT_SECONDS = 30
MCP_PROTOCOL = "2025-06-18"
# Noon UTC keeps the entry on its own calendar day in every time zone from UTC-11 to UTC+11.
BACKDATE_HOUR_UTC = 12
GIT_TIMEOUT_SECONDS = 120
GH_TIMEOUT_SECONDS = 30
RESULT_STAGES = ("after", "past")
TAG = "career"
BUILD, IMPACT, GOAL = "build", "impact", "goal"
ENTRY_TYPES = (BUILD, IMPACT, GOAL)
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


def created_at_ms(day: str) -> int | None:
    try:
        parsed = date.fromisoformat(day[:10])
    except (TypeError, ValueError):
        return None
    return (calendar.timegm(parsed.timetuple()) + BACKDATE_HOUR_UTC * 3600) * 1000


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
                             measurement.get("updated_at") or measurement.get("created_at")))
    return entries


def goal_entries(paths: dict) -> list[dict]:
    entries = []
    for item in read_json(paths["initiatives"], []) or []:
        if not isinstance(item, dict) or item.get("status") != "active":
            continue
        proposal = item.get("proposal") or {}
        detail = proposal.get("metric") or proposal.get("problem") or ""
        text = f"Own {item.get('title', item.get('id'))}" + (f". Measured by: {detail}" if detail else "")
        entries.append(entry(f"initiative:{item.get('id')}", GOAL, text, item.get("active_at")))
    target = block(read_json(paths["map_json"], {}), "target", "target_level").get("value")
    if target:
        entries.append(entry("promotion:" + digest(target), GOAL, f"Reach {target}"))
    return entries


def planned_entries(home: str) -> list[dict]:
    paths = career_state.paths(home)
    entries = log_entries(home, paths) + measurement_entries(paths) + goal_entries(paths)
    # An empty message makes the Resumancer CLI open an editor and wait, which would hang the hook.
    return [item for item in entries if item["content"].strip()]


def sent_path(home: str) -> Path:
    return Path(career_state.paths(home)["career_dir"]) / SENT_FILE


def load_sent(home: str) -> set[str]:
    sent_file = read_json(str(sent_path(home)), {})
    return set(sent_file.get("sent") or []) if isinstance(sent_file, dict) else set()


def save_sent(home: str, sent: set[str]) -> None:
    path = sent_path(home)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps({"sent": sorted(sent)}, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def pending(home: str) -> list[dict]:
    sent = load_sent(home)
    return [item for item in planned_entries(home) if item["key"] not in sent]


class McpSession:
    """Resumancer's own MCP server over stdio. Its add_entry takes created_at, which the CLI can't set."""

    def __init__(self, binary: str, home: str):
        self.process = subprocess.Popen([binary, "mcp"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                        stderr=subprocess.DEVNULL, text=True, env={**os.environ, "HOME": home})
        self.next_id = 0
        self.request("initialize", {"protocolVersion": MCP_PROTOCOL, "capabilities": {},
                                    "clientInfo": {"name": "flagrare-career", "version": "1"}})
        self.notify("notifications/initialized")

    def notify(self, method: str) -> None:
        self.process.stdin.write(json.dumps({"jsonrpc": "2.0", "method": method}) + "\n")
        self.process.stdin.flush()

    def request(self, method: str, params: dict) -> dict:
        self.next_id += 1
        self.process.stdin.write(json.dumps({"jsonrpc": "2.0", "id": self.next_id, "method": method,
                                             "params": params}) + "\n")
        self.process.stdin.flush()
        deadline = time.time() + MCP_TIMEOUT_SECONDS
        while time.time() < deadline:
            ready, _, _ = select.select([self.process.stdout], [], [], deadline - time.time())
            if not ready:
                break
            line = self.process.stdout.readline()
            if not line:
                break
            if not line.lstrip().startswith("{"):
                continue
            message = json.loads(line)
            if message.get("id") == self.next_id:
                if "error" in message:
                    raise RuntimeError(str(message["error"]))
                return message.get("result") or {}
        raise RuntimeError(f"no answer to {method}")

    def add(self, item: dict) -> bool:
        # Never send "public": true. Entries stay private.
        arguments = {"content": item["content"], "type": item["type"], "tags": [TAG]}
        when = created_at_ms(item["date"]) if item.get("date") else None
        if when is not None:
            arguments["created_at"] = when
        try:
            result = self.request("tools/call", {"name": "add_entry", "arguments": arguments})
        except (OSError, ValueError, RuntimeError):
            return False
        # The tool reports a refused entry as {"error": ...} inside a normal result, not as an MCP error.
        text = "".join(part.get("text", "") for part in result.get("content") or [] if isinstance(part, dict))
        try:
            answer = json.loads(text)
        except ValueError:
            return False
        return not result.get("isError") and isinstance(answer, dict) and "error" not in answer and "id" in answer

    def close(self) -> None:
        try:
            self.process.stdin.close()
            self.process.wait(timeout=5)
        except (OSError, subprocess.TimeoutExpired):
            self.process.kill()


def open_mcp(binary: str, home: str) -> McpSession | None:
    """None when this Resumancer version has no MCP server; the caller falls back to the CLI."""
    try:
        return McpSession(binary, home)
    except (OSError, ValueError, RuntimeError):
        return None


def send_with_cli(home: str, binary: str, item: dict) -> bool:
    # The CLI can't backdate, so the date goes in the text. "--" keeps a message that starts with "-"
    # from being read as a flag. Never pass --public.
    content = f"{item['date']}: {item['content']}" if item.get("date") else item["content"]
    command = [binary, item["type"], "-t", TAG, "--", content]
    try:
        completed = run(command, CLI_TIMEOUT_SECONDS, env={**os.environ, "HOME": home})
    except (OSError, subprocess.TimeoutExpired):
        return False
    return completed.returncode == 0


def mirror(home: str, mark_only: bool = False) -> dict:
    lock = sent_path(home).parent / MIRROR_LOCK_DIR
    lock.parent.mkdir(parents=True, exist_ok=True)
    # Two syncs from back-to-back turns would both send the same pending entries, and Resumancer keeps duplicates.
    if not take_lock(lock):
        return {"sent": 0, "failed": 0, "skipped": "another mirror is running"}
    try:
        return mirror_unlocked(home, mark_only)
    finally:
        release_lock(lock)


def mirror_unlocked(home: str, mark_only: bool) -> dict:
    sent = load_sent(home)
    todo = [item for item in planned_entries(home) if item["key"] not in sent]
    binary = None if mark_only else resumancer_bin(home)
    if not mark_only and not binary:
        return {"sent": 0, "failed": len(todo), "error": "resumancer not found"}
    # The file marks the first mirror as done, even with nothing to send: the hook mirrors only after that.
    save_sent(home, sent)
    session = open_mcp(binary, home) if todo and not mark_only else None
    failed = 0
    try:
        for item in todo:
            if mark_only:
                ok = True
            elif session:
                ok = session.add(item)
            else:
                ok = send_with_cli(home, binary, item)
            if ok:
                sent.add(item["key"])
                save_sent(home, sent)  # after each one, so a crash never sends an entry twice
            else:
                failed += 1
    finally:
        if session:
            session.close()
    return {"sent": len(todo) - failed, "failed": failed, "marked_only": mark_only,
            "via": "mcp" if session else ("cli" if todo and not mark_only else None)}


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
    if not take_lock(repo / LOCK_DIR):
        return "another sync is running"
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
    elif args.command == "mirror":
        output = mirror(args.home, args.mark_only)
    elif args.command == "restore":
        output = restore(args.home)
    else:
        output = sync(args.home)
    print(json.dumps(output, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
