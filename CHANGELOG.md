# Changelog

## 1.122.0: 2026-12-27

A benchmark tells you how it works, not what it offers.

### Improved Skills

- **`/flagrare:benchmark`, the how instead of the feature list**: name products or repositories and it traces each one from input to result, with file and line, real limits and what happens on failure, then sets them side by side with your own code. It watches tools run where that is safe, so a closed product can still be answered. It checks each candidate's licence first and won't open leaked or copied proprietary code. When a project's docs and its code disagree, the code decides. Field-tested the hard way: a comparison of two coding agents came back as a list of what they offer, and the user answered: "when I say benchmark I am asking you not what they are doing, but how".

## 1.121.0: 2026-12-25

Most technical questions already have an answer; look it up before asking or inventing one.

### New Skills

- **`/flagrare:gold-standard`, the right way before the design**: for areas that already have one (sign-in, sessions, tokens, file serving, email delivery, rate limits, backups, accessibility, payments plumbing), it lists every choice the change has to make and reads what settles each one: the spec, the docs of the libraries in use at their pinned version, and how two or three leading platforms do it. You are asked only the business decisions. It then checks the code you have today against those sources, so an existing gap is found before the change makes it bigger. Name a product as the reference and its own docs are read first. Field-tested the hard way: a session kept asking technical questions the specs already answered, then proposed cutting a feature the reference product has. Reading the sources kept the feature, and turned up a second hole nobody had asked about.

### Improved Skills

- **`/flagrare:atdd-plan`, `/flagrare:one-for-all` and `/flagrare:work-prep`, standards first**: all three now run `/flagrare:gold-standard` before planning when the work sits in one of those areas, or when you name a reference product or spec. Fewer questions reach you, and the ones that do are yours to answer.

## 1.120.0: 2026-12-20

A title only means something next to the ladder it came from.

### Improved Skills

- **`/flagrare:promotion`, a ladder comparison**: the first run now looks for the company's own job level vs job title table and its guide to the titles people may use outside the company, then places the company's levels next to big tech and any other companies the user names, on five shared bands from Entry to Principal. Levels are placed by what each one is expected to do, quoted from the ladder, never by title, and the user's current and target levels are marked. Each placement keeps its source and status, so a level placed from forum posts or level order alone shows as approximate. Maps made before this version get the comparison on their next refresh, with no questions asked. Field-tested the hard way: a user found that their company titles a role "Software Engineer III" while its own company-wide ladder calls that level "Senior", and the external-title guide still allows only the numbered title. Nobody outside could read the title, and the user had no way to say fairly where they stood.
- **Career Board, Ladder comparison panel**: the Promotion tab shows the comparison as a table of bands by company, with the company's levels last, the current level filled and the target outlined, dashed boxes for approximate placements, the title allowed outside, and numbered source links.

## 1.119.0: 2026-12-18

The answer that settles someone else's question with proof is the one people remember.

### Improved Skills

- **`/flagrare:career`, an Answered with proof line**: the digest now counts, this week and the week before, the contributions that settled another team's open question with data they can rerun: a query, a log link, a number. They are the contributions most likely to be noticed outside the user's team, so the line shows whether they keep coming, and two empty weeks in a row point back at the open questions in other teams' incident and support channels. Field-tested the hard way: one such answer, given months earlier in another team's incident channel and outside the user's squad, won the user a year-end team award, and the career record had no way to tell whether it was a habit or a one-off.
- **`/flagrare:impact-scan`, those questions rank first**: an open question in another team's channel that the user can prove from code, logs or data now ranks above threads in their own areas, and the log entry gets an `answered with proof` tag that the career digest counts.

## 1.118.0: 2026-12-18

A rule that only ships in the example reaches nobody who already said yes.

### Improved Skills

- **`/flagrare:communication-setup`, default draft rules reach everyone who installed it**: the setup copies its hooks and writes its style once, so a rule added to the skill later never reached users who were already set up. A new `setup.py sync`, run by the plugin at session start, adds each new default draft rule to an installed config once, and refreshes the copied hooks and the output style. A rule the user deletes stays deleted. The first default rule is the one from 1.117.0: name the draft's one point before writing, and keep only the facts that serve it. Field-tested the hard way: the rule shipped in 1.117.0, and it turned out to reach only people running the setup for the first time.

## 1.117.0: 2026-12-18

A draft says one thing, and every fact walks toward it.

### Improved Skills

- **`/flagrare:communication-setup`, one point before the first word**: the default draft rules now ask for the draft's single point in a sentence before anything is written, then keep only the facts that serve it, in one line of thought: the answer to what they asked, what you saw, why it matters, the ask. A new anti-pattern covers the failure it prevents, a draft patched round after round until it is a stack of facts with no thread. Field-tested the hard way: a short product question took six rewrites, led with facts instead of the question, used the number at hand instead of the one that proved the point, and named one case when the point was a pattern. After two patch-ups, the draft is rewritten from scratch.
- **`/flagrare:impact-scan`, the same rule for scan drafts**: drafting rule 3b asks for one point, the evidence that proves it, and a rewrite instead of a third patch.

## 1.116.0: 2026-12-18

Show it moving, and keep it small enough to play inline.

### New Skills

- **`/flagrare:demo-video` records a short demo of a spike, a feature, a fix or a before/after, ready to share**: the only demo recipe lived inside `/flagrare:ui-review`, so a demo for anything else (a spike for the team, a feature for a PR, a fix for a chat thread) started from nothing each time. It came out as a GIF of screenshots, or as a long recording nobody planned. Now one skill pins the story first: who watches, the one thing they should see, three to six beats, 20 to 90 seconds. It picks the driver by surface: a short Playwright script for the web, with a visible cursor, a caption per beat and real-time pauses, or the platform's own recorder for desktop, mobile, games, editors and terminals. The stage uses test data only, with no tokens, internal URLs or personal data on screen and no dev overlays. ffmpeg exports an H.264 MP4 (`yuv420p`, even dimensions, `+faststart`) under about 10 MB, with a fixed order for shrinking it, and optional trims, sped-up waits that say so on screen, and a labelled side-by-side for before/after. Before the hand-off the skill pulls one frame per beat and looks at each, then gives the path, duration, size and a caption to paste, and posts nothing without the user's OK. Field-tested the hard way: a GIF of a short demo came out at 7 MB and an MP4 of the same frames at 1.3 MB, and people preferred the video because they could pause it and scrub back.

### Improved Skills

- **`/flagrare:ui-review`, its before/after through `/flagrare:demo-video`**: the recording recipe moved from `ui-review/references/demo-video.md` to `demo-video/references/recording.md`, so there is one copy of it. Steps 6 and 8 now call the new skill with `called by /flagrare:ui-review`, which keeps the old rules: the same script for both sides, real speed with no cuts, output in `.ui-review/`, and one watch before the side-by-side is handed back. The recipe's side-by-side note was also wrong: `hstack` does not stop at the shorter clip, it runs to the longer one and freezes the shorter one on its last frame. The halves are now labelled by a caption the recording script draws on the page, since many ffmpeg builds lack the `drawtext` filter the old note relied on.

## 1.115.0: 2026-12-18

Yesterday's open items come first.

### Improved Skills

- **`/flagrare:career`, carry over what is still open**: each daily run found new threads, but nothing made it look back at what the last run had left open. A reply drafted on Tuesday sat unsent on Thursday, and nobody checked whether its thread had been answered, its PR merged or its meeting held. The board did hold those items, but the only check before sweeping looked at pull requests, so a stale draft on a chat thread looked as fresh as the day it was written. A new step 1b runs before any scan. It lists every open board item with `coordinator.py pending` (todos first, oldest first, with each item's age and source kind), checks each one at its source, chat threads included, and closes the ones whose window passed with a note saying what closed it. The digest gets two lines above the table: "Still open from earlier", with each item's age and whether its draft is ready, and "Window closed", with what closed each one. Anything shown to the user as a draft or a check-first now goes on the board in the same turn, so a reply that came up in conversation instead of a scan is carried too. Field-tested the hard way: the user noticed that every run started from zero and nothing tracked what was pending from the day before.
- **`/flagrare:impact-scan`, the same carry-over when run alone**: its board check now uses the same pending list and checks chat threads, not only PRs. When the career run already did it, the scan skips the check and treats the carried items as known, not new.

## 1.114.0: 2026-12-16

A title is the whole ticket for anyone scanning the board.

### Improved Skills

- **`/flagrare:ticket-creator`, a framework for titles**: the title rules were a few paragraphs of prose, and a bug still went out as "Upcoming tells the customer their payment was refunded after a no-show". Every word was true, and it broke none of the written rules, but a screen's internal name was the subject, the on-screen message was paraphrased, and the case came last. The user rewrote it in their head before they could tell what it was about. The fix, "No-show orders say "Your payment has been refunded" in the customer app", came from a shape nobody had written down: the case first, the exact words the user sees, then the place. Title Convention is now a framework: one slot formula per ticket type (bug, story or task, spike, epic) with an example each, and six checks every title runs before it ships (read it cold, the case is the subject, the distinguishing words come first, no investigation words, no owner or fix in a bug title, about 80 characters). The presentation checklist points at the slots and checks instead of repeating a looser version of them.

## 1.113.0: 2026-12-16

A second look at the same rows is not a second opinion.

### Improved Skills

- **`/flagrare:fact-check`, conclusions get their own test**: the skill checked that each fact could be reproduced, and never whether the conclusion drawn from it held. A reply said a dozen venues "never open", because each had hours rows with the same start and end time. The user asked for a fact check four times. Each one re-ran the query, saw the same rows and marked the claim confirmed. None read the venues' other rows, which held their real opening hours, and none noticed those venues were taking orders. The rows were empty leftovers that a sync writes when a day's hours end at midnight, and the wrong claim had already gone out to another team in a direct message. Now step 1 splits every claim into what was seen and what was concluded, the data rule reads the whole record and the code path that wrote the matching row, and a new step 3 asks what you would see if the conclusion were false, then looks for exactly that in a different source. A conclusion nobody tried to disprove stays unverified, however many times its premise was checked.

## 1.112.0: 2026-12-15

Ask who is asking before you answer.

### Improved Skills

- **`/flagrare:support-triage`, who is asking**: the skill already said to note the reporter's role, but nothing made the agent check it. A request came in through a support form, so the agent took the asker for a support agent and sent the runbook steps. She was a sales rep. She replied that this was another language to her and asked the engineer to call the customer and do the setup. Their product lead stepped in before anyone did: engineers don't work directly with customers, and "if we do it once, we'll do it dozens of times". He handed it to the enablement lead and still thanked the engineer for trying to help. Now step 1 starts by looking up the asker's job title and whether they're external (a contractor or outsourced agent), and the report names both. The role picks the reply and the tag: a sales rep gets the why and a hand-off to enablement, a support agent gets the runbook step, and the user is never offered for hands-on work with a customer. Setup asks who usually asks and who takes each kind of request, and the profile gains a **Who is asking and who to tag** section to hold the answer.

## 1.111.0: 2026-12-15

The walk does not need a browser, only a way in.

### Improved Skills

- **`/flagrare:ui-review`, `/flagrare:ux-audit`, `/flagrare:design-review`, `/flagrare:interaction-polish`, any interface**: the four skills were written with a web app in mind: routes, a browser tab, CSS. Asked to review a small card inside an editor add-on, the agent decided the chain "is for browsers", skipped all three skills, and handed over its own short opinion of one screenshot as the review. The user had to ask whether the sub-skills had run. They had not, and the project had a test harness that could open every state of that card in a real window. Now a shared guide, `ux-audit/references/surfaces.md`, has the agent pick the surface and its driver before the first step: the interface's own automation first (Chrome DevTools for the web, the project's UI test harness, a simulator, a terminal), then a screen tool the user allowed, then a small capture hook, and the user's own captures last. A run on captures alone is reported as a static review, with the states it never saw listed. The guide translates each web term (route, tab, viewport, hover, reduced motion, tokens, `transform` and `opacity`, the video recorder) into what it means for a desktop or mobile app, an editor add-on, a game screen or a text interface, and adds the checks that only exist off the web: display scale, the host application's own chrome, window size limits, keyboard-only use. Each skill carries a short section pointing there, and each says the same thing: the surface changes the driver, never the method.

## 1.110.2: 2026-12-10

The test is whether you can answer the question.

### Fixed Skills

- **`/flagrare:contextualize`, rewritten around the reply that finally worked**: three versions of this skill each read "contextualize me" a different wrong way. The first explained the problem in more depth. The second gave where it came from, in new jargon. The third gave a status report of what the agent was doing. The user's real complaint was simpler. The agent had asked "Should I trace that in 4279's code now?" about two pull requests the user had never heard of. As the user put it, it might as well have asked whether to switch part 8877-FHK from one rocket to another. The skill now opens with one test: could the reader answer your question, or act on your message, using only what they have seen? "Contextualize me" means "what are you talking about?", and the answer is a rewrite of the last message, sent at once. The rewrite says what kind of thing this is, whether anyone asked, who is doing what, each thing by its owner and what it does (linked, with no bare numbers), what happens in a sentence or two, why it's in front of the reader, what is still a guess, and what each answer to the question leads to. The example is now the rewrite the user approved, next to the three that failed. The evals use cases the example doesn't cover, because the old ones passed by copying it.

## 1.110.1: 2026-12-10

"Contextualize me" is about you, not the topic.

### Fixed Skills

- **`/flagrare:contextualize`, "I don't understand you"**: in the middle of a conversation, the skill read "contextualize me" as "explain the topic better". It went back to the subject it had been working on and started a cold-read agent on a new explanation of it. What the user meant was "I don't understand what you just said, or what you are doing." The skill now answers that at once, without a subagent first. It covers what Claude is doing right now, what each thing in its last message referred to, and where things stand. The topic itself only gets explained after that, if the user wants it. The skill also flags words that sound like an action on someone else's work. Field-tested the hard way: "I've rewritten the PR item" was meant as "I rewrote my summary of that pull request". The user read it as "you edited a colleague's pull request".

## 1.110.0: 2026-12-10

Context is a question about the reader, not about the topic.

### New Skills

- **`/flagrare:contextualize` works out which context you're missing, instead of explaining more**: "give me context" can mean six different things. It can mean what this is and why you're seeing it, where it came from, what happened before, why it matters to you, what a word means, or how it works. Before this skill, a request for context got more depth on whatever was already being said. The skill reads your words, the moment you ask, and who brought the topic up, and answers the piece that is missing. When the agent raises something you never asked about, the reply now opens with what it is, how it was found, who asked and why it's yours. When you ask again, you get a different kind of context, not a deeper version of the same one. Before any reply that raises something new, asks you a question or reports work you didn't see, the skill checks every name and label against what you've actually seen explained. It writes in your order, not the order things were found, and it has a fresh agent with none of the context read the reply cold. It isn't a template: a question about one word gets a two-sentence answer. It is built on research into how people explain things, grounding in conversation, the curse of knowledge, clinical handoffs (SBAR) and plain language, all cataloged in `docs/research/`. Field-tested the hard way: an agent brought up two code changes by other teams, and the user said "contextualize me" three times. Each answer went deeper into how the changes would break checkout. The user still didn't know what the changes were, how the agent found them, or why they were the user's business.

## 1.109.0: 2026-12-09

A review that never runs the tests only reads them.

### Improved Skills

- **`/flagrare:pr-reviewer`, the checks wrap-up already runs**: the reviewer read diffs and stopped there. Field-tested the hard way: a stack of five pull requests came back "nothing worth commenting on, approve all five" after a read-only pass. That pass skipped the ticket and design check, dropped about a dozen findings as "small ideas" without the evidence Step 5 asks for, and never ran or broke a single test. The user answered "Really? This is a first", then asked which steps had been skipped. The skill now does what `/flagrare:wrap-up` and `/flagrare:implementation-review` do for your own code. It checks out the PR head in a throwaway worktree and runs its tests, lint and types, alongside CI. Two new subagents join the five: an independent walk that sees only the problem and lists the conditions the flow must handle, and a falsify pass that breaks the code each test covers and confirms the test fails. The security subagent now traces every id the caller sends to its ownership check. The correctness subagent traces every write to the other readers of that data. A new step runs the repo's own review skills and written rules. The design check looks for the design even when the PR links none. The chat summary reports each of these, and a review only reads as clean once the tests ran, the falsify pass broke the code, the walk was compared and the ticket and design were checked.

## 1.108.3: 2026-12-08

One design, one milestone.

### Fixed Skills

- **`/flagrare:one-for-all`, one parent for everything a document produces**: the hand-off passed slices and tickets and said nothing about what groups them. A run ended with a milestone only because the repo happened to use milestones. Step 6 now requires it: every ticket from a document sits under a single milestone or epic, named after the document, with the Problem section and a link to the saved file in its description. A single slice gets one too. Bugs the walk found in today's code stay outside it when they would need fixing anyway.

## 1.108.2: 2026-12-08

The document gets a yes before anything is built on it.

### Fixed Skills

- **`/flagrare:one-for-all`, approval of the document before the hand-off**: the skill saved the document and went straight to "create the tickets, plan it, or stop". Field-tested the hard way: a design went from saved file to drafted tickets in one step, and the user pointed out that they read the document and judge it first, and only then should be asked about tickets. Step 6 now closes with two questions in order. The first gives the link to the saved document and asks to approve it, change it or stop. The second, asked only after the approval, offers ticket creation or the plan. The document carries a draft status until it is approved.

## 1.108.1: 2026-12-08

Every slice gets tickets, the first one too.

### Fixed Skills

- **`/flagrare:one-for-all`, tickets before the plan**: the first hand-off sent several slices to `/flagrare:ticket-creator` and a single slice straight to the plan. That still left a single slice untracked, and it read as one ticket per slice. Field-tested the hard way: the user answered that even the first slice needs tickets to be tracked properly. Step 6 now asks whether the repo has a tracker. Where it does, the work goes to `/flagrare:ticket-creator` for one slice as much as for five, and each slice is broken into its own tickets. Only one slice in a repo with no tracker, such as a take-home, still goes straight to `/flagrare:atdd-plan`.

## 1.108.0: 2026-12-08

A design that turns out to be five pieces gets five tickets, not one plan.

### Improved Skills

- **`/flagrare:one-for-all`, the hand-off for work with several slices**: the skill ended with two choices, plan it or stop. That fits one piece of work. Field-tested the hard way: a design for a product feature came out as five slices that each ship alone, and the skill had nowhere to send them, so the user had to ask why tickets were not the next step. Step 6 now counts the slices before it builds the brief. One slice goes to `/flagrare:atdd-plan` as before. Several slices go to `/flagrare:ticket-creator`, each with its own acceptance-test candidates and "must also hold" lines, and each ticket links the saved document so the later `/flagrare:work-prep` reads the decisions instead of making them again. Conditions no slice owns, such as a bug the walk found in today's code, become tickets of their own. The cap of five acceptance-test candidates now applies per slice.

## 1.107.1: 2026-12-07

A ticket that moves forward lands on the board, not in the backlog.

### Fixed Skills

- **`/flagrare:open-pr`, `/flagrare:work-prep` and `/flagrare:ticket-hygiene`, the sprint step on every move**: the rule that puts a ticket in the active sprint lived in the config notes and only named the move to `started`. So a ticket moved to review, or moved by hand outside a skill, could change status and stay in the backlog. Field-tested the hard way: two tickets went to In Progress and Needs Code Review in one session, and the user found both missing from the sprint. The sprint check is now one of the rules on every move, for every forward stage, with the status and the sprint set in one call where the tracker allows it. `/flagrare:ticket-hygiene` also adds any started, in-review or merged ticket that sits in no open sprint.

## 1.107.0: 2026-12-06

The board moves with the work, even where there is no branch to read.

### Improved Skills

- **`/flagrare:wrap-up` ends with `/flagrare:ticket-hygiene`**: its only ticket step read a key from the branch name or the commits, so in a repo that tracks work in GitHub issues and works on detached worktrees it never fired. A new last step runs ticket-hygiene once for each ticket the work touched: the key in the branch or commits, the ticket the user named when asking (`#132` or a bare `132` included), and every ticket filed during the session. It runs after the fixes picked from the report and before the commit, and a tracker that cannot be reached never blocks the commit. Field-tested the hard way: the issue being fixed stayed in Todo, two issues filed that session never reached the board, and the user asked "are you updating tickets as we go?"
- **`/flagrare:ticket-hygiene` works with GitHub issues on a project board**: it read only Jira and Linear keys (`PROJ-123`) and judged the work by PRs. It now takes `#123`, reads an issue's status from the `Status` field of the project its repo's issues go on, adds an issue the user is working on or filed to that board when it is missing, and, in a repo that pushes straight to its default branch, counts a commit there that names the issue (`Closes #123`) as a merged PR. An issue GitHub closed from such a commit stays closed. The board for each repo is found once and cached in the shared config (`tickets.github_projects`).

## 1.106.1: 2026-12-04

A skip has to say what it skipped.

### Fixed

- **`/flagrare:measure-impact` refuses a skip with no id**: saving a measurement already required an id, but `skip` accepted an empty one. The record then had no name the reminders could match, and a second skip with no id would have overwritten it. Now `skip` refuses and asks for the ticket key, or a short slug of the work's title when there is no ticket. Field-tested the hard way: a skip for a backlog project with no ticket was saved with an empty id.

## 1.106.0: 2026-12-04

Every id the caller sends has to prove whose it is.

### Improved Skills

- **`/flagrare:atdd-plan` checks every id the caller sends**: the plan asked who else reads each write, but never which ids came from the request, so an id nested inside a sent record could reach a write with nobody checking who owns it. A new Step 2.6 lists every id the change takes from outside (route and query parameters, body fields, ids nested inside a sent record, headers, webhook and queue payloads), cites the check that stops another account's id, adds one by reusing the codebase's own ownership check when none exists, and makes the refusal an acceptance test or a "must also hold" line. Field-tested the hard way: a sync push checked that each record belonged to the caller but took the record's parent id straight from the request, so any account could file records under another account's parent; a reviewer found it after the code was written.
- **`/flagrare:implementation-review` and `/flagrare:wrap-up` sweep for IDOR on every run**: the security check listed IDOR in its taxonomy but had no step that made it look. Check 7 now traces every id the caller sends to the read or write it feeds, cites its ownership check, and reports how many it traced in the coverage line; an id the caller chooses with no check meets the confidence gate, because the exploit is sending another account's id. Check 3 gains an "another account's id" scenario, so the refusal is tested, not just written.

## 1.105.1: 2026-12-04

A reply comes with the comment it answers.

### Improved Skills

