---
name: career
description: Run the career skills that are due, in one pass, and return one short combined digest plus an updated board. It reads timestamps and flags to decide: the promotion map's first run when there is none (after asking), a refresh of map sections that are older than 90 days or flagged by a scan, an opportunity scan when the last one is a month old, and an impact scan every time. The digest leads with the initiative the user owns and its next step, then up to 5 threads worth weighing in on, one line on the promotion map (open rubric rows, people who haven't seen the work, when to talk to the manager, the packet deadline), anything that needs the user, and an "all answering, nothing owned" warning when the user keeps replying but owns nothing. A scheduled run (from /loop or a schedule) never asks questions and never posts; it lists what needs the user as pending. Use when the user says "career", "career check", "career digest", "run my career skills", "what should I do for my promotion this week", "daily career scan", or sets up a recurring career run. Also trigger for a scheduled career run.
---

# Career

> **No em-dashes.** Nothing this skill writes may contain an em-dash; use a comma, colon, or parentheses instead. Enforced by a repo hook. See `/flagrare:write-docs`.

> **Plain words.** In anything the user reads, use the plain names in `<plugin root>/lib/career/GLOSSARY.md` ("Senior behaviors", not "rubric rows"; "your written case", not "packet"; "the project you own", not "initiative"). The first time a term appears, say what it means in a few words and add the company's own word in parentheses when the user will hear it at work.

Four skills share one folder of state (`~/.claude/skills/flagrare/career/`): `/flagrare:promotion` keeps the map of where the user is going, `/flagrare:opportunity-scan` finds work to own, `/flagrare:impact-scan` finds threads to weigh in on, and this skill runs whichever are due and folds their results into one digest and one board. It decides from timestamps and flags, not from a fixed routine, so a daily run is cheap on days when only the impact scan is due.

**This skill never posts, sends, or publishes anything**, and neither do the skills it runs.

## Library

Helper scripts live at `<plugin root>/lib/career/`, where the plugin root is two directories above this skill's base directory. They only read and print JSON; every state file is written with the Write tool. Shapes are in `<plugin root>/lib/career/STATE.md`.

