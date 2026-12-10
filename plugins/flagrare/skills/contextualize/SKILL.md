---
name: contextualize
description: "Make a reply understandable to someone who didn't watch the work. Before a reply that brings up something new, asks the user a question, or reports work they didn't see, it lists every name, number, system and label in the reply and keeps only those the user already saw explained; everything else gets one plain clause and a link. It opens with what the thing is, how it was found, who asked and why it's the user's. The point comes as a short story in time order with one real example, in plain sentences, and a fresh agent reads it cold before it goes out. Also rewrites a reply from zero on demand. Use when the user says 'contextualize me', 'contextualize', 'I don't follow', 'I have no idea what you're talking about', 'what are you talking about', 'what is X', 'you're being cryptic', 'convoluted', 'explain properly', 'start from zero'. Also run it on your own before you switch topic after a finished task, before any question to the user, and before you report work the user didn't watch (subagents, scans, scheduled runs, other sessions, long tool chains)."
---

# Contextualize

> **No em dashes.** Nothing this skill writes may contain an em dash; use a comma, colon or parentheses instead.

The user can't see what you saw. They didn't read the tool output, the subagent report, the scan or the code. A reply that leans on any of that reads as noise to them, even when every word in it is true. This skill turns a reply into one that a person who joined the conversation a minute ago can follow on the first read.

The rules for this already exist in most setups ("give context", "no bare ticket numbers", "say it plainly") and still fail, because a rule is easy to agree with and skip. So this skill is a procedure with checks: a list you build, a story you write in a fixed order, and a cold read by someone without your context.

---

## When to run it

**On demand.** The user says one of the phrases above. Rewrite the reply they point at (by default, your last one) from zero. A longer version of the same reply is not a rewrite.

**"Contextualize me" asks for the story around the thing, not more detail about it.** The user wants to know what it is, where it came from, how you found it, who is involved, and why it is in front of them at all, told as if they had never heard of it. All of that comes before any detail about the problem. A deeper explanation of the mechanism is the wrong answer, however clear it is. Field-tested the hard way: asked to contextualize three times, an agent explained the bug in more depth each time (which price gets saved, why the payment fails). The user still had no idea what the thing was or why they were looking at it.

**On your own,** before you send a reply that:

- **Brings up something new**: a topic the user didn't raise. The worst case is "Next is..." right after a finished task, which drops the user into the middle of something they never heard of.
- **Asks the user a question or a decision**, including "should I post this?".
- **Reports work the user didn't watch**: subagent results, a scan, a scheduled run, another session, or a long chain of tool calls.

**Drafts for other people** (PR replies, chat messages, ticket comments) get the same check. The reader is whoever gets the message.

A reply about something the user raised themselves, where every name is already explained, needs none of this. Don't pad it.

---

## Step 1: List what the reader can't know

List every name in the reply:

- people
- pull request, ticket and issue numbers
- services, screens, files and product terms
- acronyms
- labels you made up: row numbers, "option B", "the second case"
- words for your own process: sweep, pass, scan, run, brief, trace, fixture, board item

For each one, ask: **did the user see it explained, in text they read?**

- **Counts:** the user's own messages, and earlier replies of yours that explained it in plain words.
- **Doesn't count:** an earlier reply that only mentioned it, and anything the user never read (tool output, subagent reports, files you opened, other sessions).
- **The user's own work doesn't count as remembered.** Their own pull request, doc or decision from last week still gets its clause. Writing something is not recalling it.

Every name that fails gets fixed in Step 3. Words for your own process get deleted, unless the user uses them too.

---

## Step 2: Write the one point

Write one sentence: what happens, to whom, and why it reaches the user now.

