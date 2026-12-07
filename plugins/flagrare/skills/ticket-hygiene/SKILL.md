---
name: ticket-hygiene
description: "Match the user's tickets with the real state of their work and fix the gaps. Pairs every open ticket assigned to the user with its PRs (open, draft, merged, closed), works out the stage the work is really at (started, in review, merged, done), and shows each ticket's status next to the one it should have. It also finds what is keeping each piece of work from its next stage: approved PRs that are ready to merge, review comments nobody answered, failing checks, conflicts, reviews that never came, merges waiting on a deploy. Forward moves backed by a PR are applied right away; done, reopened, unassigned and stale tickets are proposed. Also takes one ticket (`PROJ-123`, or `#123` where work is tracked in GitHub issues) or an event (`merged PROJ-123`, `deployed PROJ-123`). Works with Jira, Linear and GitHub issues on a project board, including repos that push straight to their default branch without PRs. /flagrare:wrap-up calls it last, once per ticket the work touched. Use when the user says 'ticket hygiene', 'sync my tickets', 'are my tickets up to date', 'move my tickets', 'fix ticket statuses', 'the PR merged', 'it's deployed', or right after a merge or deploy of their work. Also for a scheduled hygiene run, which only reports."
---

# Ticket hygiene

The board should show what is really happening, and the work should not sit still without anyone noticing. This skill reads the user's tickets and PRs, pairs them, moves each ticket to the status its work is at, and says what is stopping each one from reaching the next stage. It is the place where merges and deploys get reflected, since no other skill runs at those moments.

A status that matches its PR is only half the answer. A ticket in review whose PR was approved yesterday is in the right column and still stuck: it should have merged. The sweep is not done until every open PR has a next step or a clear "waiting on someone else".

**REQUIRED BACKGROUND:** read `<plugin root>/lib/tickets/LIFECYCLE.md` first, the plugin root being two directories above this skill's base directory. It defines the stages, how a stage maps to a real status, and the rules every move follows. This skill does not repeat them.

## Modes

- **Sweep** (no args): every open ticket assigned to the user, plus every ticket the user's recent PRs mention.
- **One ticket** (`PROJ-123`; `#123`, `owner/repo#123` or a bare number where the tracker is GitHub issues): the same checks for that ticket only. `/flagrare:wrap-up` runs this mode last, once per ticket its work touched.
- **Event** (`merged PROJ-123`, `deployed PROJ-123`, `verified PROJ-123`): the user is telling you something happened. Use it as evidence for that ticket, then run the one-ticket checks.
- **Scheduled** (started by `/loop`, a schedule or another agent, or args contain `scheduled`): run the sweep, write nothing, and list the moves for the user.

## Step 1: Load the config and the tracker

Read `~/.claude/skills/flagrare/config.json` (`github_login`, `repo_scope`, and the `tickets` block). Find the tracker MCP or CLI the same way `/flagrare:intake` Step 0 does. With no tracker reachable, say so in one line and stop.

**GitHub issues as the tracker.** When the repo's own instructions (`CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING.md`) say work is tracked in its GitHub issues, or the ticket given is `#123` or a bare number, the tracker is `gh`. An issue's status is the `Status` field of the GitHub Project its repo's issues go on (`gh project field-list`, `gh project item-list`, `gh project item-edit`); find that project once, as "Shared config" in LIFECYCLE.md says. With no project, open and closed are the only statuses, and the only moves are the ones closing and reopening make.

## Step 2: Collect tickets and PRs

Run these in parallel.

**Tickets.** Open tickets assigned to the user, not in a Done-category status.
- Jira: `assignee = currentUser() AND statusCategory != Done ORDER BY updated DESC`
- Linear: assignee is me, state type not `completed` or `canceled`
- GitHub issues: `gh issue list --repo <owner/repo> --assignee @me --state open --json number,title,url,updatedAt --limit 100` for each repo in scope, and each one's `Status` from `gh project item-list <number> --owner <owner> --format json`
- Others: the equivalent filter

**PRs.** The user's PRs in the configured repo scope:

```bash
gh search prs --author "@me" --owner <org from repo_scope> --state open --json number,title,url,isDraft,repository,updatedAt --limit 50
gh search prs --author "@me" --owner <org from repo_scope> --merged-at ">=<14 days ago>" --json number,title,url,repository,closedAt --limit 50
gh search prs --author "@me" --owner <org from repo_scope> --state closed --closed ">=<14 days ago>" --json number,title,url,repository,closedAt --limit 50
```

Get each PR's branch name with `gh pr view <url> --json headRefName,body,mergeCommit`. Closed PRs that also appear in the merged list are merged, not abandoned.

