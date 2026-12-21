---
name: fractal-docs
description: "Write a long technical document in a closed loop that grows it in levels: one sentence, one paragraph, one page, the full document. Every level is a complete document, and each pass only adds detail. Before any drafting, a separate agent writes the questions a reader must be able to answer, with their answers, from the source. After each level a gate of four checks runs (names exist, a fresh reader answers the questions from the document alone, nothing in the level before was lost, every claim holds against the source), and the writer fixes only what the gate named. Nobody is asked anything until the finished document is presented, together with what never passed. Use when the user says 'fractal docs', 'fractal writing', 'write this doc in levels', 'grow the doc', 'closed-loop doc', 'write the doc and gate it', or asks for a design doc, architecture doc, guide or long README written without check-ins. Do not use for a document that fits on one page, or for editing an existing document."
---

# Fractal docs

> **No em dashes.** Nothing this skill writes may contain an em dash; use a comma, colon or parentheses instead.

A long document written in one pass tends to lose its thread, and a document written section by section tends to come out as parts that don't fit. This skill does neither. It writes the whole document very small, checks it, and then grows it, so that there is a complete, checked document at every step.

The loop is closed. From the request to the finished document, nobody is asked anything. The user's request is the plan, and the gate does the checking.

## When to use it, and when not

Use it for a document longer than a page that has a source of truth to check against: a codebase, a spec, a set of tickets, research notes.

| The situation | Use |
|---|---|
| A long doc, written unattended, checked against a source | this skill |
| A doc that fits on one page | `/flagrare:write-docs` directly. The loop has no measured benefit on short documents. |
| A draft that already exists and needs repair | `/flagrare:editorial-pass` |
| A technical design document with its own required sections | `/flagrare:tdd-writer` for the sections, and this loop to grow them |

This skill decides the **order of work and the checks**. `/flagrare:write-docs` decides how the sentences read. The writer follows both.

The loop costs much more than one pass: expect 15 to 25 helper agents for a three-page document, and never fewer than 13. Say so when the user has not asked for it by name.

## Words this skill uses

- **Source:** the material the document must be true to (code, specs, tickets, notes).
- **Level:** one complete version of the document at one size.
- **Parent:** the level before the current one.
- **Gate:** the checks a level must pass before it is expanded.
- **Answer key:** the reader's questions with their correct answers, written from the source before drafting.
- **Fresh reader:** an agent that is given only the document, and nothing about how it was written.

## Before the first level

### 1. Fix the brief from the request

Write down, from the request and the source alone: who reads the document, what they need to do after reading it, what kind of document it is, and the size of each level in words (see the table below). If the request leaves one of these open, choose the most likely answer and record it as an assumption. Do not ask.

### 2. Start the facts sheet and the answer key at the same time

**The facts sheet** is the writer's own. Read the source and note the facts the document will probably need, each with where it comes from (file and line, section, ticket).

- When the source's prose and its code disagree, the code wins. Record the conflict.
- A summary that no single line states ("no function here takes a lock") is a derived fact. Mark it as derived and list the lines it rests on.
- The sheet grows. When a level needs a fact that is missing, go back to the source, add the fact with its source line, and continue.
- A fact the document needs that the source does not hold goes on a **gaps** list. It is never invented, and nobody is asked for it mid-loop. The document may state a gap in plain words ("the source does not say which process applies the change").

**The answer key** is written by a separate agent that gets the brief (with the level sizes) and the source, and never the facts sheet. It writes 5 to 10 questions that the brief's reader must be able to answer from the finished document. For each one it writes the correct answer, taken from the code and not from comments or notes about the code, and where the source says so. It marks the smallest level that should answer each question: one or two for the paragraph, the rest split between the page and the full document. A question marked for the paragraph must have an answer that fits in one sentence. A question whose answer is a list or needs a paragraph belongs to the page or later.

It saves two files: the key, and the questions alone. **The writer opens neither.** The key is written by a different context, before drafting, so that the writer cannot shape the questions to fit the draft or the draft to fit the questions.

## The levels

| Level | Size | What it is |
|---|---|---|
| 1 | one sentence, up to 40 words | What the thing is, for whom, and the one point the reader must leave with |
| 2 | one paragraph, up to 150 words | The whole document as a paragraph: each main claim in a sentence, with its reason where there is one |
| 3 | one page, up to 500 words | Every section present, each as a short paragraph |
| 4 | the full document | The target length from the brief |

Rules for every level:

