---
name: contextualize
description: "Write so that someone who didn't watch the work understands it on the first read. In the middle of a conversation, 'contextualize me' means 'I don't understand you': it answers at once with what Claude is doing, what its last message meant and where things stand, instead of re-explaining the topic. When the user asks for context, work out which kind they're missing: what this is and why it's in front of them, where it came from, what happened before, why it matters to them, what a word means, or how it works. A request for context is rarely a request for more depth. Before replies that raise something new, ask a question, or report work the user didn't see, it checks every name and label against what the user has actually seen, writes in the reader's order instead of the order things were found, and has a fresh agent read it cold. Use when the user says 'contextualize me', 'contextualize', 'more context', 'I don't follow', 'I have no idea what you're talking about', 'what is this', 'where did this come from', 'why are you telling me this', 'you're being cryptic', 'convoluted', 'explain properly'. Also run it on your own before you switch topic after a finished task, before any question to the user, and before you report work the user didn't watch (subagents, scans, scheduled runs, other sessions, long tool chains)."
---

# Contextualize

> **No em dashes.** Nothing this skill writes may contain an em dash; use a comma, colon or parentheses instead.

When you've been working on something, you can't easily imagine not knowing it. That's the curse of knowledge, and it's a measured bias, not a lapse of effort. In one study, people who tapped a song's rhythm predicted that listeners would name half the songs. The listeners named 3 out of 120. Writing makes it worse. In a conversation, the listener stops you at the first unknown word. In a written reply, they can't, so they hit the gap and stop reading.

So "give me context" isn't one request. This skill is about working out which piece is missing, then writing it the way a person would explain it to a coworker who just walked in. It isn't a template. The right reply might be one sentence or a short story, depending on what the reader lacks.

---

## "Contextualize me" means "I don't understand you"

When the user says it in the middle of a conversation, the problem is you, right now. They mean "I don't understand what you just said, or what you are doing." They don't mean "go back to the topic you were working on and explain it better."

So the answer is about the conversation itself, and it comes at once:

- **What you are doing right now**, in plain words, and why.
- **What your last message meant.** Say again each thing it referred to: which thing "it", "the item" or "the rewrite" was.
- **Where you both are**: what's done, what's in progress, and what comes next.

Answer it inline, in that reply. Don't start a process first (a subagent, a scan, a cold read), because the user is waiting and lost. Don't switch to an older topic either. If the topic itself also needs explaining, do it after they know what's going on, and only if they want it.

**Watch for words that sound like an action on someone else's thing.** "I've rewritten the PR item" was meant as "I rewrote my summary of that pull request for you." The user read it as "I edited someone else's pull request." Name the object exactly: "my explanation of the two pull requests", not "the item".

Field-tested the hard way: the user said "contextualize me" after a confusing message. The agent went back to the code changes it had been discussing and started a cold-read agent on a new explanation of them. The user still didn't know what the agent was doing, and its next message ("I've rewritten the checkout PR item...") read as if it had edited a colleague's pull request.

---

## What people mean by "context"

People mean one of six things, often more than one at a time:

| They're missing | What they'd ask out loud | What answers it |
|---|---|---|
| **Orientation** | "What is this? Why am I seeing it?" | What the thing is, in plain words, and why it reached them now |
| **Where it came from** | "Where did this come from? Who asked?" | How you found it, and who raised it, if anyone did |
| **Background** | "What happened before?" | The earlier events that led here, and what changed since they last saw it |
| **Stakes and the ask** | "Why does this matter to me? What do you want?" | Their link to it, and the decision or action you need |
| **A term** | "What's X?" | What that one name or word refers to |
| **How it works** | "How does that happen?" | The mechanism: one or two causes, not the full chain |

**To tell which piece is missing, look at three things.**

- **The words.**
  - "Where did this come from?" means where it came from.
  - "Why are you telling me?" and "contextualize me" usually mean orientation and stakes.
  - "What's X?" means a term.
  - "How?" means how it works.
- **The moment.**
  - At the first mention of something, they're missing orientation.
  - Coming back to a topic after other work, they're missing background: the goal, and what changed while they were away. People pick a set-aside task back up through a cue tied to its goal, and reorienting takes real effort.