**Default-branch commits**, for repos that push straight to their default branch instead of opening PRs: `git fetch` and `git log origin/<default> --since=<14 days ago> --format='%H %s%n%b'`. Uncommitted work in the session's working tree counts as started.

**Review state**, for every open PR:

```bash
gh pr view <url> --json reviewDecision,mergeable,reviewRequests,reviews,comments,commits,statusCheckRollup
gh api repos/<owner>/<repo>/pulls/<n>/comments   # inline review comments
```

For each PR, note: the review decision, who is still requested, whether checks pass, whether it merges cleanly, and every review, review comment and inline comment from someone else that is newer than the author's last commit or reply. A comment the author has not answered stays unanswered even on an approved PR; an approval can carry a suggestion, and merging past it surprises the reviewer.

**Deploy evidence**, for merged PRs only: did a release or deploy run that holds the merge commit finish? Check the repo's release workflows (`gh run list --commit <merge sha>` or the runs created after the merge), or the deploy tool the user has connected. Record "deployed" only with a finished run or the user's word. "Verified" needs a check in production, or the user saying it works there.

## Step 3: Pair them

A PR belongs to a ticket when the ticket key appears in its branch name, title or body. Use the project keys from the tickets in Step 2 to build the pattern (`\b(PROJ|OPS)-\d+\b`); for GitHub issues the key is `#123` or `owner/repo#123`. In a repo that pushes straight to its default branch, a commit there that names the key (`Closes #123`, `#123`) counts as a merged PR. One ticket can have several PRs and a PR can mention several tickets; keep all the pairs.

Then work out each ticket's stage from its PRs, using "What stage the work is at" in LIFECYCLE.md.

**Epics and parent tickets are out.** Their status follows their children and the team lead usually moves them, so never move one and never flag one as stale. Leave them out of the table.

## Step 4: Decide the action for each ticket

| Situation | Action |
|---|---|
| A PR backs a forward move to `started` or `in_review` | **Apply** |
| All PRs merged, `merged_auto` is true | **Apply** |
| All PRs merged, `merged_auto` is false or unset | **Propose** (the first time, also ask whether to make it automatic, and store the answer) |
| Merged, deployed and verified | **Propose** `done`, quoting the evidence |
| Merged and deployed, not verified | **Flag**: say what check would prove it works |
| Every PR closed without merging | **Propose** `reopened`: back to its earlier status, or the user's choice |
| Ticket is `started` or later, no PR, nothing touched it in 5 working days | **Flag** as stale |
| Ticket is `in_review` or later but has no PR at all | **Flag**: a PR may be missing the key |
| PR with no ticket key | **Flag**: the PR needs a ticket |
| An issue the user is working on or filed is not on the project board the repo's issues go on | **Apply**: add it to the board, at the status of its stage (To Do when nobody has started it) |
| `add_to_active_sprint` is on and a ticket at `started`, `in_review` or `merged` is in no open sprint | **Apply**: add it to the active sprint of `sprint_board` |
| GitHub closed the issue from a `Closes #123` commit or a merged PR | Nothing: the repo closes issues on merge by its own rule, so don't propose reopening it to wait for a check |
| Ticket unassigned but a user's PR references it | **Propose** assigning it to the user |
| Open PR approved, checks green, merges cleanly, no unanswered comment | **Merge**: apply when `merge_approved` is true (re-read every review and comment first), otherwise propose |
| Open PR approved, but a comment is unanswered | **Flag**: quote each one in a line and say it must be answered (or the user says to merge anyway) before it merges |
| Open PR with changes requested, or a reviewer comment newer than the author's last commit or reply | **Flag**: who commented, how many comments, and a one-line read of the main one |
| Open PR with failing checks or merge conflicts | **Flag**: which check, or that it needs a rebase |
| Open PR with no reviewer requested | **Flag**: nobody has been asked to review |
| Open PR with a reviewer requested and no review after 2 working days | **Flag**: waiting on review, and who to nudge |
| Merged, no deploy evidence 2 working days after the merge | **Flag**: waiting on a deploy |
| Ticket already at or past the expected stage, and its PR has nothing holding it back | Nothing |

Map every target stage to a real status with "Picking the real status for a stage" in LIFECYCLE.md, and follow its rules on every move (own tickets only, read before writing, forward only).

## Step 5: Show the table, apply, ask

Show one table, then act. Skip tickets that need nothing. The **Action** column says what happens next: a status move, a merge, comments to answer, a review to chase, a deploy to run. A ticket whose status is right but whose PR is stuck still gets a row.

