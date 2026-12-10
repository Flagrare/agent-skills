# Research: what people mean when they ask for more context

- **Slug:** `2026-12-10-what-people-mean-by-context`
- **Date:** 2026-12-10
- **Status:** complete
- **Triggered by:** An agent raised two code changes that the user had never heard of. The user asked for context three times, and each answer went deeper into the mechanism. What the user wanted was what the thing was, where it came from and why it was theirs. The user then asked for research on what people mean by "context" instead of a fixed template.
- **Informed:** [`/flagrare:contextualize`](../../plugins/flagrare/skills/contextualize/SKILL.md)

## Question

When someone at work says "give me more context", "contextualize me" or "I don't follow", what are they asking for? What is usually missing from the explainer's message, and how can the explainer tell which kind of context the person needs?

## Sources

### [Explanation in artificial intelligence: insights from the social sciences](https://arxiv.org/abs/1706.07269)
- **Authors / Org:** Tim Miller
- **Type:** academic paper (survey)
- **Published:** 2019 (Artificial Intelligence journal; arXiv 2017)
- **Accessed:** 2026-12-10
- **Relevance:** high
- **What this contributed:** Explanations are contrastive, selected and social. People ask about events that are unexpected from their own point of view, and the contrast they have in mind usually goes unsaid. They want one or two chosen causes, not the full causal chain. This supports reading a repeated request as a different question, not a request for depth, and the "pick one or two causes" principle.
- **Quoted:**
  > "relative to the explainer's beliefs about the explainee's beliefs"

### [Grounding in Communication](https://web.stanford.edu/~clark/1990s/)
- **Authors / Org:** Herbert H. Clark, Susan E. Brennan
- **Type:** academic paper (book chapter)
- **Published:** 1991
- **Accessed:** 2026-12-10
- **Relevance:** high
- **What this contributed:** Common ground is mutual knowledge, beliefs and assumptions. Understanding only needs to reach "a criterion sufficient for current purposes". Written media lack copresence and simultaneity, so the reader can't interrupt, which makes grounding cost more. This is the reason context has to come first in a written reply. The chapter also quotes Grice's Quantity maxim.