- `coordinator.py due --home "$HOME" --today <YYYY-MM-DD>`: the steps to run, in order, each with `skill`, `mode`, `sections`, `needs_user` and `why`.
- `coordinator.py balance --home "$HOME" --today <date>`: contributions in the last 30 days, the active initiative, and the `warn` flag with its `message`.
- `coordinator.py map --home "$HOME" --today <date>`: the map line (target level, open rubric rows, people who haven't seen the work, the manager-conversation dates, the packet deadline), or `has_map: false`.
- `coordinator.py readiness --home "$HOME" --today <date>`: evidence per rubric row (`strong` 3 or more, `thin` 1 or 2, `empty`).
- `coordinator.py pending --home "$HOME" --today <date>`: board items still open from earlier runs (`todo` and `waiting`), todos first and oldest first, each with its link, source `kind`, `age_days`, whether it has a draft, and `nudge` for a reply waited on 3 days or more.

## Interactive or scheduled

Decide this first, and say it in the digest header.

- **Interactive:** the user started this run in the conversation. Steps that need the user may ask.
- **Scheduled:** the run came from `/loop`, a cron or schedule, or a prompt that says it runs unattended. **Never ask a question, never wait for an answer, never post.** Every step with `needs_user: true` is skipped and listed under "Needs you", except a promotion refresh, which still runs for the sections that need no answer (see step 2). Steps that only read and propose still run.

## Workflow

### 1. Load state

First anchor the clock the way `/flagrare:impact-scan` step 0 describes: run `date '+%Y-%m-%d %a %H:%M %Z'`, keep it as **now**, use its date as `--today` for every script, put it in the digest header, and pass it in the arguments of every skill this run calls (`now: <value>`), so all of them judge dates the same way. Then run `python3 <plugin root>/lib/career/career_state.py plan --home "$HOME"` and apply each `write` action with the Write tool, reading the target first if it exists. **Never delete anything.** Then run `coordinator.py record` and handle it as [Where the record starts](#where-the-record-starts) says, then `coordinator.py due`. In an interactive run, also run `backup.py status` and offer what is missing (see [Backup and Resumancer](#backup-and-resumancer)).

### 1b. Carry over what's still open

Every run starts from what earlier runs left open, before any new scan. Yesterday's draft that was never sent, or the PR someone was going to be warned about, is easy to lose under today's list.

1. Run `coordinator.py pending` and check **every** item at its source, whatever its kind: a PR's state, a chat thread's newest replies, a doc comment's resolution, a ticket's status. Chat items need the chat tool, like the sweeps; checking only the PRs is not enough.
2. Decide each item:
   - **Window closed:** the PR merged or closed, someone else answered the question, the decision was made, the meeting happened. Set a `todo` to `dropped` with a `note` saying what closed it ("a teammate answered on Dec 17"). Never send a draft into a closed window.
   - **Still open:** keep it. Re-read a draft against the newest replies; if the thread moved, mark it `check_first` with what changed instead of keeping a stale draft.
   - **A reply arrived** on a `waiting` item: `done`, or back to `todo` when the reply asks something of the user.
3. Save `data.json` and pass the ids that are still open to the impact scan (`carried: <ids>`), so it doesn't surface the same threads as new.

A scheduled run does the same, read-only at the source. When a source can't be reached, leave the item as it is and say so in the caveat line.

Anything a run shows the user as a draft or a check-first goes on the board as a `todo` in the same turn, even when it came up in conversation and not in a scan. Otherwise tomorrow's run can't carry it.

### 2. Run what is due, in order

Run each step by invoking that skill with the Skill tool, passing `called by /flagrare:career, <interactive|scheduled>, <mode>, sections: <sections>, now: <now>` as its arguments; a called skill uses that now instead of reading the clock again. Each skill's own rules still apply (its owner checks, its hard filters, its approval gate for drafts). Ask each one to return its digest without its closing question; this skill asks once at the end.

- **`promotion`, `first_run`** (no map): interactive, ask once: "Full promotion setup now (it is long and saves as it goes), or just today's scans with your current config?" Run the first run only on yes. On no, save today's date as `skills.career.promotion_setup_declined_at` in `config.json` and do not ask again for 30 days (list it under Needs you instead). Scheduled: skip it and list it under Needs you.
- **`promotion`, `resume` or `refresh`:** run the refresh (or the resume of an interrupted first run) of exactly the listed `sections`, and pass the step's `rows` when it has them (`rows: <ids>`): those behaviors are due for a new rating (never rated, new proof since the last rating, or not rated in 14 days). Rating reads evidence and never asks, so it runs in a scheduled run too. In a scheduled run with `needs_user` true, still call promotion: it re-researches the sections that need no answer and returns the rest (target, people, manager questions) as lines for Needs you. A scheduled `resume` goes under Needs you whole, since the remaining phases start with questions.
- **`opportunity-scan`:** due when the last one is 30 days old (or its configured cadence), not merely because nothing is owned: the balance warning covers that. It records its proposals as candidates and the run date before returning, so the next run is not due again tomorrow. Turning a proposal into the user's initiative needs the user and their manager, so a scheduled run lists the proposals under Needs you.
- **`measure-impact`, `check`:** due when saved measurements have checks past their date (`checks`: their ids and due dates). Call `/flagrare:measure-impact` once with `check <id> ...` for every listed check: it re-runs each saved query, read-only, records the verdict, and returns one line per check. Reading data never needs the user, so it runs in a scheduled run too, except a check whose tool asks for a login there: skip that one and list it under Needs you.
- **`impact-scan`:** every run. A scheduled run keeps its drafts in the digest and the board; nothing is sent. Its step 1b logs the user's own projects (PRs they wrote, docs they drive, the meetings and threads about them), so running the impact scan directly records the same evidence as a career run.

If a step fails (a missing MCP, a failed write, a script error), keep going with the next one and put the failure in the caveat line.

### 3. Combined digest

Run `coordinator.py board` (the active initiative with its proposal, the proposals on the table, the candidates still waiting for the user's decision, the map line, readiness per rubric row, the balance check, and what needs measuring, in one call), then write one digest. It replaces the separate digests of the skills it ran: do not repeat them in full.

```
## Career: <date>, <interactive|scheduled>. Ran: <skills>. <caveats: failed steps, surfaces skipped, no map>

**The project you own:** <title>: <its next step, from proposal.first_step or the latest evidence> (or "none yet", plus the top proposed project when there is one)

**Still open from earlier:** <up to 5 carried items, oldest first: the action in plain words, how many days old, and "draft ready" or "check first"; then "and N more on the board">
**Window closed:** <each item step 1b closed this run, with what closed it in a few words>

| # | What's going on | What you'd do | Why it matters | Next step |
|---|---|---|---|---|
<up to 5 rows from the impact scan, same rules as its table>

**Promotion:** <met> of <total> Senior behaviors met (<holding> hold for the bar's <months> months by <effective>); exceeding at your level: <labels>; not yet: <labels>; haven't seen your work yet: <names>; talk to your manager by <comfortable_by> (latest <absolute_by>); written case due <date> (<status>).
**Logged from your work:** <the impact scan's line: projects logged this run>
**Measure:** check due: <up to 3 titles not checked this run, then "and N more">; checked: <title>: <verdict in plain words>, one per check this run; waiting for a launch date: <same>; <N> wins with no number
**Needs you:** <each pending interactive step, one line with why>; for each of `own_work.building_candidates`: "You're already building <title>: take it to <manager> as the project you own?"
**Answered with proof:** <proof_answers.this_week> this week (<proof_answers.last_week> the week before)
**Heads up:** <balance message, only when warn is true>
```

A candidate the user is already building (`building` set by the impact scan) is the strongest proposal there is: the work and the evidence exist, only the manager conversation is missing. List it under Needs you every run until the user keeps or dismisses it (opportunity-scan step 6); never mark it active without that conversation.

Rules:

- **Carried items come first.** The two carried lines sit above the table, so an old draft is never buried under new finds. Omit a line when it has nothing. An item that is in both (carried and seen again today) appears once, in the table, marked "from <date>".
- **Cap it.** Initiative line, the two carried lines, at most 5 table rows, one map line, one Measure line, the Needs you list, the warning. Item blocks with drafts follow the table only for rows that have a draft, in the impact-scan item format. Opportunity proposals appear as one line each under Needs you or the initiative line, with a pointer to the full proposals ("run /flagrare:opportunity-scan to see them in full").
- **The table follows impact-scan's rules:** plain product language, no ticket keys or row ids in cells, verb-first actions, a next step in every row.
- **The Measure line** comes from `measure` in the board data. Print it when this run checked something, or when `count` is above 0 and `reminders` is not false, and omit any empty group (no "check due:" when nothing is due). The `checked:` group comes from the measure-impact step's results, since a recorded check no longer counts in `measure`. When `measure.error` is set, put "measurements file unreadable" in the caveat line instead; when `measure.problems` is not empty, add "<N> saved measurements could not be read" there. Interactive: the closing question may offer to measure one of the wins with `/flagrare:measure-impact`; scheduled: only list them. Due checks are not offered: the run already ran them.
- **The map line marks inferred dates as inferred**, and when the map has no people, rubric or calendar yet, it says which part is missing instead of guessing.
- **The Answered with proof line** counts log entries tagged `answered with proof`: another team's open question settled with data they can rerun (a query, a log link, a number). These are the contributions most likely to be noticed outside the user's team, so the line shows whether they keep coming. Print it every run, zeros included. When two weeks in a row are 0, add one sentence pointing at the impact scan's open questions in other teams' incident and support channels.
- **The "lots of answering, nothing owned" warning lives only here.** Show it when `warn` is true, in the script's words, and add one sentence on what would fix it (the top proposal, or running an opportunity scan).
- **Without a map** the map line reads "No promotion map yet: run /flagrare:promotion to build one", and the first-run question goes under Needs you in a scheduled run.

Interactive: end with one question: which rows to act on, which proposals to keep or dismiss (recorded with opportunity-scan's step 6), and anything under Needs you to do now. Scheduled: end after the last line.

### 4. Board

Rebuild the board once, after everything else: update `<board dir>/data.json` with the impact scan's items, reading it first and keeping the items already there that are `waiting` or `done` (the impact-scan skill describes the shape), then run `python3 <plugin root>/lib/career/board/build.py <board dir> --home "$HOME"`. The board dir is `skills.career.board.dir` in `~/.claude/skills/flagrare/config.json` (or `skills["senior-scan"].board.dir`). The build adds the rest on its own, from the career folder:
- the initiative card, including the candidates awaiting the user's decision;
- the promotion panel, with deadline countdowns;
- the packet readiness panel (from the map's `packet_readiness`);
- evidence per rubric row by `label`, with the three biggest gaps and each row's `next_step`;
- a sparkline of contributions logged per week over the last eight weeks;
- the Recognition card (from `career/recognition.json`, when a recognition tool is set up): totals, company values, who recognized the user most, and the latest thanks.

The page also has search and filters, foldable panels, keyboard shortcuts, "new since your last visit" marks and "Tell Claude" buttons that copy a sentence for the user to paste into chat; impact-scan describes how to handle those sentences.

The page itself warns when its scan is two or more days old. If no board folder is configured: interactive, ask once where it should live (default `~/career-board`) and save it as `skills.career.board.dir`; scheduled, skip the board and say so in the caveat line. If the sandbox blocks the write, rerun the build outside it; if the build fails, say so in the caveat line.

## Where the record starts

A career record that starts the day the skills were installed misses everything before: the projects the user led, the design docs they wrote, the incidents they ran. Brag documents, promotion packets and the Resumancer mirror then show a few weeks of work as if it were the whole story. So the record has a chosen start, and the time between that start and the first evidence gets backfilled.

`coordinator.py record` returns `needs`:

- **`ask`** (no start chosen yet). Interactive: before anything else in the run, ask once, with `AskUserQuestion`, from when the career record should start. Offer three options: **since I joined** (recommended), **since a date I pick**, **from today**. For "since I joined", find the join date yourself before asking the user for it: the user's first authored pull request in the organization (`gh api "search/issues?q=org:<org>+is:pr+author:<login>&sort=created&order=asc&per_page=1"`), their first message in the team chat, the contract start in the HR tool, or the hire date in the promotion map. Show the date found and its source, and let the user correct it. Save the answer as `skills.career.record.start` (`YYYY-MM-DD`; "from today" saves today's date) in `config.json`. Scheduled: list it under Needs you, once.
- **`backfill`**: the record starts before the first evidence. `window` gives the dates to cover. Interactive: say how many months are missing and offer to backfill now; it is long (often an hour or more for a year) and saves as it goes. On yes, run `/flagrare:impact-timeline` for the window with `called by /flagrare:career, backfill`: besides its timeline, it writes one fact per project the user led and per notable moment into `career/history.json` (shape in `lib/career/STATE.md`). When it finishes, save `skills.career.record.backfilled_from` as the window's start. Scheduled: list it under Needs you.
- **`null`**: nothing to do.

Facts in `history.json` feed everything that reads the career record: `/flagrare:brag-doc` and `/flagrare:promotion` read them as evidence, and the Resumancer mirror sends each as an entry with its real date.

## Backup and Resumancer

Both are optional and run on their own once set up: the plugin's Stop hook calls `<plugin root>/lib/career/backup.py hook` after every turn. The hook does nothing when neither is set up. Otherwise it returns at once and does the work in the background, so it never slows a turn.

- **Backup:** copies the career folder (and the board's `data.json`, plus the Resumancer export when that is on) into a private git repo the user owns, then commits and pushes only when something changed. It never deletes a file from the backup, so a new or half-restored laptop can't erase it. When the backup was pushed from another machine, it rebases and pushes again. Errors go to `.sync.log` in that repo.
- **Resumancer:** when the [Resumancer](https://resumancer.com) CLI is installed, each career fact also becomes a Resumancer entry, once: a log entry for the user's own project is a `build`, any other log entry (help, reviews, unblocking someone) and a measured result is an `impact`, and the project the user owns and the promotion target are `goal`s. Entries are private and tagged `career`. Entries keep the date they happened, through Resumancer's own MCP server (`resumancer mcp`, which takes a `created_at`). A measured result takes the date of its latest check. Before each entry, the MCP server is searched for the same text, so an entry is never created twice, even when an answer timed out. An older Resumancer without the MCP server gets the CLI instead, which can't set a date, so there the date goes at the start of the text. Reflections are not created: the user writes those in Resumancer.
- **Entry writer:** a career fact is a note written for the promotion packet: links, ticket ids, team names and internal jargon. A Resumancer entry is a brag-sheet entry the user rereads alone, months later, and copies into a CV. So the raw note is never sent: a headless Claude session (`claude -p --model sonnet`, no tools, hooks off) rewrites each fact first, with the rules in `lib/career/resumancer-writer.md`. Each entry stands alone, with as much context as it needs to make sense to someone outside the company: the outcome first, the challenge, how the user worked it out, the judgment involved, and the impact with every number the note gives, in the first person. It leaves out names, links, ids, insider words and labels, and it never adds a result or a lesson the note doesn't state. There is no length cap. The writer also judges each entry's type from what the fact says (build, impact, goal or reflection), since the note's type is only a guess made by a rule; a goal stays a goal. The rewrites and their types are kept in `resumancer-text.json`, so each fact is written once. When the writer gives no text (Claude Code missing, an error), the entry stays pending and the next run tries again. Optional settings under `skills.career.resumancer`: `about` (one or two lines on the user's job, so the writer can explain context), `model` (default `sonnet`), `writer` (a full command to use instead) and `branch` (the Resumancer branch for career entries, such as the employer's name, so one job's work stays together; it is created private when missing, because Resumancer would create it public).

Step 1 runs `python3 <plugin root>/lib/career/backup.py status`. Offer each missing piece once (save the refusal as `skills.career.backup_declined_at` or `skills.career.resumancer_declined_at` in `config.json`, and do not ask again for 90 days). Never offer in a scheduled run.

To set up the backup:

1. Ask for a folder that is a clone of a **private** repo the user created. Never create the repo for them.
2. Run `backup.py check-repo <dir>`. Refuse when `is_git` is false, `remote` is null or `private` is false. When `private` is null (no `gh`), ask the user to confirm the repo is private.
3. Save `skills.career.backup.repo_dir` in `config.json` with the Write tool, reading the file first and keeping every other key.
4. On a new laptop, when the repo already has a `career/` folder, run `backup.py restore` first. It copies back only the files missing here and never overwrites.
5. Run `backup.py sync` once and report what it says.

To turn on Resumancer:

1. Run `backup.py mirror-plan` and tell the user how many entries it would create, by type. Ask for one or two lines on their job, and save them as `skills.career.resumancer.about`.
2. Run `backup.py preview` and show the user each raw note next to its rewritten entry. Adjust `about` until they like the entries.
3. Ask whether to add them all now, each with its real date, or only new ones from now on.
4. Save `skills.career.resumancer.enabled: true`. Then run `backup.py mirror` for all now, or `backup.py mirror --mark-only` for only new ones. Run it outside the sandbox: it writes under `~/.claude/skills`, and it says so in `error` when it can't.

Entries sent before the entry writer existed went over as raw notes. `backup.py rewrite` takes them back and sends them rewritten: it deletes only an entry whose text is still exactly the raw note, so an entry the user edited stays. Ask before running it, and say how many entries it will replace.

## Setting up a recurring run

When the user asks for a daily or weekly career run, suggest `/loop` or a scheduled task with the prompt "run /flagrare:career (scheduled)", and explain that it will never ask or post, and will list anything that needs them under Needs you.