- **Each level is a whole document.** A reader could stop at it and have a true, smaller version of everything. It is never an outline, a list of headings or a promise of what later sections will say.
- **Every sentence is a claim that could be false.** "This section covers authentication" is a label. "Requests are signed with a key that rotates every 24 hours" is a claim.
- **Which point matters most is the writer's call,** made from the brief. No source states it, so no check asks for its source.
- **Expansion adds detail and new claims under the parent. It never contradicts the parent.** A level may say things its parent had no room for. It may not say something that makes the parent false.
- **One writer expands the whole level with the whole parent in view.** Never expand sections in parallel or in separate contexts.
- **Expand the vaguest part first,** so that no section ends up far more detailed than its neighbors.
- **Sizes are targets, not quotas.** A level may come out shorter, and a fix may take it up to a quarter over. When a level would only restate its parent in more words, stop: the parent is the finished document.
- **Scale the ladder.** A two-page document stops at level 3. A very long one may add a level between 3 and 4. Never use more than five levels.
- **Content that has no smaller version** (a reference table, a full list of options, a code sample) enters at the first level where it fits whole.
- **Links and diagrams enter at the page.** From level 3 on, link each existing thing at its first mention and draw a flow that has more than three steps, as `/flagrare:write-docs` asks.
- **Keep every level** as its own file. The earlier levels are what the checks compare against, and the paragraph usually becomes the document's opening.

## The gate

The sentence and the paragraph are written one after the other and gated together, as the paragraph. The page and the full document each get their own gate. So a four-level document has three gates. The sentence is checked as the paragraph's parent, in check 3.

Each gate runs all of its checks, collects every failure, and hands the writer one list.

### Check 1: names exist

Every file path, command, function, flag and URL in the level exists in the source. Links resolve. Code samples run when they can be run. This is a search, with no judgment in it, so the writer runs it directly. It catches invented names and typos, and nothing else.

### Check 2: a fresh reader answers the questions

A fresh reader gets **only the level** and the questions marked for this level or a smaller one. For each question it answers from the document alone and quotes the sentence it answered from, or says "the document doesn't say". A separate grader gets those answers and the answer key, and marks each one correct, wrong or missing. The reader saves its answers to a file that only the grader opens. The grader returns to the writer, for each pass, the question's number and the sentences the reader quoted. For each failure it returns the number and what the document fails to say or says wrongly, as a statement about the document ("the document does not say what happens to a change when the lock is held"). It returns neither the question's text nor the key's answer.

A wrong answer is worse than a missing one: it means the document says something false, or says it in a way that misleads.

### Check 3: nothing lost from the parent

A fresh agent gets the level and its parent. It lists every claim in the parent that the level drops or contradicts, quoting both sentences. New claims in the level are not failures.

### Check 4: every claim holds against the source

A fresh agent gets the level, the gaps list and the source, and not the facts sheet. It checks each claim against the source itself and lists the ones the source contradicts or does not support, with the sentence and what the source says. It looks hardest at sentences with "only", "every", "each", "never" and "always", which is where most false claims hide.

This check runs at every gate. A fresh reader answers correctly from a false sentence, so check 2 cannot catch a false claim, and most claims enter the document at the page.

It reads the source and not the facts sheet because the sheet is the writer's own reading. A check against the sheet only proves the writer copied their notes correctly. In the first trial of this method, two errors copied from a repository's own notes passed a check against the sheet and were caught only by a context that had read the code.

### What the gate returns

A list of failed items, each with the sentence it is about and what is wrong with it. Never a score, and never "improve clarity".

### Who runs the gate

Checks 2, 3 and 4 are never run by the context that wrote the level. A writer asked to critique its own draft finds little and can make the draft worse. If the environment cannot start a separate agent, do each check as literally as possible (answer each question by quoting the sentence that answers it; open the source for each claim) and say in the final report that the gate was not independent.

## Fixing what the gate found

- **Fix only the named items, all in one round.** Leave every sentence that passed as it is. Rewriting a whole level to fix three sentences is how content gets lost.
- **A fix may also shorten or merge a sentence that no reader quoted,** as long as its claim is still there. Otherwise every fix adds words and the level only grows.
- **A checker's side note is not a failure.** When a checker says a sentence is true under one reading and false under another, reword it so only the true reading is possible. Leave other notes alone.
- **Then re-run only what the fix touched:** the questions that failed, checks 1 and 4 on the new and changed sentences, and check 3 only if a sentence it flagged changed. A question that passed stays passed while the sentence the reader quoted for it is unchanged. Graders vary from run to run, and re-running everything spends the rounds on that variance.
- **Two fix rounds per gate.** After that:
  - **A claim the source contradicts** is cut or corrected. It never goes forward.
  - **A question the reader still can't answer,** or a claim the parent check still flags: keep the level, record the item as open, and go on to the next level.