**Name every ticket by what it does, not by its number.** The user does not know tickets by key. Wherever a ticket appears (the table, the questions, the one-line move notes, the closing line), lead with a short plain description of what the ticket changes, in the product's words ("say when the venue is closed in the test order dialog", "hide another venue's items on the menu page"), with the key as a link after it. The ticket title is the starting point; rewrite it when it reads like code or shorthand. A bare key, or a list of keys like "PROJ-1029 + PROJ-1048", is never enough.

```
| Ticket | PR | Now | Should be | Action |
|---|---|---|---|---|
| [PROJ-123](url) Menu disabled state | [#481](url) open | To Do | Needs Code Review | moved |
| [PROJ-130](url) Payout export | [#490](url) merged Nov 10, deployed | Needs Code Review | Ready to Release | moved |
| [PROJ-131](url) Report email | [#495](url) merged, deployed, checked | Ready to Release | Finished | proposed |
| [PROJ-140](url) Image upload | none, quiet 6 days | In Progress | ? | stale |
| [PROJ-150](url) Order menu width | [#500](url) approved, green, 1 unanswered suggestion | Needs Code Review | Ready to Release | answer the suggestion, then merge |
| [PROJ-151](url) Test order hours | [#501](url) 4 new comments from a reviewer | Needs Code Review | Needs Code Review | answer comments |
```

Apply every **Apply** row (in a scheduled run, mark them "would move" instead). Merge the **Merge** rows that apply (in dependency order, re-reading every review and comment right before each merge, never deleting the branch), and move each merged ticket on with the `merged` rule. Then ask about the **Propose** rows in one `AskUserQuestion` with `multiSelect: true`, one option per move, and apply the ones the user picks. Each option's label is the plain description of the ticket, and its description says the move and why ("finished during this sprint, so it counts here"), with the key at the end. The question names what kind of move it is asking about, never only the keys. **Flag** rows need no answer; they stay in the table.

**Offering a reply to a reviewer.** When a row has an unanswered comment and you draft a reply or ask whether to post one, the message must let the user decide from it alone. Before the draft, give:

1. **Who** said it.
2. **Where**: the PR named in plain words with its link, the file and line, and a link to the comment itself.
3. **What the code there does**, in one plain sentence.
4. **Their words**, verbatim.
5. **What the reply says and why**, in a sentence.

Then the draft, then one yes/no question. A paraphrase of the comment with a draft under it is not enough: the user cannot tell what is being asked about, so they cannot say whether to post. Ask about one reply at a time.

Close with one line: how many moved, how many merged, and how many are waiting on the user (comments to answer, approvals to merge, deploys to run).

## Anti-patterns

- **Don't stop at "the status matches".** A matching status with an approved PR, unanswered comments or a merge waiting on a deploy is still work that has not moved. Field-tested the hard way: a sweep reported "0 moved, 0 waiting on you" while one PR was approved and ready to merge and two others had a day of unanswered reviewer comments. The user: "Ticket hygiene is not about only matching the status, but checking what should be moved but has not moved."

- **Don't move a ticket to done on a merge or a deploy alone.** Done needs proof the change works in production. Field-tested the hard way: two tickets went to Finished right after the user said "Deployed", and the next message was "but did you test/check?".
- **Don't pick a status by its category.** "Ready to Release" sits in the In Progress category in Jira, so a category match puts merged work back in the in-progress column.
- **Don't override a teammate.** A ticket already past the expected stage stays there, even with a status this skill would not have picked.
- **Don't ask about the automatic moves.** A PR opened or a ticket started is not a question. Asking about them is the noise this skill exists to remove.
- **Don't touch anything but assignee, status and sprint.** Comments and descriptions still need the user's OK.
- **Don't write in a scheduled run.** Nobody is there to catch a wrong move.
- **Don't offer a reply without the comment's context.** A draft needs who said what, where (PR, file, line, comment link) and about which code. Field-tested the hard way: a sweep offered a reply to a reviewer's one-line question with only the question and the draft, and the user answered that they had asked for this before and could not decide whether to post it without knowing who said what, where, about what.
- **Don't refer to a ticket by its key alone.** Field-tested the hard way: a sprint question offered "PROJ-1029 + PROJ-1048", "PROJ-1123" and "PROJ-1099" as options, and the user stopped the run: "I don't understand tickets by number. I need context."

## Flow position

```
/flagrare:work-prep    → started      (automatic, through intake)
/flagrare:open-pr      → in_review    (automatic)
[PR merges]            → merged       /flagrare:ticket-hygiene
[deploy + check]       → done         /flagrare:ticket-hygiene (asks)
/flagrare:standup-report flags mismatches and points here
```