- **Who brought it up.** If you raised the topic and the user never asked about it, assume they need orientation, where it came from and stakes, before anything else. Their silent question is "why am I seeing this at all?", not "how does it work?". To you, the origin feels too obvious to say, and that's the curse of knowledge at work.

**When they ask again, give a different kind of context, not more of the same.** A second "I don't follow" after a mechanism explanation means the mechanism was the wrong piece. Going deeper into it answers a question nobody asked.

Field-tested the hard way: an agent brought up two code changes the user had never heard of. The user asked for context three times. Each time, the agent explained in more depth how the two changes would break checkout. The user still didn't know what the changes were, how the agent had found them, or why it was their business. Each answer gave them more detail instead.

---

## How to write it

These are principles, each with the reason behind it. Use what the situation needs.

- **Start with why it's in front of them.** Say what the thing is, where it came from, and why now, before any detail. A reader can't interrupt a written reply to ask. Clinical handoff formats (SBAR) open by naming the caller and the reason for the call. Journalism's "nut graf" tells readers early why they should care.
- **Write in the reader's order, not the order you found things.** A draft that follows your own steps (I scanned, I found, I checked) reads as an interior monologue. Say how you found it in one line, when the reader needs to know where it came from. Don't build the reply around it.
- **Say why it's theirs, or that it isn't.** Name the link: they built it, they own the screen, someone asked them. If nobody asked, say so. If you can't name the link, think twice before you bring it up.
- **Pick one or two causes.** People want the causes that matter for their next step, not the complete chain. Completeness buries the point.
- **Make it concrete.** Use one real example with real values, told in the order things happen. A list of facts sorted by component leaves the reader to put them in order.
- **Ask for what you need.** Say plainly what you want them to decide or do. Without an explicit ask, the reader has to guess what you're hinting at.
- **When they come back to a topic, restate the goal and what changed.** Don't assume the earlier reply is still in their head. People juggle a couple of other things between returns.

**Sentences.** Follow "Say it plainly" in `/flagrare:write-docs`. The usual problems:

- **Nouns made from verbs**, which hide who did what. Write "Tom's change replaces the price", not "a price overwrite occurs".
- **Stacked nouns**, like "an unpaid paid add-on". Write "an add-on the customer didn't pay for".
- **Abstract verbs that stand in for a mechanism**, like "the two changes disagree". Say what each one does.
- **Your own process words** (sweep, pass, trace, brief, board item), unless the user uses them too.

Keep one fact per sentence, put the actor first, and keep sentences short. A reader working in their second language pays for every extra clause.

---

## Checks before sending

**Names.** List every name in the reply:

- people
- pull request, ticket and issue numbers
- systems, screens and product terms
- acronyms
- labels you made up

For each one, ask whether the user saw it explained in text they actually read. Their own messages count. An earlier reply of yours counts only if it explained the name, not if it just used it. Tool output, subagent reports, files you opened and other sessions don't count, because the user never saw them. The user's own old work doesn't count as remembered either.

Give each name that fails one plain clause, with a link after it: "[the change that saves the price the customer saw (#815)](url)". A link proves a claim, and it never replaces the sentence that says what the thing is.

**The point.** Write one sentence: what happens, to whom, and why it reaches the user now. If you can't, read more before you write. If the point is a guess you haven't checked, the reply says so.

**A cold read.** When the reply carries a decision or will be posted, give a fresh agent only the reply text. Don't fork your own context, because an agent that knows what you know can't see the gaps. Ask it two things:

- What can't it follow?
- What's the point, in two sentences?

Fix what it lists. If its two sentences don't match your point, change the opening. Skip the cold read when the user is waiting on you because they're lost: answer first.

---

## Length

Context costs words. Pay for them by cutting how you found it, caveats and history. Never cut the clause that says what a thing is.

If the user has a reply-length check (for example from `/flagrare:communication-setup`), a reply they asked to have contextualized is a request for depth. Offer to add their word for it ("contextualize") to the check's depth words, so the rewrite isn't trimmed back into the shape that failed.

---

## Make it run every time