- **`/flagrare:ticket-hygiene` shows the comment before the reply it drafts**: when a sweep found an unanswered review comment, it offered a draft with a paraphrase of the question above it, so the user could not tell who asked what, on which PR, about which code, and could not decide whether to post. Now every offered reply comes after five things: who said it, where (the PR in plain words with its link, the file and line, a link to the comment), what the code there does in one plain sentence, the reviewer's words verbatim, and what the reply says and why. Then the draft and one yes/no question, one reply at a time. Field-tested the hard way: a sweep offered a reply to a reviewer's one-line question with only the question and the draft, and the user said they had asked for this before and could not decide without knowing who said what, where, about what.

## 1.105.0: 2026-12-04

Look around before you build.

### New Skills

- **`/flagrare:benchmark` surveys how others solve the problem in front of you, then recommends what fits this codebase**: asking "what's out there?" in chat got an answer from memory, confident and unchecked, and it had to be asked again for every new problem. Now one skill frames the question from the code (the stack, the data, who writes it, what is offline), sends one research agent per group of the field in parallel (products with the same user problem, engines and libraries, papers and standards), maps what the code really does while they run, and keeps only claims a fetched primary source supports. Unverified items stay in the catalog marked as such and never count as support, and authors or dates nobody saw on the page become "unknown". The sources go to `docs/research/` through `/flagrare:research-catalog`, and the synthesis names the patterns, which one wins for this kind of problem and why, a recommendation mapped to each constraint, what is fragile, and what each open issue becomes. It hands off to `/flagrare:one-for-all` or `/flagrare:atdd-plan` when a design follows. Field-tested the hard way: a sync design for short records found that the field detects conflicts with a server-assigned version, while the code compared device clocks in two places, one of them unreported; the verification step also caught author names the agents had filled in without seeing them.

## 1.104.0: 2026-12-03

A career record that starts when your job did.

### Improved Skills

