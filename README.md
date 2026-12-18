# agent-skills

Forty-eight skills that wrap around your development cycle in Claude Code. They turn tickets into ATDD plans, smoke-test features against a running app or service, hunt down bugs with runtime evidence, guard commits against doc drift, run nine-check code review, draft changelogs that read like patch notes, and review PRs with full context from your tracker and design tools.

All skills are namespaced under `flagrare:*` to avoid collisions with other plugins. Installing this marketplace adds `/flagrare:intake`, `/flagrare:work-prep`, `/flagrare:smoke-test`, `/flagrare:wrap-up`, `/flagrare:pr-reviewer`, and forty-three more to every Claude Code session.

## Install

```bash
bash <(curl -sL https://raw.githubusercontent.com/Flagrare/agent-skills/main/install.sh)
```

One command. It registers the marketplace, installs the `flagrare` plugin, and makes all forty-one skills available. Restart Claude Code or run `/reload-plugins` afterward.

If you prefer to clone first:

```bash
git clone git@github.com:Flagrare/agent-skills.git && ./agent-skills/install.sh
```

### Already installed on an older version?

If you're on a release before `1.3.1`, the cached version of `/flagrare:update` has obsolete logic baked into its text and can't update itself. Run the canonical updater directly from GitHub once, it will heal any stale marketplace, plugin, or settings state:

```bash
bash <(curl -sL https://raw.githubusercontent.com/Flagrare/agent-skills/main/update.sh)
```

After this one-time bootstrap, `/flagrare:update` works for all future versions because it now just calls the same script from main.

## What each skill does

### Planning and context

`/flagrare:intake` reads a ticket (via Jira MCP, Linear, GitHub CLI, or a pasted URL), dispatches parallel subagents to follow every linked doc and PR, and assembles a context brief. Before asking clarifying questions, it grounds the brief in the actual code via `/flagrare:codebase-explore`, so questions reference specific files (`src/x.ts:84`) instead of abstract architecture. Hands off to `/flagrare:atdd-plan`.

`/flagrare:atdd-plan` produces an implementation plan in Claude Code's native plan mode. It enters plan mode via `EnterPlanMode`, runs `/flagrare:codebase-explore` to ground the plan in real files, checks every write the change makes (who else reads it, in any repo, and what it assumes about the data already there, with a query when the data is reachable), checks every id the caller sends for an ownership check, and produces a plan-mode plan that must include 3-5 behavior-first acceptance tests defining "done" before implementation and any non-trivial structural decisions named as design patterns with a one-line rationale. `ExitPlanMode` closes with the native approve/edit/reject button UI. The skill stops at the plan; it does not write implementation code.

`/flagrare:work-prep` orchestrates the full ticket-to-plan workflow. It calls `/flagrare:intake` first (which now grounds the brief in code before asking codebase-aware clarifying questions), then `/flagrare:atdd-plan` (which runs its own thorough exploration pass and produces an ATDD-first plan). One command from ticket to plan.

`/flagrare:one-for-all` is the design step a team gets from a design doc and its review, for a developer working alone: a solo project, a freelance job, a take-home. One For All: a team's design process, handed down to one developer (subtitle: Agile Waterfall For One, which spells "awful", on purpose). It reads first, then drafts one short document in one pass: the time budget and no-gos, 5 to 10 domain terms, the system boundary, the rules that must always hold, and the main flow walked step by step with what can fail at each step. Every step that writes data asks who else reads it and what it assumes about the data already there. It asks at most four questions, only about decisions that are costly to reverse, each with a recommended answer. A fresh agent then walks the flow on its own, as a stand-in for the design review. Every condition lands as an acceptance-test candidate (five at most), a "must also hold" line, a decision or a no-go, and the result goes to `/flagrare:atdd-plan` in `/flagrare:intake`'s brief shape. Where the repo has a tracker, it goes to `/flagrare:ticket-creator` first, so every slice has tickets before anyone plans it. It isn't a spec: the acceptance tests are the spec, and the document keeps only the decisions and assumptions, which are what a client or an interviewer reads. It inherits its powers from Matt Pocock's grilling, superpowers' brainstorming, Shape Up, Cockburn's use cases and the light end of Domain-Driven Design.

`/flagrare:codebase-explore` maps conventions, reusable utilities, analogous features, and data flows for a planned change. Returns raw findings only (no plan, no tests). Used as the codebase grounding step by `/flagrare:intake`, `/flagrare:atdd-plan`, and `/flagrare:ticket-creator`, or standalone when you need to understand a feature area.