### The Curse of Knowledge (Harvard Business Review)
- **Authors / Org:** Chip Heath, Dan Heath
- **Type:** magazine article
- **Published:** 2006
- **Accessed:** 2026-12-10 (from a reprint PDF; secondary source for Newton's 1990 study)
- **Relevance:** high
- **What this contributed:** In Newton's tapping study, tappers predicted that listeners would name 50% of the songs. Listeners named 3 of 120. Concrete language and stories are the fix. This supports the skill's opening, and the concrete example principle.
- **Quoted:**
  > "We can't readily re-create their state of mind."

### [The Curse of Knowledge in Economic Settings](https://www.cmu.edu/dietrich/sds/docs/loewenstein/CurseknowledgeEconSet.pdf)
- **Authors / Org:** Colin Camerer, George Loewenstein, Martin Weber
- **Type:** academic paper (Journal of Political Economy)
- **Published:** 1989
- **Accessed:** 2026-12-10
- **Relevance:** medium
- **What this contributed:** Better-informed people can't ignore their private information, even when it pays to do so. This shows the bias is measured, not a lapse of effort, so the skill relies on checks (name list, cold read) instead of good intentions.

### [Memory for goals: an activation-based model](https://www.interruptions.net/literature/Altmann-CogSci02.pdf)
- **Authors / Org:** Erik M. Altmann, J. Gregory Trafton
- **Type:** academic paper
- **Published:** 2002
- **Accessed:** 2026-12-10
- **Relevance:** medium
- **What this contributed:** A suspended goal comes back to mind only through a cue linked to it. This supports restating the goal and what changed when the user returns to a topic.

### [No task left behind? Examining the nature of fragmented work](https://www.interruptions.net/literature/Mark-CHI05-p321-mark.pdf)
- **Authors / Org:** Gloria Mark, Víctor M. González, Justin Harris
- **Type:** academic paper (CHI 2005)
- **Published:** 2005
- **Accessed:** 2026-12-10
- **Relevance:** medium
- **What this contributed:** Returning to interrupted work carries a cost to reorient. People worked on about 2.26 other things before going back. This supports treating "background" as its own kind of context, the one needed on return.

### [SBAR Implementation and Training Guide](https://www.england.nhs.uk/improvement-hub/wp-content/uploads/sites/44/2017/11/SBAR-Implementation-and-Training-Guide.pdf)
- **Authors / Org:** NHS England (NHS Improvement)
- **Type:** practitioner guide
- **Published:** 2017 (approximate, from the upload path)
- **Accessed:** 2026-12-10
- **Relevance:** high
- **What this contributed:** The Situation step opens by naming yourself and the reason for the call, before any clinical detail. Recommendation states what you want. SBAR replaces "hinting and hoping" with a shared mental model. This supports "start with why it's in front of them" and "ask for what you need".

### SBAR Tool: Situation-Background-Assessment-Recommendation
- **Authors / Org:** Institute for Healthcare Improvement
- **Type:** practitioner guide
- **Published:** unknown
- **Accessed:** 2026-12-10 (read through a fetch summary)
- **Relevance:** low
- **What this contributed:** It confirms the SBAR definitions used above, and adds nothing beyond the NHS guide.

### [The Nut Graf, Part I](https://www.poynter.org/archive/2003/the-nut-graf-part-i/)
- **Authors / Org:** Chip Scanlan (Poynter)
- **Type:** engineering blog (journalism craft)
- **Published:** 2003
- **Accessed:** 2026-12-10 (read through a fetch summary)
- **Relevance:** medium
- **What this contributed:** The nut graf answers "why should I bother with this story?" and often why it matters now. This is the journalism version of orientation and stakes coming early.

### Zombie nouns (podcast transcript) and digital.gov plain language guides
- **Authors / Org:** Helen Sword; digital.gov (US General Services Administration)
- **Type:** podcast transcript; government guide
- **Published:** unknown; ongoing
- **Accessed:** 2026-12-10 (read through a fetch summary)
- **Relevance:** medium
- **What this contributed:** Nominalizations hide who is doing what. Active voice makes clear who should act. Writers should account for the audience's current knowledge. This supports the sentence rules. That these matter more for non-native readers is an inference that no source here tested.

### Writer-Based Prose: A Cognitive Basis for Problems in Writing
- **Authors / Org:** Linda Flower
- **Type:** academic paper (College English)
- **Published:** 1979
- **Accessed:** 2026-12-10 (secondary only: Writing Commons and a Hayes and Flower ERIC report, ED240608)
- **Relevance:** medium
- **What this contributed:** Writer-based prose follows the writer's own thought process, like an interior monologue. The fix is to turn it into reader-based prose. This supports "write in the reader's order, not the order you found things".

**Not verified, and not relied on:** Hinds 1999 on experts predicting novices, Endsley's situation awareness levels, Clark and Haviland's given-new contract, Minto's SCQA, and the exact wording of commander's intent.

## Synthesis

"More context" covers six different needs:

- **Orientation:** what this is and why it's in front of me.
- **Where it came from:** how it was found, and who asked.
- **Background:** what happened before, and what changed since I last saw it.
- **Stakes and the ask:** why it matters to me, and what you want.
- **A term:** what a word or name refers to.
- **The mechanism:** how it works.

The person's words, the moment of the request, and who raised the topic tell these needs apart:

- **Who raised it.** When the explainer raised the topic uninvited, the reader's silent question is "why am I seeing this at all?". That calls for orientation, where it came from, and stakes ([Miller](#explanation-in-artificial-intelligence-insights-from-the-social-sciences), [SBAR](#sbar-implementation-and-training-guide)). The fact that the person who raised a topic must lead with orientation is an inference from these sources. No study here tested it directly.
- **A repeated request.** When the person asks again, the last answer was the wrong kind of context. Going deeper on the same kind doesn't help.
- **The explainer's blind spot.** The explainer hears "go deeper" because the origin feels obvious to them ([the curse of knowledge](#the-curse-of-knowledge-in-economic-settings)).
- **The written medium.** A written reply can't be interrupted, so the orientation has to come first ([Clark and Brennan](#grounding-in-communication)).

The principles that follow are:

- Lead with why the thing is in front of the reader.
- Write in the reader's order, not the order you found things in.
- Select one or two causes.
- Make it concrete.
- State the ask.
- Restate the goal when the reader returns to a topic.
- Use active sentences that name the actors.

## Downstream uses

- [`/flagrare:contextualize`](../../plugins/flagrare/skills/contextualize/SKILL.md), its "What people mean by context" table and its "How to write it" principles.
