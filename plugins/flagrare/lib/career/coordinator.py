"""What /flagrare:career should run, and the numbers its digest and the board show. Read-only.

The skill decides how to run each step (asking the user, or listing it as
pending when nobody is there to answer); this module only reads timestamps,
flags and the log, so the decision is the same every time.
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import date, timedelta
from pathlib import Path

import assessment
import career_state
import initiatives
import measurements
import own_work
import recognition
from map_schema import missing_sections, stale_sections
from scoring import open_rows, unseen_people

BALANCE_WINDOW_DAYS = 30
BALANCE_MIN_CONTRIBUTIONS = 3
PROOF_TAG = "answered with proof"
PROOF_WINDOW_DAYS = 7
READINESS_STRONG = 3
NEEDS_USER = {"target", "people", "manager_questions"}
# Sections added after maps already existed: the next refresh researches them, and none needs the user.
BACKFILL = ["ladder"]
BANDS = ["Principal", "Staff", "Senior", "Mid-level", "Entry"]
ISO_DAY = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LOG_ENTRY = re.compile(r"- (\d{4}-\d{2}-\d{2}) \|.*?(?:\| row: (\S+))?$")


def _load(path: str) -> object:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def _map(home: str) -> dict | None:
    m = _load(career_state.paths(home)["map_json"])
    return m if isinstance(m, dict) else None


def _log(home: str) -> list[tuple[str, str | None]]:
    """(date, row id or None) for every log entry, old and new locations together."""
    out = []
    for line in career_state.read_contributions(home):
        m = LOG_ENTRY.match(line.strip())
        if m:
            out.append((m.group(1), m.group(2)))
    return out


def due(home: str, today: str) -> list[dict]:
    """The steps a career run takes, in order. `needs_user` steps become pending in a scheduled run."""
    steps: list[dict] = []
    m = _map(home)
    if m is None:
        steps.append({"skill": "promotion", "mode": "first_run", "sections": [], "needs_user": True,
                      "why": "no promotion map yet"})
    else:
        flags = career_state._load_list(Path(career_state.paths(home)["flags"]))
        flagged = {f.get("section") for f in flags if isinstance(f, dict)}
        missing = missing_sections(m)
        stale = stale_sections(m, date.fromisoformat(today))
        backfill = [s for s in BACKFILL if s not in m]
        sections = [s for s in dict.fromkeys(missing + stale + backfill + sorted(s for s in flagged if s))]
        if sections:
            why = []
            if missing:
                why.append("not researched yet: " + ", ".join(missing))
            if stale:
                why.append("older than 90 days: " + ", ".join(stale))
            if backfill:
                why.append("new in this version: " + ", ".join(backfill))
            if flagged - set(missing) - set(stale) - {None}:
                why.append("flagged by a scan: " + ", ".join(sorted(flagged - set(missing) - set(stale) - {None})))
            steps.append({"skill": "promotion", "mode": "resume" if missing else "refresh", "sections": sections,
                          "needs_user": bool(set(sections) & NEEDS_USER) or bool(missing), "why": "; ".join(why)})
    if m is not None:
        _add_rerating(steps, assessment.due_rows(m, _log(home), today))
    cadence = initiatives.context(home, today)["cadence"]
    if cadence["due"]:
        since = "never run" if cadence["days_since"] is None else f"last run {cadence['days_since']} days ago"
        steps.append({"skill": "opportunity-scan", "mode": "scan", "sections": [], "needs_user": False, "why": since})
    steps.append({"skill": "impact-scan", "mode": "scan", "sections": [], "needs_user": False, "why": "every run"})
    _add_checks(steps, home, today)
    return steps


def _add_checks(steps: list[dict], home: str, today: str) -> None:
    """Measurement checks past their date become one measure-impact step, so the run re-runs each saved query
    instead of only listing it. Reading data never needs the user. Reminders turned off mean no step, and a broken
    measurements file is left to the board, which reports it."""
    try:
        if not measurements.reminders_on(home):
            return
        found = measurements.due(home, today)["checks_due"]
    except measurements.CorruptFile:
        return
    if found:
        steps.append({"skill": "measure-impact", "mode": "check", "sections": [],
                      "checks": [{"id": c["id"], "due": c["due"]} for c in found], "needs_user": False,
                      "why": "checks due: " + ", ".join(c["title"] for c in found)})


def _add_rerating(steps: list[dict], rows: list[dict]) -> None:
    """Rows due for a new rating join the promotion refresh step, or start one. Rating reads evidence, so it never
    needs the user. A first run or a resume rates every row anyway, so it gets nothing extra."""
    if not rows:
        return
    why = "rate again, " + assessment.describe(rows)
    step = next((s for s in steps if s["skill"] == "promotion"), None)
    if step is None:
        steps.append({"skill": "promotion", "mode": "refresh", "sections": ["rubric"], "rows": [r["id"] for r in rows],
                      "needs_user": False, "why": why})
    elif step["mode"] == "refresh":
        if "rubric" not in step["sections"]:
            step["sections"].append("rubric")
        step["rows"] = [r["id"] for r in rows]
        step["why"] = f"{step['why']}; {why}"


def _log_links(home: str) -> list[tuple[str, str]]:
    """(date, link) for every log entry."""
    out = []
    for line in career_state.read_contributions(home):
        m = career_state.LOG_LINE.match(line.strip())
        if m:
            out.append((m.group(1), m.group(2)))
    return out


def proof_answers(home: str, today: str) -> dict:
    """Log entries tagged "answered with proof" (another team's open question, settled with data they can rerun)
    in the last 7 days and the 7 before, so the digest shows whether they keep coming."""
    end = date.fromisoformat(today)
    this_start = (end - timedelta(days=PROOF_WINDOW_DAYS - 1)).isoformat()
    last_start = (end - timedelta(days=2 * PROOF_WINDOW_DAYS - 1)).isoformat()
    this_week = last_week = 0
    for line in career_state.read_contributions(home):
        m = career_state.LOG_LINE.match(line.strip())
        if not m or PROOF_TAG not in m.group(4).lower():
            continue
        if this_start <= m.group(1) <= today:
            this_week += 1
        elif last_start <= m.group(1) < this_start:
            last_week += 1
    return {"this_week": this_week, "last_week": last_week}


def balance(home: str, today: str) -> dict:
    """The "all answering, nothing owned" check: recent replies to other people's work against an initiative
    the user owns. Entries about the user's own projects are counted apart, never as answering."""
    start = (date.fromisoformat(today) - timedelta(days=BALANCE_WINDOW_DAYS - 1)).isoformat()
    mine = own_work.own_links(home)
    recent_links = [link for d, link in _log_links(home) if start <= d <= today]
    own = sum(1 for link in recent_links if link in mine)
    recent = len(recent_links) - own
    items = [i for i in career_state._load_list(Path(career_state.paths(home)["initiatives"])) if isinstance(i, dict)]
    active = next((i for i in items if i.get("status") == "active"), None)
    warn = active is None and recent >= BALANCE_MIN_CONTRIBUTIONS
    message = (f"Lots of answering, nothing owned: {recent} contributions in the last {BALANCE_WINDOW_DAYS} days, but no project you own yet."
               if warn else "")
    return {"window_start": start, "contributions": recent, "own_work": own, "active": active.get("id") if active else None,
            "warn": warn, "message": message}


def readiness(home: str) -> list[dict]:
    """Evidence per rubric row: log entries tagged with the row plus the row's own evidence. strong 3+, thin 1-2, empty 0."""
    m = _map(home)
    if m is None:
        return []
    tagged: dict[str, int] = {}
    for _, row in _log(home):
        if row:
            tagged[row] = tagged.get(row, 0) + 1
    out = []
    for row in ((m.get("rubric") or {}).get("rows") or []):
        if not isinstance(row, dict) or not row.get("id"):
            continue
        count = tagged.get(row["id"], 0) + len(row.get("evidence") or [])
        state = "strong" if count >= READINESS_STRONG else "thin" if count else "empty"
        out.append({"id": row["id"], "area": row.get("area", ""), "label": row.get("label", ""),
                    "next_step": row.get("next_step", ""), "status": row.get("status", ""),
                    "evidence": count, "state": state})
    return out


TREND_WEEKS = 8


def trend(home: str, today: str) -> dict:
    """Contributions logged per week for the last eight weeks, oldest first; each week ends on `ending` and covers the 7 days up to it."""
    end = date.fromisoformat(today)
    dates = [d for d, _ in _log(home)]
    weeks = []
    for i in range(TREND_WEEKS - 1, -1, -1):
        ending = end - timedelta(days=7 * i)
        start = (ending - timedelta(days=6)).isoformat()
        weeks.append({"ending": ending.isoformat(), "count": sum(1 for d in dates if start <= d <= ending.isoformat())})
    return {"weeks": weeks}


def packet(home: str) -> list[dict]:
    """The map's packet readiness, one entry per packet section: what calibration will read."""
    m = _map(home)
    if m is None:
        return []
    return [{"section": p.get("section", ""), "state": p.get("state", ""), "note": p.get("note", "")}
            for p in (m.get("packet_readiness") or []) if isinstance(p, dict)]


def _placement(fact: object) -> dict | None:
    """One ladder placement as the board shows it: its value, plus its status and source."""
    if not isinstance(fact, dict) or not isinstance(fact.get("value"), dict):
        return None
    v = fact["value"]
    if v.get("band") not in BANDS:
        return None
    return {**v, "status": fact.get("status"), "source": fact.get("source")}


def ladder(m: dict) -> dict | None:
    """The ladder comparison: the company's levels and other companies' levels placed on shared bands."""
    lad = m.get("ladder")
    if not isinstance(lad, dict):
        return None
    framework = lad.get("framework") if isinstance(lad.get("framework"), dict) else {}
    titles = lad.get("external_title") if isinstance(lad.get("external_title"), dict) else {}
    return {
        "company": lad.get("company") or "",
        "bands": BANDS,
        "own": [p for p in map(_placement, lad.get("own") or []) if p],
        "others": [p for p in map(_placement, lad.get("others") or []) if p],
        "framework": {"value": initiatives._value(framework), "status": framework.get("status"), "source": framework.get("source"),
                      "alternatives": len(framework.get("alternatives") or [])} if framework else None,
        "external_title": {"value": initiatives._value(titles), "status": titles.get("status"), "source": titles.get("source")} if titles else None,
        "reading": lad.get("reading") or "",
    }


def map_line(home: str) -> dict:
    """The one map line of the digest, and the board's promotion panel."""
    m = _map(home)
    if m is None:
        return {"has_map": False}
    cal = m.get("calendar") or {}
    talk = cal.get("manager_conversation") if isinstance(cal.get("manager_conversation"), dict) else {}
    deadline = cal.get("packet_deadline")
    return {
        "has_map": True,
        "target_level": initiatives._value((m.get("target") or {}).get("target_level")),
        "open_rows": len(open_rows(m)),
        "total_rows": len([r for r in ((m.get("rubric") or {}).get("rows") or []) if isinstance(r, dict) and r.get("id")]),
        "unseen_people": unseen_people(m),
        "talk_to_manager": {k: talk.get(k) for k in ("comfortable_by", "absolute_by", "state", "status") if talk.get(k)},
        "packet_deadline": {"value": initiatives._value(deadline), "status": deadline.get("status")} if isinstance(deadline, dict) else None,
        "ladder": ladder(m),
    }


def assessment_summary(home: str, today: str) -> dict:
    """Each next-level behavior rated against the company's bar, or has_map false."""
    m = _map(home)
    return {"has_map": False} if m is None else {"has_map": True, **assessment.summary(m, today)}


def measure(home: str, today: str) -> dict:
    """The Measure card and digest line: what is due, from the same list the session-start reminder uses.
    A broken measurements file is reported here, so it never hides the rest of the board."""
    try:
        saved = measurements.load(home)
        return {"has_measurements": bool(saved), "reminders": measurements.reminders_on(home), **measurements.due(home, today)}
    except measurements.CorruptFile as exc:
        return {"error": str(exc)}
    except (TypeError, ValueError, AttributeError) as exc:
        return {"error": f"{measurements.file_path(home)} has an entry that could not be read ({exc})"}


def _history_dates(home: str) -> list[str]:
    facts = _load(str(Path(career_state.paths(home)["career_dir"]) / "history.json"))
    return [str(f["date"]) for f in facts or [] if isinstance(f, dict) and ISO_DAY.match(str(f.get("date", "")))] \
        if isinstance(facts, list) else []


def record(home: str, today: str) -> dict:
    """Where the career record starts, and whether the time before the first evidence still needs a backfill.

    `skills.career.record` in config.json holds `start` (the date the user chose: when they joined, a date, or the
    day they set this up) and `backfilled_from` (how far back a backfill has already gone)."""
    config = _load(career_state.paths(home)["config"])
    chosen = ((config or {}).get("skills", {}).get("career", {}) or {}).get("record", {}) if isinstance(config, dict) else {}
    chosen = chosen if isinstance(chosen, dict) else {}
    start = str(chosen.get("start") or "")
    evidence = sorted([d for d, _ in _log(home)] + _history_dates(home))
    first = evidence[0] if evidence else None
    if not ISO_DAY.match(start):
        return {"needs": "ask", "start": None, "first_evidence": first,
                "why": "nobody chose yet from when the career record should start"}
    covered = min(d for d in (str(chosen.get("backfilled_from") or ""), first or "", today) if ISO_DAY.match(d))
    if start < covered:
        until = (date.fromisoformat(covered) - timedelta(days=1)).isoformat()
        return {"needs": "backfill", "start": start, "first_evidence": first, "window": {"from": start, "to": until},
                "why": f"the record starts {start} but evidence begins {covered}"}
    return {"needs": None, "start": start, "first_evidence": first}


PENDING_STATUSES = ("todo", "waiting")
NUDGE_AFTER_DAYS = 3


def _link_kind(link: str) -> str:
    if not link:
        return "none"
    if "github.com" in link:
        return "code_review"
    if "slack.com" in link or "teams.microsoft.com" in link or "discord.com" in link:
        return "chat"
    if "atlassian.net/browse" in link or "linear.app" in link:
        return "ticket"
    if "notion" in link or "atlassian.net/wiki" in link or "docs.google.com" in link:
        return "doc"
    if "granola" in link:
        return "meeting"
    return "other"


def pending(home: str, today: str) -> dict:
    """Board items still open from earlier runs, todos first and oldest first, each with the kind of source to check."""
    cfg = _load(career_state.paths(home)["config"])
    bdir = career_state.board_dir(cfg if isinstance(cfg, dict) else {})
    if not bdir:
        return {"board": None, "items": []}
    data = _load(str(Path(bdir).expanduser() / "data.json"))
    if not isinstance(data, dict):
        return {"board": bdir, "items": []}
    seen = _load(career_state.paths(home)["scan_state"])
    surfaced: dict[str, str] = {}
    if isinstance(seen, dict):
        for s in seen.get("seen", []):
            if isinstance(s, dict) and s.get("id") and ISO_DAY.match(str(s.get("surfaced_at", ""))[:10]):
                surfaced.setdefault(s["id"], str(s["surfaced_at"])[:10])
    day = date.fromisoformat(today)
    out = []
    for it in data.get("items", []):
        if not isinstance(it, dict) or it.get("status") not in PENDING_STATUSES:
            continue
        since = it.get("since") or surfaced.get(it.get("id"))
        since = str(since)[:10] if since else None
        age = (day - date.fromisoformat(since)).days if since and ISO_DAY.match(since) else None
        kind = _link_kind(it.get("link") or "")
        out.append({"id": it.get("id"), "status": it["status"], "action": it.get("action"),
                    "link": it.get("link"), "kind": kind, "since": since, "age_days": age,
                    "has_draft": bool(it.get("draft")), "urgency": it.get("urgency"),
                    "deadline": it.get("deadline"), "waiting_on": it.get("waiting_on"),
                    "checkable": kind != "none",
                    "nudge": it["status"] == "waiting" and age is not None and age >= NUDGE_AFTER_DAYS})
    out.sort(key=lambda x: (x["status"] != "todo", -(x["age_days"] or 0)))
    return {"board": bdir, "items": out}


def board(home: str, today: str) -> dict:
    """What the board adds to data.json: the initiative card (with the candidates still waiting for a decision), the promotion and packet panels, row coverage and the weekly trend."""
    ctx = initiatives.context(home, today)["initiatives"]
    return {"initiatives": {"active": ctx["active"], "proposed": ctx["proposed"], "candidates": ctx["candidates"]},
            "promotion": map_line(home), "readiness": readiness(home), "balance": balance(home, today), "proof_answers": proof_answers(home, today),
            "packet": packet(home), "trend": trend(home, today),
            "recognition": recognition.summary(home, today), "measure": measure(home, today),
            "own_work": own_work.summary(home), "readiness_target": READINESS_STRONG,
            "assessment": assessment_summary(home, today)}


def main() -> None:
    parser = argparse.ArgumentParser(description="Read-only inputs for /flagrare:career.")
    parser.add_argument("command", choices=["due", "balance", "readiness", "map", "board", "trend", "assessment", "record", "pending"])
    parser.add_argument("--home", default=str(Path.home()))
    parser.add_argument("--today", required=True)
    args = parser.parse_args()
    try:
        date.fromisoformat(args.today)
    except ValueError:
        parser.error("--today must be YYYY-MM-DD")
    result = {
        "due": lambda: due(args.home, args.today),
        "balance": lambda: balance(args.home, args.today),
        "readiness": lambda: readiness(args.home),
        "map": lambda: map_line(args.home),
        "board": lambda: board(args.home, args.today),
        "trend": lambda: trend(args.home, args.today),
        "assessment": lambda: assessment_summary(args.home, args.today),
        "record": lambda: record(args.home, args.today),
        "pending": lambda: pending(args.home, args.today),
    }[args.command]()
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