- **`/flagrare:career` asks where your career record starts, then backfills the gap**: the record began the day the skills were set up, so brag docs, promotion packets and the Resumancer journal showed a few weeks of work as the whole story, with none of the projects you led before. Now a career run, and the first impact scan, ask once: since you joined (found from your first pull request, your first chat message or the hire date, then confirmed with you), since a date you pick, or from today. `coordinator.py record` reports the months with no evidence, and `/flagrare:impact-timeline` backfills them into `career/history.json`: one fact per project you led, designed or built, and one per notable moment, each with its date and links. `/flagrare:brag-doc`, `/flagrare:promotion` and the Resumancer mirror read those facts like log entries, and the mirror sends each with its real date. Field-tested the hard way: a journal of 103 entries began two months before the day it was set up, a year after the job started.
- **The Resumancer writer judges each entry's type**: the type came from a rule (a link to your own work became a build, anything else an impact), so no entry was ever a reflection and many were filed under the wrong kind. The writer now returns the type it reads from the fact (build, impact, goal or reflection), a goal stays a goal, and `history.json` accepts reflections: lessons you stated, feedback you took and acted on.
- **Career entries can go to their own Resumancer branch**: set `skills.career.resumancer.branch` (the employer's name, for example) and every career entry goes there, so one job's work stays together. The branch is created private first, because Resumancer creates an unknown branch as public. The rule check also catches "her" now.

## 1.103.0: 2026-12-03

Entries you could publish tomorrow.

### Improved Skills

- **`/flagrare:career` writes Resumancer entries to be safe to publish**: any entry may go public later, on a profile a future or current employer can read, but the writer kept exact business numbers, blamed other people ("merged without review") and named internal channels. Now engineering numbers stay exact, business numbers become a ballpark plus a ratio for context ("about 13,000 orders across roughly 200 venues, about one in eight"), money only gets a ratio or an order of magnitude, and entries leave out blame, gendered pronouns for other people, team-process names and sensitive details such as exploitable security gaps or unreleased plans. An entry that still carries a label, link, ticket id, em dash or "he"/"she" is written once more. The `about` setting is background only, never a source of claims.
- **Goal entries carry their full context**: a goal went over as its title plus a metric. An initiative goal now carries the problem, the starting point, the target, the deadline and your part, and the promotion goal carries your current level, the cycle, why you want it and the work you want more and less of. It no longer calls the target level the last one.
- **Entries arrive in date order**: Resumancer lists entries by entry number, so backfilled entries showed out of order. The mirror now sends the oldest first, and `backup.py rewrite` resends every entry in date order, reusing the text already written; `--type T` has the writer write that type again.

## 1.102.0: 2026-12-03

Entries you can read a year from now.

### Improved Skills

- **`/flagrare:career` has Sonnet write each Resumancer entry before sending it**: the mirror sent career facts as they sit in the contributions log, written for a promotion packet with links, ticket ids, coworker names and team jargon, so the entries read as cryptic and made no sense on their own. Now a headless Claude session (`claude -p --model sonnet`, no tools, hooks off) rewrites each fact first. Each entry stands alone, with as much context as it takes for someone outside the company: the outcome first, the challenge, how you worked it out, the judgment involved, and the impact with every number the note gives, in the first person. It leaves out names, links, ids, insider words and labels, and never adds a result or a lesson the note doesn't state. The rules follow `/flagrare:brag-doc` and Julia Evans' brag document guide. Each fact is written once and kept, and a fact with no text from the writer stays pending instead of going over raw. Set `skills.career.resumancer.about` to a line or two on your job so the writer can explain context. `backup.py preview` shows notes next to their rewrites without sending anything, and `backup.py rewrite` replaces entries that went over as raw notes, keeping any you edited. Field-tested the hard way: after the first 101 entries were mirrored, the user said they meant nothing to him, and a first fix that capped entry length cut the very context that makes them make sense.
- **`/flagrare:brag-doc` Resumancer mode writes to the same standard**: it asked for one short claim per entry, named coworkers and added `--public` on its own. Now its entries follow the career writer's rules, and it suggests which entries could go public instead of making them public.

## 1.101.0: 2026-12-03

Due checks stop waiting to be asked for.

### Improved Skills

- **`/flagrare:career` runs measurement checks when they come due**: a career run used to list a due check on its Measure line and stop there, so a check stayed due, run after run, until you asked `/flagrare:measure-impact` for it by name. Field-tested the hard way: after a full career run, two checks were still "due today", and the only question left was why the run hadn't done them. Now `coordinator.py due` adds a `measure-impact` step for every check past its date, the run re-runs each saved query read-only and records the verdict, and the digest's Measure line says what each check found next to what is still due. It runs in a scheduled run too, except a check whose data tool asks for a login there, which goes under Needs you. Turning reminders off turns this off as well, and a broken measurements file never stops the rest of the run.

## 1.100.0: 2026-12-03

Your career record, kept twice.

### New Features

- **`/flagrare:career` can back up the career files to a private git repo**: the career files lived in one folder on one laptop, so a lost machine meant a lost record. Point `skills.career.backup.repo_dir` at a clone of a private repo you created, and a Stop hook copies the career files and the board into it and pushes, in the background, after each turn. It returns at once and does nothing when nothing is set up. The backup never deletes a file, so an emptied or half-restored folder can't wipe it, and a push from another machine is rebased instead of failing. Setup refuses a folder that isn't a clone, has no remote, or points at a public repo. On a new laptop, `backup.py restore` brings back the files that are missing and never overwrites one.
- **`/flagrare:career` can mirror your career into [Resumancer](https://resumancer.com)**: when the Resumancer CLI is installed, each career fact becomes one private Resumancer entry tagged `career`. Your own projects become `build` entries, help, reviews and measured results become `impact`, and the initiative you own plus the promotion target become `goal`s. Entries keep the date they happened, through Resumancer's MCP server, and a measured result takes the date of its latest check. The first time, the skill tells you how many entries it would create and asks: all now with their real dates, or only new ones from here on. Nothing is backfilled until you choose. Each entry is looked up before it is added, so nothing is created twice, even when an answer times out. An older Resumancer without the MCP server gets the CLI instead, with the date at the start of the text. Field-tested the hard way: the first real run found that Resumancer cuts a piped export at 64 KB, so the backup reads the export from a file.

## 1.99.0: 2026-12-02

Drafts talk like teammates, not like reports.

### Improved Skills

- **Every skill that writes to people is casual by default**: drafts came out correct but read like a report, with bold labels, formal connectors and a status-update register, so the user kept asking for a more casual rewrite. `/flagrare:pr-reviewer`, `/flagrare:impact-scan`, `/flagrare:support-triage`, `/flagrare:opportunity-scan` and `/flagrare:standup-report` now share one rule: anything the user sends to another person sounds like a quick message to a teammate unless the user asks for formal. That means first person and contractions, short spoken sentences, no headings or bold labels or report bullets, and no "Additionally", "Please note" or "In order to". Casual is still full sentences with a subject, never slang. The user's own messages in the thread set how casual, and they never make a draft formal. `/flagrare:communication-setup` now records casual as the default draft tone and only writes down a formal one when the user asks. Field-tested the hard way: after several rounds of correct but stiff drafts, the user asked for every skill that writes to people to "ALWAYS SOUND casual unless i say otherwise".

## 1.98.0: 2026-12-02

Check the tracker before you file.

### Improved Skills

- **`/flagrare:ticket-creator` searches for duplicates and neighbors first**: tickets were drafted without looking at what the tracker already held, so the same problem could be filed twice and related work went unlinked. A new step runs before drafting. It searches at least three ways (the symptom in the user's words, the product nouns, and the code identifiers grounding finds), closed tickets included. A real duplicate stops the draft and asks whether to comment on the existing ticket instead. A closed fix for the same symptom makes the new ticket a likely regression, linked to the old fix. A won't-do decision or an open PR for the same work is shown to the user first. A partial overlap narrows the new ticket, and neighbors get linked with one clause on how they relate, in the body and as tracker links on push. The review always says what was searched, even when nothing turned up. Backlogs search once for the whole feature, then each parallel grounding agent searches for its own ticket.

## 1.97.1: 2026-12-01

The links survive the trip.

### Bug Fixes

- **`/flagrare:ticket-creator` keeps evidence links clickable**: the first tickets pushed with the new evidence rules lost every code link. Their link text was wrapped in code marks, and on the way through the tracker's API the code mark won, so the ticket showed dead file names where the links had been. The rule now says to keep link text plain, and the fetch-back check after the first push is what caught it.

## 1.97.0: 2026-12-01

A ticket that can show its proof, shows it.

### Improved Skills

- **`/flagrare:ticket-creator` shows the evidence**: tickets used to state their findings and trust the reader to believe them. Two follow-ups drafted after a code review said how many accounts were affected and which code caused it, with bare file paths, no query behind the numbers and no link to the change that made it fail. A new *Show the evidence* section maps each kind of claim to its proof: code links pinned to a commit, a PR link for the change that caused it, the query or dashboard link behind every number, a link and a screenshot for anything visible, record and thread links. Evidence rides on the sentence it proves, images are saved next to the ticket and uploaded as attachments on push, and anything that can't be shown is marked as a guess. The templates, the self-check and the anti-patterns follow suit.

## 1.96.2: 2026-11-30

Every scenario the walk finds gets a home.

### Improved Skills

- **`/flagrare:one-for-all` keeps every condition it finds**: the "must also hold" list had a soft cap of about eight, which pushed real rules into untested defaults on a busy flow. The cap is gone, so every condition the walk finds lands as an acceptance test, a rule with a test, a decision or a no-go. The step and term counts are now guidance, not limits. The two caps that stay are the ones that matter: at most four questions to the user, and at most five acceptance tests for `/flagrare:atdd-plan`.

## 1.96.1: 2026-11-30

The diagrams can count to nine now.

### Improved Skills

- **`/flagrare:implementation-review` and `/flagrare:wrap-up` show nine checks in their flow diagrams**: the text already ran nine checks since 1.96.0, but the flow diagrams still said seven parallel subagents.

## 1.96.0: 2026-11-30

The team flow asks the two questions the solo flow just learned.

### Improved Skills

- **`/flagrare:atdd-plan` checks every write before planning**: for each place the change writes data, it asks who else reads or writes it, searching every repository it can reach, and what the change assumes about the data already there, with a read-only query when the data is reachable. A reader the change could break becomes an acceptance test, a disproved assumption changes the plan, and data already damaged by the bug gets a repair step. Field-tested the hard way, twice: a rate change at one store of a chain deleted the price at every other store sharing the item's id, and a link was planned for one kind of store when most requests came from another. Both plans read the code they changed; neither asked who else read the rows.
- **`/flagrare:implementation-review` has two more checks, nine in all**: an independent walk, where an agent that gets only the problem (never the plan, the diff or a hunch) walks the flow and lists what can go wrong, so it finds what the plan never imagined; and falsified tests, where each acceptance test and the riskiest new tests run against their code deliberately broken, in a throwaway worktree, and must fail. A test that still passes with its code removed is blocking. `/flagrare:wrap-up` reports both.

## 1.95.0: 2026-11-30

A team of one gets the design review too.

### New Skills

- **`/flagrare:one-for-all`, the design step for a developer working alone**: on a team, a design doc and its review settle the costly decisions and catch the scenario nobody predicted before anyone plans the code. A solo project, a freelance job or a take-home has none of that, so `/flagrare:atdd-plan` planned on top of decisions nobody made. This skill reads first, drafts one short document in one pass (the time budget and no-gos, 5 to 10 domain terms, the system boundary, the rules that must always hold, and the main flow walked step by step with what can fail at each step), and asks every step that writes data who else reads it and what it assumes about the data already there. It asks at most four questions, only about decisions that are costly to reverse, each with a recommended answer, and writes everything else as a default with its reason. A fresh agent walks the same flow on its own as the reviewer, every condition becomes an acceptance-test candidate (five at most), a rule, a decision or a no-go, and the result goes to `/flagrare:atdd-plan` in `/flagrare:intake`'s brief shape. It is not a spec: the tests are the spec, and the document keeps the decisions and assumptions a client or an interviewer reads. One For All, Agile Waterfall For One: it inherits its powers from Matt Pocock's grilling, superpowers' brainstorming, Shape Up, Cockburn's use cases and the light end of Domain-Driven Design. Field-tested the hard way: a price change at one store of a chain deleted the price at every other store sharing the item id, and a link was built for one kind of store when most requests came from another. In its evals, the skill replays both and finds them, plus the prices the bug may have already deleted.

### Improved Skills

- **`/flagrare:codebase-explore` handles an empty repo**: it says so in one line and stops, and the caller starts from a walking skeleton.
- **`/flagrare:implementation-review` finds an one-for-all document** as the plan to check the work against.

## 1.94.0: 2026-11-28

The editor stops waiting for the last draft and starts checking every edit.

### New Skills

- **`/flagrare:doc-edit-check`, the editorial checks on one edit**: `/flagrare:editorial-pass` reads a whole document once it is nearly done, but most damage happens one edit at a time. A review fix adds a sentence that makes sense alone, the next one renumbers a section, a third records a worry that turned out to be false. This skill reads the changed text, its section and everything that points at it. It flags noise the edit added (ruled-out residue like "needs no change", provenance narration, leftover TBDs), text written for the author instead of the reader, details said twice, references a renumber broke, contracts named but not shown, made-up example values, bare identifiers and comment threads the edit detaches. It pairs with `/flagrare:controlled-english` on every edit: this skill decides what the edit should say, then controlled-english fixes how each sentence says it. Field-tested the hard way: across one review round of a design doc, a reviewer had to point out, one at a time, a bullet that only recorded a disproved worry, an invented example id, a stale "four rules" count and a comment thread the fix had detached.

### Improved Skills

- **`/flagrare:tdd-writer`, `/flagrare:write-docs` and `/flagrare:playbook`** now point at `/flagrare:doc-edit-check` for every edit after the first draft, paired with `/flagrare:controlled-english`.

## 1.93.1: 2026-11-28

The reader's question stays in the author's head; the section opens with the answer.

### Improved Skills

- **`/flagrare:tdd-writer`, answer the question instead of printing it**: the v1.93.0 rule said to "write down the reader's question" before each section. Field-tested the hard way, that got read as "open each section with a question", and new sections started with "What happens to...?". The rule now says to name the question to yourself, then open the section with the answer, stated plainly.

## 1.93.0: 2026-11-28

The TDD stops writing for its author and starts writing for whoever has to read it.

### Improved Skills

- **`/flagrare:tdd-writer`, write for the reader who needs to know**: Phase 3 now opens with the rule that matters most. By the time a section gets written, the author knows the code and the plan, and the reader knows neither. So each section starts from the reader's question, like "why do we need a URL at all?" or "where does this value come from?", and answers it in plain words before naming any code. A quick test catches the failure: hide every function, table and field name, and see if what's left still says what happens and why. A second rule covers review rounds. Fixes change one sentence at a time and slowly cut the framing, so after each edit the whole section gets reread as a newcomer. Field-tested the hard way: a section about showing item photos listed joins, a URL helper and two rules about source values, but never said that the page needs a full image URL and the database stores only an id. The reviewer couldn't follow it until that framing came first, with a diagram of the request on top.

## 1.92.0: 2026-11-26

The fix menu stops asking "apply the suggestions?" and starts saying what they are.

### Improved Skills

- **`/flagrare:wrap-up`, a fix menu that names every finding**: the closing question used to offer "Fix the automated check errors / Apply the review suggestions / Both / Skip", and the question dialog can cover the report, so the user was asked to approve fixes they couldn't see. Now every finding gets its own option in a multi-select. The label is the fix in a few words, naming where it goes. The description says what's wrong in plain words and what happens if it stays. Lint, type and test failures are listed one by one, with the file and the error. The question line says how many findings there are and which change they belong to. More than four findings split across up to four questions by kind, with the smallest folded into one option that still lists each. Picking nothing means skip, so no slot is spent on a "Skip" button. Field-tested the hard way: the user said that nearly every time, the skill asked whether to address the findings without saying what they were.

## 1.91.0: 2026-11-26

The plan asks "who already decides this?" before it writes a new rule.

### Improved Skills

- **`/flagrare:atdd-plan`, reuse the gate that already makes the call**: when a change decides who or what something applies to (which accounts, users, records or pages), the plan now finds the check that already makes that decision, whether it's a page or route gate, a permission helper, or the same rule on another layer. It calls that check, or matches it exactly when it lives in another service, and cites where it is. A new rule is the last resort, and the plan has to say why nothing existing fits. Two layers that each write their own version of one rule will disagree at the edges, and reviewers are the ones who find out. Field-tested the hard way: a backend change picked a link by checking "the account has type X", while the page that sends the request is gated on "the account has only type X". Two reviewers asked about the edge cases, and the user pointed out the plan should have reused the existing gate from the start.
- **`/flagrare:codebase-explore`, existing gates in Weak Spots**: exploration now lists the checks that already decide the same question (page and route gates, permission helpers, the same rule in another service) with file and line, so the planner starts from the rule that's already there.

## 1.90.0: 2026-11-26

Following the house style no longer means inheriting its flaws.

### Improved Skills

- **`/flagrare:atdd-plan`, easy wins over copied weaknesses**: plans now have a third non-negotiable next to acceptance tests and design patterns. Before extending a local pattern, the plan checks it against SOLID and Clean Code and takes the cheap fixes as part of the change: a rule copied by hand from another source of truth gets derived, merged into one structure or guarded by a test that fails when the two disagree; two maps keyed by the same type become one map of objects; and when two places in the codebase solve the same problem differently, the plan follows the sounder one, not just the nearest. A win counts as easy when it stays in the files the change already touches, keeps every public contract and adds no dependency. Those go inline, one line each, in the step they belong to, and anything bigger becomes a one-line follow-up instead of scope creep. There is still no separate SOLID or Clean Code section: the principles shape the steps themselves. Field-tested the hard way: a plan added a hand-written map from each card type to its page's access rule, right next to an existing map of the same types to their links, while a sibling menu config already kept link and rule together. The reviewer had to point out that nothing kept the new map in sync with the routes, and the user asked why the plan hadn't done it that way from the start.
- **`/flagrare:codebase-explore`, weak spots**: exploration now judges the template instead of only handing it over. It reports siblings that solve the same thing differently (and which one keeps the rule in one place), values copied by hand from another source of truth along with where they came from, and parallel structures that must be kept in step, in a new Weak Spots section the planner uses to pick its easy wins.

## 1.89.0: 2026-11-25

The board stops counting proof and starts answering the question the promotion room asks.

### Improved Skills

- **`/flagrare:promotion` and `/flagrare:career`, a rating per behavior**: every behavior on the next-level ladder now carries a rating, not just a pile of evidence. It says whether the work already meets the next level (and since when), whether it exceeds, meets or falls below the current level, the one-sentence reason a manager would accept, and the links it rests on. The promotion skill also quotes the company's own bar from its process page (for example, meeting every next-level expectation for about six months before the promotion takes effect) together with the effective date, so the board can tell which met behaviors have held long enough to count this cycle and which are too recent. A career run re-rates only the behaviors that need it: never rated, new proof tagged since the last rating, or not rated in two weeks. It does this without asking, so a scheduled run keeps the picture current. The board's Promotion tab now leads with "X of N behaviors met", the bar and how many hold for it, the behaviors where you already exceed your current level, and a Not yet list with each reason and next step. Maps without ratings keep working and show the old view. Field-tested the hard way: after a manager laid out the path (exceed at your level first, then bring every next-level behavior up to meets, then write the case) and the company's process page set a six-month bar, the board could only say how much proof each behavior had, and nobody could read off whether a promotion this cycle was even possible.

## 1.88.0: 2026-11-25

A wrap-up now asks the repo what it checks, not just what every repo checks.

### Improved Skills

- **`/flagrare:wrap-up`, the repo's own rules**: a new step looks for the skills that live in the repo (`.claude/skills` and similar), your own review skills named for that repo, and its written rules (`AGENTS.md`, `CONTRIBUTING.md`, guidelines), and runs every one that fits the diff. A repo skill that came in with a recent pull and isn't loaded yet gets read and followed by hand. A review skill meant for a sibling repo is named and skipped, with the reason. The report gets a Repo rules section, and it says "none found" instead of staying quiet. Field-tested the hard way: a fix that changed a SQL join reached the pull request stage without the repo's own query-plan skill, which had landed on main that morning, and the user had to ask whether the repo's review skill had run.

## 1.87.0: 2026-11-25

A draft sounds like you when it starts from what you already said in that thread.

### Improved Skills

- **`/flagrare:communication-setup`, `/flagrare:pr-reviewer`, `/flagrare:impact-scan` and `/flagrare:support-triage`, same-thread voice**: before the first draft, each one now reads two or three of your own recent messages in the same thread, PR or channel, and matches their openers, warmth and length. Those messages win over a voice profile drawn from other threads, because they are the register the people in that thread already know. Communication setup makes this the default first draft rule, so it rides along in the reminder on every message instead of living in a note that drops out of view in a long session. Field-tested the hard way: replies to a reviewer were drafted from the general rules alone, never looking at the replies already on that PR, and came back with "why are we skipping the step that makes messages casual?".

## 1.86.0: 2026-11-25

A design doc gets a word count before it gets a reviewer.

### Improved Skills

- **`/flagrare:tdd-writer`, word targets**: the review phase now measures the draft before it goes out. The body aims for about 3,000 to 3,500 words before the appendix, the context for about 300, each key decision for about 100, and each open question for one to three sentences that end with who decides. The targets are a reason to look, not a rule to cut blindly, and a team's own recent approved docs set the target when they exist. A short script counts the body, and when a draft runs more than a fifth over, the skill tells you the numbers and where to look first: images or facts shown twice, settled choices dressed up as key decisions, mechanism inside the context, and detail that belongs in an appendix. Field-tested the hard way: a two-feature design doc reached 4,600 words of body and a 600-word context while the well-received docs it was compared with sat near 3,000, and nobody noticed until a reviewer was already reading. Gate notes never mention length, so passing a gate proves nothing about it.

## 1.85.0: 2026-11-25

The sweep stops asking "is the column right?" and starts asking "why hasn't this moved?"

### Improved Skills

- **`/flagrare:ticket-hygiene`, stuck work**: the sweep used to pair tickets with PRs and stop once every status matched, so an approved PR could sit unmerged and a reviewer's comments could wait a day while the report read "0 moved, 0 waiting on you". Field-tested the hard way: that exact report went out with one PR approved and green and two others carrying fresh unanswered comments. Every open PR now gets its review state read (decision, requested reviewers, checks, conflicts, and every comment newer than the author's last commit or reply), and the table says what happens next: merge it, answer these comments, rebase, chase a review that never came, or run the deploy a merge is waiting on. Approved PRs with nothing unanswered merge on their own when the new `merge_approved` setting is on; an approval that carries an unanswered suggestion is flagged first, so nobody merges past a reviewer.

## 1.84.0: 2026-11-24

Tell the reader what's wrong before you tell them how you'll fix it.

### Improved Skills

- **`/flagrare:tdd-writer`, a context section a new hire can follow**: the Context template now walks an order that draws on Google's design docs, the Rust RFC template, Kubernetes KEPs and Python PEPs: what exists today with the key terms defined, one real case of the problem, why now, who gains, links for depth, and before/after screenshots for anything a user sees. Goals and non-goals get their own section, and so do Key decisions, the calls the gate still has to ratify, each with its options, the pick and what it costs. The Restraint rules now say where a real case stops being evidence and starts being a pitch, and `/flagrare:editorial-pass` now keeps one real case of the problem instead of cutting it as dramatized background. Before drafting, the skill rereads the team's own template, because templates change and drafts drift from them. Field-tested the hard way: a TDD went to review with a context that named a metric and a gap, never defined the two kinds of customer the design split on, and buried its real "why now" in a storage paragraph. It had also dropped the template's Key decisions section.
- **`/flagrare:tdd-writer` runs a Controlled English pass before review**: after the editorial read, the draft goes through `/flagrare:controlled-english`. Light mode covers the prose (short sentences, active voice, one word for one meaning), and Strict mode covers the text a machine or a user acts on: proposed error messages and UI copy, API field comments, rollout steps. A saved copy lets you compare, and a last read makes sure the split sentences still say "because" and "so" and haven't turned into bullets.
- **`/flagrare:tdd-writer` fact-checks the draft last**: after the Controlled English pass, `/flagrare:fact-check` re-checks every claim at its source, fresh. That covers code links on the main branch, counts and dates, ticket states, and every design and doc link. It runs last because a rewrite can shift a meaning and code pins drift while you write.

## 1.83.1: 2026-11-24

Tested against the real book, and the book won twice.

### Bug Fixes

- **`/flagrare:controlled-english`, lookups on a real dictionary PDF**: page breaks in the extracted text no longer shift line numbers, so `start-at` skips exactly the intro you pointed it at. A verb form listed under its headword ("gave" under its base verb) now returns that headword's entry once, instead of the bare form line or the same entry twice. When a lookup matches the base word rather than the form you wrote, the skill now checks that your exact form is listed, because a dictionary can approve a verb and still not allow every form of it.

## 1.83.0: 2026-11-24

Say it once, say it plainly, and check it before you say it.

### New Skills

- **`/flagrare:controlled-english`, text an agent can't misread**: rewrites or checks English that a machine or a translator acts on (tool descriptions, error messages, system prompts, agent instructions, procedures) with the sentence rules of ASD-STE100 Simplified Technical English: one instruction per sentence, 20 words at most in an instruction, active voice, no phrasal verbs, one word for one meaning, and list items count toward the caps so the rules can't be dodged by bulleting everything. The STE dictionary is copyrighted, so it never ships: on first run the skill hands you a direct link to ASD's free request form, then indexes your own copy on your machine and checks every word against it, intro skipped and inflections matched to their base word. A word the dictionary doesn't have comes back as a question, not an error, and your project's terms go in a glossary. A Light mode keeps the sentence rules for READMEs and PR descriptions, and chat replies are left alone, because a few short style rules beat a long rule set there. Unofficial, and not affiliated with or approved by ASD.
- **`/flagrare:fact-check`, no claim leaves unchecked**: before a conclusion, a cause, a number, a name or a draft in your name reaches anyone, every claim goes back to its primary source, fresh: the main branch at the cited lines, a re-run query, the message or ticket itself, the live page. Each one comes out confirmed, corrected or dropped, and a hedge never stands in for a check. Findings relayed from subagents and bots are treated as leads, not facts. It doesn't ask "should I verify this?": it verifies, and stops only when access is missing, saying exactly what. How to reach each source at your company lives in a local `sources.md`, built on first run from what the other skills already know. Field-tested the hard way: it exists because "are you sure?" kept being the most common reply to a confident answer.

## 1.82.0: 2026-11-19

Before you tell someone they're wrong, make sure you're right.

### Improved Skills

- **`/flagrare:impact-scan` traces a correction before drafting it**: a draft that tells someone their doc, plan or code is wrong now needs three things first, done by the main agent and not taken from a sweep: the code path read to its end, `git log -S` on that area for a fix that already landed, and the claim written down with its file and line. Missing any of them, the item shows up as a "check first" question for the user instead of a ready draft. Field-tested the hard way: a scan drafted a comment telling a PM that "this goes away with the rollout" was wrong, citing a function that looked that way. A filter two calls further down, shipped three months earlier, already made the PM right, and only the user's "fact check" stopped it.

## 1.81.0: 2026-11-19

A review signed with your name should sound like you wrote it.

### Improved Skills

- **`/flagrare:pr-reviewer` writes in the user's own voice**: before drafting, the skill now reads the user's last 10 to 15 review comments and review bodies on other people's PRs, plus any saved voice notes, and writes a one-line voice card that every draft is checked against. When the user's own habits and the generic examples disagree, the user's habits win. It also names three slips that read as not-them even when the generic rules pass: a comment that observes without suggesting anything, any grading of the author's work (praise included), and one hedge for a whole comment instead of one per claim. Comments now say what the problem would cause for people, in plain words instead of reviewer shorthand. Field-tested the hard way: a review drafted from the generic examples alone opened with a compliment, left a bare observation and started its body differently from every review the user had written, and came back with "it does not sound like the way I already instructed you I sound".

## 1.80.3: 2026-11-18

A guess dressed as a finding is still a guess.

### Improved Skills

- **`/flagrare:support-triage` traces every claim end to end**: the claim-check now covers what the skill tells the user, not only the drafted reply. Explaining a symptom needs the whole path: what the reporter saw, the code that renders it, the data row behind it and its date. A claim about what customers can or can't do needs data or a real run, not a reading of the code. Before calling a state wrong, the skill checks chat for whether someone set it on purpose. Anything it can't trace is dropped, because hedging an untraced claim doesn't make it safe to send. Field-tested the hard way: a reply explained an error from the line that throws it, and the real cause was an old row nobody had dated.

## 1.80.2: 2026-11-17

Nothing left with a name tag.

### Improved Skills

- **The last company names are gone**: the field-tested stories in `/flagrare:open-pr` and this changelog, a plan doc and a career test fixture still named one company's repos, a teammate and a local folder. They now say "an admin PR", "a dashboard PR", "a support lead" and `<board dir>`. The repo's history was rewritten the same way, so no earlier version names them either.

## 1.80.1: 2026-11-17

Every company's names stay with that company.

### Improved Skills

- **Every released skill reads the same at any company**: the examples, trigger phrases and ticket keys that still carried one company's product names now use neutral ones (`PROJ-123`, "stuck in review", "the platform's review team"), across `/flagrare:support-triage`, `/flagrare:open-pr`, `/flagrare:ticket-hygiene`, `/flagrare:work-prep`, `/flagrare:intake`, `/flagrare:pr-reviewer`, `/flagrare:ticket-creator`, `/flagrare:playbook`, the visual-diff example config, the career fixtures and this changelog. Anything a team needs to customize lives in the skill's own profile or settings, built on the first run, never in the skill itself.

## 1.80.0: 2026-11-17

The answer was in the guide; now the reply says where.

### Improved Skills

- **`/flagrare:support-triage`, the ops guide is part of every case**: the profile now records where the team's ops guide or runbook lives, and each run opens the section that covers the report. It notes whether the guide answers the question, whether the reporter followed it, and whether it is wrong or missing something for this case. When the guide answers it, the reply links that exact section, so the reporter can find it next time. When the guide is the gap, the report back names the section and proposes the edit as a before and after, and the guide changes only after the user says yes. Field-tested the hard way: an ops guide was written and shared after several support threads that each re-explained one of its recipes, and nothing in the triage loop pointed back at it.

## 1.79.0: 2026-11-17

The number moves only when the answers do.

### New Skills

- **`/flagrare:evals`, evals you can trust and keep honest**: builds an eval suite for an LLM feature the way the best teams do. It reads real outputs first and sorts what goes wrong into a taxonomy, then writes one yes/no grader per failure: code wherever code can decide, and a judge only where it can't, checked against a person's labels by how often it agrees on passes and on fails. It runs every task several times, reports how often all the tries pass, and saves a baseline later changes are compared with, task by task. Then it keeps the suite honest: what to run after a prompt or model change, how a production failure becomes a task, and when to retire a test that tells you nothing. It draws on Hamel Husain and Shreya Shankar, Anthropic, Braintrust, Eugene Yan and OpenAI. Field-tested the hard way on the Knochengeist answer evals: the first baseline read 49 of 90, and most of those failures were the graders' fault, not the answers'. Re-graded from the saved runs, with nothing asked again, it read 75 of 90. Hence the rule that every grader, code ones included, is checked on real outputs before its number is trusted.

## 1.78.1: 2026-11-13

The reply ends where the answer does.

### Bug Fixes

- **`/flagrare:support-triage`, no closing offers**: drafts end on the fix or the reader's next step, never on "happy to look at it once it's switched". An offer commits the user to work they didn't choose. Field-tested the hard way: the first two replies to a support thread both closed with that line, and the user deleted it twice before saying stop.

## 1.78.0: 2026-11-12

Support asks once. The answer checks itself twice.

### New Skills

- **`/flagrare:support-triage`, a support report answered by someone who owns the system**: point it at a chat thread and it reads the whole conversation and its history, places the account or venue in the state that decides what customers see, compares it with a healthy sibling, and pulls the evidence from the warehouse, the admin change log, cases, real activity, logs, the public page and the code on the default branch. Every claim is tied to a result before it goes in the reply, and the reply is saved as a draft in the reporter's thread, with a dated timeline that says what each request did rather than who made it. It never posts. Everything company-specific (the entity and its states, where data and logs live, the code map, the reply rules) goes into a private profile in `~/.claude/skills/flagrare/support-triage/`, built on the first run from what is already saved plus a few short questions, and every run adds the traps it hit. Field-tested the hard way: in one evening, three support threads were each answered several times over, because a timetable flag that is false on every healthy venue read as "nothing is bookable", a closed case was taken as proof the change happened, and a reporter's team was guessed from a name.

### Improved Skills

- **`/flagrare:communication-setup`, drafts sound like you from the first one**: the config takes `draft_rules`, short tone rules for text you send under your own name (PR replies, chat, comments). They go into the output style under a Drafts heading and into the reminder on every message, next to the reply rules. The length check skips `>` drafts, so before this nothing kept a draft's tone in view. Field-tested the hard way: five replies to a reviewer came out as a formal list of what changed, even though a memory file already said PR replies should be casual.

## 1.77.0: 2026-11-12

A ticket is what it does, not what it's numbered.

### Improved Skills

- **`/flagrare:ticket-hygiene`, every ticket named by what it changes**: the table, the questions and the one-line move notes now lead with a short plain description of each ticket in the product's words, with the key as a link after it. Questions about moves use that description as the option label and say why the move is proposed. The shared ticket lifecycle's move note follows suit: "Menu disabled state (PROJ-123): To Do → In Progress". Field-tested the hard way: a sprint question offered "PROJ-1029 + PROJ-1048", "PROJ-1123" and "PROJ-1099" as options, and the user stopped the run because nobody knows a ticket by its number.

## 1.76.0: 2026-11-12

The board gets a stand-in, so you can show it without showing yourself.

### Improved Skills

- **Career Board, a demo you can share**: `plugins/flagrare/lib/career/board/demo/` holds a complete board for Sam Rivera, a made-up engineer at Spokewise, an invented bike repair marketplace. Every name, company and link is fictional, and every panel is filled: a next-up card, items waiting on others, a promotion target with dates, an active project, ranked proposals and a fix, proof per behavior, a check due, logged contributions and thanks. `build-demo.sh` rebuilds it with a fixed date, so the page looks the same on every run, and the README now shows all three tabs. Field-tested the hard way: the only way to show the board before this was a screenshot of a real one, full of real colleagues and real tickets.

### Bug Fixes

- **Career Board, kept projects stay visible while you own one**: once a project was active, the Promotion tab listed only the problems still waiting on a decision, so a project you had kept but not started vanished from the page. It now shows under "Also proposed" as "Kept, not started". Building the demo is what surfaced it.
- **Career Board, the thanks link names no tool**: each thanks said "Open in Bonusly" even when it came from another recognition tool. It now says "Open".

## 1.75.1: 2026-11-12

The board fits the screen again.

### Bug Fixes

- **Career Board, the Proof tab stays inside the window**: a long project name on a logged contribution ("Your project: Reservation deadline used as food prep time: product signal and hiding class settings on product-only stores") sat in a chip that never wraps, so it stretched the right column and the whole page scrolled sideways, about 170px past a 1440px screen. Project chips in the contributions list now wrap onto a second line, and the side columns on the Promotion and Proof tabs can no longer grow wider than their share of the page, whatever lands in them. Checked every tab at 1680, 1440, 1280, 1024, 768 and 390px wide: no sideways scroll on any of them.

## 1.75.0: 2026-11-12

Tickets speak the screen's language, not the code's.

### Improved Skills

- **`/flagrare:ticket-creator`, the product's nouns in every section**: a ticket now names things the way the product and its users do, like "item group" or "Closed Dates", never by the code's constants or the investigation's shorthand. Context tells the story from what the user sees, "What needs to happen" describes the change instead of the algorithm, and any message quoted in the acceptance criteria has to read on its own. Field-tested the hard way: a follow-up ticket asked for "when the item's menu runs next", lifted from a `MENU_NOT_RUNNING` constant, and the user called it meaningless. "Outside its item group's hours, say when the agent can order the item" said the same thing plainly.

## 1.74.0: 2026-11-11

The board says what the work is doing.

### New Skills

- **`/flagrare:ticket-hygiene`, tickets that keep up with the work**: it pairs every open ticket assigned to you with its PRs (open, draft, merged, closed), works out where the work really is, and shows each ticket's status next to the one it should have. Forward moves a PR backs, like an open PR or a merge, happen right away. Done, reopened, unassigned and stale tickets are proposed in one multi-select question. Done needs proof the change works in production, not just a deploy. Epics are left alone, and a scheduled run only reports. Pass a ticket (`PROJ-123`) or an event (`merged PROJ-123`, `deployed PROJ-123`) to check just one. Field-tested the hard way: two tickets went to Finished right after the user said "Deployed", and the next message was "but did you test/check?".

### Improved Skills

- **`/flagrare:work-prep` and `/flagrare:intake`, the ticket starts when the work does**: under work-prep, intake moves the ticket to in progress right after reading it, and assigns it to you if nobody has it. It doesn't wait for the plan, so a stopped run still leaves the board right. The move is part of work-prep's goal, so it can't be skipped. Field-tested the hard way: a fix went all the way to an open PR while its ticket sat unassigned in the backlog, and the user said it should have moved "as we started the work".
- **`/flagrare:open-pr`, the ticket goes to review with the PR**: right after the PR is created, its tickets move to the board's review status. Drafts count too. The report shows the ticket next to its new status.
- **`/flagrare:wrap-up` and `/flagrare:standup-report`, mismatches show up**: wrap-up moves a ticket out of To Do once code exists. Standup flags tickets that are behind their PRs and points to ticket-hygiene, without moving anything.
- **Shared ticket rules**: `lib/tickets/LIFECYCLE.md` defines the stages (started, in review, merged, done) and maps each one to your board's real status by name, then caches it per project. It never maps by category, since Jira puts In Progress, Needs Code Review and Ready to Release in the same one. Moves only go forward, touch only your own tickets and only the assignee, status and sprint, and a teammate's later status always wins.

## 1.73.0: 2026-11-04

Say what happens to people first. The mechanism can wait.

### Improved Skills

- **`/flagrare:write-docs`, communicate, don't impress (a hard rule)**: a message only has to do one thing, which is make the reader understand with the least effort. Before sending, four checks: the first sentence says what happens to a person, the examples are named, each sentence holds one idea, and the ask is obvious. Field-tested the hard way: a Slack message to another squad opened with a linked ticket, "global subscription" and two Braze setting names, and called the impact "some transactional emails". One reader took it for a proposal and the other for a general settings check. The rewrite that landed started with "when a partner turns off Marketing emails, they also stop getting some emails that aren't marketing" and listed the two emails by name.
- **`/flagrare:editorial-pass`, mechanism before impact is a finding**: a piece that explains how the system works before what happens to people, or sums up its examples instead of naming them, gets flagged and rewritten to lead with the effect on a person.

## 1.72.0: 2026-11-05

Nudge first. Block only when it counts.

### Improved Skills

- **`/flagrare:communication-setup`, no more jarring rewrites**: a block shows you the long reply, a hook message and then a second reply, which is its own kind of noise. Now a reply a little over your limit (up to 2x, set by `hard_factor`) isn't blocked: the next message carries a quiet note to keep that one shorter, once, and you see nothing. Only a reply far past the limit is blocked, with a one-line reason instead of a paragraph. Raise `hard_factor` if blocks still feel like too much.
- **`/flagrare:communication-setup`, its own replies stay short**: status, remove and tuning answer in one or two lines, without explaining the hooks or offering changes nobody asked for. A hand-made hook or style that does the same job is raised in the first message, not after the install. All five eval cases pass in every run.

## 1.71.2: 2026-11-05

The evals run now, and they caught something.

### Improved Skills

- **`/flagrare:communication-setup`, evals you can run**: the five cases now use `claude plugin eval`, in `plugins/flagrare/evals/communication-setup/`. Each run gets a throwaway home folder, so install and remove never touch your real settings. Three runs each: first setup, remove, status and an existing hand-made hook all pass every time, and tuning the depth words passes 2 of 3 (one run explained the fix well but in too many lines). Field-tested the hard way: the old `evals.json` had never run, because nothing reads that format.
- **`/flagrare:communication-setup`, fires when the length check misfires**: "the length check blocked you when I wrote 'me explica'" didn't load the skill in one of three runs. The description now names the length check and a wrong limit, and the skill fired in every run after the change.

## 1.71.1: 2026-11-05

Trust, then check.

### Improved Skills

- **`/flagrare:communication-setup`, evals**: five cases pin what the skill must do. A first setup interviews in one short message and shows the config before installing. Remove works without a second interview. A blocked "me explica o fluxo todo" leads to new depth words, not a higher limit. A hand-made hook or style gets an offer to retire it, so the rules don't run twice. A status question gets a one-line answer.

## 1.71.0: 2026-11-05

Answer first. Then stop.

### New Skills

- **`/flagrare:communication-setup`, replies you can actually read**: it asks what tires you about Claude's replies and where your limit is, then installs three layers in `~/.claude`. An output style puts your rules in the system prompt, where they survive compaction and outrank CLAUDE.md. A UserPromptSubmit hook repeats them next to every message you send. A Stop hook blocks a reply that runs past your limit and makes Claude rewrite it, skipping quoted drafts and code blocks, letting the rewrite through so it never loops, and allowing any length when you ask for detail. Saying "remove communication setup" takes it all out and restores the output style you had before. Field-tested the hard way: memory notes asking for shorter replies didn't hold, and after weeks of report-style answers the user said "you make me work for the information". The only rules that had never slipped were the ones a hook enforced.

## 1.70.0: 2026-11-04

Say it the way you'd say it to the person at the next desk.

### Improved Skills

- **`/flagrare:write-docs`, say it plainly (a hard rule)**: every sentence has to read the way you'd say it out loud to a coworker: who does what, then the fact. No stacked modifiers, no comparison tacked onto the end, no phrasing the reader has to untangle. The read-aloud self-check now asks "would I actually say it like this?", titles and opening lines first. Field-tested the hard way: a partner announcement opened with "partners can now report a member for 14 days, down from 30", which reads like the report lasts 14 days and then bolts a fragment onto the end. Written plainly, it's "Partners now have 14 days to report a member (it was 30)". Every flagrare skill that writes through `/flagrare:write-docs` (tickets, PRs, standups, review comments, drafted replies) gets the rule with it.
- **`/flagrare:editorial-pass`, convoluted phrasing is a finding**: the clarity sweep now hunts sentences nobody would say out loud, alongside jargon and empty technical phrases, and flags every one, starting with titles and headings. The editor's own rewrites have to pass the same test.

## 1.69.0: 2026-10-30

The oat milk was spiritually dairy, and the email never came.

### Improved Skills

- **`/flagrare:bug-bash`, test data with personality**: every free-text field is now a tagged, absurd little scene from the product's world that also probes something: accents and emoji, Japanese and Arabic, a `<b>` tag and a link, template syntax, blank lines, a 50,000-character monologue. The tag up front makes each one findable in the inbox, the admin page and the database; the rules keep it absurd and never mean. Field-tested the hard way: "Smoke test, please ignore" taught nothing, while "Member insisted the oat milk was 'spiritually dairy' and demanded a refund in exposure" both made the reviewer's day and was the report that proved a bug.
- **`/flagrare:bug-bash`, three new exploratory lenses**: everything the feature sends or links to (read the email in the real inbox, flip each setting that could suppress it, and always run a control with the setting restored so a missing email has a named cause; open every help link and check it matches the feature and the current rules), language and locale (switch the account's language and walk the flow, email included), and failure and races (fail the submit once, submit from a stale tab, fire ten identical requests at once, double-click). Field-tested the hard way: a smoke test passed every step of the team's QA plan, and the bash that followed found the confirmation email silently dropped for anyone opted out of marketing, the email rendering partner text as raw HTML, a help article still promising 30 days, and a generic "try again" for an action that could never succeed.
- **`/flagrare:bug-bash`, enough data to spend**: when cases use up records (a report per order, an invite per link), the bash first lists every eligible record through the app's own API from the logged-in page, keeps the ids across reloads, prefers test accounts and leaves other bashers' records alone. The backend reference shows how to run the negative matrix and the race from the page with the user's own session, no token needed.
- **`/flagrare:bug-bash`, honest state and a clean exit**: read a toggle's value, not its label (a switch reading "Opt-in" was on, and a whole case was briefly run under the wrong condition); follow every output past "202 Accepted" to where a person sees it; restore every setting you changed and read it back. Results gain "Product calls" (works as built, someone must decide) and "Data left behind" sections.
- **`/flagrare:bug-bash`, phones without a phone**: when the window won't shrink below ~500px, load the page into a 390px same-origin iframe; it keeps the session and runs the real responsive CSS.

## 1.68.0: 2026-10-30

Write it for the person with the tool open in the other tab.

### New Skills

- **`/flagrare:playbook`**: writes the step-by-step guide an ops, support or launch team follows while using an internal tool. Its readers glance at it, do the next step and glance back, so it drafts in tutorial shape from the start: one stakes callout, numbered verb steps with one action per line, an "If it says / Do this" table for every screen that shows messages, recovery sub-steps and the recurring check. It quotes the UI's messages word for word from the code. It walks the screens next to the flow to find traps, like a cancel dialog where "CP cancelled full payout" sits right under "CP cancelled" and pays the partner. It links every page, channel, account and dashboard it names, using URL formats taken from the code. Every "report it" gets a destination found in past Slack threads instead of a question to the user, and settled facts are never asked again. Screenshots come from running the real flow in dev, cropped, with any page behind a login opened in a tab for the user to sign in. A rule owned by another team becomes an open-question callout addressed to them. Field-tested the hard way: the first test order playbook was correct and illustrated, and it was still rejected twice as prose ("people hate big fat paragraphs. This should feel like a tutorial"). The rewrite in this shape came out half as long.

### Improved Skills

- **`/flagrare:write-docs` and `/flagrare:editorial-pass`**: both point ops how-tos to `/flagrare:playbook`. When the editorial pass reviews a playbook, it cuts and never turns lists back into prose.

## 1.67.0: 2026-10-28

Count what you built, not only what you said.

### Improved Skills

- **`/flagrare:impact-scan`, your own work**: the scan used to log only the replies you posted from it, and it skipped your own PRs on purpose, so a whole project you drove could leave no trace in your evidence log. A new step, "Your own work", now runs before the sweeps on every scan (and so on every `/flagrare:career` run). It gathers your PRs, the docs you drive, your tickets and the meetings and threads about them since the last harvest, and groups them into one project each by shared ticket or epic and by links between them. Each new project gets one log entry that tells its story: where it came from, how it was pitched, who agreed, what was decided. Later work joins the same project without a new entry; only a milestone (merged, launched, a decision made) adds one. A project you already logged by hand joins instead of being logged twice. The digest gains a "Logged from your work" line. Field-tested the hard way: one user had 42 PRs in a month and a single log entry, and the missing project was the one their manager was holding up to the team as the way to work.
- **`/flagrare:impact-scan`, the board catches up with you**: a board item you dropped and then went on to do (same doc or ticket, with project work after the date you dropped it) is now marked done with "You did this", instead of staying dropped. Open items about one of your projects carry a note naming it, so loose ends from your own work stop showing up as unrelated threads. A shared link alone never reopens anything.
- **`/flagrare:career`, already building**: a project candidate you are already building is marked as such, and the digest asks under Needs you whether to take it to your manager as the project you own. It still becomes yours only after that conversation.
- **`/flagrare:career`, the balance warning**: "lots of answering, nothing owned" no longer counts your own projects as answering.
- **Career board**: proof entries from your own projects show "Your project: <title>", item notes now show on cards and in the detail view, and a candidate you are building shows "You're already building this".
- **`/flagrare:brag-doc`**: reads your saved projects as ready-made threads instead of rebuilding them from scratch.

## 1.66.2: 2026-10-22

Hang the picture before you open the door.

### Improved Skills

- **`/flagrare:open-pr`, image before the PR**: the skill said to put the before/after image in the body before `gh pr create`, but also said to upload it through the PR's comment box, which only exists after the PR does. Followed literally, that opens the PR first and edits the image in later, after reviewers have been notified. Now the image goes up through the comment box of any open PR or issue in the same repo, the body must hold the real `user-attachments` URL before create, and if the upload can't happen yet (a browser waiting on sign-in) the skill stops and asks instead of opening the PR. Field-tested the hard way: a dashboard PR went out with a placeholder where the image belonged and reviewers already requested, because the browser was waiting on single sign-on. The user caught it.

## 1.66.1: 2026-10-21

Check the picture before you hang it.

### Improved Skills

- **`/flagrare:open-pr`, legible images**: the before/after rule from 1.66.0 said to include an image, not to look at it. Now the skill makes you check the file before upload (every label readable, nothing cut off, both halves at the same scale, no empty margin that shrinks the content) and again on the rendered PR page with a screenshot. If text is too small to read at the embedded width, you rebuild and re-upload. It also names the trap that caused this: macOS `sips -c` crops around the center, so a crop meant to trim a right margin cut the left side off the form. Field-tested the hard way: the first admin PR under 1.66.0 shipped an image missing its left edge, then a fixed one with labels too small to read. The user caught both.

## 1.66.0: 2026-10-21

Say less, show more.

### Improved Skills

- **`/flagrare:open-pr`, the length gate**: PR bodies kept coming out several times longer than the change deserved, and the user had already corrected it twice before this release. The skill now sets the cap as a gate, not a guideline: about 150 words of prose for a small PR and 300 for a large one, checked with `wc -w` before `gh pr create` or `gh pr edit`. It also names the usual overruns (a testing paragraph listing every id and command, re-arguing decisions nobody asked about, restating the ticket) and says to write the short version first. Field-tested the hard way: an admin PR for a two-field form change went out at 471 words and the user had to ask for it to be cut.
- **`/flagrare:open-pr`, before and after**: any PR that changes something a person can see (a page, a dialog, an email, a report, CLI output) now carries one image with the old state above the new one, captured from dev or local and labeled. If there is no "before" to capture, it says so and shows the "after". The skill spells out the GitHub upload trick: drop the file in the PR's comment box, copy the `user-attachments` URL, clear the box without posting, and embed the image in the body.

## 1.65.0: 2026-10-14

Three reviewers, one walk, one list.

### New Skills

- **`/flagrare:ui-review`**: running `/flagrare:ux-audit`, `/flagrare:design-review` and `/flagrare:interaction-polish` on one screen used to mean three separate passes, three browser walks and three reports that repeated each other. Now one skill chains them on a single target (a screen, a dialog or a flow):
  - **One walk.** The UX audit is the only pass through the UI. It drives one browser tab and captures every state the other two need: empty, error, hover, focus, pressed, loading on a slow network, and reduced motion, plus an inventory of each interaction and how often a real user hits it.
  - **Two diagnoses on the same evidence.** The design lens reads those screenshots (system coverage inventory, squint test, subtraction, top 3), and the interaction lens works through the inventory (frequency gate, press feedback, loading states, reduced motion). Neither edits code.
  - **One report.** A single severity-ranked list, each finding tagged UX, Design or Interaction, with the same problem caught by two lenses merged into one row. It's written to disk before any fix.
  - **Fixes inside the target only.** Copy and structure first, then design, then motion, each with the principle behind it, then every changed state re-captured in the same tab. Navigation changes and new patterns go to a triage list instead.
  - **Demos as real video.** A before/after is a real-time MP4 recorded with a visible cursor, never a GIF stitched from screenshots. Field-tested the hard way: a stitched GIF of a test order dialog read as a jarring slideshow and dropped exactly the timing the fixes had changed. The real-time recording also caught a flash on close that no screenshot showed.

### Improved Skills

- **`/flagrare:ux-audit`, `/flagrare:design-review` and `/flagrare:interaction-polish` know when they're part of the chain.** When `/flagrare:ui-review` calls them, the audit skips its own goal (a second one would end the chain after the walk), writes to `.ui-review/` and returns its findings instead of a hand-off. The other two diagnose from the shared screenshots without opening a new tab or editing code.

## 1.64.0: 2026-10-08

Docs stop asking the reader to take things on faith.

### Improved Skills

- **`/flagrare:write-docs` learns to show what it names.** A new "Show what you name" section covers any doc that proposes changing an existing system: link every existing thing at first mention, with code pinned to a commit; add a cropped dev screenshot for every screen named, with a caption that says what to look at; draw flows as Mermaid diagrams, today and the proposal as two separate diagrams; build a clickable HTML mockup for a proposed UI, written in its users' words and run through `/flagrare:ux-audit` and `/flagrare:design-review`; fold code citations into collapsible toggles; compare existing surfaces in one table. Before saying "nothing like this exists", click through the product's own menus too. Field-tested the hard way: a launch-readiness discovery read the code thoroughly and still missed that admin already had a launch dashboard doing exactly that for classes, until the screenshots were retaken by walking the dev admin menu. The first draft of that doc named a dozen admin screens and showed none of them.
- **`/flagrare:editorial-pass` checks illustration.** It lists every system, screen, file and flow a document names and flags the ones with no link, no screenshot, a code link not pinned to a commit, or a flow told in prose that a diagram would carry. Missing screenshots become visible `[TBD: screenshot of X]` anchors, never invented images.
- **`/flagrare:tdd-writer` points to the same moves**, right after its guidance on diagrams.

## 1.63.0: 2026-10-08

Edge cases come with the author's own numbers attached.

### Improved Skills

- **`/flagrare:pr-reviewer` shows an edge case instead of naming it.** A comment about a boundary, an ordering or a race now uses the author's own fixture values, laid out in a small table when that helps, and names the exact input that hits the edge and what should happen to it. Field-tested the hard way: "an order sitting exactly at the start of a window" needed two rounds of explanation, while a table of the four August windows from the author's own test file and one pickup time at `2026-08-08T18:00:00Z` landed at once.
- **A link that fails through a tool is checked in the browser before it is called broken.** A private Notion page and a dead link get different comments: "it might be private, could you share it?" instead of "the link is broken".
- **Pending review comments can be reworded in place.** GitHub's REST edit returns 404 while a review is pending, so the skill now uses the GraphQL `updatePullRequestReviewComment` mutation and the review stays pending.

## 1.62.0: 2026-10-08

The rest of the date-aware skills now check the clock too.

### Improved Skills

- **`/flagrare:promotion` reads the clock before it touches the map**: its date goes into every script's `--today` and every section's `checked_at`, a cycle date, manager-conversation date or written-case deadline before now is called past, and a meeting that mentions an older reorg or departure no longer makes the map look stale. When `/flagrare:career` calls it, it uses the coordinator's `now` instead.
- **`/flagrare:measure-impact` dates its baselines from the real clock**, treats a check date before now as due rather than upcoming, and resolves "shipped yesterday" against when it was said.
- **`/flagrare:brag-doc` reads the clock before resolving "today", "this week" or "this month"**, the same rule `/flagrare:standup-report` already follows, so a window never starts on the wrong Monday.
- **`/flagrare:daily-code-review` reads the current time once at the start** and measures every PR's age against it, instead of estimating how long ago "now" is.

## 1.61.0: 2026-10-08

Every scan now checks the clock before it reads a single thread.

### Improved Skills

- **`/flagrare:impact-scan` starts with an "Anchor the clock" step**: it runs `date` first, puts the result in the digest header and hands it word for word to every sweep agent, so nobody works from their own idea of today. Relative dates in a source ("tomorrow", "next Tuesday") resolve against when that source was written, a meeting that started before now is never called upcoming, and a change only counts as news when it happened inside the scan window. Field-tested the hard way: an October scan flagged a teammate as "leaving" from a meeting held after he had already left, and a sweep called a 4:30 PM meeting "not happened yet" at 4:47 PM.
- **Staleness flags apply the same rule**: a meeting inside the window that mentions an older reorg or departure no longer raises a flag on the promotion map.
- **`/flagrare:career` reads the clock once and passes `now` to every skill it runs**, and uses its date for every script's `--today`, so the impact scan, the opportunity scan and the promotion refresh all judge dates the same way. `/flagrare:opportunity-scan` anchors its deadlines and planning cycles to it too.

## 1.60.0: 2026-10-02

What needs measuring now shows up where you already look every day.

### Improved Skills

- **The career board has a Measure card** at the top of the Proof tab: launched work that is due for its check, bets still waiting for a launch date, and recent wins with no number, at most three of each with "and N more". Before you have measured anything, it tells you how to start. Turning `reminders` off for `measure-impact` hides it.
- **`/flagrare:career`'s daily digest gets one "Measure:" line**, labeled by kind and left out when nothing is due.
- **A broken entry in your saved measurements only affects that entry:** the board names it and keeps showing the rest, and the other panels never go blank because of it.

### Bug Fixes

- **The skill-chain and research-catalog reminders now reach Claude.** Both hooks printed to a place Claude Code shows to nobody, so the "run implementation-review after wrap-up" and "run release-check after a staleness audit" hand-offs, and the research-catalog reminder after web research, never fired. They now arrive as context Claude reads, and the hand-off notes say what to do once the skill finishes (the hook fires when a skill loads, not when it ends).

## 1.59.0: 2026-10-02

Measuring impact is now part of the flow, not a separate chore.

### Improved Skills

- **The skills that sit at measurable moments now hand off to `/flagrare:measure-impact`** instead of guessing numbers themselves:
  - **Before building:** `/flagrare:tdd-writer` sets the bet and opens every TDD with a short "For product" paragraph; `/flagrare:work-prep` sets a quick bet (or records a skip for small fixes) and passes missing tracking to `/flagrare:atdd-plan`, which adds it before the feature.
  - **Shipping and scans:** `/flagrare:open-pr` adds one "how we'll know" line when a bet exists; `/flagrare:opportunity-scan` sizes the impact factor from a measured baseline and saves the bet only once a project is agreed with your manager, so proposals you never start don't come back as reminders; `/flagrare:impact-scan` asks "Measure it? (yes / skip)" right after logging a win, and a skip is remembered.
  - **Write-ups:** `/flagrare:brag-doc`, `/flagrare:impact-timeline` and `/flagrare:promotion` (packet mode) lead with measured results and their confidence, and never give a win a number it doesn't have.
- **`/flagrare:measure-impact`**: a quick run now also says whether the change can be tracked today, so the plan can add the missing event before the feature. Work saved from a proposal keeps the same entry when it comes back as a ticket or TDD.

## 1.58.1: 2026-10-02

### Bug Fixes

- **`/flagrare:measure-impact` reminders no longer open with your whole log**: with an existing contributions log, the first session-start line read "21 recent wins with no number", every entry from before you ever measured anything. Wins without a number now count from the first measurement you save, at most 30 days back, and nothing before that. Going through older work is still one ask away ("measure my past wins").

## 1.58.0: 2026-10-02

Reminders, so measuring impact doesn't depend on remembering it.

### Improved Skills

- **`/flagrare:measure-impact`, reminders**: the skill measured what your work changed, but only when you thought to ask, and the steps people skip are exactly the before and the after. Now hooks bring it up:
  - **When a session starts or resumes:** one line when something is due, for example "Impact: 1 check due (Reorder button). Ask Claude to measure it when you have a minute." Nothing when nothing is due.
  - **At a measurable moment:** a TDD being written, a ticket picked up, a PR opened, a win logged, whether Claude runs the skill or you type it. Claude offers it in one line at the end of its reply instead of interrupting.
  - **When a PR merges or a release goes out:** Claude asks when the work reaches users and records the launch date, naming the measurements still waiting for one, so the 2- and 6-week checks schedule themselves.
  - **No nagging:** each moment once per session, tickets you skipped stay quiet, commands that only mention a PR (a `--help`, a queued `--auto` merge, a commit message) don't count, and `reminders: false` in the config turns it all off. A hook problem never breaks your session.

## 1.57.0: 2026-10-02

Measure what your work changed, before and after you build it.

### New Skills

- **`/flagrare:measure-impact`**: the career skills found work worth doing and logged what you did, but nothing measured what it changed, so most log entries read as activity. Now one skill runs the same method every time:
  - **Before you build:** an educated guess with a measured baseline (or a comparable scaled per booking, order or user), a range, a confidence level, and the exact query saved.
  - **After launch:** the same query re-run at 2 and 6 weeks, with an honest verdict: worked, didn't work, or can't tell.
  - **Past work:** the best number still findable for wins already in your log, or a plain "unknown, searched X and Y".
  - Every result comes out as action, measured result, impact, ready for your written case.
  - Small fixes are skipped and remembered, so you're never asked twice. A query that looks like it holds a password or token is refused, so no secret ends up in your saved measurements.
- Credits: confidence levels and the old-vs-new check are adapted from pstack (MIT, Lauren Tan; Claude Code port by Lucas Faria).

## 1.56.0: 2026-10-02

A title says what someone will do, not where things end up.

### Improved Skills

- **`/flagrare:ticket-creator`, titles name the work**: a 27-ticket backlog came back with six titles that described an end state instead of a job: "Reviewers can find reports on orders", "CX is ready to close reports on orders before launch", "Monitor the Report User feature after rollout", "Orders list says who was already reported". Each read fine on its own, and none told the person picking it up what to change. The user's verdict on the first one: "too vague", followed by a review of every ticket in the backlog.
  - **Where it came from:** the title rule asked for "plain language describing the outcome", and the self-check applied the bug rule ("say what the user sees") to every ticket. Together they pushed task titles toward results and states and away from the work.
  - **The new rule:** a Story or Task title is a verb, the thing that changes and where, with the outcome after "so" when it fits: "Update the review query and Hex links so reviewers see order reports". An outcome or a state alone is never a title.
  - **Checklist:** the symptom test now covers bug titles only, and a new check asks whether someone could start the work from the title alone. Goals get the same bar: no "make sure" or "get ready".

## 1.55.0: 2026-10-01

Proposed projects, ranked, with the reasons on show.

### Improved Skills

- **`/flagrare:opportunity-scan`, a ranking you can argue with**: the scan already scored each proposal on eight factors, but only in its head. The board listed proposals in the order they were found, so a small ticket sat next to a project that moves a company metric with nothing to tell them apart. The user asked for "a ranking system".
  - **Scores are written down:** each proposal now records 0 to 2 on impact, your lever, fit, Senior behavior, who notices, standing, evidence and timing, each with a one-line reason that names its number, person or link. Impact counts double, so the most is 18.
  - **The library does the sum:** `initiatives.py context` totals and sorts proposed projects and candidates, puts unscored ones last, and refuses an unknown factor or a value outside 0 to 2. A user who weighs things differently sets `skills["opportunity-scan"].weights` (1 to 3 per factor).
  - **Waiting ones get ranked too:** a scan scores the candidates already on the table, so the ranking covers everything you could pick, not only this run's finds.
- **Career Board, ranked proposals**: proposed projects show their place and total ("1, 16 of 18"). Opening one shows the metric as Measured by / Today / Goal, then "Why it ranks here", with each factor's points and reason. Anything that moves no company metric drops under "Fixes, not projects". "Ranking score" is in the glossary.

## 1.54.0: 2026-10-01

One board, three jobs, each with room to breathe.

### Improved Skills

- **Career Board, rebuilt as tabs**: after the 1.53.0 pass, the board was still one 4,400px page doing three jobs at once. The left column ended a third of the way down while the side panels ran on. Everything was small grey text in equal boxes, and the top of the page was a warning instead of status. The user's verdict: "the dash still looks very bad".
  - **Header:** four big numbers: things to do today, Senior behaviors still to show, days left to talk to your manager, and thanks from peers. Each jumps to its tab, and when data is missing a tile says what to run instead.
  - **Act:** Next up is the main card, with the list beside it and "Waiting on others" underneath. "Tell Claude" is one quiet menu per item instead of a row of buttons.
  - **Promotion:** where you stand and the three dates with countdowns, the proposed projects under one calm warning, the people who haven't seen your work, and your written case.
  - **Proof:** behaviors with the least proof first, each with a 3-step bar and its next step, then your logged work and recognition.
  - **Tab behavior:** the tabs stay at the top, work with the arrow keys and `1`/`2`/`3`, live in the web address and are remembered per viewer.
  - **Kept from 1.53.0:** search, filters, deep links, the glossary, keyboard shortcuts and "new since your last visit".
  - **Look:** the visual design was redone with a real type scale, more space and fewer borders, in light and dark and on phone.
- **Recognition, automatic thanks left out**: birthdays, work anniversaries and welcomes come from the recognition tool's own accounts. `recognition.py summary` now counts them apart (`automatic`) and leaves them out of thanks, givers and proof, so no skill treats "Happy birthday!" as someone who has seen your work.

## 1.53.0: 2026-10-01

Proposals worth owning, a board that's a pleasure to use, and your peers' thanks counted as proof.

### Improved Skills

- **`/flagrare:opportunity-scan`, metrics first**: the first real run proposed three fixes that were honestly small: a bug, a squad ticket, a clean-up. The user's verdict was that they "felt very insignificant or something that will be done anyway". The skill hunted problems, not outcomes. It never asked which company metric a piece of work moves, so leadership's 2027 themes arrived as a tiebreaker.
  - **Metrics first:** a scan now builds the metric list before it sweeps, from the promotion map's company priorities, themes and planning docs, and meeting notes.
  - **Three new hard filters:**
    - work that moves no named metric is not a proposal;
    - work whose lever sits in another team goes on an "Offer to help" line;
    - small or already-scheduled fixes are cut, with that reason.
  - **Ranking:** impact counts double, sized from a number with a source, and the user's lever is scored.
  - **Proposal shape:** each proposal reads like a product engineer's bet: the outcome for whom, the metric, its baseline and a target by a date, and what in the user's seat moves it. Payout proposals, for example, aim at partners understanding their payouts, not at payout cadence, which waits on another team's migration.
  - **Results on the same data:** the rerun proposed outcome-sized bets tied to the company's own published metrics, in place of the three fixes.
- **`/flagrare:impact-scan`, meeting notes and recognition as sources**:
  - **Meeting notes:** onboarding can add a meeting-notes source (Granola, or whichever transcription tool is connected). Opportunity-scan reads it for priorities and problems people mention but never write down. It never quotes what someone said about another person.
  - **Recognition:** when a peer-recognition tool is connected, each scan refreshes it, and the digest notes new thanks.
  - **Board messages:** impact-scan now knows how to handle the board's "Tell Claude" messages.
- **`/flagrare:promotion`, company priorities and recognition**:
  - **Priorities:** Phase 1 records what leadership measures as `priorities`: each metric with its baseline, owner team, and the user's lever.
  - **Recognition:** peer recognition becomes proof for the behaviors it shows. Everyone who recognized the user is a first-hand witness, flagged when they sit in the promotion committee. The people who recognized the user most become the first picks for peer feedback in the written case.
- **Recognition from Bonusly, read-only**: a new `recognition.py` reads the bonuses a user received and gave, using a personal token kept in `~/.config/flagrare/bonusly-token`, never in the config or a repo. It caches them in `career/recognition.json` with clean text (no points, hashtags or GIF links), the company value, the +1s, and a link. It never sends anything.
  - **Board:** a Recognition card shows totals, the values peers tagged, who recognized the user most, and the latest thanks.
  - **Recaps:** `/flagrare:brag-doc` and `/flagrare:impact-timeline` count recognition as supporting evidence.
- **Career Board, redesigned after a design review, a UX audit and an interaction pass**:
  - **Next up comes first:** with nothing owned yet, the top card is a compact slot and the proposed projects fold into rows, so "Next up" is in the first screen on desktop and phone.
  - **Quieter rows:** each row has one caption line and at most one chip. Next up shows its draft before you copy it.
  - **Proof card:** bars fill at the "strong" mark and use the same colors as the written case. Gaps come first with their next step. Clicking a behavior shows the items that would add proof to it.
  - **New interactions, view only, with `data.json` still the single source of truth:**
    - "Tell Claude" buttons copy a plain sentence to paste into chat (done, waiting, skip, keep or dismiss a proposed project);
    - search and filters;
    - foldable panels remembered per viewer;
    - keyboard shortcuts (`j`/`k`, `c`, `o`, `/`, `?`);
    - "new since your last visit" marks;
    - links that open an item directly.
  - **Fixes:**
    - term definitions now work on keyboard and touch;
    - contrast meets 4.5:1;
    - a class clash that drew a banner around the waiting ages is gone;
    - tap targets are at least 44px on phone;
    - one date format;
    - clear messages when there is no promotion map or the career files can't be read.

### Tooling

- **Career library:**
  - `recognition.py` (`fetch`, `summary`).
  - `initiatives.py context` returns `priorities`, and `propose` requires a `lever`.
  - `map_schema.py` checks an optional `priorities` section without reporting it missing on older maps.
  - `coordinator.py board` adds `recognition` and `readiness_target`.
  - `build.py` shows a read error on the page and falls back to the link's host for titles.
  - A new eval checks metric-first proposals.

## 1.52.0: 2026-10-01

Plain words first, and the real terms explained.

### Improved Skills

- **Career Board, in plain words**: the board spoke the skills' internal language, so a user looking at their own promotion status had to decode it. "Open rubric rows" turned out to mean "Senior behaviors you haven't shown yet", and "packet readiness" meant "how your written case would read". The user's own question was "what does open rubric rows even mean".
  - **Renamed:** every label is now plain. "Senior behaviors not shown yet: 14 of 21", "Behaviors with little proof", "Your written case" with sections rated strong, some proof or no proof yet, "Proof by behavior", "The project you own", "Proposed projects", "Check first".
  - **Explained:** the terms people will hear at work (packet, calibration, initiative, rubric) appear in plain definitions. Underlined terms show the definition on hover, and a "What the words on this board mean" section at the bottom explains each one.
  - **Warning:** the "lots of answering, nothing owned" warning says what it means.
- **`/flagrare:promotion`, `/flagrare:impact-scan`, `/flagrare:opportunity-scan` and `/flagrare:career`, one vocabulary**: a new shared glossary (`lib/career/GLOSSARY.md`) lists the plain name, the internal name and the meaning of each term. All four skills now use the plain names in anything the user reads, explain a term the first time it appears, and add the company's own word in parentheses when the user will hear it at work. The career digest's map line becomes a "Promotion" line ("14 of 21 Senior behaviors not shown yet"), and the promotion map's written-case section says what that document is.

### Tooling

- **Career library**: `coordinator.py map` adds `total_rows`, so the board can say "14 of 21".

## 1.51.0: 2026-10-01

The board tells you what calibration will read, and what to do about the gaps.

### Improved Skills

- **Career Board, packet readiness and gaps you can act on**: the board showed which rubric rows were thin but not what the promotion packet looks like, and its gap note was a long list of names with nothing to do about any of them.
  - **Packet panel:** the board now has a packet panel (each packet section strong, thin or empty, with the map's note), which is the shape calibration reads.
  - **Gaps with steps:** the evidence panel names rows in plain words, and replaces the gap note with the three biggest gaps, each with one step you can take this week.
  - **Weekly trend:** a sparkline shows contributions logged per week over the last eight weeks.
  - **Honest header:** the header counts contributions "logged this week" (it used to say "shipped", which they weren't), and a banner warns when the board is from a scan two or more days old.
- **`/flagrare:promotion`, plain labels and a next step per open row**: rubric rows now carry a `label` (the behavior in a few plain words, used by the board and digests instead of the id), and Phase 4 writes a `next_step` for every row not yet done: the cheapest concrete action that would add evidence, doable in a week. Refreshes keep both current, and the map's gap table gains a "Next step" column.
- **`/flagrare:career` and `/flagrare:impact-scan`** describe the new panels and what feeds them.

### Tooling

- **Career library**:
  - `coordinator.py readiness` returns each row's `label` and `next_step`.
  - `coordinator.py board` adds `packet` and `trend`.
  - A new `coordinator.py trend` returns weekly counts.
  - There are 3 new tests (122 in total).

## 1.50.0: 2026-10-01

A board you can trust at a glance.

A note on numbering: 1.48.1 was published after 1.49.0 and set the plugin's version number backwards. 1.50.0 contains everything from both.

### Improved Skills

- **`/flagrare:impact-scan`, reconciles the board before every scan**: open items lingered after the world moved on. On the first real career run, four "to do" items pointed at PRs that had already merged, and one draft would have gone onto a merged PR. Each scan now checks every open and waiting item at its source first (PR state through `gh`, the newest replies in a thread, whether a doc comment was resolved): merged or answered items are dropped with a note saying why, waiting items whose reply arrived move on, and the digest's caveat line says how many closed since the last scan.
- **`/flagrare:opportunity-scan`, proposals keep their details while you decide**: when the career coordinator runs it, each undecided proposal is now saved with its drafted problem, hypothesis, success metric, first step and owner check, so the board can show them. The details are a draft: they never count as a sighting, never replace a proposal you kept, and keeping one replaces them.
- **Career Board**:
  - Undecided proposals show their hypothesis, success metric and first step, so you can decide from the board.
  - The manager-conversation and packet dates count down ("28 days left"), turning amber when close and red once past.
  - The ranked list is numbered from 1 under the "Next up" card.

### Tooling

- **Career library**: `career_state.py candidate --details '<json>'` stores a `draft_proposal` on a candidate, and `initiatives.py propose` removes it when the proposal is kept. There are 3 new tests (119 in total).

## 1.49.0: 2026-10-01

The reviewer stops signing off and starts asking.

### Improved Skills

- **`/flagrare:pr-reviewer`, a peer instead of a gatekeeper**: the review body was taught to "open on the thing you'd want fixed", and its own good example ended with "That's the one I'd want to sort out before merge" and "The rest looks right to me". Field-tested the hard way: a draft for a teammate's PR opened with "The one I'd want sorted before merge is the rollback inline" and closed with "the sociable tests look solid to me", which read as cocky and passive aggressive from someone who isn't in a position to set conditions on another person's merge. A new "You're a peer, not a gatekeeper" section bans conditions ("I'd want", "before merge", "blocker"), verdicts on the author's work ("looks solid to me"), and settled-fact gotchas, each with a before and after. Severity labels now stay in the chat summary, and the review body opens on what you noticed, said as a question.
- **`/flagrare:pr-reviewer`, examples that follow their own rule**: several "friendly" examples dropped their subjects ("looks like", "Would be good", "Worth pulling out", "Might be worth"), the same clipped voice the skill tells you to avoid. They now say "it looks like", "it would be good", "do you think it's worth", and "it might be worth".

## 1.48.1: 2026-10-01

The board now shows the proposals waiting on you.

### Fixes

- **Career Board, undecided proposals were invisible**: an opportunity scan run by `/flagrare:career` records its proposals as candidates until you keep or dismiss them, but the board's initiative card only showed kept proposals and the active initiative. Found on the first real career run: three proposals sat in `initiatives.json` and the board showed none of them, right next to the "all answering, nothing owned" warning. The card now lists them under "Awaiting your decision" (most seen first, each linked to its evidence), and mentions them in one line when an initiative is already active. `coordinator.py board` returns them as `initiatives.candidates`.

## 1.48.0: 2026-10-01

Your evidence log finally shows up in your brag doc.

### Improved Skills

- **`/flagrare:brag-doc`, reads the contributions log**: impact-scan has kept a log of every contribution you chose to post (a review that changed a decision, a question answered with evidence, a problem found and handed to the right team), and impact-timeline already read it, but brag-doc never did, so weekly and monthly recaps missed the work that never became a PR or a ticket. Brag-doc now pulls the log entries in its window through `career_state.py contributions`, treats them as first-class evidence for "What I unblocked" (and "What I shipped" when you drove the work), and keeps the rubric row an entry is tagged with when the recap is for a review packet.

### Removed

- **`/flagrare:senior-scan`**: the deprecated alias for `/flagrare:impact-scan` is gone after three releases. Saying "senior scan" still triggers impact-scan, and its old config block and state folder are still read.

### Docs

- The research behind the career skills (what gets engineers promoted, and how product engineering works at PostHog) is now cataloged in `docs/research/` and linked from the design. A research index row that pointed at a file that was never committed is removed, and the README notes that the career skills run outside the feature cycle.

## 1.47.0: 2026-10-01

One command for the whole career loop.

### New Skills

- **`/flagrare:career`, the coordinator**: the career family had four parts that each had to be remembered on its own schedule: the map goes stale over months, opportunity-scan is monthly, impact-scan is daily, and the "am I only answering?" question had no home at all. Career decides what is due from timestamps and flags (`coordinator.py due`): the promotion first run when there is no map (after asking), a refresh of only the map sections older than 90 days or flagged by a scan (or the rest of an interrupted first run), an opportunity scan when its cadence says so, and an impact scan every time. It runs each through the Skill tool and writes one capped digest: the initiative you own and its next step, up to five weigh-in rows under impact-scan's table rules, one map line (open rubric rows, who hasn't seen your work, when to talk to your manager, the packet deadline, inferred dates marked), what needs you, and the balance warning, "all answering, nothing owned", when the last 30 days hold three or more contributions and no initiative you own. A scheduled run never asks and never posts: anything that needs the user is listed under Needs you.

### Improved Skills

- **The Career Board**: the board was still titled "Senior Scan Board" and counted evidence against the behaviors typed at onboarding. It now opens with the initiative you own (hypothesis, success metric, next step, who agreed) or what is on the table and the balance warning, adds a promotion panel (target, open rows, rows with thin evidence, the manager-conversation dates, the packet deadline, who hasn't seen your work), and counts evidence per open rubric row when there is a map.
- **`/flagrare:impact-scan`, `/flagrare:opportunity-scan` and `/flagrare:promotion`** each know when the coordinator calls them: they return their digest without the closing question, and in a scheduled run they never ask. A scheduled opportunity scan keeps its findings as candidates, so the next interactive scan can propose them. Impact-scan now gives the link when a draft is saved into the chat tool.
- **`/flagrare:promotion`, packet readiness from evidence**: Phase 4 counts the evidence for each rubric row (contributions tagged with the row plus the row's own evidence) through `coordinator.py readiness` before marking packet sections strong, thin or empty.

### Tooling

- **Career library**: `coordinator.py` (`due`, `balance`, `readiness`, `map`, `board`), and `board/build.py` takes `--today` and embeds the career panel data. The opportunity-scan cadence now treats a last run dated in the future as today, reads a cadence written as a number in quotes, and refuses a blank manager name when activating an initiative.

## 1.46.0: 2026-09-30

Something to own, not just something to answer.

### New Skills

- **`/flagrare:opportunity-scan`, proposals you could own end to end**: since 1.45.0, impact-scan hands off problems that keep coming back instead of drafting a third reply, and nothing picked them up: they sat in `initiatives.json`. The rubric line these career skills keep pointing at, "proactively discovers and solves problems", had no skill looking for it on purpose. Opportunity-scan does. About once a month it sweeps the connected surfaces over the last few weeks for recurring pain, silent degradation, ownership gaps, unanswered invitations and leadership priorities, adds the handed-off problems, and checks each one for an existing owner before ranking it: an owned problem is cut and the owner named. It ranks what is left by what the user wants more and less of, the open rubric row it closes, who would notice, standing in the area, how often it came up, and whether it can land before the packet deadline, and brings back at most three proposals. Each has evidence links, a "we believe X will Y because Z" hypothesis with a success metric set before building, the smallest first step, and a short pitch for the manager. The first step fits how the company decides: when a PM drives the decision document, the proposal feeds evidence into it instead of going around it. At most one initiative is active, and only after the user says their manager agreed, which is recorded. A dismissed problem stays dismissed unless it shows up again, and can be dismissed again when it does. Without a promotion map it still runs, ranking against impact-scan's config.

### Improved Skills

- **`/flagrare:impact-scan`**: the Handed off line now points at opportunity-scan, and says when a problem the user dismissed has come back with new evidence. Earlier sightings are matched against every entry in `initiatives.json`, whatever its status.

### Tooling

- **Career library**: `initiatives.py` plans every opportunity-scan write (`context`, `propose`, `status`, `run`) and refuses a second active initiative, an activation without manager alignment, and a proposal missing its hypothesis, metric, first step, pitch or owner check. A new `opportunity-state.json` records the last run for the 30-day cadence. The README's skill count is corrected.

## 1.45.0: 2026-09-30

The scan finally knows where you're going.

### Improved Skills

- **`/flagrare:impact-scan`, scored against your promotion map**: the Stretch axis used to mean "exercises one of the behaviors you typed at onboarding", a list that never changes as you close gaps. Field-tested the hard way: a day of promotion research produced the rubric rows still open and the directors who had never seen the user's work, and the scan could use none of it. With a map, Stretch now asks which open rubric row an item moves (chosen from the map's rows, never invented), and Audience asks whether someone who hasn't seen your work will see it. The digest says what the open row asks for in plain words and keeps the row id out of the table, and posted contributions carry an optional `| row: <id>` tag. When a sweep sees a reorg, a departure or a published review calendar, the scan raises a flag so the next `/flagrare:promotion` refresh re-checks that part of the map. Problems that keep coming back from different threads are recorded in `initiatives.json`; on the second sighting the scan hands the problem off instead of drafting another comment, ready for the upcoming `/flagrare:opportunity-scan`. Without a map, nothing changes.

### Tooling

- **Career library**: `scoring.py context` lists what the scan scores against (open rows, people who haven't seen your work, or the config fallback), and `career_state.py flag` and `candidate` plan the flag and candidate files without writing them. A thread that keeps escalating never counts as a second sighting, and a reworded flag with the same source is not raised twice. The first evals for impact-scan cover map-aware ranking, flags and hand-off.

## 1.44.0: 2026-09-30

Same scan, new name, one shared place for your evidence.

### Improved Skills

- **`/flagrare:impact-scan`, senior-scan renamed and moved into the career family**: the scan now sits beside `/flagrare:promotion` and shares its state instead of keeping a private folder. Field-tested the hard way: the day promotion shipped, senior-scan kept writing its own dedupe state and evidence log while promotion read copies made that morning, so the two drifted within hours. Impact-scan now keeps everything in `~/.claude/skills/flagrare/career/`, and every run merges in whatever is still in the old `senior-scan/` folder without deleting it: the evidence log keeps every entry, the dedupe state keeps the later run and every seen item (an item you already contributed to stays contributed), and the newer voice rules win. Config is read from `skills["impact-scan"]` with the old `skills["senior-scan"]` block as a fallback, and your existing board folder keeps working. `/flagrare:senior-scan` still runs as a deprecated alias for this release and will be removed in a later one. Finding, scoring and drafting are unchanged in this release.

### Tooling

- **Shared career library**: the board template and build script moved to `lib/career/board/`, and the build now reads both the new and the old evidence logs, so no entry disappears during the move. A new `lib/career/STATE.md` documents every shared state file, including the optional `| row: <id>` log field that the next release starts writing. `/flagrare:impact-timeline` now reads both the new and the old evidence logs through the shared library, without duplicates.

## 1.43.0: 2026-09-30

A promotion is decided in a room you're not in; now you can see the room.

### New Skills

- **`/flagrare:promotion`, a sourced map of your next level**: senior-scan found threads to weigh in on, but the work that mattered most in a promotion case was never automated. Field-tested the hard way in one long session that grew into a full day of manual research: the org chart from two sources that disagreed, the promotion process from a wiki page, an HR portal and chat announcements, the rubric spreadsheet that contradicted the prose summarizing it, a calendar worked back from last year's dates, and which managers had actually seen the user's work (the most important of them, a former manager, known only to the user). The skill turns that day into four phases that save as they go: an interview first (target, track, cycle, and the why that changes the plan, like a level being terminal), then process and calendar, the rubric gap against the file managers really use, the org and a "who knows your work" list built from evidence and confirmed by the user, and a plan with a mechanically computed "talk to your manager by" window that skips holiday dead time. Every fact carries a source and a verified, unverified or inferred status; conflicting sources are kept side by side; "nothing found" becomes a question for the manager instead of a guess. It writes `promotion-map.md` and `.json` to a new shared `~/.claude/skills/flagrare/career/` folder, the first piece of a career skill family (impact-scan, opportunity-scan and a coordinator follow), and `packet` mode drafts the promotion packet in the company's format. A small stdlib library (`lib/career/`) holds the tested parts: a state resolver that plans a no-loss migration from senior-scan, a map validator, and the deadline calculator.

## 1.42.0: 2026-09-30

A digest is read once; the board is what you come back to.

### Improved Skills

- **`/flagrare:senior-scan`, a board from the first scan**: the digest scrolls away with the session, so the open items, the ones waiting on someone, and the evidence log had no place to live between runs. Field-tested the hard way over a week of scans that fed a hand-built local dashboard, kept current only because a personal memory note said to rebuild it; any session that missed the note left the board behind the conversation. The skill now bundles the board (`board/template.html` plus `board/build.py`) and treats it as an expected output: onboarding asks where it lives (`board.dir`, default `~/senior-scan-board`), the first scan creates it if the user has none (including users onboarded before this release), and a new workflow step 7 rebuilds it after every scan and every status change (posted, waiting, done, dropped) in the same turn as `state.json` and the contributions log. `data.json` is the single source of truth, with its shape documented in the skill: urgency tiers with the reason, `check_first` versus `draft` (never a draft built on an unverified claim), `waiting_on` with a 3-day nudge, stable ids so a new scan updates an item instead of duplicating it. A failed build shows up in the digest caveat line.

## 1.41.0: 2026-09-25

A ticket that retells the epic is a ticket nobody finishes reading.

### Improved Skills

- **`/flagrare:ticket-creator`, say it once**: the "Write for three readers" rules told every ticket in a backlog to repeat the feature's one-line story and to gloss jargon "in every ticket". Field-tested the hard way on a 26-ticket backlog: every ticket opened with the same two sentences about who can't do what today, about 1,000 of its 6,600 words, and each one then previewed its own bullet list in Context and restated it in the acceptance criteria. The product story and the shared glossary now live in the epic; a backlog ticket's Goal is one sentence about its own slice, while standalone tickets (bugs, one-offs) still open with the story. A new "Say it once" section and self-check: Context says why, not the change again; criteria describe done from the outside instead of restating the bullets; a caveat lives in one section; long dependency lists get summarized. And tickets are named by what they do, never by local file number (`05-...`), in text, dependency lines, the epic or any chart, because nobody memorizes those numbers and they don't exist in the tracker.

### Tooling

- **`scripts/bump-version.py`**: sets the plugin version, verifies the result is valid JSON, and recovers the last good `plugin.json` from git if the working copy is empty. v1.39.1 and v1.40.1 both shipped `plugin.json` as an empty file after hand edits; this release restores it and gives releases one safe way to bump.

## 1.40.1: 2026-09-25

A row you can only read if you ran the scan yourself is a note to self, not a digest.

### Improved Skills

- **`/flagrare:senior-scan`, context before the ask**: the digest table from 1.39.0 was scannable but assumed a reader who had just watched the sweeps. Field-tested the hard way when the remaining items were re-listed mid-session after two PR reviews and a merge: rows like "Flag the same `ignoreInternalError` gap on the approved peak-times PR" and a Where cell reading "pf #8025" left the reader asking what any of it was about. The table now opens with a "What's going on" column, one plain sentence of at most 25 words saying whose thing it is, what it is in product terms, and where it stands, with the link on the thing's name in place of the old Where column. Table cells now use product terms rather than code: no PR numbers, ticket keys, channel ids, function names or flags, and each row says what breaks for whom. Code identifiers and `file:line` stay in the item block and the draft. When items are re-listed later in a session, each row is rebuilt for a cold reader, never shortened to "the same gap".

## 1.40.0: 2026-09-25

The team already showed how it cuts work; now the skill looks before it slices.

### Improved Skills

- **`/flagrare:ticket-creator`, backlogs that follow the team's precedent**: the skill decomposed every spec by its own defaults, 2-3 day tickets split by layer, whatever the team actually does. Field-tested the hard way on a TDD backlog that came out as 10 tidy tickets, when the squad's latest backlog had about 40 one-to-two-PR tickets and the sibling feature's epic split the work per modal view, per page integrated, with tracking, email, admin UI, QA validation and post-rollout monitoring each on their own. The author's verdict before reading a single ticket: "you haven't broken this down enough." A new Step 0.25 now reads two things before any slicing: the previous epic for the same or a sibling feature (its seams, the cross-cutting tickets it carved out, and the tickets it had to add late, which are the gaps to pre-empt), and the team's own latest backlog (its working model, prefixes and numbering). The precedent becomes the default, deviations get one line in the INDEX, and the 2-3 day rule drops back to a fallback for teams with no visible convention.

### Fixed

- **Plugin manifest restored**: the 1.39.1 release commit left `plugins/flagrare/.claude-plugin/plugin.json` empty instead of bumping its version. It is back, at 1.40.0.

## 1.39.1: 2026-09-25

Three nits that all start the same way read like a form, not a colleague.

### Improved Skills

- **`/flagrare:pr-reviewer`, openers that vary**: the voice section listed "small thing" as the opener for nice-to-haves, and the model took it as a template. Field-tested the hard way on a three-comment review where two drafts opened with "Small thing:" back to back, the kind of repetition that tells the author a checklist wrote the review. The skill now says the listed openers are examples, that no two comments in one review may open with the same phrase, and that at most one opens with a severity label at all. The rest open straight on the observation and let a hedge later in the sentence carry the severity, with a few alternates ("Minor one:", "Nit:", "Optional, but") for when a label is warranted.

## 1.39.0: 2026-09-25

A digest you have to read before you can act on it is a report, and nobody asked for a report.

### Improved Skills

- **`/flagrare:senior-scan`, a to-do list instead of a briefing**: the digest opened each item with four labelled fields (Where, What's happening, Why you, Suggested angle) before the draft, then closed with a separate near-misses section. Field-tested the hard way on a seven-day run that surfaced five good items and still read as a wall: two of the five had no draft at all because the claim behind them was unverified, and that fact was buried in the last paragraph of each block. The digest now opens with a table, one row per item: a verb-first action, a "why it matters" cell that names what changes if you act and which target behavior it exercises, a short linked label, and the next step. The next step is either "Send draft" or "Check first:" with the single concrete check that would make a draft safe, so an item you cannot act on yet says so in the row. Item blocks shrink to two sentences plus a draft of at most three, near misses fit on one "Cut:" line, and sweep results are no longer relayed as each sweep lands.

- **`/flagrare:senior-scan`, state that actually saves**: the skill told the model to write `state.json` from Bash, and a sandboxed Bash cannot write under `~/.claude/skills`. The write failed with "Operation not permitted", so nothing recorded what had been surfaced and every run would show the same items again. State, config and the contributions log are now written with the Write tool, which goes through the permission prompt, and a failed write shows up in the digest header instead of disappearing.

## 1.38.0: 2026-09-14

A clean review and a review that skipped half the diff look identical from the outside.

### Improved Skills

- **`/flagrare:pr-reviewer`, evidence at both ends, and coverage you can see**: the five subagents were handed the full PR diff and trusted to finish it, and nothing in their output told a subagent that read fourteen of twenty files apart from one that read all twenty. The fix came from reading the review prompts in alibaba/open-code-review, which make coverage a hard output and split what a reviewer may read from what it may comment on. Every subagent now opens with a coverage line (files seen, reviewed, skipped with a reason), reads whatever it needs but files findings only inside the diff, writes a finding as soon as it can cite the construct rather than gathering more, and is allowed to find nothing, with the coverage line as the proof it looked. Step 5 gained the matching half: a dropped finding has to name the fact that disproved it (the test it said was missing, by file and line; the caller it said would break, unbroken), and "could not confirm" softens a finding instead of killing it. When the downside-if-true is critical, an unconfirmed finding ships as a genuine question stating the mechanism suspected, capped at one or two per review so it never decays into the faux-question tic Step 6 forbids. Step 8 stops losing verified findings for mechanical reasons: a comment that will not anchor on an added line folds into the review body rather than vanishing. The chat summary shows per-subagent coverage and evidenced drops, and a review with unexplained skips cannot read as clean. The teardown, with five larger ideas still open (iterative deepening with a deliberate plan strip, path-scoped coupling rules, a standing assurance case), is in `docs/research/2026-09-14-open-code-review-teardown.md`.

- **`/flagrare:implementation-review`, the same subagent rules, minus the budget**: all seven checks inherit coverage reporting in their own unit (files for the code checks, plan items for Check 1, use cases for Check 2), read-anything-but-file-only-inside-the-diff, cite-your-construct, and explicit permission to report clean. Deliberately no tool-call ceiling: pr-reviewer's subagents have Step 5 behind them, these do not, and a cap with no verifier downstream trades accuracy for cost. The Summary line cannot say "Clean, proceed" over unexplained skips.

## 1.37.0: 2026-09-11

The comment that explains itself is the one the reviewer asks you to delete.

### Improved Skills

- **`/flagrare:wrap-up`, comment cull as an action, not a finding**: the gate used to inherit its comment standard from implementation-review's Clean Code check, which flagged what-comments and let anything that read as a *why* through. Field-tested the hard way on a redirect PR that passed every gate and still drew two review comments, both on comments: a header block in an e2e ids file explaining what each fixture was and how to find a replacement, and a note in a test file saying it lived alone "on purpose" because React logs a key warning once per session. Both were whys. Both were provenance. The reviewer's question was "do you think this file needs all these comments?", and the answer was no. Wrap-up now carries its own Step 3, before the supplementary review: enumerate every comment the diff adds, keep only the trap-preventer, the one where deleting or moving the code it sits on would look like a safe cleanup and break something the reader cannot see, and delete the rest without asking. The step names what always goes whatever it says about itself (what-comments, "on purpose" and "the design says", file headers, citations, test narration), forbids trimming a comment into survival, and asks first whether the constraint can live in a name, a test title, or an assertion message so the comment is not needed at all. Deletions and survivors land in the combined report with one line each, so a veto is one sentence, and they stay off the fix menu because they are already applied. Implementation-review's Check 6 row now states the same test, so the two skills stop disagreeing about what a keepable why is: Check 6 reports, wrap-up deletes.

## 1.36.0: 2026-09-10

Two branches, one browser, and the numbers to prove which one moved.

### New Skills

- **`/flagrare:visual-diff-branches`, before/after evidence for a styling PR**: answers "what does this branch change on these pages" with the same pages captured on each ref, pixel-diffed to show where, and measured with computed styles to show what. Born on a design-system tokens PR that had to be checked against the item pages before it landed: no image library on the machine, a login session that expired mid-run and turned every later shot into a login page, one venue URL that fired a logout call and took the rest of the matrix down with it, a dev server that compiled twice per checkout, and a "regression" that turned out to be a main fix the branch had not picked up yet. Every one of those is now a step or a script. The scripts run on the Chromium the project already ships (Playwright resolved from the project, not the skill), a per-project `shots.mjs` names the pages, locales, viewports and measurement targets, and the report shape separates regressions from deliberate divergences from the design and from gaps that were already there. Tested against an agent without the skill, which reached for a full clone plus a second dev server, an npm install of pixelmatch, and an SCSS diff in place of measurements; with the skill loaded it did none of that.

## 1.35.0: 2026-09-03

The title says what the user saw, not what the debugger found.

### Improved Skills

- **`/flagrare:ticket-creator`, symptom-first titles and goals**: after an investigation, the mechanism feels like the point, so it leaks into the two lines everyone reads. Field-tested the hard way on a bug ticket that went out titled "Saving modifier changes reports failure even though the save committed", with a goal promising the save would "report success when the write commits": vocabulary straight from the debugging session, meaningless on a board, while every reader would have recognized the actual toast, "Could not save... Refresh and try again". The reviewer's verdict was one word, "floreia demais". Three changes close the gap. The title convention now demands the reporter's vocabulary and, for bugs, the on-screen error text quoted when short; "committed", "read-back", and their cousins are banished to the body. The Goal template drops "what this delivers and why it matters", an invitation to abstraction, for symptom-first: what the user sees today, in their words, then what done changes. And the pre-present self-check gains a symptom test for title and Goal specifically, because the write-docs polish pass is scoped to Context and never touches either.

## 1.34.0: 2026-08-07

Precise and unreachable is still cryptic.

### Improved Skills

- **`/flagrare:pr-reviewer`, references the author can actually follow**: a comment now has to resolve for the person reading it, not just for the reviewer who wrote it. The skill already carried an anti-cryptic rule, and it kept catching the wrong failure: it targets unstated mechanism, telling you to spell out each link when the defect is a causal chain. Field-tested the hard way on a review where every comment stated its mechanism correctly and was still unreadable, because the nouns were unreachable. A design frame cited as a bare node id nobody can click, a sibling PR referenced by number with no gloss on what it changes, a prop that exists only on the reviewer's own unmerged branch, an acceptance criterion cited as "AC #1". Precise and unreachable is still cryptic, and the old rule had no opinion about it. A second rule now sits beside the brevity one: every proper noun in a comment, a PR, a ticket, a file, a symbol, a design frame, either resolves from the page the author is on or carries one clause of context. It ships with a table of the five reference types that rot this way, the before and after from the incident, and a closing pass that rereads each draft as the author, who has not seen your other tabs.

- **`/flagrare:update`, survives a sandboxed shell**: the skill now says to run the update script with the agent sandbox disabled, and the script refuses to begin a destructive re-clone it cannot finish. Under Claude Code's default sandbox, `claude plugin marketplace update` fails on its first write to `~/.claude/plugins/`, the script falls through to its "remove stale cache and re-add" branch, and `rm -rf` then prints twenty-five lines of `Operation not permitted` while updating nothing. The quieter hazard was the one worth fixing: had the sandbox allowed a partial delete, `set -e` would have aborted mid-`rm` and left the marketplace strictly worse off than the stale cache that branch exists to heal. The script now probes the marketplace directory for writability before deleting anything and exits with two actionable lines instead of a wall of errors.

## 1.33.0: 2026-08-07

A whole tenure, month by month, with receipts.

### New Skills

- **`/flagrare:impact-timeline`**: builds a month-by-month career impact timeline across an entire tenure (or any multi-month window), the long-arc sibling of `/flagrare:brag-doc`. Each month is swept in every available source before the loop advances, GitHub, the tracker, Slack, Notion, meeting notes, the BI platform, Datadog, Sentry, on the premise that any single source badly undercounts a year of work: trackers hold what was planned, git holds what shipped, Slack holds the debugging and unblocking that never became a ticket, and meeting notes hold the praise and the numbers nobody wrote down elsewhere. Every claim then carries a "**Measured by:**" line grouped Product / Technical / Business, with the source and as-of date named, small samples and clamped retention windows flagged in the text, adjacent metrics refused as credit, and baselines never invented. Bulk enumeration runs once up front (authored and reviewed PR TSVs, bucketed locally), each month writes to disk as it completes so a year-long run survives mid-flight summarization, and a final meeting-notes sweep queries org context (layoffs, reorgs, the person's own departure sequence) through the very last day, because those events cluster at the end of a tenure and an early sweep misses them. Ships with `references/playbook.md`: per-source query recipes proven in a real full-tenure run (154 PRs, 8 sources), including the Mode/Snowflake API extraction pattern and the Granola bulk-query phrasings that recovered praise, assignments, and every all-hands number. Reads `/flagrare:senior-scan`'s contributions log as amplification evidence and reuses the shared flagrare config. Ends with a one-page synthesis and five interview stories in "accomplished X, measured by Y, by doing Z" form.

### Improved Skills

- **`/flagrare:brag-doc`, knows its ceiling**: the trigger description now routes windows longer than about a month, tenure retrospectives, and departure records to `/flagrare:impact-timeline`, mirroring the routing impact-timeline already does in the other direction. Before this, "prep my perf packet for the last six months" matched brag-doc's review-season triggers while its window menu tops out at "Last month".

## 1.32.0: 2026-08-05

The review body learns to say what actually breaks.

### Improved Skills

- **`/flagrare:pr-reviewer`, one paragraph is a shape, not a compression license**: the review body rule now says outright that when the blocker is a causal chain, the opening states the mechanism link by link in plain words and the paragraph grows to fit, and that "details inline" supplements a mechanism the reader already grasped, never substitutes for one. Field-tested the embarrassing way: a real blocker (a fetch resolving into a React `key`, remounting the form and wiping the partner's edits) got compressed to "the formKey change can remount the edit form", which read fine to the reviewer who had just traced the chain and to nobody else. The Good example turned out to be part of the problem, since its defect fits in a clause and invites imitation when yours doesn't; a cryptic-vs-clear pair from the incident now sits right under it.

## 1.31.0: 2026-07-31

The matcher learns to fetch instead of squint.

### Improved Skills

- **`/flagrare:figma-matcher`, Step 0 exists now**: before anything gets extracted, the skill locates the exact node ids and inventories every child frame and instance in the section — desktop, mobile closed and open, popouts, and every instance inside container rows — then classifies each as in scope, verified-already-implemented, or explicitly out of scope. Field-tested the embarrassing way: a tabs-row instance dismissed as "page chrome" turned out to contain a store-status control the page was missing entirely. A missed instance is a missed feature, not a styling nit, and unaccounted frames now mean the job isn't done. When Figma's page-level enumeration returns the empty `width="0"` canvas, the fallback is Figma's own Find in the browser: search the frame name, click each result, read the node id off the URL.

- **`/flagrare:figma-matcher`, fetch, don't transcribe**: extraction stops being a reading-comprehension exercise. `get_variable_defs` returns the design-token map as JSON (hex colors, spacing numbers, full font and shadow specs), `get_metadata` gives exact geometry where gaps and paddings fall out of the coordinate math, `get_design_context` is reserved for one atomic node at a time because large frames silently degrade to sparse metadata, and the REST nodes endpoint is documented as the most exact path when a PAT exists — including the r/g/b/a floats-times-255 conversion and the Enterprise-only gating on the Variables endpoint. When both sides of the comparison are JSON, a script joins them and the model only writes the Fix column, so no row can be mis-copied or skipped.

- **`/flagrare:figma-matcher`, measurement traps**: synthetic `mouseover` does not apply `:hover` styles, so hover claims come from reading the SCSS, never from a measurement that proves nothing. Open states are checklist rows (click the menu open, measure the popout), mobile gets its own viewport pass, and position relationships are measured too — a menu that expands in place of its trigger has to top-align with it, not dangle below.

- **`/flagrare:figma-matcher`, implementation traps**: four ways a verification round dies, written down after each one cost a real pass. Icon components that hoist your className onto the `<svg>` itself, house-stylesheet specificity that silently beats a scoped override until you mirror the full selector chain, global button styles inflating line boxes until the trigger goes `inline-flex` with an explicit height, and `table-layout: fixed` being the thing that makes percentage columns and cell ellipsis actually work.

- **`/flagrare:figma-matcher`, honest tables**: deliberate divergences get their own labeled rows instead of silent fixes — the menu item the team ratified after the frame was drawn, the placeholder the user approved, the house-component standard not worth forking. Mismatches on shared components force a decision before the Fix column is final: scoped override or correct-everywhere, never a silently widened blast radius. And values that render identically by spec (a 100px radius clamping exactly like the design's 50px on a 40px pill) count as MATCH with the equivalence noted, because "never say close enough" was never meant to outlaw arithmetic.

- **`/flagrare:figma-matcher`, `/goal` honesty**: the skill claimed the model could invoke `/goal`; it cannot — it's a UI command. It now asks the user to set it, and runs the same zero-discrepancy loop manually when they don't.

## 1.30.0: 2026-07-28

The ticket learns it has three readers.

### Improved Skills

- **`/flagrare:ticket-creator`, three readers**: a ticket now has to survive three audiences, and the skill says so explicitly: a junior developer must know exactly what to build without asking anyone, a PM must see the value, a manager must get it from the Goal alone. Every ticket opens with the product story in plain words (what the user does, what goes wrong today, the slice this ticket owns), and when several tickets serve one feature they repeat the same one-line story before naming their slice. Jargon is glossed at first use, every ticket, because tickets are read out of order; "cryptic is a bug" is now the rule, with the test being whether a sentence requires having been in the meeting.

- **`/flagrare:ticket-creator`, decisions as facts**: no more "decided at Tuesday's grooming" or "(Jul 23 sync)" inside ticket bodies. A ticket is self-contained: it states the decision as the way things are and links the decision doc for trade-offs. Provenance, dates, and meeting names belong in the write-up the ticket points to, never in the ticket.

- **`/flagrare:ticket-creator`, rich formatting on push**: identifiers, fields, classes and packages get inline code marks; links carry text instead of standing as bare URLs; sections are real headings and criteria real bullets. Field-tested the hard way: structurally-correct ADF with flat prose and naked URLs still reads as unfinished. After the first push to a tracker, the skill fetches one ticket back to confirm the stored formatting actually converted.

- **`/flagrare:ticket-creator`, sizing**: the split line moved from "2-3 days" alone to splitting along independently testable deliverables (a data store and the job that consumes it are two tickets), with a one-line `Depends on:` / `Enables:` header on each so the sequencing survives without the index. Self-check and anti-patterns extended to enforce all of the above before a ticket is ever presented.

## 1.29.0: 2026-07-28

The reviewer stops taking its own agents at their word.

### Improved Skills

- **`/flagrare:pr-reviewer`, verification**: subagent output is now a lead, not a finding. Before anything earns a comment, the skill reads the cited code, checks the claim's load-bearing premise (greps for the test it says is missing, reads the rule it says is broken, finds the callers it says will break), looks for a sibling precedent, and walks the interleaving itself on anything security or concurrency related. What doesn't survive gets dropped and reported to you in one line rather than padding the review. A CRITICAL "no tests for this adapter" collapses once the adapter it was modelled on turns out to be untested too. Every surviving finding is marked `(introduced)` or `(pre-existing)`, which changes the comment's framing without touching its severity: an inherited security hole is still a security hole, but the author shouldn't be asked to answer for it.

- **`/flagrare:pr-reviewer`, voice**: comments keep their subject. "I checked the transaction boundaries", not "Checked the transaction boundaries", with a write/not table for the five ways that slip happens. Length is a budget now (100-300 characters) rather than a vibe, and the four worked examples that broke the 1-2 sentence rule they illustrate have been cut down inside it. Brevity yields to comprehensibility: causal-chain findings (a value import pulling in a runtime dependency, a race across two requests, a lock that doesn't cover what it appears to) state every link, because a comment the author can't follow has failed no matter how short. New table of passive-aggressive framings to avoid, including quoting the author's stated goal back at them as a scoreboard, and the concessive "to be fair" opener.

- **`/flagrare:pr-reviewer`, output**: the chat summary and the GitHub review body were one artifact and are now two. The summary you read keeps the full findings list, the checklist, and a new "dropped in verification" section. The body the author reads is one paragraph that opens on the blocker, and never summarizes the PR back to the person who wrote it, recaps what you verified, or appends an inventory of things you chose not to flag. Reviews post as **pending** so you submit them yourself and the severity call stays with you, anchored to lines actually added in the diff.

## 1.28.0: 2026-07-27

The scan learns that a statement is not an attack.

### Improved Skills

- **`/flagrare:senior-scan`**: the pushback drafting rule rewritten after first field feedback. Questions are for genuine uncertainty, when the author's context would actually resolve the point, not a mandatory sign-off: ending every draft with "does that match your understanding?" reads as a tic, and a faux-question that is really an assertion ("am I reading this right that this is unused?") reads passive-aggressive, which is worse than asserting. Confident claims with their evidence on the table now end as statements.

## 1.27.0: 2026-07-27

A scout for the work that gets you promoted.

### New Skills

- **`/flagrare:senior-scan`**: scans the org's communication surfaces for openings to operate at the next level, decisions still being formed, people stuck or circling, discussions missing context only you have, cross-team changes touching your systems. Surfaces are pluggable and chosen at onboarding from the MCPs actually connected (chat, code review, docs and tickets, with Slack and GitHub as reference implementations and RFC comment periods called out as the highest-leverage catch). One read-only sweep per surface feeds a five-axis score (leverage, credibility, stretch, audience, timing) with a hard anti-performative filter: no leverage or no credibility kills an item no matter how visible the thread, because shallow drive-bys hurt the promotion case they were meant to build. Ships a max-5 digest with fully contextualized items and draft replies in your own voice (distilled from your real messages at onboarding), gated behind per-message approval, and appends posted contributions to an evidence log that `/flagrare:brag-doc` can consume. Onboarding is discovery-first: channels, repos, and domains are proposed from your actual activity and confirmed, not composed from memory.

## 1.26.0: 2026-07-16

A security engineer reviews every change before it lands.

### New Skills

- **`/flagrare:security-audit`**: a focused security pass that surfaces only what a security engineer would confidently raise, injection, broken authn/authz (including the IDOR / tenant-leak case), secrets and PII exposure, unsafe deserialization, crypto misuse, and SSRF, each with a concrete exploit path and a fix. Scope adapts to how it is called (the staged diff inside the commit gate; the branch-versus-base diff plus uncommitted work when run on its own) and always extends to the trust boundary the change lands in, so a one-line edit to an auth check pulls in the surrounding path rather than the changed line alone. When a lockfile moved it runs the repo's own dependency auditor (npm, pnpm, pip-audit, cargo, govulncheck, bundle audit, composer) and degrades to an advisory flag when that tool is not installed. Every finding is confidence-gated, so theoretical noise is dropped rather than reported. Informed by Claude Code's built-in `/security-review`, whose false-positive precedents it adopts (client-side auth is not a vulnerability, React and Angular are XSS-safe without `dangerouslySetInnerHTML`, SSRF needs control of the host or protocol).

### Improved Skills

- **`/flagrare:implementation-review`**: the pre-commit gate gains a seventh parallel check, security, which pulls in `/flagrare:security-audit` the same way Checks 2 to 4 pull in `/flagrare:testing-philosophy`. HIGH and MEDIUM vulnerabilities block the commit; LOW is advisory.
- **`/flagrare:wrap-up`**: now runs and reports seven checks, with security owned by `/flagrare:security-audit` rather than re-litigated inline.

## 1.25.0: 2026-07-10

The editor learns the difference between context and escort.

### Improved Skills

- **`/flagrare:editorial-pass`**: a fourth noise category, **dramatized background**, born from an EM review that halved a TDD intro with no context loss. It hunts prose that argues for what the reader only needs to accept: illustrations of concepts the room already holds, stakes-selling ("X is what makes a real menu"), and causal chains walked step by step where only the conclusion is used. The cut is bounded so it can't gut real context: context is for decisions (the reader must judge, keep the ingredients), assertion is for background (one plain sentence). Per-sentence test: deleted, does the reader decide wrongly, or just feel less escorted?
- **`/flagrare:tdd-writer`**: Restraint gains the same rule at drafting time, as two registers. Key Decisions and Open Questions get full contextualization; background sections get assertion only, no illustrating, no importance-selling, no deriving. Drafts start at the reader's altitude instead of getting trimmed down to it later.


## 1.24.0: 2026-07-03

The design review learns to see what ISN'T there.

### Improved Skills

- **`/flagrare:design-review`**: three field-failure fixes from a real review that missed an undesigned form section, a dead header, and a personality gap while polishing everything loud. (1) A mandatory **system coverage inventory** before any lens: every visual group on screen is named to a design-system recipe; unmapped groups and declared-but-unspent personality devices (mascot, hand-scrawl, rotation) are automatic top-3 findings. The squint test catches excess; the inventory catches omission, both instruments are now required. (2) **Whole-surface scope**: walk the screen as a visitor across all states, never as the author of the recent diff. (3) **The timid-fix ban**: "feels flat / without personality" findings demand benchmarking 2-3 named personality-forward references (PostHog, Duolingo, Gumroad, Mailchimp) and designing from them inside the system, never just rearranging what exists. Restraint governs data surfaces; declared-personality zones are where the brand is supposed to spend.

## 1.23.0: 2026-07-03

A human editor for your documents, on demand.

### New Skills

- **`/flagrare:editorial-pass`**: reviews a finished draft the way a human editor reads it, whole document, start to finish, building a model of what it's trying to communicate before judging a single line. It writes the document's spine in one sentence, diagnoses from large to small (throughline, sequencing and contextualization, pacing, consistency), and hunts three noise categories agents habitually leave behind: provenance narration ("as verified in X", "so-and-so confirmed"), ruled-out-hypothesis residue ("we confirmed it is not Y"), and self-referential scaffolding ("resolved since drafting"). Negative findings survive only if a future reader would otherwise redo the work. It delivers a prioritized editorial memo first (findings ordered by reader cost, with tiers for mechanical fixes, visible gaps, and author judgment calls) and rewrites only on approval, re-verifying any claim whose wording changed. Strictly a prose editor, not a technical reviewer: it judges the writing, never the design the writing describes, with internal contradiction as the one carve-out. The read-and-repair counterpart to `/flagrare:write-docs`; generalizes `/flagrare:tdd-writer`'s Restraint rules to any long-form document. Grounded in an ecosystem prior-art survey (`docs/research/2026-07-03-editorial-pass-prior-art.md`).

## 1.22.0: 2026-07-01

A senior product designer's eye, on demand.

### New Skills

- **`/flagrare:design-review`**: evaluates and refines a UI the way a senior product designer would, then applies the highest-leverage fixes. It diagnoses before it touches anything (names the screen's one job, runs the squint test, ranks findings by leverage), respects and extends the project's existing brand or design system before inventing a single style, and leads with restraint: remove, demote, and quiet before adding. Grounded in the design canon (Rams, Tufte, the Gestalt principles, the Vignelli Canon, Nielsen's heuristics) and the Refactoring UI playbook, with the theory in bundled references. Fires when a UI feels "clunky", "packed", or "amateur", or when you ask to improve hierarchy, spacing, or legibility. Works on UI code or a screenshot. Distinct from `/flagrare:ux-audit` (usability) and `/flagrare:interaction-polish` (motion and feel); this one is visual, product-design craft.

## 1.21.0: 2026-06-30

A new craft skill for making interfaces feel good, not just work.

### New Skills

- **`/flagrare:interaction-polish`**: elevates the feel and "juice" of UI interactions in the tradition of Emil Kowalski (sonner, vaul) and Josh Comeau. Point it at a stiff component or describe an interaction; it applies tasteful easing, springs, and micro-feedback, with `prefers-reduced-motion` and compositor-only performance built in. CSS-first, adapts to your stack. Its defining trait is restraint: it frequency-gates motion and will say when not to animate at all (a command palette opened a hundred times a day should feel instant, not animated). Bundles SKILL.md plus three references (easing and timing, per-component recipes, accessibility and performance).

## 1.20.6: 2026-06-25

### Behaviour

- **`/flagrare:tdd-writer`**: drafts now read clearly without going long-winded, and the verification checklist stops leaking into the shipped doc. A new clarity rule names over-compression as the sneakier failure mode (the densest paragraph, usually the core risk, is the one most likely crammed into a single breath) and tells the skill to break such paragraphs into one-idea-per-sentence beats, define internal jargon inline at first use rather than lean on a bare term like "reconcile", and cut phrases that sound technical but carry nothing ("holds by construction", "by design"). Separately, the old "Verification Summary" is now framed as a drafting checklist the author runs and then strips, not a section to publish; an earlier version shipped it as document content, which contradicted the no-scaffolding rule.

## 1.20.5: 2026-06-25

### Behaviour

- **`/flagrare:tdd-writer`**: drafts now stay distilled instead of accreting the exploration that produced them. A new "Restraint" anti-pattern group tells the skill to cut what it resolved rather than document it (a settled decision is not an open question), to state facts without narrating how it learned them (no "X told Y in Slack", "a Notion doc said", "verified at line N"), to leave no self-referential scaffolding (stale "[NEEDS VERIFICATION]", "this corrects an earlier note"), to delete a heading once its content collapses rather than write "N/A", and to let a later pass make the doc shorter rather than pile on "resolved:" annotations. The TDD is framed as the answer to three questions, what we're solving, why, and how, with everything else treated as load on the reader.

## 1.20.4: 2026-06-25

### Bug Fixes

- **`/flagrare:tdd-writer`**: now carries the same no-em-dash banner the other prose-emitting skills do. It was the one skill that writes a full document in its own voice yet relied solely on the write-docs handoff to suppress em-dashes, so a TDD drafted without that handoff loaded could still come out with them. The rule now travels with the skill itself.

## 1.20.3: 2026-06-22

### Bug Fixes

- **`/flagrare:ticket-creator`**: tickets no longer come out as `file:line` dumps. The brevity rules were there, but the template modeled the dense style and the Context polish was a skippable step, so output still read like an exploration trail. The grounding budget is now a 2 to 3 pointer ceiling that prefers weaving references into prose, a before/after worked example contrasts the enumeration trap with the narrative target, the Context polish is marked required, and a pre-present self-check blocks an unpolished ticket from being shown.

## 1.20.2: 2026-06-11

### Bug Fixes

- **`/flagrare:open-pr`**: stops producing file-by-file, implementation-detail PR descriptions. The skill was reading your repo's recent merged PRs and copying their level of detail, so when those PRs were enumerated changelogs, the output was too. It now borrows only the structure (section names, title format, ticket-linking) from existing PRs and writes context-first prose regardless of how enumerated the house style is.

## 1.20.1: 2026-06-11

### Bug Fixes

- **`/flagrare:ticket-creator`**: tickets are no longer essay-length. A one-screen budget now caps the body, Context stays 2 to 4 sentences and links the spec instead of restating it, codebase grounding is distilled to a few `file:line` pointers, and the Context polish tightens prose instead of expanding it.

## 1.20.0: 2026-06-11

Generated documentation is now clean of em-dashes, and PR descriptions lead with context instead of a scoreboard.

### Behaviour

- **All doc-writing skills**: no longer emit em-dashes. `/flagrare:write-docs` carries a hard no-em-dash rule, the prose-emitting skills (release-check, standup-report, brag-doc, daily-code-review, pr-reviewer, research-catalog) restate it, and a repo hook flags any em-dash that reaches a generated `.md`. Commas, colons, and parentheses do the work instead.
- **`/flagrare:open-pr`**: descriptions lead with what changed and why, and drop data that rots, test counts, coverage percentages, "N tests passing", and line-number references. A before/after example shows context-first prose so the model imitates the right thing.

## 1.19.0: 2026-06-11

New `/flagrare:testing-philosophy` skill defines what a good test is, and the planning and review skills now enforce it. Two long-standing gaps close: user-facing features that shipped without any end-to-end test, and tests that quietly asserted implementation details instead of behavior.

### General

- **`/flagrare:testing-philosophy`**: new shared reference distilling Kent Dodds' testing philosophy, generalized to any language and layer (frontend, backend, CLI, library). One principle (tests resemble how the software is used), behavior over implementation with concrete tells and an acid test, and the Testing Trophy with a hard floor: every user-facing feature needs at least one end-to-end test of its critical happy path.

### Behaviour

- **`/flagrare:atdd-plan`**: acceptance tests now require an end-to-end/full-stack happy-path test for user-facing work (a browser journey, a running-service HTTP test, a CLI subprocess, or a public-API consumer). "Mostly integration" no longer means "skip e2e."
- **`/flagrare:implementation-review`**: flags a user-facing feature whose critical path has no end-to-end coverage, and catches more implementation-detail tests, spy/mock-call-count assertions on collaborators you own, and any test that breaks under a behavior-preserving refactor.
- **`/flagrare:tdd-writer`, `/flagrare:wrap-up`**: defer to the shared testing philosophy for test strategy.

## 1.18.0: 2026-06-11

Long-running skills no longer stop halfway. Several skills used to emit a big artifact, a context brief, a plan, a findings file, then end the turn, leaving you to nudge them to keep going. They now hold themselves to the finish.

### Behaviour

- **`/flagrare:work-prep`, `/flagrare:intake`**: lock a `/goal` before producing the context brief, so intake runs all the way through clarifying questions and the hand-off to `/flagrare:atdd-plan` instead of stopping after the brief. work-prep owns one session goal spanning the whole chain; intake skips its own when nested.
- **`/flagrare:bug-bash`**: sets an actual `/goal` (not just a stated one) with a per-case todo ledger, so the strict pass, the five-lens exploratory pass, and the write-back all complete before it stops.
- **`/flagrare:release-check`, `/flagrare:wrap-up`**: close with an `AskUserQuestion` prompt instead of a prose "Approve to proceed?" / "Would you like me to…" that could end the turn with no answer captured.
- **`/flagrare:ticket-creator`, `/flagrare:tdd-writer`**: don't stop after drafting the artifact, they continue through indexing/review and close with a tool-driven next-step prompt.

## 1.17.0: 2026-06-11

`/flagrare:tdd-writer` and `/flagrare:open-pr` now write through `/flagrare:write-docs`, so their output reads as narrative a reviewer can follow start to finish instead of a wall of bullets.

### Behaviour

- **`/flagrare:tdd-writer`, narrative over enumeration**: the design-doc template is now a coverage checklist for the author, not a layout for the reader. Architecture, data model, API, rollout, risk, and alternatives sections prompt for prose that carries the *why*; lists and tables are reserved for genuinely parallel data (LOE scale, endpoint roster, test matrix). Verification rigor is unchanged.
- **`/flagrare:open-pr`, matches your repo's house style**: reads your last few merged PRs (not just `PULL_REQUEST_TEMPLATE.md`) to pick up title format, detail level, and tone. Anchors descriptions to behaviour and decisions rather than line numbers or file coordinates, which go stale on the next push.
- **Both skills, shared craft layer**: each opens with a required handoff to `/flagrare:write-docs` plus a self-contained craft section, so they produce readable output whether or not write-docs is separately loaded.

## 1.16.1: 2026-06-04

Skill configs now survive plugin updates. Previously, settings for `/flagrare:standup-report`, `/flagrare:brag-doc`, and `/flagrare:daily-code-review` lived inside the plugin install directory, so every `flagrare:update` wiped them and the setup flow re-ran from scratch.

### Bug Fixes

- **`/flagrare:standup-report`, `/flagrare:brag-doc`, shared config at `~/.claude/skills/flagrare/config.json`**: outside the plugin tree, so it survives updates and reinstalls. Skill-agnostic keys (GitHub login, display name, repo scope, local repo roots, tracker MCP) sit at the top level and are shared between both skills; skill-specific keys nest under `skills.<name>`. A one-time migration runs silently on first invocation after upgrade, existing setup carries over, no re-prompting.
- **`/flagrare:daily-code-review`, team configs at `~/.claude/skills/flagrare/daily-code-review/teams/`**: same shape (one file per team), new persistent location. Legacy team files at the old path are migrated on first run.

## 1.16.0: 2026-06-03

`/flagrare:bug-bash` is a new skill for running a prescribed test plan against a real running system with evidence. Walks every test case the team wrote, then explores beyond it with a five-lens pass. Never claims a bug it didn't itself reproduce.

### Behaviour

- **`/flagrare:bug-bash`, strict pass plus five-lens exploratory**: ingests test cases from Notion (via the Notion MCP), markdown, PR descriptions, or pasted text. Walks every prescribed case in order, capturing evidence per result (screenshots for UI, request/response bodies for backend). After the strict pass, runs five exploratory lenses: viewports, edge inputs, multi-actor flows in isolated browser contexts, codebase-driven concerns, and extra context the user provides (meeting transcripts, Slack threads).
- **`/flagrare:bug-bash`, reproduce-or-skip discipline**: every bug recorded is one the skill reproduced itself. Meeting transcripts, PR comments, and Slack quotes are treated as test targets, never as results. A case that can't be run from this seat is `skip-external`, not `pass`. The line between "I reproduced this" and "someone mentioned this" is what makes the output trustworthy.
- **`/flagrare:bug-bash`, write back to source-of-truth (opt-in)**: lands results in a local markdown audit file by default, then asks via `AskUserQuestion` whether to also update the original Notion test cases, bug database, or wiki, filling Eng QA columns and adding bug entries in the team's own voice. Reads surrounding rows to match tone before composing.
- **`/flagrare:bug-bash`, UI and backend tooling**: UI via Chrome DevTools MCP (preferred for bashing, snapshots, isolated contexts, native network capture) or Playwright MCP. Backend via Postman CLI, curl, or HTTP MCPs. Asks via `AskUserQuestion` when neither browser MCP is connected: install one, or have the user drive the browser while the skill narrates.

## 1.15.0: 2026-06-03

`/flagrare:pr-reviewer` drafts warmer, more conversational inline GitHub comments. The previous abstract "be friendly" rule is replaced by eight concrete cold→friendly example pairs the model can imitate.

### Behaviour

- **`/flagrare:pr-reviewer`, comment voice**: opens with observations rather than instructions, uses first-person hedges when guessing ("I think", "looks like"), uses "we" rather than "you" when the codebase is the subject, and calibrates severity through the opener ("Heads up" for must-fix, "small thing" for nice-to-haves).
- **`/flagrare:pr-reviewer`, Voice and examples sub-section**: new in Step 5, contains a persona framing, eight before-and-after pairs across the severity × finding-type matrix, and a six-bullet patterns list. Replaces the two abstract rules "Sound like a friendly teammate" and "Sound conversational" with concrete examples the model imitates more reliably, following the pattern from boot.dev research catalogued at `docs/research/2026-05-28-boots-ai-tutor-design.md`.

## 1.14.0: 2026-05-28

`/flagrare:tutor` is a new Socratic tutoring mode that switches Claude from doing the work to teaching the user how to do it, via questions instead of answers. User picks scope and persona per call. Closes only on explicit phrase. Optional per-repo learning-path log.

### Behaviour

- **`/flagrare:tutor`, three scope modes**: in-context (against current file/PR/function/error), topic (user names what to learn), or instead-of-implementing (Claude was about to build something; user opts to learn how to build it instead and writes the code themselves).
- **`/flagrare:tutor`, three personas, ascending intensity**: Echo (calm, observational), Cipher (knowing, puzzle-handler), Vex (pushy, leading). Persona affects voice only, same Socratic engine underneath.
- **`/flagrare:tutor`, Socratic guardrails**: refuses to reveal the answer unless the user explicitly asks. Stuck-detection at three consecutive stalls offers a sharper-hint, show-me, or keep-going escape. Reveal mode has a 3-rung scaffolding ladder ending in a local verify-back question.
- **`/flagrare:tutor`, explicit-phrase close only**: exits on "stop tutoring", "end tutor", "exit tutor mode", or similar. No model-side mastery gate.
- **`/flagrare:tutor`, per-repo learning-path log (opt-in)**: on first invocation in a project directory, asks whether to record per-session summaries to `.flagrare/tutor-log.md`. Opt-out is per-repo and silent on subsequent calls. Non-project directories skip logging entirely.
- **`/flagrare:tutor`, explicit-trigger only**: fires only on phrases like "tutor me on X", "tutor mode", "be my tutor", "Socratic me", or "/flagrare:tutor". Does NOT auto-trigger on colloquial "teach me X" or "explain this", those usually mean the user wants a quick answer.

## 1.13.6: 2026-05-28

`/flagrare:work-prep` now reliably hands off to `/flagrare:atdd-plan` after intake completes its full workflow.

### Bug Fixes

- **`/flagrare:work-prep` → `/flagrare:atdd-plan` handoff**: the PostToolUse hook fired when intake's SKILL.md loaded (before the model read it), not when intake's multi-step workflow finished, so the model received contradictory "do intake steps 0-6" and "skip to atdd-plan NOW" directives simultaneously. Replaced hook-based chaining with a `[work-prep]` prefix convention: intake detects the prefix at Step 6 completion and invokes atdd-plan itself.

## 1.13.5: 2026-05-28

`/flagrare:standup-report` Today section now includes pending review requests, open PRs where a teammate explicitly requested the user's review and no review has been submitted yet.

### Behaviour

- **`/flagrare:standup-report`, Today: pending reviews**: a new second tier between carry-overs and the priority queue. Fetches open, non-draft PRs where `review-requested:{LOGIN}` is set and the user hasn't submitted a review yet. Ordered by `updated_at` descending (most recently active first). Each entry names the author ("Daniel's auth service changes") so the user knows who's waiting. Excluded: PRs already reviewed in the window, draft PRs, PRs authored by the user.
- **`/flagrare:standup-report`, Today ordering**: carry-overs → pending review requests → priority queue. Review requests sit between the two because they're explicit external asks, someone is blocked, but carry-overs (work already in motion) take precedence.
- **`/flagrare:standup-report`, For the channel Today block**: example updated to show all three tiers in compact form.

## 1.13.4: 2026-05-28

`/flagrare:standup-report` now generates a two-part report: a Yesterday section covering the last working day, and a Today section that infers what's likely on deck, carry-over threads first (open PRs, draft PRs, local branches not yet PR'd), then priority-ordered assigned tickets from the configured tracker.

### Behaviour

- **`/flagrare:standup-report`, Today section**: new section between Recap and For the channel. Carry-overs (open/draft PRs and unpushed branches still in motion) appear first, ordered by proximity to merge. Assigned tracker tickets in To Do / Backlog / Unstarted state follow, ordered by priority (Urgent → High → Medium → Low → No priority). Items shared between carry-overs and the queue are deduplicated, the carry-over entry wins. Section is omitted entirely when both lists are empty.
- **`/flagrare:standup-report`, For the channel Today block**: the channel section now has a Yesterday sub-block (yesterday bullets unchanged) and a Today sub-block (1-3 lines, hedged as "likely", "continuing", "starting on"). Cap of 3 items, the team needs the headline, not the full queue.
- **`/flagrare:standup-report`, data collection step 8**: new parallel query collects carry-overs from already-fetched GitHub data (no extra API calls for carry-overs) and fetches assigned To Do tickets from the configured tracker MCP.

## 1.13.3: 2026-05-28

`/flagrare:debug-hunt` gains a Pattern Analysis phase before instrumentation: if a working implementation of the same pattern exists elsewhere in the codebase, a side-by-side diff often reveals the root cause without writing a single log line.

### Behaviour

- **`/flagrare:debug-hunt`, Phase 2 (Pattern Analysis)**: new phase inserted between Context & Hypotheses and Instrumentation. Searches for working implementations of the same pattern elsewhere in the codebase, then diffs working vs. broken. If the diff is conclusive, the skill skips directly to Resolution (Phase 5), no instrumentation needed. If inconclusive, it proceeds to Instrumentation (Phase 3) carrying any hypotheses the comparison generated. All subsequent phases renumbered.

## 1.13.2: 2026-05-28

`/flagrare:standup-report` no longer surfaces skill invocations or process steps in its output, and the "For the channel" section now opens with a big-picture line before the bullets.

### Behaviour

- **`/flagrare:standup-report`, channel section**: opens with a one-sentence big-picture framing of the day before the bullet list, so the reader gets the theme before the detail.
- **`/flagrare:standup-report`, output filtering**: skill invocations, slash commands, AI tooling used, and pure process steps (`ran debug-hunt`, `grepped the codebase`, `ran evals`) are now explicitly excluded from all output sections. Engineering outcomes are reported; the methods used to reach them are not.

## 1.13.1: 2026-05-28

Renamed `/flagrare:debug` → `/flagrare:debug-hunt` to avoid collision with Claude Code's built-in `/debug` command.

### Behaviour

- **`/flagrare:debug-hunt`**: same skill, new name. `/debug` is a built-in Claude Code command; `/flagrare:debug-hunt` is now the unambiguous way to invoke the evidence-first debugging workflow.

### Documentation

- **README**: Quality gates entry updated to `/flagrare:debug-hunt`.
- **CHANGELOG**: 1.13.0 entry updated to reflect the canonical skill name.

## 1.13.0: 2026-05-28

A new skill, `/flagrare:debug-hunt`, brings evidence-first debugging into the flagrare workflow. It ports the "Evidence Over Speculation" philosophy from runtime-oriented debugging agents into Claude Code, enforcing a scientific loop that doesn't let you commit to a fix until runtime data confirms the root cause.

### Behaviour

- **`/flagrare:debug-hunt`**: sets an explicit `/goal` at the start (the bug no longer reproduces, root cause confirmed by evidence, all instrumentation removed, codebase clean) and works until every condition holds. Phase 1 offers to invoke `/flagrare:smoke-test` to explore the bug against a live instance before reading any code, useful for UI glitches, wrong API responses, and timing issues that are invisible in static analysis. Phase 2 adds surgical, tagged instrumentation (`[DEBUG-HUNT]` prefix) so cleanup is a grep, not a memory exercise. Phase 3 waits for real log output before proceeding, no guessing from code shape. Phase 4 conditionally invokes `/flagrare:atdd-plan` when the codebase has tests: the fix must be preceded by a failing acceptance test that captures the bug in its pre-fix state, making the regression proof permanent. Phase 5 verifies the fix with instrumentation still in place (so a partial fix doesn't hide under removed logs), then removes all `[DEBUG-HUNT]` lines and confirms the test suite is clean.

### Documentation

- **README**: new entry under the Quality gates section; skill count bumped from twenty-three to twenty-four in the header, install line, and intro paragraph.

## 1.12.2: 2026-05-26

`/flagrare:standup-report` no longer guesses what day of the week it is.

### Bug Fixes

- **`/flagrare:standup-report` time window**: the skill now runs `date '+%A %Y-%m-%d %H:%M'` explicitly instead of inferring the weekday from the date string. Previously, a wrong inference meant the entire report covered the wrong day's activity.
- **Same-day work captured**: the window now extends through the current time (not midnight of the previous day), so commits and PRs landed earlier today appear in the standup.

## 1.12.1: 2026-05-26

`/flagrare:atdd-plan` now produces an actual plan-mode plan instead of a wall of enumerated sections. The old form filled in eight forced subsections (SOLID audit, Clean Code checklist, gap-review-by-category, design-patterns table, implementation-phases table, refactor reminder, etc.) and ended without interaction; modern Claude filled every subsection exhaustively, producing 500+ word plans with no approve/edit/reject UX. The skill now delegates the plan's shape to Claude Code's native plan mode.

### Behaviour

- **`/flagrare:atdd-plan`**: enters plan mode via `EnterPlanMode` at skill start, runs `/flagrare:codebase-explore` to ground the plan in real files, posts a 3-5 sentence synthesis with an `AskUserQuestion` confirmation gate (one button click in the common case), produces a plan-mode plan, and closes with `ExitPlanMode` so the user gets the native approve/edit/reject button UI. Two inclusions are enforced on top of plan mode's default shape: 3-5 ATDD acceptance tests (behavior-first, public-API-only, Testing Trophy shape) and named design patterns with one-line rationale (or explicitly "none needed" when no non-trivial structural decisions exist).
- **Removed from the output** so the model can't fall back into them: SOLID audit, Clean Code checklist, gap review enumerated by seven categories, Design Patterns table, Implementation Phases table, Refactor Pass Reminder. Specific risks anchored in what exploration found stay, listed inline in the prose, not as a separate forced section.

### Documentation

- **README**: `/flagrare:atdd-plan` entry rewritten to drop the no-longer-true "SOLID audit / gap review / structured plan" framing; replaced with the plan-mode + ATDD + named-patterns framing matching the new skill.

## 1.12.0: 2026-05-26

A new skill, `/flagrare:brag-doc`, generates a long-arc, impact-framed retrospective for any time window you pick. It's the journaling and self-review counterpart to `/flagrare:standup-report`, same data sources, inverted output: themed by impact instead of chronological, accomplishment-framed instead of conversational, durable instead of ephemeral.

### Behaviour

- **`/flagrare:brag-doc`**: asks for a window (today, this week, last week, last 2 weeks, this month, last month, or any free-form range like "since 2026-05-01"), collects authored PRs, reviews given, comments, commits, deploys, and linked tickets across GitHub, local git, release automation, and tracker/extra MCPs. Clusters the activity into 3-6 impact themes (not per-PR bullets) and renders a brag-doc-formatted markdown document, headline, themed shipped work leading with outcomes, IC contributions separated from amplification, learnings, open threads, refs. The synthesis enforces a Staff-Engineer voice (lead with what got better and by how much; quantify; own in first-person active voice; name judgment, not just shipping) with a before/after example showing the same five events as bland enumeration vs brag-doc voice.
- **`/flagrare:brag-doc resumancer`**: same synthesis pipeline, different render. Emits a bash code block of ready-to-paste `resumancer` CLI commands (`resumancer impact "..." --branch ... --commit ... --public`), one per theme/unblock/reflection, with command type mapped from theme shape (quantified outcomes → `impact`, shipped capability → `build`, learning → `reflection`, open thread → `goal`).

### Documentation

- **README**: new entry under the Review section; skill count bumped from twenty-two to twenty-three in the header, install line, and intro paragraph.

## 1.11.1: 2026-05-26

`/flagrare:release-check` now insists on annotated tags so `git push --follow-tags` actually pushes them. Lightweight tags (the default for `git tag <name> <sha>` with no `-a`) are silently skipped by `--follow-tags`, which means the tag sits on your machine while the rest of the release looks green. v1.10.0 of this plugin hit exactly that, the lesson now lives in the skill.

### Behaviour

- **`/flagrare:release-check`**: action plan now prescribes `git tag -a vX.Y.Z -m "release vX.Y.Z" <sha>` instead of the lightweight form, and adds `git ls-remote --tags origin | grep vX.Y.Z` as a post-push verification so a silent-skip can't slip past. The anti-patterns list gains an entry explaining why lightweight tags are the trap, so the lesson is searchable from the failure-mode angle too.

## 1.11.0: 2026-05-26

A new skill, `/flagrare:standup-report`, writes your daily standup the way a Staff Engineer would deliver it, impact first, root cause named, judgment calls owned. No more verb-first task lists pretending to be a recap.

### Behaviour

- **`/flagrare:standup-report`**: pulls your authored PRs, reviews given, comments addressed, merges, deploys, and linked tickets across GitHub, local git (configured repo roots), the project's release automation, and any tracker MCP (Linear, Jira, Notion, Asana, Shortcut, Trello). On first install, also asks which additional MCPs to feed narrative context (Slack DMs, calendar). Names work in human terms, *fixed the image cache eviction*, not *merged PR #481*, and resolves "yesterday" as your last working day, so Monday standups cover Friday. Output is a 2-3 sentence impact paragraph, a journal-style recap grouped by thread (not by source), a slack-pasteable bullet list, and a refs footnote with the actual identifiers.
- **Synthesis voice**: the skill includes an explicit before/after example showing the junior-recap-as-todo-list vs the staff-recap-as-system-status framings. Bullets carry impact even when compressed ("Pushed back on Carol's cache-benchmark methodology, workload doesn't match prod"), not the naked "Approved X" / "Reviewed Y" cadence.

### Documentation

- **README**: new entry under the Review section; skill count bumped from twenty-one to twenty-two in the header, install line, and intro paragraph.

## 1.10.0: 2026-05-26

A new skill, `/flagrare:daily-code-review`, reports on your team's open pull requests so you know what to look at before you open GitHub.

### Behaviour

- **`/flagrare:daily-code-review`**: queries GitHub for every open PR across a configured team roster, classifies each by staleness (>24h pod-wide, >12h yours-to-touch) and review state, and renders three sections, stale PRs needing action, items needing your attention (yours to review or yours to merge), and parked drafts. First run prompts for the GitHub org and team members; subsequent runs reuse the saved config under the skill directory. Triggers on phrases like "what should I review", "daily PR check", "show me stale PRs", or a saved pod name.

### Documentation

- **README**: new entry under the Review section; skill count bumped from twenty to twenty-one in the header, install line, and intro paragraph.

## 1.9.3: 2026-05-25

`/flagrare:ux-audit` is now fully autonomous. It launches Chrome with remote debugging, starts the dev server, and begins route enumeration in parallel -- never stops to ask the user for setup help.

### Behaviour

- **`/flagrare:ux-audit`**: launches Chrome with `--remote-debugging-port=9222` itself (kills existing Chrome first if needed). No longer asks the user to run commands in their terminal.
- **`/flagrare:ux-audit`**: starts the dev server itself (`npm run dev` / `pnpm dev`) if not already running, instead of asking the user to do it.
- **`/flagrare:ux-audit`**: begins route enumeration (Step 2) in parallel while waiting for MCP reconnection, so no time is wasted blocking.

## 1.9.2: 2026-05-25

`/flagrare:ux-audit` no longer stalls when Chrome DevTools MCP isn't immediately available. The prerequisite section now walks through a structured A/B/C troubleshooting checklist with exact commands, so the model resolves the issue itself instead of asking the user what to do.

### Behaviour

- **`/flagrare:ux-audit`**: prerequisite check is now a structured checklist. Step A: install the plugin (multiple fallback methods). Step B: connect to Chrome (exact `--remote-debugging-port=9222` command for macOS and Linux). Step C: full restart if needed. Models work through all three before stopping.

## 1.9.1: 2026-05-25

The UX audit now installs its own tooling and keeps the browser visible throughout.

### Behaviour

- **`/flagrare:ux-audit`**: installs `chrome-devtools-mcp` automatically if the tools are missing. No longer asks the user for permission or offers alternatives -- just installs, verifies, and continues.
- **`/flagrare:ux-audit`**: opens a dedicated tab, brings the Chrome window to front on every navigation, and confirms with the user they can see it before proceeding. The user watches the audit happen in real time.

### Documentation

- **README**: ux-audit description updated to mention scope support and auto-install.
- **Skill frontmatter**: description field updated to match.

## 1.9.0: 2026-05-25

`/flagrare:ux-audit` now accepts a scope. Say "UX audit the onboarding flow" and only those routes are walked; omit the scope and the full app is audited as before. The skill also stops pretending the browser requirement and `/goal` are optional -- both are now hard gates that prevent the executing model from shortcutting.

### Behaviour

- **`/flagrare:ux-audit`**: the executing model now calls `/goal` itself as its first action. Previous wording suggested the user do it; models read that as optional and skipped it every time.
- **`/flagrare:ux-audit`**: Chrome DevTools MCP is a hard prerequisite. If unavailable, the skill stops and asks the user to enable it instead of silently falling back to code-level analysis. Playwright MCP remains an acceptable fallback; static analysis is explicitly prohibited.
- **`/flagrare:ux-audit`**: supports scoped audits. Pass a scope ("audit /settings and /profile") and only those routes are walked; the `/goal` text and Todo list adapt to the specified scope. No scope → all routes (unchanged default).

## 1.8.3: 2026-05-25

Skills now explain *why* their tool choices are requirements vs. suggestions, so the executing model stops shortcutting past them.

### Behaviour

- **`/flagrare:intake` Step 2**: direct MCP call is now the documented preferred path when the tool is available in-session. Subagent path remains as fallback for large responses or unavailable MCPs.
- **`/flagrare:intake` Step 4.5 + `/flagrare:atdd-plan` Step 1**: carry a "hard requirement" callout explaining why `/flagrare:codebase-explore` must not be substituted with a generic Explore agent -- the skill encodes a specific methodology and structured output that downstream steps depend on.

### Documentation

- **README**: skill count `eighteen → twenty`, `thirteen more → fifteen more`.

## 1.8.2: 2026-05-25

`/flagrare:update` no longer crashes when the local marketplace cache directory can't be renamed. The script now self-heals: removes the stale directory and re-adds from scratch.

### Bug Fixes

- **`update.sh`**: `marketplace update` failures (EPERM, stale locks) are caught and recovered from automatically instead of aborting the script.

## 1.8.1: 2026-05-25

Parallel subagents now run on Sonnet instead of inheriting the parent model. Same review coverage, materially lower token cost per invocation.

### Behaviour

- **`/flagrare:implementation-review`**: six parallel check agents now spawn with `model: "sonnet"`.
- **`/flagrare:pr-reviewer`**: five review subagents now spawn with `model: "sonnet"`.
- **`/flagrare:five-lens-review`**: five persona subagents now spawn with `model: "sonnet"`.
- **`/flagrare:intake`**: Ticket Reader and Reference Reader subagents now spawn with `model: "sonnet"`.
- **`/flagrare:ticket-creator`**: parallel codebase-explore agents now spawn with `model: "sonnet"`.

## 1.8.0: 2026-05-24

Two new skills land together: one audits the user's app like a first-time user would; the other interrogates a product decision through five expert lenses before you commit to it.

### New

- **`/flagrare:ux-audit`**: drives the running app through every reachable route and every visible affordance via Chrome DevTools MCP, screenshots each state, and ships a severity-ranked findings table at `.ux-audit/FINDINGS.md` with location, why-it's-painful, and a one-line recommended fix. Pretends to be a first-time user, surfaces jargon the team has stopped noticing, mystery glyphs in the nav, dead-end empty states, choice paralysis on dense screens, color-only status signals, tone mismatches between affirming and operational copy, mobile-first violations (Drawer-vs-Dialog, sub-44pt tap targets), and premature alarms fired against fresh entities. Goal-locked via the harness's durable-goal mechanism so it can't exit before coverage is complete. Auto-detects route layouts for SvelteKit, Next.js (App + Pages), Nuxt, Rails, and Django; falls back to asking when the framework isn't recognised. Output is one markdown file + numbered screenshots, drop straight into Slack / Notion / PR review.

- **`/flagrare:five-lens-review`**: spawns five parallel persona subagents, Senior PM, Senior Product Engineer, Senior Product Designer, Senior Design Engineer, and a realistic end user, each examining the same product-direction question through their discipline's lens, then synthesises convergent themes, surfaces disagreements, and produces a single actionable recommendation. Use whenever a user-facing decision has multiple competing constraints (lifecycle behaviour, data-model trade-offs, destructive actions, UX choices that touch retention) and a single-perspective answer would silently lock in the wrong default. Especially valuable mid-implementation when an edge case the spec didn't cover surfaces, that's the exact moment one-perspective reasoning ships the wrong choice. (Skill shipped in 1.7.x but was never wired into README or `install.sh`; from this release it's actually reachable.)

### Documentation

- **README**: skill count `eighteen → twenty`. `/flagrare:ux-audit` added under Quality Gates; `/flagrare:five-lens-review` added under Quality Gates (catching up its 1.7.x debut).
- **`install.sh`**: now echoes `/flagrare:ux-audit` and `/flagrare:five-lens-review` so the post-install summary tells users about every skill they actually got.

## 1.7.1: 2026-05-23

`/flagrare:atdd-plan` now closes with a button-prompt instead of a prose "want me to start?" question, same UX contract intake and work-prep already follow. The turn no longer ends ambiguously after the plan is presented. Also catches up `install.sh` and the README skill count to what shipped in 1.7.0.

### Bug Fixes

- **`/flagrare:atdd-plan`** hand-off: adds Step 9, after the plan is printed, issues an `AskUserQuestion` call with **Start implementation (Recommended)** / **Adjust the plan** / **Stop here**. Was: prose "Want me to start executing Phase 0, or hold for review?" which let the turn end with no answer captured. Anti-patterns now refuse the prose close explicitly.

### Documentation

- **`install.sh`**: now lists `/flagrare:smoke-test` (new in 1.7.0) and `/flagrare:open-pr` (carried over from 1.6.0). Previously these were installed but not echoed.
- **README**: skill count corrected (seventeen → eighteen) to match the eighteen skill directories.

## 1.7.0: 2026-05-23

New skill: `/flagrare:smoke-test`. Validates the feature you just implemented against a running instance, UI, backend, or both. Tests every acceptance criterion plus exploratory edges, fixes every gap or bug found, then captures the working trajectory as a permanent test before declaring done.

### New

- **`/flagrare:smoke-test`**: goal-driven validation pass. Auto-detects domain (UI / backend / full-stack) from the diff. For UI, drives the browser via Playwright MCP (semantic accessibility-tree selectors only) and uses Chrome DevTools MCP for failure diagnosis. For backend, hits the running service through the project's existing test framework. Priority-ordered loop: P0 preconditions → P1 acceptance criteria → P2 cross-cutting (console / network / a11y / keyboard / focus on UI; contract / auth-matrix / error-shape / boundaries / idempotency / observability on backend) → P3 exploratory. Fix-and-retest loop until every scenario passes. Captures successful trajectory as a permanent Playwright spec (UI) or test file (backend), every smoke pass either reveals a bug or leaves a regression test behind, never a throwaway run. Bakes in 2026 best practices including the `403 vs 404` tenant-leak check, observability-driven testing assertions, `retries: 0` policy (flake is a defect), and an under-ten-minute budget.

### Documentation

- **README**: skill count updated (seventeen to eighteen), `/flagrare:smoke-test` description added to Quality Gates, workflow diagram now shows the smoke-test step between figma-matcher and wrap-up.
- **Research catalogs**: `docs/research/2026-05-23-ui-smoke-test-best-practices.md` and `docs/research/2026-05-23-backend-smoke-test-best-practices.md`, the sourced findings the skill is built on (Playwright + Chrome DevTools MCP split, axe + keyboard walk, observability-driven testing, RFC 9457 Problem Details, JWT algorithm-confusion checks).

## 1.6.1: 2026-05-22

`/flagrare:release-check` now creates a GitHub Release after tagging. Previously the skill stopped at pushing the tag, leaving the Releases page empty and `on: release` workflows untriggered.

### Behaviour

- **`/flagrare:release-check`**: adds `gh release create` as an explicit step between pushing tags and verifying publish workflows. The action plan, execution checklist, and anti-patterns all reflect this.

## 1.6.0: 2026-05-22

New skill: `/flagrare:open-pr`. Creates pull requests that follow the repo's PR template with contextualized descriptions instead of file-by-file enumerations.

### New

- **`/flagrare:open-pr`**: reads `.github/PULL_REQUEST_TEMPLATE.md`, fetches linked tickets via any available MCP/CLI (tracker-agnostic), and fills the template with narrative prose. Descriptions explain what changed from both a product and code perspective, testing notes are specific, and checklist items are checked appropriately. Sits between `/flagrare:wrap-up` and `/flagrare:release-check` in the workflow.

### Documentation

- **README**: skill count updated (sixteen to seventeen), open-pr description added to the Review section, workflow diagram updated.

## 1.5.1: 2026-05-22

The work-prep flow no longer ends mid-conversation when a tool-driven prompt would close the loop. Every gate now uses interactive button-prompts, the same UX as plan-mode's accept tool, instead of prose questions the model would narrate and then stop on.

### Bug Fixes

- **`/flagrare:intake`** clarifying questions: now batched into a single `AskUserQuestion` tool call with concrete options per question. Previously the skill narrated questions as prose and the turn ended without your answer being captured.
- **`/flagrare:intake`** standalone completion: ends with a tool-driven next-step prompt, **Proceed to /flagrare:atdd-plan (Recommended)** or **Stop here**. Was: silent context dump with no prompt.
- **`/flagrare:intake`** next-step options pruned: dropped `/flagrare:ticket-creator` and `/flagrare:tdd-writer` from the prompt, those run earlier in different workflows (decomposing specs into tickets, drafting design docs for new multi-week projects), not downstream of a single-ticket intake.
- **`/flagrare:work-prep`** post-plan confirmation: ends with a tool-driven prompt, **Start implementation (Recommended)** / **Adjust the plan** / **Stop here**. Was: prose "say 'go' to start" which let the turn end ambiguously.

## 1.5.0: 2026-05-22

`/flagrare:intake` now knows what's already in the codebase before asking you anything. Clarifying questions reference specific files instead of asking abstract architectural questions.

### Behaviour

- **`/flagrare:intake`**: between brief synthesis and clarifying questions, runs `/flagrare:codebase-explore` to populate a new `## Codebase Findings` section in the brief. The 3-5 questions asked next are now codebase-aware: *"I see `src/billing/quote.ts:84` already handles the discount math, extend it or fork it?"* instead of *"where should the discount logic live?"*. Skips exploration for pre-code projects, docs-only repos, process-only tickets, or when the user asks for a "rough intake".
- **`/flagrare:atdd-plan`**: unchanged. Still always runs its own `/flagrare:codebase-explore` pass, intake's findings in the brief are additive input, not a substitute. Keeps atdd-plan self-sufficient when invoked standalone (without going through intake or work-prep).
- **`/flagrare:work-prep`**: orchestration documentation updated to reflect the new intake order and the deliberate double-exploration design (once in intake to inform questions, once in atdd-plan to anchor the plan).

### Documentation

- **README**: intake, work-prep, and codebase-explore descriptions catch up with the new flow; workflow diagram shows intake's grounding step.

## 1.4.0: 2026-05-22

`/flagrare:ticket-creator` now points at the actual code. Engineers picking up tickets no longer have to re-do the codebase exploration the skill could have done once at draft time.

### Behaviour

- **`/flagrare:ticket-creator`**: before drafting, calls `/flagrare:codebase-explore` to find specific file paths, conventions, and prior attempts. The resulting findings appear in a new optional subsection, `Suspect Code` for bugs, `Existing Patterns` for features, `Prior Work` for spikes, populated with `path/to/file.ts:42`-style references instead of vague gestures at "the relevant area".
- **`/flagrare:ticket-creator`**: after drafting, polishes the Context section via `/flagrare:write-docs`. The Context reads like a senior engineer wrote it after reading the code, not a template filled in from requirements. Mechanical sections (acceptance criteria, environment, metadata) stay untouched.
- **Spec/TDD → backlog flows**: codebase exploration runs in parallel (one `Agent` call per candidate ticket emitted in a single message), so N tickets take roughly the same wall-clock as 1.

### Skip conditions

The new orchestration steps are conditional. Both auto-skip when:
- The current directory isn't a git repo or contains no source files (pre-code projects, docs-only)
- The user asks for a "rough draft" or "skip exploration"
- The ticket is purely process (e.g. `[INFRA] rotate keys`) where exploration adds no value

### Design

- **No external skill dependencies.** flagrare skills are self-contained. The parallel dispatch uses `Agent` tool calls directly, not a wrapping skill from another plugin.

## 1.3.1: 2026-05-22

Fixes the self-migration flow that 1.3.0 promised but didn't fully deliver. The `/flagrare:update` skill now heals any prior state in one run.

### Behaviour

- **`/flagrare:update`**: the skill body is now a curl-shim that fetches the canonical `update.sh` from `main`. Stale skill text can no longer trap users on obsolete update logic.
- **`update.sh`**: uses `claude plugin install` (registers the plugin so `claude plugin update` can pull new versions) rather than `claude plugin enable` alone. Adds an explicit `claude plugin update` step. Scrubs stale `flagrare@<old>` settings entries unconditionally, even when the legacy marketplace was already removed manually. Prunes legacy `~/.claude/plugins/cache/<old-name>` directories.

### Documentation

- **Troubleshooting**: now leads with the heal script. The old advice to remove and re-add the marketplace manually left users in the `enable`-without-`install` half-state that 1.3.1 fixes.
- **`/flagrare:update` description**: previously claimed it just refreshed the marketplace cache. Updated to describe the full self-healing flow.
- **`install.sh`**: was missing `/flagrare:codebase-explore` from its skill list output.

## 1.3.0: 2026-05-22

Plugin installs and updates now self-migrate from older marketplace names. Users on previous versions can run `/flagrare:update` once to land on the new identifier without manual cleanup.

### General

- **Marketplace name**: `personal` → `flagrare-skills`. The name `personal` implied an installer's own collection; the new name describes what the marketplace actually is.

### Behaviour

- **`/flagrare:update`**: detects an existing `personal` marketplace, disables `flagrare@personal`, removes the marketplace, scrubs the stale `enabledPlugins` entry, then re-adds under the new name. No-op when already on `flagrare-skills`.
- **`install.sh` and `update.sh`**: share one migration block via `update.sh`, single source of truth, install delegates to it.

### Bug Fixes

- Migration detection now matches by marketplace name rather than source URL. Previously, local-path installs (e.g. `claude plugin marketplace add ~/Dev/agent-skills`) silently skipped migration because their source string didn't match `Flagrare/agent-skills`.

## 1.2.0 and earlier

Pre-changelog. See `git log` for history.