A skill that only runs when asked can't fix a habit. Offer to add one rule to the user's reply rules (through `/flagrare:communication-setup`, or in `CLAUDE.md`). Ask first, because those rules speak for the user:

> Before bringing up something new, asking a question or reporting work I didn't watch: say what it is, where it came from and why it's mine before any detail, and explain every name I haven't seen explained.

---

## Settings

Optional: `~/.claude/skills/flagrare/contextualize/reader.md` keeps two lists about the reader:

- **Knows:** their domain's terms, the systems they own, and the people they work with.
- **Doesn't know:** terms they asked about before.

The name check treats terms in "Knows" as explained. Each time the user asks what something means, add the term to "Doesn't know". Without the file, assume the reader knows the vocabulary of their own job, and nothing from this session they didn't read.

---

## Example

This shows the principles at work. It isn't a shape to copy.

A task just finished, and a scan the user never saw had flagged two approved pull requests. The agent's next reply was:

> Next is the two approved billing PRs. If 812 merges after 815, it might undo 815's saved add-on price. Should I trace that in 812's code now?

The user said "contextualize me". The agent went deeper into how it works. That was the wrong piece:

> The risk is checkout failing for cheap add-ons. Two approved billing PRs disagree on which price an add-on keeps at order time:
> - Card minimum: an add-on below the processor's minimum charge, like $0.20, is offered free.
> - 815 (Priya): saves the offered price, so the add-on is stored at $0.
> - 812 (Tom): re-reads today's menu price at order time and overwrites the saved one.
> - The break: Orders sees an unpaid paid add-on and fails the order.
>
> This is still the sweep's reading. Should I trace it in 812's code now?

A version that gives orientation, where it came from and stakes, then one concrete cause:

> Nobody asked you about this. While looking at open pull requests that touch checkout this morning, I found two that could make some orders fail once both are merged. I'm raising it because you built the add-on pricing they both change. Nobody on either PR has noticed yet, and I haven't read the code myself.
>
> - [Save the price the customer saw (#815)](https://example.com/pr/815), by Priya, who owns checkout.
> - [Use today's menu price when the order is placed (#812)](https://example.com/pr/812), by Tom on the menu team.
>
> Here's the case: the app shows a $0.20 add-on as free, because the card processor can't charge less than $0.50. Priya's change saves it at $0. Tom's change then puts the $0.20 back, so checkout rejects the order as unpaid.
>
> Should I read Tom's change to confirm that before either one merges?

If the honest answer to "why is this yours?" had been "it isn't", the reply should have said that in its first lines, and maybe never been sent.

---

## Anti-patterns

- **Going deeper when asked again.** Give a different kind of context instead.
- **Re-explaining the topic when the user doesn't understand you.** "Contextualize me" in the middle of a conversation is about your last message and what you're doing now, not about the subject you were working on.
- **Making the user wait.** A subagent or a scan before the answer leaves a lost user more lost. Answer first.
- **Fixing only the gap the user named.** Re-check all six kinds. Otherwise the next rewrite fixes the mechanism and still has no origin, and the one after gives the origin in new jargon.
- **Not answering the question they asked.** "Where did this come from?" gets the origin in the first sentence.
- **Context only inside a question's options.** The buttons of a multiple-choice prompt aren't context. Put it in the reply, before the question.
- **Evidence instead of explanation.** Tables of file and line numbers, counts and run results. Evidence comes after the story, and only when it changes the decision.
- **A template where a sentence would do.** When only one term was unclear, define the term and stop.

---

## Sources

The research behind this skill is in `docs/research/2026-12-10-what-people-mean-by-context.md`: Miller on how people explain, Clark and Brennan on grounding, the curse of knowledge, memory for interrupted goals, SBAR, the nut graf, and plain-language guidance on nouns made from verbs.

## Cross-references

- `/flagrare:write-docs`, "Say it plainly": the sentence rules.
- `/flagrare:communication-setup`: reply rules and the length check, where the always-on rule and the depth word go.
- `/flagrare:fact-check`: checks claims before you say what's checked and what's a guess.
- `/flagrare:controlled-english`: for text a machine or a translator must parse. This skill is for replies and drafts that people read.
