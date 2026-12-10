---
name: contextualize
description: "Rewrite a message so the reader can act on it without having watched the work. 'Contextualize me' means 'I can't answer or use what you just said': the skill rewrites that last message so it says what the thing is, whose it is, what happens, why the reader would care and what is being asked, with no bare numbers or private labels. Use when the user says 'contextualize me', 'contextualize', 'more context', 'I don't follow', 'I have no idea what you're talking about', 'what is this', 'where did this come from', 'why are you telling me this', 'you're being cryptic', 'convoluted', 'explain properly'. Also run it on your own before you switch topic after a finished task, before any question to the user, and before you report work the user didn't watch (subagents, scans, scheduled runs, other sessions, long tool chains)."
---

# Contextualize

> **No em dashes.** Nothing this skill writes may contain an em dash; use a comma, colon or parentheses instead.

## The test

**Could the reader answer your question, or act on your message, using only what they have seen?**

The reader has seen their own messages and your earlier replies. They have not seen tool output, subagent reports, files you opened or other sessions. They don't remember pull requests by number, and they don't know other people's work.

When a message fails that test, it reads like this to them:

> Should we switch part 8877-FHK from rocket 837483 to 36474845-FHK?

Every word of your message can be true, and the reader still can't answer. They don't know what the things are, whose they are, or why they would care.

## What "contextualize me" asks for

The user is saying: "What are you talking about? I can't answer or use what you just said." Rewrite **your last message** so it passes the test. Do it in that reply, right away.

It is not a request for:

- **More depth.** A longer explanation of how the bug works is still about things they can't place.
- **A status report.** Don't answer with what you are doing or a list of what's done and what's left.
- **A process.** Don't start a subagent or a scan first. They are waiting.

## What the rewrite has to carry

These are the things the reader was missing. Give each one that applies, in plain words, and stop. This is a checklist of gaps, not a layout.

- **What kind of thing this is**, in a few words: a possible bug in another team's work, a question someone asked them, a decision about their own code.
- **Whether anyone asked them.** If nobody did, say "Nobody asked you about this."
- **Who is doing what.** Name the team or person and what they are building, in one sentence.
- **Each thing by owner and by what it does**, with a link. Write "[Priya's PR](url) saves the price the customer saw", not "#815". Numbers and keys only go inside links or parentheses.
- **What happens**, in one or two sentences a person would say out loud. Give the consequence, not the mechanism. Keep the mechanism for when they ask.
- **Why it's in front of them.** Name their link to it and what they could do about it.
- **What is checked and what is a guess.**
- **The question**, with what each answer leads to: "Should I read the code to confirm, or should we skip this one?"

If you can't say why it's in front of them, don't bring it up.

## Example

The message that failed:

> Next is the two approved billing PRs. If 812 merges after 815, it might undo 815's saved add-on price. Should I trace that in 812's code now?

The rewrite the user approved ("YES. FINALLY"):

> The next thing on this morning's scan list is a possible bug in another team's work. Nobody asked you about it.
>
> The payments team is building checkout for paid add-ons. Two of their open PRs look like they clash:
> - [Priya's PR](https://example.com/pr/815) saves the price the customer saw when they added the add-on.
> - [Tom's PR](https://example.com/pr/812) replaces that saved price with today's menu price at checkout.
>
> If both merge, I think some orders with a cheap add-on could fail. Both PRs are approved, and neither one mentions the other.
>
> It's on your list because you built add-on pricing. You could warn them before they merge.
>
> I haven't read the code yet, so this is a guess. Should I read it to confirm, or should we skip this one?

Three rewrites failed before that one, each in a different way:

- **Deeper mechanism.** It explained minimum charges, which price gets stored, and why the payment check fails. The user still didn't know what the PRs were.
- **The origin, in new jargon.** "My PR sweep surfaced it while scanning PRs across the org."
- **A status report.** "I'm not doing anything right now. The reply is done, and I was moving to the next item..."

A different case, to show the shape changes with the gap. The message that failed:

> Should I set retries to 3 with backoff, or keep the dead-letter path?

The rewrite:

> The nightly invoice job sometimes fails when the bank's API is slow. Today a failed invoice is set aside, and someone re-sends it by hand the next morning.
>
> I can make the job try again by itself, up to 3 times, before it sets an invoice aside. Most slow-API failures would then fix themselves.
>
> Should I add that?

When only one word was unclear ("what's tombstoned?"), define the word in a sentence or two and stop.

## Sentences

Follow "Say it plainly" in `/flagrare:write-docs`. The usual problems:

- **Bare identifiers**: numbers, keys and row labels standing alone.
- **Your own process words**: sweep, pass, trace, brief, item, board. Say what the thing is instead. "The item" can mean your summary or someone's pull request, and "I rewrote the PR item" reads as if you edited their pull request.
- **Nouns made from verbs** and **stacked nouns**: "an unpaid paid add-on" becomes "an add-on the customer didn't pay for".
- **Abstract verbs that stand in for what happens**: "the two changes disagree". Say what each one does.

Keep one fact per sentence, put the actor first, and keep sentences short.

## Before you send it, without being asked

Run the test on any message that raises something the user didn't ask about, asks them a question, or reports work they didn't watch. The moment that fails most often is "Next is..." right after a finished task.

List every name, number and label in the message. Each one the user hasn't seen explained gets its plain clause, or goes. The user's own old work doesn't count as remembered.

For a message that will be posted, or that carries a costly decision, a fresh agent can read it cold. Give it only the text the user saw plus your message, and ask what it is being asked and what it can't follow. Don't do this while the user is waiting on a "contextualize me".

## When they ask again

A second "I don't follow" means the rewrite still fails the test. Don't add depth. Check which gap is still open:

| They're missing | What they'd ask out loud |
|---|---|
| What this is, and why they're seeing it | "What is this?" |
| Where it came from | "Where did this come from? Who asked?" |
| What happened before | "What happened?" |
| Why it matters to them, and what you want | "Why should I care?" |
| What a word means | "What's X?" |
| How it works | "How does that happen?" |

Their words usually say which one. Answer that one first.

## Length

Context costs words. Pay for them by cutting how you found it, caveats and history. Never cut the clause that says what a thing is.

If the user has a reply-length check (for example from `/flagrare:communication-setup`), offer to add their word for this ("contextualize") to its depth words, so the rewrite isn't trimmed back into the message that failed.

## Make it run every time

A skill that only runs when asked can't fix a habit. Offer to add one rule to the user's reply rules (through `/flagrare:communication-setup`, or in `CLAUDE.md`). Ask first, because those rules speak for the user:

> Before bringing up something new or asking me a question: say what it is, whose it is, why I'd care and what each answer leads to. No bare numbers.

## Settings

Optional: `~/.claude/skills/flagrare/contextualize/reader.md` keeps two lists about the reader. "Knows" holds their domain's terms, the systems they own and the people they work with. "Doesn't know" holds terms they asked about before. Add a term to "Doesn't know" each time the user asks what something means. Without the file, assume the reader knows the vocabulary of their own job, and nothing from this session they didn't read.

## Sources

The research behind this skill is in `docs/research/2026-12-10-what-people-mean-by-context.md`: how people explain things to each other, grounding in conversation, the curse of knowledge, clinical handoffs (SBAR) and plain-language guidance.

## Cross-references

- `/flagrare:write-docs`, "Say it plainly": the sentence rules.
- `/flagrare:communication-setup`: reply rules and the length check.
- `/flagrare:fact-check`: checks claims before you say what's checked and what's a guess.