- **When a level shows its parent was wrong,** correct that sentence in every earlier level as well, in the same round, and note it in the log. The levels must never disagree with each other. This is a patch to one sentence per level. The patched file is the level from then on, it keeps its gate result, and it needs no new gate.
- **The loop always ends with the last level written.** It is presented with its open items. There is no state in which the loop has nothing to present.

## What the user gets

Only at the end, and all at once:

1. **The finished document.**
2. **The gate's result on it:** which questions the fresh reader answered correctly, and what the source check found.
3. **What never passed:** open items, each with the sentence and the reason.
4. **Gaps:** facts the document needed that the source did not hold.
5. **Assumptions** made from the brief.
6. **The count:** levels written, fix rounds used, helper agents started, and whether the gate was independent.

Say plainly when the document is not good enough to use. A list of open items is a complete, honest result. A document presented as finished with failures hidden is not.

## Checking that the loop earned its cost

No published study compares this loop with a single pass on technical documents. So when the user asks whether it helped, or the first time the skill is used on a new kind of document, run a comparison **after the loop has ended**:

1. A separate agent gets the same brief and the same source, and writes the document in one pass. It never sees the facts sheet, the levels or the answer key.
2. Both documents go through the same final checks: the fresh reader with all the questions, the grader, and check 4.
3. Report both results side by side, with the number of helper agents each one took. If the one-pass document does as well, say so.

Never start the comparison while the loop is running. Its grader's report names the questions, and a writer who has seen them is no longer being tested.

## Anti-patterns

| What it looks like | Why it fails |
|---|---|
| Level 3 is a list of headings with one line under each | That is an outline. The reader can't stop there, and the gate has nothing to check. |
| Each section is expanded by its own agent | The parts come out disjoint: repeated definitions, sections that contradict each other. |
| The writer reviews its own level and reports it clean | Self-review misses the writer's own errors. Only a context without the writer's knowledge sees what the page fails to say. |
| The writer reads the questions "to know what to cover" | The draft is then written to the test, and the test stops measuring the document. |
| Claims are checked against the writer's notes | An error in the notes passes every time. Check against the source. |
| The gate says "tighten the prose in section 2" | The writer can't act on it. Name the sentence and what is wrong. |
| A level is rewritten in full to fix two items | Sentences that passed get changed or dropped without anyone checking them again. |
| The whole gate is re-run after a two-word fix | A new grader reads the same sentence differently, and the rounds go to the graders' variance. |
| The loop stops to ask the user about a missing fact | The loop is closed. Record the gap and present it at the end. |
| A level is padded to reach its size | Restating the parent in more words adds reading and no information. |
| A lower level is corrected while its parent still says the old thing | The opening of the document then contradicts its body. |

## Cross-references

- `/flagrare:write-docs`: how the sentences read. The writer follows it at every level.
- `/flagrare:fact-check`: the same idea as the source check, for claims outside documents.
- `/flagrare:evals`: how to build and validate graders, when the answer key and its grader are kept as a reusable suite.
- `/flagrare:editorial-pass`: repair of a finished draft, including one this loop produced.
- `/flagrare:controlled-english`: run on the final document when it has readers in a second language.

## Why it is built this way

The research behind each choice is in [`docs/research/2026-12-18-writing-docs-by-expansion.md`](../../../../docs/research/2026-12-18-writing-docs-by-expansion.md). In short:

- Planning before writing improves long documents, and a plan with several levels beats a flat one.
- Review helps when it comes from outside the writer and names what failed and where. A model's free-form critique of its own text does not help and can lower quality.
- Long chains of edits lose content, so fix rounds are few and touch only what failed.
- Sections written apart from each other come out disjoint, so one writer always sees the whole.
- Nobody has published a comparison of this loop with a single pass on technical documents. The comparison step exists because the bet is still a bet.

The first version of the gate had five checks, re-ran all of them after every fix, and checked claims against the writer's notes. On a three-page document it started about 85 helper agents and no level passed every check, because a check for padding kept failing the sentences that answered the reader's questions. The part that paid for itself was the answer key written from the code by a separate context. The second version dropped the padding check and stopped re-running everything: 23 helper agents and half the time for the same document. It checked claims against the source only at the paragraph and at the end, and six false sentences entered at the page and were copied forward. So check 4 now runs at every gate.