`/flagrare:tdd-writer` drafts Technical Design Documents for large projects (2+ weeks). It fetches context from Jira, Confluence, Figma, and Notion via MCP, analyzes the actual codebase, and marks every unverified claim explicitly, nothing is assumed. It writes through `/flagrare:write-docs`, so the result reads as narrative a reviewer can follow start to finish (what's proposed, why, and how) rather than a checklist with the prose removed. Its context section follows the moves well-regarded design docs share (a real case, why now, who gains, goals and non-goals), and before review it runs `/flagrare:controlled-english`, so readers in a second language don't trip on it, then `/flagrare:fact-check` on every claim.

`/flagrare:ticket-creator` writes well-structured tickets as reviewable markdown files, then pushes to any tracker (Jira, Linear, GitHub Issues, Shortcut, Asana, Trello) via MCP or CLI after you review and approve. Before drafting, it searches the tracker for duplicates and neighbors, closed tickets included, so you comment on the existing ticket instead of filing it twice, and related ones get linked. Then it calls `/flagrare:codebase-explore` to find specific file paths, conventions, and prior attempts, so the ticket points at `path/to/file.ts:42` instead of gesturing at "the relevant area". For spec/TDD-to-backlog flows it dispatches the explorations in parallel. After drafting, it polishes the Context section via `/flagrare:write-docs` so the prose reads like a senior engineer wrote it, not a template.

### Learning

`/flagrare:tutor` is on-demand Socratic tutoring mode. Claude switches from doing the work to teaching you how to do it, questions instead of answers. You pick scope per call (tutor against current context, against a named topic, or instead of implementing the thing Claude was about to build) and persona in ascending intensity (Echo for calm/observational, Cipher for puzzle-handler, Vex for pushes-hard). Refuses to reveal the answer until you explicitly ask or accept a stuck-offer at three consecutive stalls. Exits only on explicit close phrase ("stop tutoring"), no model-side mastery gate. On first invocation in a repo, asks whether to record per-session summaries to `.flagrare/tutor-log.md` as a learning-path log.

### Quality gates

`/flagrare:smoke-test` validates the feature you just implemented against a running instance. For UI work it drives a browser via Playwright MCP and diagnoses failures with Chrome DevTools MCP; for backend work it hits the running service through the project's existing test framework. Auto-detects domain from the diff (UI, backend, or full-stack). Tests every acceptance criterion plus exploratory edges (long inputs, slow network, auth matrix, idempotency, observability spans, the 403/404 tenant-leak), fixes every gap or bug found, then captures the working trajectory as a permanent Playwright spec or test file before declaring done. Ten-minute budget.

`/flagrare:bug-bash` runs a prescribed test plan against a real running system with evidence at every step. Ingests test cases from Notion (via the Notion MCP), markdown files, PR descriptions, or pasted text. Drives the UI via Chrome DevTools MCP or Playwright MCP; hits backend endpoints via Postman CLI, curl, or HTTP MCPs. Walks every prescribed case (the strict pass), then layers a five-lens exploratory pass: viewports, edge inputs, multi-actor flows in isolated browser contexts, codebase-driven concerns, and extra context the user provides (meeting transcripts, follow-up Slack threads). Lands results in a local markdown audit file by default, then optionally writes back to the source of truth, filling Eng QA columns and adding entries to the linked bug database in the team's own voice. Strict rule throughout: never claims a bug it didn't itself reproduce. Distinct from `/flagrare:smoke-test`, which is narrower and scoped to the feature the author just implemented; bug-bash is wider, longer-running, and often runs against features other people built.

`/flagrare:staleness-audit` diffs your staged changes against the repo's documentation surfaces (README, ADRs, public exports, doc comments, test names, changesets) and flags drift before it lands in history.

`/flagrare:implementation-review` launches nine parallel subagents: plan-gap detection, use-case coverage, missing test scenarios, test philosophy (Kent Dodds Testing Trophy), SOLID violations, Clean Code violations, security, an independent walk of the flow by an agent that never sees the plan (so it finds what the plan never imagined), and falsifying the new tests (it breaks the code each test covers, in a throwaway worktree, and checks the test fails). The security check pulls in `/flagrare:security-audit` and traces every id the caller sends to the check that stops another account's id. Every check reports its coverage, and a check with unexplained skips cannot report clean.

`/flagrare:security-audit` is the collection's security pass. It reviews the staged diff for HIGH-confidence, concretely exploitable vulnerabilities (injection, broken authn/authz, secrets and data exposure, unsafe deserialization, crypto misuse, SSRF), scoped to the change plus its trust boundary, and audits dependencies with the repo's own package manager when a lockfile moved (degrading to an advisory flag when the auditor is not installed). Every finding carries a concrete exploit path; theoretical noise is dropped. Runs as Check 7 of `/flagrare:implementation-review` and standalone on demand.

`/flagrare:wrap-up` runs automated checks (tests, lint, types), invokes `/flagrare:implementation-review`, then layers additional SOLID and Clean Code review for anything not covered. The combined report tells you whether to commit or fix first, and it ends with `/flagrare:ticket-hygiene` for every ticket the work touched.

`/flagrare:release-check` detects the project's release mechanism, decides whether a release is due, and drafts a semver bump with a value-focused changelog entry.

`/flagrare:ux-audit` drives the running app via Chrome DevTools MCP through every reachable route and every visible affordance, screenshots each state, and writes a severity-ranked findings table (`.ux-audit/FINDINGS.md`) with location, why-it's-painful, and recommended fix. Accepts an optional scope ("UX audit the onboarding flow") to restrict to specific routes; defaults to all routes when no scope is given. Pretends to be a first-time user, surfaces jargon, mystery glyphs, dead-end empty states, choice paralysis, color-only signals, jarring tone, mobile-first violations. Goal-locked so it can't exit before coverage is complete. Installs Chrome DevTools MCP automatically if not already available.

`/flagrare:debug-hunt` is evidence-first debugging for bugs that are hard to reproduce, intermittent, or where previous static-analysis fixes have failed. It sets an explicit `/goal` (the bug no longer reproduces), then loops through Hypothesis → Instrument → Reproduce → Analyze → Fix until that goal is met. In Phase 1 it offers to invoke `/flagrare:smoke-test` to surface evidence from a live instance before touching code. When the repo has tests, Phase 4 invokes `/flagrare:atdd-plan` to write a failing acceptance test before the fix, so the bug is captured before it's killed. All instrumentation is tagged `[DEBUG-HUNT]` for clean removal once the fix is verified.

`/flagrare:support-triage` answers a support report the way an engineer who owns the system would. Point it at a chat thread ("items disappeared", "no orders since last week", "the dashboard says Available but customers can't buy it") and it reads the whole thread and its history, places the account or store in the state that decides what customers see, compares it with a healthy sibling, and pulls the evidence: warehouse data, admin change logs, cases, real activity, logs, the public page and the code on the default branch. Every claim in the reply is tied to a result before it's written, and the reply is saved as a draft in the reporter's thread, with a dated timeline when the cause is a sequence of events. It never posts. The first run builds a private company profile (the entity and its states, where data and logs live, the code map, reply rules) in `~/.claude/skills/flagrare/support-triage/`, and every run after adds the traps it hit, so the next answer starts smarter.

`/flagrare:five-lens-review` spawns five parallel persona subagents, Senior PM, Senior Product Engineer, Senior Product Designer, Senior Design Engineer, and a realistic end user, each examining the same product-direction question through their discipline's lens, then synthesizes convergent themes, disagreements, and a single actionable recommendation. Use when a user-facing decision has multiple competing constraints (lifecycle behaviour, data-model trade-offs, destructive actions, UX choices that touch retention) and a single-perspective answer would silently lock in the wrong default.

### Review

`/flagrare:pr-reviewer` fetches linked Jira tickets, Figma designs, and Notion docs via MCP, then spawns five parallel subagents for systematic code review (correctness, security, tests, SOLID, clean code). Every subagent finding is confirmed against the actual code before it earns a comment, so inflated severity and invented line numbers never reach a colleague's PR, and every finding dropped in that pass names the fact that disproved it. Each subagent reports which files it covered, so a review that quietly skipped half the diff cannot read as a clean one. What survives becomes friendly, humanized GitHub comments, each marked introduced or pre-existing, posted as a pending review you submit yourself.

`/flagrare:open-pr` creates a pull request that follows the repo's PR template. It reads `.github/PULL_REQUEST_TEMPLATE.md`, fetches linked tickets for context (tracker-agnostic), and fills each section with narrative prose (not file enumerations). Descriptions explain what changed from both a product and code perspective, link relevant tickets, and include specific testing notes.

`/flagrare:ticket-hygiene` keeps your tickets in step with your work. It pairs every open ticket assigned to you with its PRs, works out where the work really is (started, in review, merged, done), and shows each ticket's status next to the one it should have. Moves a PR backs are applied right away; done, reopened, unassigned and stale tickets are proposed. Done always needs proof the change works in production, not just a deploy. Pass a ticket (`PROJ-123`, or `#123` for GitHub issues) or an event (`merged PROJ-123`) to check one. It also works with GitHub issues on a project board, including repos that push straight to main without PRs.

`/flagrare:daily-code-review` reports on your team's open PRs. It queries GitHub for every open PR across a configured roster, classifies each by staleness (>24h pod-wide, >12h yours-to-touch) and review state, and renders three sections: stale PRs needing action, PRs needing your attention (yours to review or yours to merge), and parked drafts. First run prompts for the GitHub org and team members, then saves the config under the skill for future runs.

`/flagrare:standup-report` writes your daily standup as a Staff Engineer would deliver it, impact-driven, root-cause-aware, and honest about judgment calls. It pulls from GitHub (your PRs, reviews left, comments addressed, merges, deploys), local git across configured repo roots, the project's release automation, and any tracker MCP you've configured (Linear, Jira, Notion, etc.). The output is a short narrative paragraph plus a journal-style recap plus a slack-pasteable bullet list. Names work in human terms, "fixed the image cache eviction" not "PR #481", and resolves "yesterday" as your last working day, so Monday standups cover Friday. On first install, prompts for additional MCPs (Slack, calendar) that can feed narrative context.

`/flagrare:brag-doc` is standup-report's long-arc counterpart. Ask for a day, week, biweek, month, or custom range, and the skill clusters your activity (authored PRs, reviews given, commits, deploys, linked tickets) into 3-6 impact themes, then renders a brag-doc-formatted markdown document, headline, themed sections leading with outcomes, IC contributions separated from amplification, learnings, open threads, refs. The output drops into a dev journal, a personal bragging sheet, or a performance-review packet as-is. Pass `resumancer` as a mode argument (`/flagrare:brag-doc resumancer`) and the skill emits a bash block of ready-to-paste `resumancer` CLI commands instead, with command types (build / impact / reflection / goal) mapped from theme shape.

`/flagrare:impact-timeline` is brag-doc at tenure scale. Point it at a whole job (or any multi-month window) and it walks the window one month at a time, sweeping every source that holds a trace of the work before it advances: GitHub, the ticket tracker, Slack, Notion, meeting notes, the company BI platform, Datadog, Sentry. The premise is that no single source survives the audit alone, trackers show what was planned, git shows what shipped, Slack shows the debugging and unblocking that never became a ticket, and meeting notes hold the praise and the numbers nobody wrote down anywhere else. Every claim then earns a **Measured by:** line, grouped Product, Technical, and Business, with the source and as-of date attached, small samples and clamped retention windows flagged in the text rather than quietly rounded away, and adjacent metrics explicitly refused as credit. It writes each month to disk as it finishes, so a run spanning a year survives its own length, and closes on a one-page synthesis with five interview stories in "accomplished X, measured by Y, by doing Z" form. Built for a departure record, a promotion packet, or a year in review; for anything shorter than a few months, `/flagrare:brag-doc` is the right tool.

`/flagrare:measure-impact` measures what a piece of your work changed, the same way every time, at any stage. Before you build, it makes an educated guess: a measured baseline (or the closest comparable, scaled per booking, order or user), a range, a confidence level, and the exact query that will measure it, saved so it can be re-run. After launch it re-runs that same query at two and six weeks and gives an honest verdict: worked, didn't work, or can't tell. For wins already in your contributions log, it finds the best number still available or says plainly that none exists. Every result comes out as action, measured result, impact, ready for your written case, and small fixes are skipped and remembered. It reminds you too: one line when a session starts and something is due, and a nudge after a TDD, a PR or a logged win, once per session and quiet for tickets you chose to skip. The career board shows the same list in a Measure card, and `/flagrare:career` in one line of its daily digest. Where `/flagrare:impact-timeline` reconstructs impact after the fact, this sets the measurement up before the work and follows it through.

`/flagrare:promotion` builds a promotion map for your next level and keeps it current. It interviews you first (target level, track, cycle, and why, plus what work you want more and less of), then researches how promotion actually works at your company: the process, the calendar, the packet template, and the rubric file managers rate against, preferring that file over prose about it. It maps the org and who has first-hand knowledge of your work, confirming each person with you, and computes when to talk to your manager ("comfortable by, absolute by", skipping holiday dead time). Every fact carries a source and a verified, unverified or inferred status, and conflicting sources are shown side by side. The map lives locally in `~/.claude/skills/flagrare/career/`, where the other career skills read it, and `packet` mode drafts your promotion packet in the company's format. It never posts anything.

`/flagrare:impact-scan` (formerly `/flagrare:senior-scan`; "senior scan" still triggers it) scans your org's communication surfaces for openings to operate at the next level, decisions still being formed, people stuck or circling, discussions missing context only you have, cross-team changes touching systems you own. One read-only sweep agent per surface (chat, code review, docs and tickets, chosen at onboarding from the MCPs actually connected) feeds a five-axis score (leverage, credibility, stretch, audience, timing) behind a hard anti-performative filter: no leverage or no credibility kills an item no matter how visible the thread, because shallow drive-bys hurt the promotion case they were meant to build. Output is a max-5 digest with fully contextualized items and draft replies in your own voice (distilled from your real messages at onboarding), gated behind per-message approval. Before the sweeps it also logs your own work: the PRs you wrote, the docs you drive and the meetings and threads about them, grouped into one entry per project with its story (where it came from, how you pitched it, what was decided), plus a new entry when a project hits a milestone. Posted contributions and your own projects append to an evidence log in the shared `~/.claude/skills/flagrare/career/` folder that `/flagrare:impact-timeline` and `/flagrare:promotion` read. Every scan also keeps a local board current (open items ranked by urgency, what is waiting on whom, and the evidence log), created on the first run and rebuilt whenever an item changes. With a promotion map from `/flagrare:promotion`, it scores items against your open rubric rows and the people who haven't seen your work yet, raises flags when part of the map goes stale, and hands problems that keep coming back to `initiatives.json` instead of drafting another reply.

`/flagrare:opportunity-scan` proposes work you could own end to end, instead of threads to reply to. About once a month it sweeps the same surfaces as impact-scan over the last few weeks for recurring pain, silent degradation, ownership gaps, unanswered invitations and leadership priorities, and picks up the problems impact-scan handed off. Before ranking anything it checks whether someone already owns the problem, and cuts it if so. Each of the two or three proposals that survive carries evidence links, a hypothesis and success metric set before building, the smallest first step (fitted to how your company decides, so a PM-driven decision gets your evidence instead of a competing document), and a short pitch for your manager. With a promotion map it ranks by what you want more and less of, which open rubric row the work closes, and who would notice; without one it falls back to impact-scan's config. It keeps at most one initiative active, and only after your manager agrees.

`/flagrare:career` runs whichever of the career skills are due and folds them into one short digest and one board. It decides from timestamps and flags: the promotion map's first run when there is none (after asking), a refresh of only the map sections that are older than 90 days or that a scan flagged, an opportunity scan when the last one is a month old, and an impact scan every time. The digest leads with the initiative you own and its next step, then up to five threads worth weighing in on, one line on the map (open rubric rows, who hasn't seen your work, when to talk to your manager, the packet deadline), anything that needs you, and an "all answering, nothing owned" warning when you keep replying but own nothing (your own projects never count as answering, and a proposed project you're already building is flagged so you can take it to your manager). A scheduled run (from `/loop` or a schedule) never asks and never posts: it lists what needs you instead. The board, now the Career Board, gains a card for the initiative you own (or what is on the table), a promotion panel, and evidence counted per rubric row. Two optional extras keep your record safe: a backup that pushes the career folder to a private git repo you own after every turn, and, when the [Resumancer](https://resumancer.com) CLI is installed, a copy of each win, measured result and goal into Resumancer as build, impact and goal entries.

Here is the Career Board for a made-up engineer. Every name, company and link in it is invented, and `plugins/flagrare/lib/career/board/demo/build-demo.sh` rebuilds it. Act holds what to do next and what is waiting on others, Promotion the target, the dates and the project you own, Proof the evidence per behavior, what to measure and the thanks you got.

![Career Board, Act tab](docs/images/career-board/act.png)
![Career Board, Promotion tab](docs/images/career-board/promotion.png)
![Career Board, Proof tab](docs/images/career-board/proof.png)

### Implementation support

`/flagrare:figma-matcher` enforces pixel-perfect implementation of Figma designs. It extracts every visual property from Figma, spins up Chrome DevTools to measure the current implementation, builds a comparison checklist, and fixes all discrepancies in a single pass.

`/flagrare:interaction-polish` elevates the feel and "juice" of UI interactions, in the craft tradition of Emil Kowalski (sonner, vaul) and Josh Comeau. Point it at a stiff component or describe an interaction, and it applies tasteful motion (easing, springs, micro-feedback, the small details that make an interface feel alive) with accessibility (`prefers-reduced-motion`) and performance (compositor-only properties) built in. CSS-first, adapts to the project's stack. Its defining trait is restraint: it frequency-gates motion, leads with feedback over decoration, and knows when not to animate at all (a command palette summoned a hundred times a day should feel instant, not animated). Distinct from `/flagrare:ux-audit`, which finds usability problems; this one improves how an interaction feels.

`/flagrare:design-review` evaluates and refines a UI the way a senior product designer would, then applies the highest-leverage fixes: visual hierarchy, spacing and rhythm, a real type scale, legibility, information density, and restraint. It diagnoses first (names the screen's one job, runs the squint test, prioritizes findings by leverage), respects and extends the project's existing brand or design system before inventing anything, and grounds every call in the canon (Dieter Rams, Edward Tufte, the Gestalt principles, the Vignelli Canon, Nielsen's heuristics) plus the Refactoring UI playbook. Its instinct is to remove, demote, and quiet before adding. Works on UI code or a screenshot. Distinct from `/flagrare:ux-audit` (a usability walkthrough) and `/flagrare:interaction-polish` (motion and feel); this one is visual, product-design craft.

`/flagrare:ui-review` runs `/flagrare:ux-audit`, `/flagrare:design-review` and `/flagrare:interaction-polish` together on one screen, dialog or flow. The first-time-user walk goes first and is the only pass through the UI: it drives one browser session and captures every state, including hover, pressed, loading and reduced motion. The design lens then diagnoses those same screenshots (system coverage inventory, squint test, subtraction, top 3), and the interaction lens works on the interactions the walk found (press feedback, loading and transition states, frequency-gated motion). Their findings merge into one report: a single severity-ranked list, each finding tagged UX, Design or Interaction, overlaps merged into one row. The report is written before any code changes; then the skill applies the fixes that live in the target's own code, names the principle behind each, re-captures the changed states in the same session, and leaves navigation changes and new patterns for the team to triage. When a demo or before/after is part of the output, it records an MP4 in real time with a visible cursor instead of a GIF stitched from screenshots.

`/flagrare:demo-video` records a short demo of a spike, a feature, a fix or a before/after, ready to drop into a PR, a chat thread or a doc. It pins the story first (who watches, the one thing they should see, three to six beats, 20 to 90 seconds), then records in real time: a short Playwright script with a visible cursor and per-beat captions for the web, the platform's own recorder for anything else. The stage uses test data only, with nothing secret or personal on screen. ffmpeg exports an H.264 MP4 under about 10 MB so it plays inline, with optional trims, a labelled side-by-side for before/after, and sped-up waits that say so on screen. Before handing it over, the skill pulls one frame per beat and looks at each, then gives you the path, duration, size and a caption to paste, and posts nothing without your OK. `/flagrare:ui-review` uses it for its before/after clips.

`/flagrare:benchmark` answers "how do others solve this?" before you design. It frames the question from the code, sends one research agent per group of the field in parallel (products with the same user problem, engines and libraries, papers), maps the current code while they run, keeps only claims a fetched source supports, catalogs them with `/flagrare:research-catalog`, and recommends an approach mapped to the codebase's constraints. It hands off to `/flagrare:one-for-all` or `/flagrare:atdd-plan` when a design follows.

`/flagrare:research-catalog` fires whenever you do external research (WebFetch, WebSearch, Explore-agent). It catalogs sources under `docs/research/` in the consuming project before returning the synthesis, so decisions trace back to evidence.

`/flagrare:write-docs` guides documentation writing using Pinker's classic style, the Diataxis framework, and concrete examples from React, Stripe, and Anthropic's docs.

`/flagrare:playbook` writes a step-by-step tutorial that a non-engineer follows to use an internal tool or run an ops process: launch agents, support, ops. It runs the real flow in dev to capture cropped screenshots, quotes the UI's exact messages from the code, links every page, channel and dashboard it names, and finds escalation paths in past Slack threads instead of asking. It writes in tutorial shape (numbered steps, one action per line, "If it says / Do this" tables), not prose, because the person reading it has the tool open in another tab.

`/flagrare:editorial-pass` reviews a finished draft the way a human editor reads it: whole document, start to finish, building a model of what it's trying to communicate before judging a single line. It diagnoses throughline, sequencing, pacing, and consistency from large to small, then hunts three noise categories agents habitually leave behind (provenance narration like "as verified in X", ruled-out-hypothesis residue like "we confirmed it is not Y", and self-referential scaffolding like "resolved since drafting"). It delivers an editorial memo first and only rewrites on approval. Strictly a prose editor, not a technical reviewer: it judges the writing, never the design the writing describes. The read-and-repair counterpart to `/flagrare:write-docs`.

`/flagrare:fact-check` re-checks every claim before it leaves the agent: conclusions, causes, numbers, names, drafts in your name, and findings relayed from subagents or bots. Each claim goes back to its primary source, fresh (the main branch at the cited lines, a re-run query, the message or ticket itself, the live page), and comes out confirmed, corrected or dropped. A hedge never stands in for a check, and it never asks "should I verify this?": it verifies, and only stops when access is missing. How to reach each source at your company lives in a local `sources.md`, built on first run from what the other skills already know.

`/flagrare:doc-edit-check` runs the editor's checks on a single edit, before it lands in a shared doc. It reads the changed text, its section and everything that points at it, and flags noise the edit added (ruled-out residue like "needs no change", provenance narration, leftover TBDs), text written for the author instead of the reader, details said twice, references broken by a renumber, contracts named but not shown, made-up example values, bare identifiers and comment threads the edit detaches. Pair it with `/flagrare:controlled-english` on every edit: this skill decides what the edit should say, controlled-english fixes how each sentence says it. The per-edit counterpart to `/flagrare:editorial-pass`.

`/flagrare:controlled-english` rewrites or checks text that a machine or a non-native reader must parse with no one to ask: tool descriptions, error messages, system prompts, agent instructions, procedures. It applies the sentence rules of ASD-STE100 Simplified Technical English (one instruction per sentence, length caps, active voice, no phrasal verbs, one word for one meaning). The STE dictionary is copyrighted, so the skill never ships it: on first run it sends you a direct link to ASD's free request form, then indexes your own copy locally and checks every word against it. Words the dictionary doesn't have come back as questions, not errors, and project terms go in a glossary. Unofficial, and not affiliated with or approved by ASD.

`/flagrare:testing-philosophy` is the shared definition of a good test, distilled from Kent Dodds and generalized to any language and layer (frontend, backend, CLI, library): behavior over implementation details, the Testing Trophy, and a hard floor requiring at least one end-to-end test of the critical happy path for user-facing features. It's the required background for `/flagrare:atdd-plan`, `/flagrare:implementation-review`, and `/flagrare:tdd-writer`.

`/flagrare:evals` creates and maintains evals for an LLM feature: an in-app assistant, a chatbot, an agent. It starts from error analysis on real outputs, writes one binary grader per failure mode (code where it can decide, a judge validated against a person's labels where it can't), runs k trials and reports pass^k with a confidence interval, and saves a baseline every later change is compared with, task by task. It also covers the upkeep: what to run when the prompt changes, when the model changes, when production gets an answer wrong, and on a schedule. Grounded in Hamel Husain and Shreya Shankar's error-analysis method, Anthropic's agent-eval guidance and Braintrust's dataset, scorer and experiment loop.

`/flagrare:visual-diff-branches` shows what a branch changes on your pages, for a styling, tokens or design-system PR. It captures the same pages on each git ref, pixel-diffs them to show where they changed, and measures computed styles to show what changed. It runs on the Chromium the project already ships, so nothing gets installed, and a small `shots.mjs` per project names the pages, locales and viewports. The report keeps real regressions apart from deliberate changes and from gaps that were already there.

### Maintenance

`/flagrare:communication-setup` changes how Claude talks to you, for when its replies are too long to read. It asks what tires you and what your limit is, then installs three things in `~/.claude`: an output style with your rules, a reminder of those rules on every message you send, and a length check. A reply a little over your limit gets a quiet note for next time, so you never see it; only a reply far past the limit is blocked and rewritten. Drafts and code blocks don't count toward the limit, and any length is fine when you ask for detail. Drafts get their own short rules for tone (how a message you send under your name should sound), shown in the style and on every message so the first draft already sounds like you. Saying "remove communication setup" undoes all of it and puts your old output style back.

`/flagrare:contextualize` rewrites a message so you can act on it without having watched the work. "Contextualize me" means "what are you talking about? I can't answer what you just said". It doesn't mean "explain it in more depth" or "tell me your status". The skill rewrites Claude's last message so it says what the thing is, whose it is, what happens, why you'd care and what each answer to its question leads to. Things are named by their owner and by what they do, with links, never by a bare number. Claude also runs the same test on its own, before it brings up something new, asks you a question or reports work you didn't see. The test is whether you could answer using only what you have seen.

`/flagrare:update` pulls the latest skills from GitHub. It runs the canonical `update.sh` from `main` directly, so the update logic is always current even if your locally cached skill is from an older release. It migrates legacy marketplace names, installs the plugin so version refreshes propagate, scrubs stale settings entries, and prunes obsolete caches in a single run.

`/flagrare:uninstall` removes the flagrare plugin and marketplace registration. Run it to cleanly disable all skills.

## Workflow

A typical feature cycle:

```
/flagrare:work-prep [ticket]     you have a ticket, need context + plan
  /flagrare:intake                 (context gathering, called by work-prep)
    /flagrare:codebase-explore       (ground brief in code, then ask codebase-aware questions)
  /flagrare:atdd-plan              (codebase exploration + plan, called by work-prep)
    /flagrare:codebase-explore       (atdd-plan's own pass, stays self-sufficient for standalone use)
[implementation]                 you have a plan, write code
/flagrare:figma-matcher          UI work done, verify against Figma
/flagrare:smoke-test             feature done, validate behaviour against a running app or service
/flagrare:wrap-up                code done, full quality gate
  /flagrare:implementation-review  (nine-check review, called by wrap-up)
/flagrare:staleness-audit        docs didn't drift
git commit                       everything passes, commit
/flagrare:open-pr                push and open a PR with proper context
/flagrare:release-check          committed, decide if a release ships
/flagrare:ticket-hygiene         PR merged or deployed, move the ticket on
```

Tickets move with the work. `/flagrare:work-prep` moves the ticket to in progress as soon as it reads it, `/flagrare:open-pr` moves it to review, and `/flagrare:ticket-hygiene` handles merge and deploy. The shared rules live in `plugins/flagrare/lib/tickets/LIFECYCLE.md`.

The career skills sit outside this cycle and run on their own schedule: `/flagrare:career` runs whichever of `/flagrare:promotion`, `/flagrare:opportunity-scan` and `/flagrare:impact-scan` are due.

Working alone, with no ticket and no reviewer, start with `/flagrare:one-for-all` instead of `/flagrare:work-prep`: it does the design step the team's doc and review would have done, then hands off to `/flagrare:atdd-plan` (through `/flagrare:ticket-creator` first where the repo has a tracker), and the rest of the cycle is the same. When the problem is one other products have already met, run `/flagrare:benchmark` first: its recommendation and sources feed the design step.

`/flagrare:research-catalog` slots in wherever external research happens. `/flagrare:pr-reviewer` runs when reviewing someone else's PR. `/flagrare:open-pr` runs when you're ready to push and get reviewed. `/flagrare:tdd-writer` and `/flagrare:ticket-creator` run during planning phases for larger projects. `/flagrare:update` refreshes skills from GitHub; `/flagrare:uninstall` removes everything cleanly.

## Developing skills locally

If you want to edit these skills and see changes without pushing to GitHub:

```bash
git clone git@github.com:Flagrare/agent-skills.git ~/Dev/agent-skills
claude plugin marketplace remove flagrare-skills
claude plugin marketplace add ~/Dev/agent-skills
```

After this, edits in `~/Dev/agent-skills` take effect on `/reload-plugins`. To switch back to the published version, reverse the process: remove and re-add with the GitHub path.

## Troubleshooting

Run `/doctor`. It names the specific plugin and the specific failure.

For most issues, run the canonical heal script, it fixes stale marketplace names, half-installed plugins, missing settings entries, and obsolete caches in one pass:

```bash
bash <(curl -sL https://raw.githubusercontent.com/Flagrare/agent-skills/main/update.sh)
```

| Symptom | Fix |
|---|---|
| `N errors during load` | Run `/doctor` for the exact plugin and error |
| `Plugin X not found in marketplace flagrare-skills` | Run the heal script above |
| Slash commands missing, 0 errors | Run the heal script above, most often the plugin is enabled but not installed |
| Marketplace operation hangs | Run the heal script above, it cleans the marketplace and re-clones from GitHub |
| `/flagrare:update` runs old logic | You're on a pre-1.3 cached skill. Run the heal script above once; future `/flagrare:update` calls work correctly |