If you can't write that sentence, you don't understand the thing well enough yet. Read more before you write. If the point is a guess (a scan's reading, an agent's claim you haven't checked), the sentence says so.

---

## Step 3: Write it in this order

Answer-first only works once the reader knows the subject. When the subject is new to them, line one names it and says why they are hearing about it. The answer comes right after.

1. **What this is, how you found it, and why it's theirs.** Two or three sentences, before anything else:
   - **What it is**, named in plain words.
   - **How you found it, and who asked.** Say what you were doing, in the user's words, not your tool's: "While looking at open pull requests that touch checkout, I found...". When nobody asked, say "Nobody asked you about this."
   - **Why it reaches the user**: what links it to them (they built the code it changes, they own the screen, they review there). If it isn't theirs, say that here, not at the end.

   Then the point. If you can't say why it's theirs, don't bring it up.
2. **What's involved.** Each name from Step 1, plain description first, identifier after it, linked: "[the change that saves the price the customer saw (#815)](url)". People get their role, or how they relate to the user: "Priya, who owns checkout". Use one line each. Skip this part when the opener already covered the one or two things named.
3. **How it works or breaks, in time order.** A numbered story with one real example and real values: who does what, what the system does next, where it goes wrong, and what a person sees. Use one fact per step. Don't write a list of facts sorted by component, because that leaves the reader to put them in order.
4. **What's checked and what's a guess.** One line, only when something isn't checked.
5. **What you need.** One question. Say what each answer leads to when that isn't obvious.

A link proves a claim. It never replaces the sentence that says what the thing is.

---

## Step 4: Say each sentence plainly

Follow "Say it plainly" in `/flagrare:write-docs`. These are the patterns that most often make a reply convoluted:

| Pattern | Example | Plain |
|---|---|---|
| Stacked nouns | "an unpaid paid add-on", "the saved add-on price" | "an add-on the customer didn't pay for" |
| Abstract verbs standing in for a mechanism | "the two PRs disagree", "it might undo it" | say what each one does to the data |
| A label that only makes sense after the sentence | "**Card minimum:** an add-on below..." | start with the sentence; drop the label |
| Tacked-on clauses | "14 days, down from 30" | "14 days (it was 30)" |
| Words for your own process | "the sweep's reading of the code" | "the scan's guess, which I haven't checked" |

Use one fact per sentence. Keep each sentence under about 20 words and put the subject first.

---

## Step 5: Read it cold

Read the reply as someone who has only this reply and the user's own messages. Could they explain the point to a coworker in two sentences? If not, fix it.

**Use a fresh agent for the read** when the reply carries a decision, will be posted, or the user already said once that they didn't follow. Give the agent only the reply text. Don't fork your own context, because an agent that knows what you know can't spot what's missing. Ask it to do two things:

- list every word, name or step it can't follow;
- explain the point back in two sentences.

Fix everything it lists. If its two sentences don't match your Step 2 sentence, the reply says something else; rewrite the opener.

---

## Length

Context costs words. To keep a reply short, cut how you found it, caveats and history. Never cut the clause that says what a thing is.

If the user has a reply-length check (for example from `/flagrare:communication-setup`), a reply they asked to have contextualized is a request for depth. Offer to add their word for it ("contextualize") to the check's depth words, so the rewrite isn't trimmed back into the old shape.

---

## Make it run every time

A skill that only runs when asked can't fix a habit. To make Step 1 run on every reply, offer to add one rule to the user's reply rules (with `/flagrare:communication-setup`, or in their `CLAUDE.md`). Ask first, because the rules speak for the user:

> Before bringing up something new, asking a question or reporting work I didn't watch: every name, number and label in the reply is either something I saw explained, or gets one plain clause and a link.

---

## Settings

Optional: `~/.claude/skills/flagrare/contextualize/reader.md` notes what the reader already knows, in two lists.

- **Knows:** their domain's terms, the systems they own, the people they work with.
- **Doesn't know:** terms they asked about before.

Step 1 treats terms in "Knows" as explained. Each time the user asks what something means, add the term to "Doesn't know".

Without the file, assume the reader knows the vocabulary of their own job, and nothing from this session that they didn't read.

---

## Example

A task just finished. A PR scan, which the user never saw, flagged two approved pull requests. The first reply:

> Next is the two approved billing PRs. If 812 merges after 815, it might undo 815's saved add-on price. Should I trace that in 812's code now?

The user says "contextualize me". This rewrite still fails. It has no origin, bare numbers, facts sorted by component, process words, and stacked nouns:

> The risk is checkout failing for cheap add-ons. Two approved billing PRs disagree on which price an add-on keeps at order time:
> - Card minimum: an add-on priced below the processor's minimum charge, like $0.20, is offered free. Menu already does this.
> - 815 (Priya): saves the offered price, so the add-on is stored at $0.
> - 812 (Tom): re-reads today's menu price at order time and overwrites the saved one.
> - The break: the app didn't charge for it, so Orders sees an unpaid paid add-on and fails the order.
>
> This is still the sweep's reading of the code. Should I trace it in 812's code now?

After Steps 1 to 5:

> Nobody asked you about this. While looking at open pull requests that touch checkout this morning, I found two that could make some orders fail once both are merged. I'm raising it because you built the add-on pricing they both change. Nobody on either PR has noticed yet, and I haven't read the code myself.
>
> **What's involved**
> - [Save the price the customer saw (#815)](https://example.com/pr/815), by Priya, who owns checkout.
> - [Use today's menu price when the order is placed (#812)](https://example.com/pr/812), by Tom on the menu team.
>
> **How it breaks**
> 1. A café sells extra cheese for $0.20.
> 2. The card processor can't charge less than $0.50, so the app shows the cheese as free.
> 3. A customer orders it and pays nothing for it.
> 4. Priya's change saves the cheese at $0, the price the customer saw.
> 5. Tom's change then replaces that with today's menu price, $0.20.
> 6. The order now holds $0.20 the customer never paid, and checkout rejects it.
>
> Should I read Tom's change to confirm step 5 before either one merges?

---

## Anti-patterns

- **More words, same gaps.** A longer copy of the reply that failed. Start again from what the thing is and why now.
- **Fixing only what the user complained about.** Each "I don't follow" gets the full Steps 1 to 5, not a patch for the one gap they named. Otherwise the second rewrite fixes the mechanism and still has no origin, and the third gives the origin in new jargon ("my sweep", "the board").
- **Not answering the question asked.** "Where did this come from?" gets the origin in the first sentence, in plain words. It doesn't get the mechanism again.
- **The real answer at the end.** A rewrite that ends with "it isn't yours, so I'd drop it" means the item should never have been raised, or should have opened with that.
- **Context only inside the question's options.** The buttons of a multiple-choice prompt are not context. The context goes in the reply, before the question.
- **A link instead of a sentence.** The reader has to open it to learn what you are talking about, and most won't.
- **Evidence instead of a story.** Tables of file and line numbers, counts and run results. Evidence comes after the story, and only when it changes the decision.
- **History instead of context.** The reader needs what it is, why now and what happens. They don't need how you found it.
- **"The user wrote it" taken as "the user remembers it".** Their own work still gets its clause.

---

## Cross-references

- `/flagrare:write-docs`, "Say it plainly": the sentence rules Step 4 points at.
- `/flagrare:communication-setup`: the reply rules and the length check, where the always-on rule and the depth word go.
- `/flagrare:fact-check`: checks the claims, before Step 3's "what's checked and what's a guess" line.
- `/flagrare:controlled-english`: for text a machine or translator must parse. This skill is for replies and drafts that people read.
