# Research: why readers keep reading, and why a doc gets longer

- **Slug:** `2026-12-21-why-readers-keep-reading`
- **Date:** 2026-12-21
- **Status:** complete
- **Triggered by:** Three ideas put forward while designing the fractal-docs skill, after a benchmark showed its docs were accurate but left out design reasons. (1) A sentence's job is to make the reader want the next one. (2) A technical doc exists so the reader understands how a technology models a business problem. (3) A short and a long version make the same case, and the long one differs by which objections it breaks. Also two analogies for working from a rough whole: shape carving in digital painting, and diffusion generation.
- **Informed:** [`/flagrare:fractal-docs`](../../plugins/flagrare/skills/fractal-docs/SKILL.md) (draft, redesign pending)

## Short answer

- Idea 1 is an old craft rule (Zinsser, Sugarman). In technical text the pull comes from the next sentence answering the question the current one raised, in known-to-new order. Teasers and withheld answers do not fit. Readers who scan are the main counter (Nielsen).
- Idea 2 matches domain-driven design, decision records and design-doc practice. Studies of developers find the reasons behind code are what they most lack. Naur's limit applies: a document helps a reader build the theory of a program and cannot carry all of it.
- Idea 3 holds for the case being made (Minto, Toulmin, Amazon's PR/FAQ grow a text by answering the reader's questions). Sales sources add that each length also asks for a different next step.
- No study was found that tests whether text grown by answering readers' questions beats text grown by adding detail.
- The weak link is a simulated reader. Model readers know too much, are lenient and ask generic questions, so "no objections left" arrives too early. They need a written profile, limits on what they may use, more than one of them, and a check against planted gaps.

The notes follow as written by each researcher, with URLs and a mark for whether each page was read.

---

## Notes: Craft literature notes for a level-by-level writing method

Date of research: 2026-12-21. Scope: practitioner and classic sources. A second researcher covers academic papers and LLM systems.

How to read the marks. VERIFIED means I read the page myself (through a fetch tool that summarizes the page) and the quote comes from it. SECONDARY means I read a page that quotes or summarizes the primary text, so the quote is faithful only as far as that page is. UNVERIFIED means I only saw it named in search results or recall it from memory, and I did not read it. No primary book text was available for any book below; every book citation is therefore SECONDARY at best. Inferences are labelled INFERENCE.

Tool caveat. The fetch tool returns a model summary of a page, not raw text. Quotes under 25 words were returned by it as verbatim; I could not diff them against the page. Treat every quote as "as reported by the fetched page".

---

### Claim 1. "The job of a sentence is to make the reader want to read the next sentence."

### 1.1 Origin and best statements

**Sugarman (copywriting).** Your belief checks out, with a caveat on wording.
- Claim: Sugarman's The Adweek Copywriting Handbook (Wiley, 2007) has chapters titled "The First Sentence", "The Slippery Slide" and "Seeds of Curiosity". The first sentence exists to get the second read, and the slippery slide is the momentum that carries the reader through the whole piece.
- Quote as rendered by a blog (not Sugarman's own words, the blog says so): "The first sentence has one purpose: to get the second sentence read."
- Source: https://en.kreativkontroll.hu/sugarman-15-copywriting-axioms/ (SECONDARY, read). Author: the blog's author, undated.
- Chapter titles and page numbers (First Sentence p. 31, Slippery Slide p. 45) come from the Wiley table of contents, surfaced in search: https://catalogimages.wiley.com/images/db/pdf/9780470051245.toc.pdf (UNVERIFIED, seen in a search result only).
- Quote attributed to Sugarman about the slide: "copy compelling enough that the prospect keeps moving through the message". The fetched page says it is quoting AWAI, not Sugarman. https://revvyscales.com/slippery-slide (SECONDARY).
- I did not find Sugarman's exact sentence in his own text. The book's text is not freely online. The Wiley edition would settle it.

**Zinsser (nonfiction writing teaching).**
- Claim: the first sentence has to earn the second, and each sentence the next.
- Quote: "If it doesn't induce the reader to proceed to the second sentence, your article is dead." Also reported: "Your lead must capture the reader immediately and force him to keep reading."
- Source: William Zinsser, On Writing Well, chapter on the lead and the ending. Quoted at https://dansilvestre.com/?p=1817 (SECONDARY, read) and NPR Training, https://www.npr.org/sections/npr-training/2025/05/31/g-s1-65833/a-good-lead-is-everything-heres-how-to-write-one (UNVERIFIED: the search snippet showed the quote, my later fetch of the page timed out).
- A search summary reports the passage continues: if the second sentence does not induce him to continue to the third, it is equally dead. That longer form is the closest classic statement of your claim. SECONDARY (search summary of dansilvestre.com, not independently re-read).
- INFERENCE: Zinsser says it in 1976, Sugarman in the 1980s and after. Neither cites the other in anything I read. I could not establish priority. Zinsser's wording is the more general, Sugarman's the more procedural.

**Ogilvy (advertising).** Related but one level up, about headlines.
- Quote, widely attributed: "On the average, five times as many people read the headlines as read the body copy."
- Source: Ogilvy on Advertising (1983), seen quoted at https://swipefile.com/five-times-as-many-people-read-the-headlines-david-ogilvy (UNVERIFIED, search result only). Other versions of his lines on headline value vary in wording between sources, so I did not quote them.

**Schwartz, Caples, Halbert.** UNVERIFIED. I found no page that quotes any of them on "first sentence leads to second". From memory only, not checked: Halbert's The Gary Halbert Letter and Boron Letters teach that each part of a letter exists to get the next part read; Schwartz's Breakthrough Advertising is about headline and awareness stages; Caples' Tested Advertising Methods is about testing headlines. Do not cite these three until someone reads the books.

**Journalism: lede and nut graf.** Only partly covered.
- The NPR Training page above is a practitioner guide to leads (UNVERIFIED for content, see above).
- Nut graf: I did not fetch a primary source. UNVERIFIED.

**Roy Peter Clark, Writing Tools.** SECONDARY via a search summary.
- "Place gold coins along the path": a gold coin is any bit that rewards the reader, and without them the reader may drift out of the forest. Also a tool about propelling readers by making them wait. Exact tool numbers and wording not confirmed. https://www.poynter.org/reporting-editing/2006/suspense-and-the-short-sentence (UNVERIFIED, listed in search, not read).

**McPhee.** UNVERIFIED. I did not find a page on his writing on structure and openings.

**Joseph Williams, Style.** SECONDARY via a New York State Bar Association column.
- Claim: put old, familiar information at the start of a sentence and new, complex information at the end; begin the next sentence with what the last one ended on. This gives cohesion, "a sense of flow".
- Source: https://nysba.org/thoughts-on-legal-writing-from-the-greatest-of-them-all-joseph-m-williams-part-i/ (SECONDARY, seen in search only, not fetched). Book: Williams and Bizup, Style: Lessons in Clarity and Grace, 12th ed., 2016.
- INFERENCE: this is the sentence-to-sentence mechanism behind Zinsser's slogan. The next sentence is "wanted" partly because it picks up the last sentence's end. It is a coherence pull, not a curiosity pull.

**Loewenstein (psychology of the mechanism).**
- Claim: curiosity arises when attention focuses on a gap between what you know and what you want to know. Prior knowledge is needed; you are not curious about what you know nothing about.
- Primary confirmation I could read: Golman and Loewenstein, "Information Gaps: A Theory of Preferences Regarding the Presence and Absence of Information", which cites Loewenstein (1994). I read it by converting the PDF to text. Quote: "an information gap opens when a person becomes aware of a question and is uncertain about the correct answer." URL: https://www.cmu.edu/dietrich/sds/docs/golman/Information%20Gaps--Golman%20and%20Loewenstein.pdf (VERIFIED for this later paper; the 1994 paper itself, "The Psychology of Curiosity", Psychological Bulletin 116, is UNVERIFIED because its PDF is a scanned image I could not read).
- Gap-size claims (small gaps give high curiosity, large gaps low, inverted U) come from a search-result summary of reviews. SECONDARY.
- INFERENCE, important: Golman and Loewenstein define a gap as a question the reader is aware of. That is the same object as Minto's reader question (Claim 3). Curiosity and Minto's dialogue are one mechanism seen from two sides.

### 1.2 Techniques for creating pull

Reported by sources above, with my fit assessment for technical documentation (INFERENCE throughout, not from the sources).

| Technique | Who | Fit for technical docs |
|---|---|---|
| Short, almost too short first sentence | Sugarman (via kreativkontroll) | Fits. A plain short claim opens a section without cost. |
| Seeds of curiosity: "But there is a catch", "Let me explain", "It gets better" | Sugarman (via kreativkontroll) | Mixed. A transition that names the next question ("Why not retry? Because the call is not idempotent.") is fine. Teaser phrases with no content are the manipulation a technical reader resents. |
| Question raised, then answered | Minto, Loewenstein | Fits best. The question is the reader's real one, so the pull is honest. |
| Known-to-new ordering | Williams | Fits fully. It costs the reader nothing and creates no false suspense. |
| Gold coins (rewards along the path) | Clark | Fits as concrete examples, a surprising constraint, a worked case. Not as anecdotes for their own sake. |
| Stakes | Minto's complication; Amazon's "so what" | Fits when it is the real cost of not knowing this. Fake urgency is resented. |
| Specificity | general craft advice; Nielsen below | Fits fully. |
| Withholding the answer to build suspense | Clark ("making them wait") | Does not fit. In technical writing the answer goes first. |

The line between pull and manipulation, as I read the sources: pull is acceptable when the gap it opens is a question the reader already has or would own after one sentence, and the answer arrives soon. It is manipulation when the gap is manufactured (teaser, cliffhanger, withheld conclusion) and the reader pays attention for no information. Sugarman's own setting is a sales letter read by someone who owes the writer nothing. A technical reader at work has a task and will leave when pulled without payoff. This distinction is my inference; no source I read states it in these terms.

### 1.3 Who argues against it for technical or reference writing

- **Nielsen, "How Users Read on the Web" (Sept 30, 1997).** VERIFIED (fetch). Quote: "People rarely read Web pages word by word; instead, they scan the page, picking out individual words and sentences." Also "79 percent of our test users always scanned any new page they came across." He recommends one idea per paragraph, lead with the conclusion, bulleted lists, and avoiding promotional language. https://www.nngroup.com/articles/how-users-read-on-the-web/ Implication (INFERENCE): the next-sentence model assumes linear reading; scanners read headings and first words, so the first words of each unit must carry the point, not tease it. Nielsen is about web pages in 1997; the finding is old and about general web readers.
- **Diataxis (Daniele Procida).** VERIFIED (fetch of the explanation page only). It separates tutorials, how-to guides, reference and explanation by reader need. Explanation "deepens and broadens the reader's understanding of a subject"; it explains "why things are so - design decisions, historical reasons, technical constraints." https://diataxis.fr/explanation/ INFERENCE: pull-through-reading applies most to explanation and tutorials. Reference is entered by lookup and read in fragments; a reader who arrives mid-document needs each unit self-contained. I did not fetch the reference page of Diataxis, so the claim that Diataxis forbids narrative in reference is not verified here.
- **Journalism's inverted pyramid** (UNVERIFIED, not fetched) is the standard counter: put everything at the top because readers stop at any point. This conflicts with suspense and agrees with Minto's answer-first.
- **Sugarman's own limit.** SECONDARY, one blog: the slippery slide is for persuasion. I found no source where Sugarman discusses documentation.
- INFERENCE: nobody I found argues "do not make the reader want the next sentence" outright. The objection is to the method (suspense, teasers) and to the assumption of linear reading, not to the goal.

---

### Claim 2. "A technical document is a proxy for understanding how a technology is modeled after a business problem."

### 2.1 Naur, "Programming as Theory Building" (1985)

Naur, Microprocessing and Microprogramming 15, 1985, pp. 253-261. I could not read the scanned journal PDF. I read an OCR transcription in a GitHub gist (https://gist.github.com/onlurking/fc5c81d18cfce9ff81bc968a7f342fb1), through the fetch summarizer. Status: SECONDARY transcription of the primary; wording could carry OCR errors. Another host of the PDF: https://pages.cs.wisc.edu/~remzi/Naur.pdf (scanned image, unreadable to me).

What he argues, with quotes as reported:
- Theory, from Ryle: someone with a theory "knows how to do certain things and in addition can support the actual doing with explanations." (Definition of Theory section.)
- The programmer with the theory can "explain how the solution relates to the affairs of the world that it helps to handle." This is the closest Naur comes to your claim: the theory is the link between program and the real-world affairs it serves. It is the programmer's understanding, though, not the document.
- Not reducible to rules: "the knowledge held by someone who has the theory could not, in principle, be expressed in terms of rules."
- Case 1 (a compiler built by group A, extended by group B): "the program text and its documentation has proved insufficient as a carrier of some of the most important design ideas." (The group A and B setup and the outcome are from my memory of the paper, not from the fetched text. UNVERIFIED.)
- Case 2 (fault finding): the programmers "are unable to conceive of any kind of additional documentation that would be useful to them."
- Death of a program: "The death of a program happens when the programmer team possessing its theory is dissolved."
- Revival: "program revival, that is reestablishing the theory of a program merely from the documentation, is strictly impossible."
- Modification: "it is mandatory that each modification is firmly grounded in the theory of it." Many changes satisfy a request; only the theory holder can pick the one that fits.
- Conclusion: "the primary aim of programming is to have the programmers build a theory." (Reported as the conclusion's thrust.)

Warning on a trap: the gist ends with a section "Applying 'Theory Building'" containing "That which helps the next programmer build an adequate theory of the program" and "Documentation cannot - and so need not - say everything." The fetch reported a commenter attributing that section to Alistair Cockburn, not Naur. It is not Naur's text. Do not quote it as Naur. A search summary says Naur's essay appears as an appendix in Cockburn's Agile Software Development: The Cooperative Game (2nd ed., 2006), so the Cockburn gloss may live there (UNVERIFIED).

Accurate summary of what Naur says documentation can and cannot carry (my wording, from the quotes): documentation and program text can carry the program's rules and structure. They cannot carry the theory: why the parts have their shape, how they map to the world, which modifications fit. That knowledge lives in people and cannot be rebuilt from documents alone. Two cautions:
1. Naur does not say documentation is worthless. He says it is insufficient and cannot revive a dead program. The practical remedy he reports is close contact with the people who hold the theory (reported in the revival section summary).
2. Naur does not say a document is a proxy for the model. He says the theory is not in the document at all. Your practitioner's claim ("proxy for understanding") is compatible with Naur only if "proxy" means "a weak stand-in that helps someone start building the theory". Taken as "the document carries the understanding", Naur contradicts it. That reading is an INFERENCE of mine.

### 2.2 Others who frame docs as carrying the model of a business problem

- **Evans, Domain-Driven Design (2003) and Fowler's gloss.** Fowler, UbiquitousLanguage (31 Oct 2006): Evans uses it for "building up a common, rigorous language between developers and users"; the language rests on the software's domain model and changes as understanding grows. VERIFIED (fetch). https://www.martinfowler.com/bliki/UbiquitousLanguage.html A thesis search result quotes Evans calling the model-to-code connection a "crucial cord that weaves the model into development activity and binds it with the code" (SECONDARY via search, https://scitepress.org/Papers/2019/83194/pdf/index.html, UNVERIFIED). Best fit to your claim: the model is the shared object between business and code, and the language is the test (domain experts challenge terms that do not convey the domain). Not explicitly about documents.
- **Brooks, conceptual integrity.** SECONDARY via a course sheet reproducing the book: "Conceptual integrity is the most important consideration in system design." https://warwick.ac.uk/fac/sci/dcs/research/em/teaching/cs405-0708/conceptual_integrity.pdf (read through a PDF-to-text of the saved file). Also from No Silver Bullet, reproduced there: complexity makes "overview hard, thus impeding conceptual integrity", and descriptions that "abstract away its complexity often abstract away its essence." Not about business problems; it is about one coherent idea held in few minds. Related to Naur: both locate the integrity in people.
- **Nygard, ADRs (Cognitect, 2011).** VERIFIED (fetch). Context section describes the forces at play: "These forces are probably in tension, and should be called out as such." Language is "value-neutral. It is simply describing facts." Size: "Large documents are never kept up to date." and "The whole document should be one or two pages long." https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions Fit: context and forces are the business problem written into the decision. He argues for short documents because long ones rot, which supports a level-by-level approach.
- **Google design docs (Malte Ubl).** VERIFIED (fetch). Context and scope: "This isn't a requirements doc. Keep it succinct!" Goals and non-goals: non-goals are "things that could reasonably be goals, but are explicitly chosen not to be goals." Purpose: record trade-offs and why the design best fits the goals, reach consensus, preserve organizational memory. Write one only when the solution is ambiguous. https://www.industrialempathy.com/posts/design-docs-at-google/ Fit: partial. The doc is a vehicle for agreement, which is a team-level way of building shared theory, in Naur's terms (INFERENCE).
- **Amazon working backwards.** VERIFIED (fetch of aboutamazon.com). Start with "defining the customer experience", then work backward. PR "a few paragraphs, always less than one page"; FAQ "should be five pages or less". Executives ask "so what?" https://www.aboutamazon.com/news/workplace/an-insider-look-at-amazons-culture-and-processes Fit: the business problem comes first and the technology follows. An AWS 2020 deck (read as converted text) lists five customer questions to answer first: who is the customer, what is the problem, the most important benefit, how you know, what the experience looks like. https://d1.awsstatic.com/events/reinvent/2020/Working_Backwards_Amazons_approach_to_innovation_INO206.pdf (VERIFIED). The deck says to use it "to get clarity, not to document what you've already decided to do." That is a Naur-like stance: the writing is how the theory gets built.
- **arc42.** SECONDARY via search: Section 3 "delimits your system (i.e. your scope) from all its communication partners" and separates business context from technical context. https://docs.arc42.org/section-3/ (UNVERIFIED, search snippet only).
- **C4 (Simon Brown).** Only confirmed that the model is "A set of hierarchical abstractions - software systems, containers, components, and code." https://c4model.com/ (VERIFIED, homepage only). Zoom levels begin at system context. I did not read his statements on audience per level. INFERENCE: C4 is an existing instance of "same subject at growing depth", the nearest structural cousin of your levels.
- **Diataxis explanation mode.** See 1.3. Explanation is the mode for "why": design decisions, constraints, alternatives. It is where a business-problem model belongs in a doc set.
- **Hohpe, The Architect Elevator.** SECONDARY via a ThoughtWorks podcast summary: "it needs to be the same root and the same core of the story, but told in different ways, so that different audiences can relate." https://www.thoughtworks.com/en-ca/insights/podcasts/technology-podcasts/architect-elevator (UNVERIFIED, search snippet). Bears on Claim 3 as well.
- **Docs for Developers.** UNVERIFIED. I did not find or read it.

### 2.3 What a reader must come away with; how to test

- Naur: a reader can explain how the program relates to the world and can choose among modifications. The implied test is behavioral: can the reader make a modification that fits? He gives no test for documents (his point is that documents do not suffice). INFERENCE.
- Evans (via Fowler): domain experts can read the language and challenge it. Test: talk with experts in the model's terms; confusion shows a bad model.
- Amazon: leaders read, discuss and ask questions; the "so what?" test (VERIFIED above).
- Nygard and Google: no explicit reader test found. Google's is consensus and trade-offs recorded.
- INFERENCE for your method: the Naur-compatible test of a level is "can a reader who read only this level answer a modification question correctly", for example "should a change to X be allowed?". This is a test I propose; none of these sources gives it.

---

### Claim 3. "A 30-second pitch, a 5-minute pitch and a 50-minute pitch all do the same job. They differ in depth and in which objections they break."

### 3.1 Same job or different jobs

- **Different jobs (each earns a next step).** Rackham, SPIN Selling (1988), via secondary summaries: a call has an outcome of order, advance, continuation or no-sale. An advance is "an event, either in the call or after it, that moves the sale forward towards a decision" (reported as a quote from p. 44; verbatim status unconfirmed). Large sales are won by advances, not by closing. A short call's job is the next step. https://oreilly.com/library/view/spin-selling/9781260027099/ch02.html (UNVERIFIED, search result only). Rackham's own finding, as summarized: in large sales, standard closing and objection-handling techniques matter less; building need first prevents objections. https://www.supersummary.com/spin-selling/preface-chapter-2-summary (UNVERIFIED, search result only).
- **Founder advice: the pitch earns a meeting.** Search results from Medium (Bonsal Capital), Built In, Madrona's seed template, and a David Cohen post say the goal of a first pitch is the next meeting, not the investment. Example wording reported: "your immediate goal is not to get a term sheet. It is to get a follow-on meeting". https://medium.com/bonsal-capital/there-is-only-one-objective-in-an-investor-pitch-and-its-not-perfection-6274876e72b (UNVERIFIED: the page refused my fetch). All are founder blogs, not firm policy.
- **Same story, different depth.** Hohpe: same core of the story told in different ways (see 2.2, UNVERIFIED). Kawasaki's 10/20/30 rule limits length but I could not read his page (403); a search summary says the rule forces succinctness, with skeptics saying investors rarely sit through 20 minutes. UNVERIFIED.
- **Challenger Sale (Dixon and Adamson).** Teach, tailor, take control. Tailoring means adjusting message to stakeholder; the book warns "If you teach without tailoring, you come off as irrelevant." SECONDARY via Salesforce blog snippet: https://www.salesforce.com/blog/challenger-sales-methodology (UNVERIFIED). Different version for different stakeholders, which is a variation by audience rather than by length.
- INFERENCE: the literature splits. Sales and fundraising practice treats each length as its own job with its own call to action (earn the next step). Writing and consulting practice (Minto, Hohpe) treats the lengths as one message at different resolution. Your claim holds for the content and fails for the ask. A level should carry both: the same governing claim and its own next step ("read the next level", "approve", "meet again").

### 3.2 Methods that build the longer version by answering questions to the shorter

**Minto, The Pyramid Principle.** SECONDARY (Will Larson's notes, https://lethain.com/pyramid-principle/, read; reports exact book quotes).
- Quote: "Any point you make must raise a question in the reader's mind, which you must answer horizontally on the line below."
- Quote: "You write primarily to tell people what they don't know."
- Quote: "Limit the introduction to what the reader will agree is true."
- Introduction runs Situation, Complication, Question, Answer. The check: the Complication should lead naturally to the Question; if not, revise.
- Deciding which question: the question is "what the reader should be left wanting answered, based on who they are." So the rule is audience-relative. Minto's grouping rule (items under one point answer the question together and are logically alike, MECE) comes from search summaries and I did not read it in the book. SECONDARY.
- What goes wrong (INFERENCE from the rules): if the reader would not ask the question, the answer is padding; if the introduction states something the reader does not agree with, the dialogue starts in dispute.
- Link to Loewenstein: see 1.1 (a gap is a question the reader is aware of).
- Ordering: Minto's order is top-down, answer first, then the reader's "Why? How do you know?". Not "strongest objection first"; it is the question the claim raises.

**Toulmin.** VERIFIED via Wikipedia (read), Uses of Argument, 1958. Six parts: claim, grounds, warrant (authorizes the move from grounds to claim), backing (certifies the warrant), rebuttal ("acknowledges the legitimate restrictions on the claim"), qualifier (degree of force). Claim, grounds and warrant are essential; the other three "may not be needed in every argument." https://en.wikipedia.org/wiki/Toulmin_model INFERENCE: each part answers a standard challenge ("Why believe it?", "Why does that support it?", "Why trust that?", "When not?"). This yields a depth ladder: 30 seconds claim plus grounds; 5 minutes adds warrant and rebuttal; 50 minutes adds backing and qualifiers. Toulmin gives no rule for ordering or choosing among challenges beyond "needed or not".

**Amazon PR/FAQ.** VERIFIED (AWS 2020 deck, read as text). FAQ guidance: "Include both customer FAQs and internal FAQs", "Include the hard questions", "Share your press release early to gather questions". Sample internal questions: what will customers be most disappointed in; what other options did we consider and reject; what are our hotly debated topics; are we stepping through one-way doors. Sample customer questions: how is this different from today; can I get a refund; how much does it cost. The questions are collected from real readers of the short document, which is the safeguard against answering objections nobody has. Ordering: no rule given; internal questions are about decisions. The FAQ is capped ("five pages or less" per aboutamazon.com). A search summary notes the point is not to answer every possible question; that is from a vendor toolkit and not Amazon's wording (UNVERIFIED).

**Rackham SPIN.** Questions go from the seller to the buyer to build need, so objections never arise. UNVERIFIED beyond summaries (above). It is an order of questions (Situation, Problem, Implication, Need-payoff), a different shape from answering objections afterward. INFERENCE: it moves the objection work before the claim, which suggests a level should name the problem so that its solution is not an objection target.

**Quintilian and classical rhetoric.** The Perseids text of Institutio Oratoria 5.13 was reported by a search summary: the prosecutor first establishes his own case then answers the opposition; the defender begins with refutation; answering one objection can prompt fresh objections. SECONDARY (search summary; my fetches of the page failed with 502 and an expired certificate). https://fgh.perseids.org/read/latinLit/phi1002/phi001/perseus-eng2/5.13.53-5.14.11 (UNVERIFIED). The search found no strongest-first rule, and I did not read about procatalepsis, prolepsis or the Rhetorica ad Herennium at all. The Nestorian order (strong, weak, strongest) is from memory only and unverified.

**Not researched.** Socratic method, debate "blocks", legal briefs anticipating counter-arguments, pre-mortem. I did not get to them. Any claim about them in your notes would be unverified.

### 3.3 Rules for choosing which objection at which depth

What the sources support:
- Audience-relative (Minto): answer the question this reader would ask.
- Collected, not guessed (Amazon): ask real readers of the short version and answer what they ask.
- Needed or not (Toulmin): add rebuttal and backing only when the argument needs them.
- Prevent rather than handle (Rackham, via summaries): establish need first.
- Blocking-the-decision-first: none of the sources I read states it. The Amazon internal list leads with "what decisions and guidance do we need today?", which comes close. INFERENCE: an order of "the objection that blocks the decision first, then the most common, then the strongest" is a reasonable synthesis but is mine.
- Failure modes: padding with objections nobody has (Minto's reader-question rule implies it; Amazon's early-sharing guards against it); defensive tone; burying the claim. For the last, Minto's answer-first rule and Nielsen's "lead with the conclusion" both guard against it. I did not find a source that lists defensive tone as a failure; that one is INFERENCE.

---

### What this means for a level-by-level writing loop

### Claim 1: partly supported
- Support: Sugarman, Zinsser and Loewenstein say it in nearly these words. Williams adds a no-suspense mechanism (old to new). Minto and Golman and Loewenstein suggest the "want" is a reader's question.
- Add: the way to "make the reader want the next sentence" in technical text is to make the next sentence answer a question the current sentence raised, in known-to-new order. In a loop, test each level by listing the question each sentence raises and checking that the next one answers it.
- Correct: do not use withholding, teasers or manufactured stakes. State the answer first at every level, then raise the next real question.
- Strongest objection: readers scan and arrive mid-document (Nielsen), so a doc whose logic depends on linear pull breaks when entered at a heading. Counter: make each level self-contained and let pull operate within a level.

### Claim 2: partly supported, and the framing is risky
- Support: DDD, ADR context and forces, Google context and goals, Amazon working backwards, arc42 context all put the business problem and its model first.
- Add: a level should name the business problem, the model chosen, and the forces and rejected alternatives. Test the doc by asking a reader a modification question, as Naur's argument suggests (my inference, 2.3).
- Correct: Naur says the theory is not in the document, and that a program cannot be revived from documentation alone. A level-by-level method can reduce the loss but cannot replace people holding the theory. If "proxy" means "carrier", Naur contradicts it; if it means "starting aid", he agrees. The Cockburn-attributed line "Documentation cannot say everything" is not Naur's.
- Strongest objection: Naur's own (insufficiency in principle), plus Nygard's practical one that long documents go stale.

### Claim 3: contested
- Support: Minto, Toulmin and the PR/FAQ build the longer version by answering the reader's questions to the shorter. Hohpe says same core, different telling.
- Add: give each level a separate next-step ask, since sales and fundraising sources treat each length as earning a next step (Rackham, founder blogs). Collect objections from real readers of the short level (Amazon) before writing the next.
- Correct: "same job" is wrong for the ask and right for the claim. The choice of objections is not "which breaks the decision" in any source I read; it is audience-relative (Minto) and collected from readers (Amazon).
- Strongest objection: Rackham's research (via summaries) says in large sales the work is preventing objections by building need, not answering them afterward, so a loop that appends objection answers at each level may produce defensive documents. Treat this objection as unverified until his book is read.

---

### What I could not find or read
- Primary text of Sugarman, Zinsser, Ogilvy, Halbert, Schwartz, Caples, McPhee, Williams, Clark, Evans, Brooks, Minto, Rackham, Dixon and Adamson. Only secondary quotation.
- Loewenstein 1994 and Naur's journal PDFs are scanned images; I used a later Loewenstein paper and an OCR transcript of Naur.
- Halbert, Schwartz, Caples on the first sentence: nothing found.
- Nut graf sources, McPhee, Docs for Developers, Hohpe's own text, C4 zoom guidance, Kawasaki pitch page, Quintilian text, Rhetorica ad Herennium, Socratic method, debate blocks, legal briefs, pre-mortem: not read.
- No source states a "which objection first" rule. The ordering in 3.3 is my synthesis.

---

## Notes: Academic evidence for and against the "fractal" document design

Date of research: 2026-12-21. Scope: peer-reviewed work, preprints and documented LLM systems. Craft books are covered by a second researcher.

### How to read the verification marks

- **Verified, results**: I fetched the paper page (arXiv HTML, ACL Anthology, PMC, publisher) and read the numbers I quote.
- **Verified, abstract only**: I fetched the abstract or record page. I did not read the results, so any number comes from the abstract.
- **Search summary only (unverified)**: I saw the claim in a web search summary or a secondary page. I did not open the paper. Treat as a lead, not a finding.
- Several PDF fetches returned unreadable binary (Ko 2020 PDF, DCQA PDF, LaToza PDF, Loewenstein/Kang PDF, PubMed cookie walls). I report those only at the level I could read.
- What a paper shows is written as "Shows". What I conclude is written as "Inference".

### The design under test

Every level makes the same case. A longer level exists only to answer the objections and questions the shorter level leaves. A fresh simulated reader reads each level and lists its objections. The next level answers them. The loop stops when no objection matters. The purpose is for the reader to understand how a technology models a business problem, and each sentence should make the reader want the next.

The design bundles five separable claims. The evidence differs for each.

1. Text works as answers to implicit reader questions (area 1).
2. An LLM can play the reader and produce questions that resemble real readers' (area 2).
3. Answering objections improves persuasion or understanding (area 3).
4. Pull (curiosity) helps reading and does not hurt comprehension (area 4).
5. Purpose-first framing helps technical readers (area 5).
6. Growth by answering questions, not by adding detail, is the right way to lengthen (area 6).

---

### Area 1. Text as answers to implicit questions (QUD, inquisitive discourse)

### 1.1 Roberts, van Kuppevelt, Onea (theory)
Questions Under Discussion treats discourse as a sequence of questions, each sentence answering one raised earlier. I did not fetch these theory sources. They are the theoretical base and carry no effect size. Status: unverified, not relied on. The NLP and psycholinguistic papers below cite them.

### 1.2 Ko, Chen, Huang, Durrett, Li (2020), "Inquisitive Question Generation for High Level Text Comprehension", EMNLP
URL: https://aclanthology.org/2020.emnlp-main.530/ , https://arxiv.org/abs/2010.01657
Verified, abstract only.
Shows: INQUISITIVE is about 19K questions that readers wrote while reading, with each question tied to the point in the text where it arose. The questions lean toward high-level semantics and discourse, unlike factoid datasets. A GPT-2 generator produces reasonable questions, and the task is hard. Context matters for generating them.
No effect on comprehension or ratings was measured.
Inference: this is direct evidence that real readers do produce running questions while reading, and that these are pragmatic ("why", "how", "what is the consequence"), not trivia. It gives a taxonomy to borrow for the simulated reader. It is not evidence that answering them improves a text.

### 1.3 Ko et al. (2022), DCQA, EMNLP
URL: https://arxiv.org/abs/2111.00701
Verified, abstract only (I read a paraphrase of the abstract; the abstract itself reports no figures; the search summary gave about 22K question-answer pairs over about 607 news articles, unverified).
Shows: a corpus where each sentence is paired with a free-form question it answers and an earlier anchor sentence where the question arose. The authors report that DCQA gives useful supervision for answering open-ended questions. A search summary says fewer of the questions are answered by the immediately next sentence (unverified).
Inference: supports the idea that a document can be represented as a chain of question-answer links. Says nothing about whether such a chain is better for readers.

### 1.4 Wu, Mangla, Durrett, Li (2023), QUDeval, EMNLP
URL: https://arxiv.org/abs/2310.14520 , https://arxiv.org/html/2310.14520
Verified, results.
Measured: 2,190 questions from fine-tuned parsers and LLMs, judged by humans on answer compatibility, givenness (no new concepts, no leaked answer) and anchor relevance. Baseline: human-written DCQA questions.
Results (human labels, percent): direct answer 71.4 for human questions, 90.6 for GPT-4, 52.5 for the fine-tuned Ko et al. parser. "No new concepts" 85.7 human, 61.8 GPT-4. Answer leakage 10.9 human, 34.3 GPT-4. Fully grounded anchor 80.3 human, 54.1 GPT-4. Reference-based metrics (BLEU, ROUGE, BERTScore) correlate poorly with human judgment (Spearman 0.12 to 0.32 for similarity); GPT-4 scoring reached 0.57.
Inference, important for the design: GPT-4's questions answer the sentence too well because they leak the answer into the question (34.3 percent against 10.9 for humans). A simulated reader that writes objections knowing the next level's content will do the same: it will write "objections" that already contain the answer. The reader must not see the answer, and its questions must be checked for givenness.

### 1.5 Wu et al. (2023), "Discourse Analysis via Questions and Answers: Parsing Dependency Structures of Questions Under Discussion"
URL: https://arxiv.org/abs/2210.05905
Verified, abstract only.
Shows: the first QUD dependency parser, trained on DCQA. Human evaluation suggests LMs can do QUD parsing. The authors show QUD trees differ from RST trees and are useful for document simplification.
Inference: the QUD tree is a usable structure for checking that a longer level elaborates the shorter one. This is the closest NLP match to "a longer level answers the questions the shorter level leaves".

### 1.6 Clifton and Frazier (2012), "Discourse integration guided by the 'Question under Discussion'", Cognitive Psychology 65(2), 352-379
URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC3394877/
Verified, results (partial: first 100K characters of the page).
Measured: eye-tracking reading times for answers that did or did not fit the question under discussion, explicit (Experiment 1) and implicit (Experiments 2 and 3).
Results: when an answer matched the QUD, go-past times were lower (Question Bias by Syntax interaction t = 2.62), but regressions out went the opposite way (t = 2.80), which the authors do not explain. Experiments 2 and 3: material that failed to address the implied question disrupted reading late in the sentence (total time 648 against 608 ms, t = 2.49; 1122 against 1057 ms, marginal).
Inference: this is the one experimental result I verified that says text addressing the reader's current question is processed more easily. The effects are tens of milliseconds at the sentence level, on constructed items. It does not show better understanding or higher ratings of a whole document.

### 1.7 Westera, Mayol, Rohde (2020), "TED-Q", LREC; Westera, Amidei, Mayol (2020), COLING
URL: https://aclanthology.org/2020.lrec-1.141/
Search summary only (unverified beyond the record). A dataset of TED talks annotated with questions readers have while reading and where the talk answers them. Not read.

### 1.8 RST elaboration relations
I did not find a verified study that tests RST elaboration relations against reader ratings. Not covered.

### Area 1 summary
Supports: readers do generate running questions (Ko 2020), these can be annotated and parsed, and sentences that fit the current question are read faster (Clifton and Frazier, small effects).
Does not show: that a text whose structure follows readers' actual questions is rated better or understood better. I found no direct test. The design's central premise is therefore a plausible theory with indirect support, not an established effect.

---

### Area 2. Simulated readers in the writing loop

### 2.1 STORM (Shao et al. 2024, NAACL)
URL: https://arxiv.org/abs/2402.14207 , https://arxiv.org/html/2402.14207v2
Verified, results.
Measured: Wikipedia-like article generation. A writer LLM asks questions to an expert LLM, guided by perspectives mined from related articles. Baseline: outline-driven retrieval-augmented generation (oRAG).
Results: outline heading soft recall 86.26 (GPT-3.5) and 92.73 (GPT-4). Article-level entity recall 14.10 against 12.57. Rubric: Interest 3.99, Relevance 4.45, Coverage 4.88 of 5, significantly higher than baseline. Human evaluation, 20 article pairs, 10 Wikipedia editors: organization 4.00 against 3.25 (p = 0.005); interest, coverage and relevance higher but not significant; editors preferred STORM in 26 pairs against 14; inter-annotator agreement low (Krippendorff alpha 0.22 to 0.39). Ablation: removing perspective-guided questions or simulated conversations lowered outline recall, removing conversation more.
Known problems: the paper does not assess question quality directly, only through ablations. Editors found the tone "emotional" or "unneutral" in 7 of 10 cases and unverifiable connections between facts in more than half the cases where they preferred the baseline. The LLM evaluator may overrate machine text. The authors say that plain instruction-tuned models mostly ask basic questions, which is why they add perspectives.
Inference: perspective-conditioned questioning beats unconditioned questioning for coverage and organization. Coverage and organization are not the same as "the reader's real objection". STORM's questions drive research and outlining, not revision of a draft that a reader just read.

### 2.2 Co-STORM (Stanford OVAL group, 2024; author list and venue not checked)
URL: https://arxiv.org/abs/2408.15232
Verified, abstract only.
Shows: users watch and steer a discussion among LLM agents that ask questions for them. Human evaluation: 70 percent preferred it to a search engine and 78 percent to a RAG chatbot. Automatic evaluation says Co-STORM beats baselines on discourse trace and report quality, without scores on the abstract page.
Inference: supports the idea that LLM-asked questions help a reader find what they did not know to ask. The comparison is against search tools, not against a text without such questions.

### 2.3 KnowledgeGain (2026), simulated readers calibrated against humans
URL: https://arxiv.org/abs/2605.31099 , https://arxiv.org/html/2605.31099
Verified, results (first 100K characters).
Measured: how much readers learn from science news, using pre-reading and post-reading questions. An LLM reader simulator with a "memory bottleneck" was calibrated to human answer distributions (30 STEM undergraduates in a crossover design). Baseline: a strong agentic generator, plus human-written ScienceAlert articles.
Results: calibration quality, KL divergence between simulated and human answer distributions 0.007 to 0.119 depending on text type for the full simulator, against 4.953 for direct LLM answering. Raw LLM answering was hyper-accurate: 91.6 percent correct against 35.2 percent for humans, and it never abstained. The full simulator over-abstained (30.4 against 24.1 percent) and under-produced wrong answers (30.5 against 40.7 percent). It predicted the aggregate direction but not topic-level human gain (the reported correlation is weak, 0.263 for one variable, and the target variable is not clear in what I read). Filtering articles with the simulator then improved human outcomes: post-reading accuracy 0.855 to 0.881 (p = 0.032), normalized gain 0.719 to 0.777 (p = 0.048); raw gain 0.446 to 0.457 was not significant (p = 0.695). 20 topics, 640 observations. Pairwise preference for optimized articles 87.0 percent.
Limits stated: small, STEM-only pool, dependence on the question set, supervised filtering and not full optimization.
Inference: this is the best evidence I found that a calibrated simulated reader can improve a text as judged by real readers, and that an uncalibrated LLM reader is far too knowledgeable (91.6 against 35.2 percent). The gains are small (about 2.6 points accuracy). The simulator needed explicit information hiding to be useful.

### 2.4 Generative Students (Lu and Wang 2024, L@S)
URL: https://arxiv.org/html/2405.11591v1
Verified, results.
Measured: GPT-4 simulated students defined by knowledge components mastered, confused or not shown, against 100 real college students on 20 multiple-choice items.
Results: per-item correlation with real students r = 0.72 for generative students, against r = -0.16 for random students. Only 3 hard items overlapped, with 4 flagged hard by the simulator and not by humans and 1 the reverse; 2 easy items overlapped. Simulated students were sometimes too accurate, over-applied confusions, and missed confusions the instructor profile did not list. Items revised after flagging scored higher by 0.248 on average in a 280-student class, though "less difficult" is not "better".
Inference: a simulated reader tracks real difficulty at the aggregate level but its specific complaints only partly overlap with real ones. Profiles written by an expert carry the signal. The simulator misses confusions nobody anticipated.

### 2.5 Impressona / writer-defined AI personas (Benharrak et al. 2024, CHI)
URL: https://arxiv.org/abs/2309.10433 , https://arxiv.org/html/2309.10433v2
Verified, results (first 100K characters).
Measured: two user studies, N = 5 and N = 11, qualitative. Writers defined persona readers who gave feedback.
Results: all 16 found the feedback helpful and 12 revised their text. They found it verbose, generic, abstract and repetitive. Of 68 generated feedback texts, 63 contained positive comments, 66 a concluding summary, 47 suggested adding examples, 34 requested clarification, 13 requested more detail.
Inference: a persona reader out of the box is mostly positive and generic, and its most common move is "add examples". That is a failure mode for a stopping rule based on "no objection that matters": it will rarely run dry, and it will rarely be harsh.

### 2.6 Agreement and leniency of LLM judges and critics
- Sharma et al. (2023), "Towards Understanding Sycophancy in Language Models". URL https://arxiv.org/abs/2310.13548. Verified, abstract only. Shows: five assistants showed sycophancy on four free-form tasks; humans and preference models sometimes preferred persuasive agreeable answers over correct ones.
- Huang et al. (2023/ICLR 2024), "Large Language Models Cannot Self-Correct Reasoning Yet". URL https://arxiv.org/abs/2310.01798. Verified, abstract only. Shows: without external feedback, self-correction often does not help and can hurt, on reasoning tasks. Inference only for prose: the finding is about reasoning with answer-correctness, not writing, so the transfer is uncertain.
- LLM reviewers: "Pre-review to Peer review: Pitfalls of Automating Reviews using Large Language Models" (2025). URL https://arxiv.org/html/2512.22145v1. Verified, results. Shows: LLM scores run 3 to 5 points above human reviews (LLM means 7.5 to 9.0, human medians 3 to 7), correlation with human reviewers about 0.15 (0.01 to 0.15 abstract-only), confidence uniformly 8 to 9 of 10, errors about ten times larger for papers humans rated low. LLM scores correlated better than human scores with five-year citations for one model (0.21 against 0.14). Inference: an LLM reader is lenient on weak text, which is exactly where the loop needs it to object.
- Wynn, Satija, Hadfield (2025), "Talk Isn't Always Cheap", ICML MAS workshop. URL https://arxiv.org/abs/2509.05396. Verified, abstract only. Shows: in multi-agent debate, models often abandon correct answers after seeing peers' flawed reasoning, preferring agreement to pushback. Inference: a critic that sees the writer's reasoning, or a conversation with the writer, is likely to be talked out of its objection.
- Khan et al. (2024), "Debating with More Persuasive LLMs Leads to More Truthful Answers". URL https://arxiv.org/abs/2402.06782. Verified, abstract only. Shows: with two expert LLMs arguing opposite answers, non-expert judges improved from 48 to 76 percent (models) and 60 to 88 percent (humans). Inference: adversarial structure, with two sides and an independent judge, works better than one agreeable critic. It is for question answering with answer keys, not prose.

### 2.7 LLM question distributions differ from human ones
- Jung et al. (2025), "How Do LLMs Ask Questions? A Pragmatic Comparison with Human Question-Asking", NeurIPS 2025 CogInterp workshop. URL https://neurips.cc/virtual/2025/129764. Verified, abstract only. Shows: LLMs concentrate on a narrower set of question types than humans on Reddit; prompting adds biases.
- "Can LLMs Ask Good Questions?" (2025). URL https://arxiv.org/html/2501.03491v2. Search summary only (unverified). Reports LLM questions demand longer descriptive answers and are more evenly distributed over the context.
- Wang, Morgenstern, Dickerson (2025), "Large language models that replace human participants can harmfully misportray and flatten identity groups". URL https://arxiv.org/abs/2402.01908. Verified, abstract only. Shows: with 3,200 human participants over 16 identities and four LLMs, persona prompting misportrays and flattens groups. Inference: a persona "reader" will be a stereotype of a reader, and will be less varied than real readers.

### 2.8 Reader guiding questions (human outcome)
Cui et al. (2024), "How to Engage Your Readers? Generating Guiding Questions to Promote Active Reading", ACL 2024. URL https://arxiv.org/abs/2407.14309. Verified, abstract only. Shows: a 10,000 question set of in-text questions from textbooks and papers. In a human reader study, generated questions were rated high quality and performed nearly as well as human-written ones for memorization and comprehension. No numbers on the page. Inference: LLM-generated questions inserted into a text help readers about as much as human ones. That is evidence for LLMs generating useful questions, though the paper is about inserted questions and not about revising a text.

### 2.9 What I did not find
- No study in which an LLM audience's objections drive expansion or revision of a document, and where real readers then rate or are tested on the result, other than KnowledgeGain (filtering, not revision) and Impressona (qualitative, N = 16).
- No direct test of the overlap between simulated-reader objections and real-reader objections to the same technical document. The nearest is Generative Students (items, not objections) and QUDeval (question quality, not reader overlap).
- No verified agreement statistic between LLM "objection lists" and human objection lists.

### Area 2 summary
Supports: perspective-conditioned questioning improves coverage and organization (STORM); calibrated simulated readers can lift real-reader outcomes modestly (KnowledgeGain); simulated learners track item difficulty (r = 0.72).
Cuts against: uncalibrated LLM readers are too knowledgeable (91.6 against 35.2 percent) and lenient (3 to 5 point inflation, weak correlation about 0.15); personas are generic, positive and verbose; critics fold under debate; LLM questions leak answers (34.3 against 10.9 percent) and are narrower than human questions.

---

### Area 3. Persuasion and objections

### 3.1 Allen (1991) meta-analysis, Western Journal of Speech Communication 55, 390-404
URL: https://informahealthcare.com/doi/abs/10.1080/10570319109374395
Search summary only (unverified; the PDF copy was empty when fetched). Reported: two-sided messages with refutation are more persuasive than one-sided messages, which are more persuasive than two-sided messages without refutation. I did not retrieve effect sizes.

### 3.2 O'Keefe (1999), "How to handle opposing arguments in persuasive messages: A meta-analytic review of the effects of one-sided and two-sided messages", Communication Yearbook 22
URL: https://typeset.io/papers/how-to-handle-opposing-arguments-in-persuasive-messages-a-2bcmhajwgo (page content empty when fetched)
Search summary only (unverified). Reported: on non-advertising topics, refutational two-sided messages beat one-sided ones on persuasion and credibility; non-refutational two-sided did not differ in persuasion. On advertising topics, refutational two-sided did not differ from one-sided, and non-refutational two-sided earned more credibility and less persuasion. Audience initial position and education appeared to matter little. I could not confirm effect sizes.

### 3.3 O'Keefe and Hoeken (2021), "Message Design Choices Don't Make Much Difference to Persuasiveness and Can't Be Counted On", Frontiers in Psychology 12
URL: https://www.frontiersin.org/articles/10.3389/fpsyg.2021.664160/full
Verified, results (first 100K characters; the appendix with refutational moderator results was not in what I read).
Measured: 1,149 studies across 30 message variations. One-sided against two-sided messages: k = 107, N = 20,111.
Results: mean r = -0.002, 95 percent CI [-0.035, 0.030], 95 percent prediction interval -0.277 to 0.273. Across all 30 message variations the median mean effect was about r = 0.10, and prediction intervals include both directions. Moderators did not noticeably increase effects or consistency.
Inference: this is the strongest evidence against treating "answer the objection" as a reliable lever. Averaged over sidedness, there is no difference, and any single application could go either way. The refutational subtype may be better (3.1, 3.2 say so), but I could not verify that, and the prediction interval warning applies.

### 3.4 Inoculation theory
I did not retrieve a verified inoculation meta-analysis. Not covered. Lead for follow-up: Banas and Rains (2010) meta-analysis, unverified.

### 3.5 LLM persuasion studies
- Salvi et al. (2025), "On the conversational persuasiveness of GPT-4", Nature Human Behaviour 9. URL https://pmc.ncbi.nlm.nih.gov/articles/PMC12367540/. Verified, results. N = 900, debates against humans or GPT-4. Personalized GPT-4 had 81.2 percent higher odds of higher post-debate agreement than human opponents (95 percent CI +26.0 to +160.7); more persuasive in 64.4 percent of unequal pairs. Non-personalized GPT-4 not significant (+21.9 percent, p = 0.30). Not significant on high-strength topics. GPT-4 used much more logical and analytical language. The paper does not measure whether GPT-4 answered the opponent's specific points, and GPT-4's prompt told it not to address its opponent directly unless the opponent did so first. Inference: it does not test the design's claim about answering objections.
- Hackenburg et al. (2025), "The Levers of Political Persuasion with Conversational AI". URL https://arxiv.org/abs/2507.13919. Verified, abstract only. 76,977 participants, 19 LLMs, 707 issues. Persuasion comes mostly from post-training (up to 51 percent) and prompting (up to 27 percent), not personalization or scale. The authors attribute gains to retrieving and deploying information, and the same methods lowered factual accuracy. Inference: dense information drives persuasion in dialogue. Not tested on documents. The accuracy trade-off is a warning for a loop that rewards "answers that satisfy the critic".
- Hackenburg et al. (2024/2025), log scaling law for political persuasion. URL https://arxiv.org/abs/2406.14508. Search summary only (unverified). Reported: diminishing returns with model size, and task completion (coherence, staying on topic) explains much of the larger model advantage.
- Costello, Pennycook, Rand (2024), "Durably reducing conspiracy beliefs through dialogues with AI", Science. Search summary only (unverified). Reported: 2,190 participants, about 20 percent reduction in belief, lasting two months. This is tailored counterevidence to a stated belief, in dialogue. I did not retrieve a standardized effect size.

### 3.6 When raising an objection the reader did not have backfires
I did not find a verified study that tests this directly for expository text. What I have:
- O'Keefe (1999), unverified: non-refutational two-sided messages (raising the other side without answering it) lowered persuasion in advertising.
- Allen (1991), unverified: same ordering, non-refutational two-sided lowest.
- Inference: the supported rule is "raise an objection only if you answer it". The design already does that. Whether an objection the reader never had, once raised and answered, helps or plants doubt is untested in what I found.

### Area 3 summary
Supports: refutational two-sided messages beat one-sided in older meta-analyses (unverified); tailored counterevidence worked in dialogue (unverified).
Cuts against: the 2021 reanalysis finds average sidedness effects near zero with prediction intervals of +/-0.27; no verified study tests "answer the reader's actual objections" in a document; persuasion gains in LLM studies come from information density and dialogue, with an accuracy cost.
Note for the design's purpose: the document aims at understanding, not attitude change. Persuasion literature is an indirect proxy.

---

### Area 4. Curiosity and continued reading

### 4.1 Loewenstein (1994), "The psychology of curiosity: a review and reinterpretation", Psychological Bulletin 116
Search summary only (unverified; journal named from memory in the search tool's answer, record confirmed at CMU working-paper pages). Claim: curiosity arises from a perceived gap between what one knows and what one wants to know; some prior knowledge is needed, so a topic one knows nothing about rarely sparks it. Inference: the gap must be one the reader can see. A first sentence that opens a gap about an unknown technology will not create curiosity unless it connects to something the reader already knows (here, the business problem).

### 4.2 Kang et al. (2009), "The wick in the candle of learning", Psychological Science 20
URL: https://pubmed.ncbi.nlm.nih.gov/19619181/ (cookie wall, not read)
Search summary only (unverified). Reported: fMRI of 19 undergraduates on 40 trivia questions; curiosity tracked caudate activity; higher curiosity predicted better recall of surprising answers one to two weeks later. Inference: curiosity helps memory for answers to questions the reader was curious about. Trivia is far from technical exposition.

### 4.3 Seductive details
- Harp and Mayer (1998), Journal of Educational Psychology 90(3). Search summary only (unverified). Interesting but irrelevant material harmed recall of the main content, more when placed early. Distinguishes emotional interest (seductive, harmful) from cognitive interest (cues relationships among concepts, helpful).
- Rey (2012), meta-analysis. Search summary only (unverified). Reported d = 0.30 for retention (34 effects) and d = 0.48 for transfer (21 effects) over 39 studies; stronger under limited study time.
- Sundararajan and Adesope (2020), "Keep it Coherent", Educational Psychology Review 32(3), 707-734. URL https://www.e-teaching.org/materialien/literatur/sundararajan-adesope-2020 (bibliographic record only). Search summary only for the findings (unverified): 58 studies, more than 7,500 learners, interesting but irrelevant material lowered learning. Harm greater on paper than digital. Most sessions were 6 to 12 minutes. I did not retrieve Hedges g.
Inference: the harm is for irrelevant interesting material. Relevant "pull" is the opposite case. This literature supports the rule "every element that creates pull must also be part of the case", and warns against hooks, anecdotes and teasers that are not.

### 4.4 Cohesion and the reverse cohesion effect
- McNamara, Kintsch, Songer, Kintsch (1996), Cognition and Instruction 14(1), 1-43. Search summary only (unverified). Globally coherent and more explanatory text helped; interactions among cohesion, background knowledge and level of understanding. Low-knowledge readers gained from high-cohesion text; high-knowledge readers gained on situation-model measures from low-cohesion text.
- O'Reilly and McNamara (2007), "Reversing the reverse cohesion effect", Discourse Processes 43, 121-152. Search summary only (unverified). Skilled high-knowledge readers benefited from high cohesion; the low-cohesion advantage was limited to less skilled, high-knowledge readers.
Inference: filling every gap with an answer helps readers with little background and can hurt readers with more. The design names a reader but does not fix the reader's knowledge. The right simulated reader depends on who the document is for.

### 4.5 Interest and comprehension, other
- Schiefele reviews (1990, 1992). Search summary only (unverified): topic interest effects on comprehension independent of verbal ability. I did not find a pooled effect size.
- Where readers stop reading: I did not find a verified study of this. Not covered.

### 4.6 Related, adjunct and guiding questions
- A 2024 Psychonomic Bulletin and Review meta-analysis of guessing and prequestions (authors as given by the search tool: St. Hilaire et al.; not checked). URL https://doi.org/10.3758/s13423-023-02353-8. Search summary only (unverified). Pretesting by guessing: specific effect g = 0.54 (k = 97), but a virtually null general effect; generating answers g = 0.65 against reading questions g = 0.22. Inference: posing a question helps memory for that question's answer, and does not lift memory for everything else. It supports "pull helps for the answers you set up", and warns it will not lift the rest.
- Hamaker (1986), review of adjunct questions. Search summary only (unverified). Adjunct questions helped repeated test items strongly and related items weakly; factual prequestions hurt unrelated items under fixed study time.

### Area 4 summary
Supports: curiosity linked to a visible gap improves memory for the answer (unverified, trivia). Questions set before an answer improve learning of that answer (unverified).
Cuts against: irrelevant interesting material harms learning (d about 0.3 to 0.5, unverified); making text more cohesive helps novices and can hurt skilled high-knowledge readers; pre-questions can hurt unrelated content under time pressure.
Not found: any study that tests "each sentence makes the reader want the next" as a writing property for technical exposition, or its effect on understanding.

---

### Area 5. Understanding a system through its purpose

### 5.1 Developers ask why
- LaToza and Myers (2010), "Hard-to-answer questions about code", PLATEAU. Search summary only (unverified; the PDF would not render). Reported: 179 professional developers, 371 reported questions, clustered into 21 categories and 94 questions; questions about intent and rationale were the most frequently reported category. URL (slides): https://ecs.wgtn.ac.nz/foswiki/pub/Events/PLATEAU/2010Program/plateau10-latoza-slides.pdf
- Ko, DeLine, Venolia (2007), "Information needs in collocated software development teams", ICSE. URL https://www.microsoft.com/en-us/research/publication/information-needs-in-collocated-software-development-teams/ . Verified, abstract only. 17 developers observed in 90-minute sessions, 21 information types. The most-deferred searches were knowledge about design and program behavior (why code was written a certain way, what a program should do, what caused a program state). Developers often deferred work because the only source was an unavailable coworker.
- Sillito, Murphy, De Volder (2008), "Asking and answering questions during a programming change task", IEEE TSE 34(4), 434-451. Search summary only (unverified): catalog of 44 question types. Mostly about finding and connecting code. Not a rationale study.
- Robillard (2009), "What makes APIs hard to learn?", IEEE Software 26(6); Robillard and DeLine (2011), field study, Empirical Software Engineering 16. URLs https://www.cs.mcgill.ca/~martin/papers/ese2011.pdf . Search summary only (unverified): documentation and learning resources were among the most severe obstacles; factors named include documenting intent, code examples, and matching APIs to scenarios.
Inference: three sources point the same way (unverified except Ko): developers lack rationale and intent, and documentation that matches scenarios is wanted. Note this is questions asked while changing code, not questions asked by a reader trying to understand a technology's model.

### 5.2 Top-down comprehension
- Brooks (1983), "Towards a theory of the comprehension of computer programs", Int. J. Man-Machine Studies. Search summary only (unverified): top-down, hypothesis-driven comprehension; an initial vague hypothesis about the program's purpose is refined against code; domain knowledge is mapped to code.
- Shaft and Vessey (1995), "The relevance of application domain knowledge: the case of computer program comprehension", Information Systems Research 6(3), 286-299. URL https://pubsonline.informs.org/doi/fpi/10.1287/isre.6.3.286 . Search summary only (unverified): programmers use more top-down processes when they know the application domain and more bottom-up processes when they do not; a related 1998 paper reports that flexible switching gave the highest comprehension.
Inference: purpose-first framing fits experts who already know the domain. Readers who lack the domain use bottom-up reading. For a document whose goal is to show how a technology models a business problem, the reader is assumed to know the business problem (the domain) and not the technology, which is the case where top-down reading is expected, if the findings hold.

### 5.3 Naur
Naur (1985), "Programming as theory building". The essay is argument and anecdote. I found no controlled study testing it. Search summary only. Inference: it supports the design's focus on the reader building a theory (a model of the problem), and warns that a document cannot fully transmit it.

### Area 5 summary
Supports: developers repeatedly report missing rationale and intent (Ko, verified abstract; LaToza, unverified), and top-down comprehension with domain knowledge is the dominant account for those who know the domain (unverified).
Not found: any experiment that gives one group a purpose-first document and another a component-first document and measures understanding.

---

### Area 6. Different lengths of the same message

### 6.1 Multi-length summaries and expansion
- LCFO (Meta FAIR, 2024), a benchmark for gradual summarization and summary expansion. URL https://arxiv.org/html/2412.08268v3 . Verified, results (first 100K characters).
Measured: documents of about 5,000 words with human summaries at 20, 10 and 5 percent, and an expansion task from the 20 percent summary to about five times longer. Human evaluation: 306 outputs, 102 documents, 10 raters on coverage, cohesion, detail, creativity, non-repetition and interest.
Results: GPT-4o-mini human summary scores 7.25 against 6.61 for humans at 5 percent, 7.50 against 7.44 at 10 percent, 7.52 against 7.78 for humans at 20 percent. Expansion was harder for all models; GPT-4o-mini scored 6.43 of 10 in human evaluation, with repetition (REP-3) 0.707 for GPT-4o-mini and coherence 0.609 (the lowest of three); LLaMA 3.1-70B scored 4.47. Automatic metrics correlate only about 0.4 with humans (about 0.6 for fluency and attribution). The paper does not check facts beyond the source.
Inference: LLMs write short levels as well as humans do, but expanding a short level into a longer one is harder and produces repetition. This is a concrete risk for the design's expansion step.
- Hierarchical summarization, SUMMA (ACL 2014, University of Washington; authors not checked). URL https://homes.cs.washington.edu/~mausam/papers/acl14.pdf . Search summary only (unverified): a user study reported that a hierarchical summary helped learning of a complex topic compared with timelines and flat multi-document summaries.
- GranuSum (2022, EMNLP Findings) URL https://arxiv.org/abs/2201.12502 and GP-TSM (arXiv 2401.10873). Search summary only (unverified). GranuSum evaluates automatically only. GP-TSM, an 18-participant within-subjects study, found graded-detail text helped GRE reading tasks be done more efficiently and was preferred.

### 6.2 Elaborative simplification
Srikanth and Li (2021), "Elaborative Simplification: Content Addition and Explanation Generation in Text Simplification", Findings of ACL. URL https://arxiv.org/abs/2010.10035 . Search summary only (unverified; I saw the abstract through search). 1.3K annotated instances in Newsela; elaborations are definitions, explanations or clarifications; models struggle to add new content; considering contextual specificity helps. Inference: adding explanatory content is a recognized, harder task than deleting or substituting.

### 6.3 Expertise reversal and redundancy
Kalyuga and colleagues (2003 onward) and a 2011 JEP:Applied study (PubMed 21443379). Search summary only (unverified; the page was a cookie wall). Reported: additional explanatory text helped novices' retention and transfer and reversed for experts. A meta-analysis by Tetzlaff et al. (5,924 participants) exists; I did not find its pooled effect. Inference: a longer level that answers more questions will help readers who lack the knowledge and can hurt those who have it. This is the same pattern as the reverse cohesion effect (4.4).

### 6.4 Does "answer likely questions" beat "add detail to the same points"?
I did not find a study that compares those two ways of lengthening. The adjunct-question literature (4.6) is the nearest and says: questions help the answer they target. The guiding-questions result (2.8) says inserted questions help comprehension. Neither compares against detail.

### Area 6 summary
Supports: hierarchical, graded-detail formats helped learning in small studies (unverified); LLMs write short summaries at human level.
Cuts against: LLM expansion is harder than summarization, produces repetition, and automatic metrics poorly track human judgment; elaboration helps novices and may hurt experts.
Not found: a direct comparison of question-driven growth against detail-driven growth.

---

### Verdict on the design

### What supports it
1. Readers do ask running, pragmatic questions as they read, and these can be modeled (Ko 2020, DCQA, QUD parsing; verified at abstract level). Sentences that address the current question are read faster in controlled experiments (Clifton and Frazier, verified, small effects).
2. Perspective-conditioned simulated questioners improve coverage and organization in long-form generation (STORM, verified, editors preferred 26 to 14, organization 4.00 against 3.25).
3. A calibrated simulated reader can raise real-reader outcomes (KnowledgeGain, verified, accuracy 0.855 to 0.881, normalized gain 0.719 to 0.777), and LLM-generated in-text questions help comprehension nearly as much as human-written ones (Cui et al. 2024, abstract only).
4. Developers report that rationale and intent are the information they most lack (Ko 2007 abstract verified; LaToza 2010 unverified), and top-down, purpose-first comprehension is the standard account for readers who know the domain (unverified).
5. The "every sentence earns its place" constraint matches the seductive-details and coherence findings: relevant pull is safe, irrelevant pull hurts (unverified effect sizes d about 0.3 to 0.5).

### What cuts against it
1. No direct test of the central premise. I found no study showing that a text built to answer its readers' running questions is rated higher or understood better than one that is not.
2. LLM readers are unlike real ones in the direction that breaks the stopping rule. Raw LLMs know too much (91.6 against 35.2 percent correct), are lenient (3 to 5 points inflation, correlation about 0.15 with humans), are generic and positive as personas (Impressona), ask a narrower set of questions (Jung et al.), leak answers into questions (34.3 against 10.9 percent), fold under peer argument (Wynn et al.), and flatten persona groups (Wang et al.). "No objection that matters" will be reached too early.
3. Lengthening by elaboration is hard for LLMs and produces repetition (LCFO, verified). Automatic metrics do not track human judgment well (QUDeval, LCFO, verified).
4. Sidedness and message-design choices have near-zero average effects on persuasion with wide prediction intervals (O'Keefe and Hoeken 2021, verified). The older refutational advantage is unverified.
5. Added answers help low-knowledge readers and can hurt skilled, high-knowledge readers (reverse cohesion, expertise reversal; unverified). A single fixed simulated reader fixes one side of that trade.
6. The gains reported for simulated readers are small (KnowledgeGain about 2.6 points) and were obtained with calibration and information hiding. Persuasion by LLMs traded accuracy for persuasiveness (Hackenburg 2025, abstract only), a risk for any loop that optimizes for a critic's satisfaction.
7. "Each sentence should make the reader want the next" is supported only by trivia-scale curiosity work (unverified) and is not tested for technical exposition. Curiosity needs a gap the reader can see (Loewenstein, unverified).

### Design choices the evidence suggests
These are inferences. None is a tested result for this design.

**Who plays the reader, and how to stop it being agreeable**
- Do not use the writer model's own view of the text. Use a separate reader call with a fresh context that sees only the level it is judging, never the next level, never the writer's rationale (leakage and conformity evidence, QUDeval, Wynn).
- Give the reader a specific, written profile: what it knows about the business problem, what it does not know about the technology, what it needs to decide. Take the profile from a real person if possible (Generative Students: expert-written profiles carried the signal; Impressona: generic personas gave generic output).
- Limit what the reader may use. KnowledgeGain needed a memory step to stop the reader answering from the text or from general knowledge. Ask the reader to say what it believes after each level before listing objections, and require that each objection quote the sentence that triggered it.
- Use several readers with different profiles (STORM: perspectives matter; Jung: single-prompt questions are narrow), at least one with low domain knowledge and one with high, because of reverse cohesion and expertise reversal.
- Add an adversarial reader that must argue the case is wrong or unneeded, and a separate judge to rank objections (Khan et al. debate structure). Do not let the reader talk with the writer.
- Require the reader to produce a minimum number of objections or an explicit "I would stop reading here" point per level, and audit how often it reports none. A loop that ends because the reader said "no objection" in round one is a signal of leniency, not of a finished text.

**What kinds of objection to collect**
- Question types from Ko 2020 (pragmatic, high-level: why, how, what follows), not factual lookup.
- Rationale and intent questions first (Ko 2007, LaToza): why this model, what problem it solves, what the alternative would have been.
- Disbelief objections ("I do not see why this is needed") separately from missing-information objections ("what is X"). They need different answers: the first needs argument, the second definition. Collapse neither into "add detail".
- Reject objections that already contain their own answer (QUDeval givenness check).
- Drop objections the case does not need answered. The design's own rule ("only answer what a reader of the shorter level is left with") is consistent with the seductive-details result, but needs an explicit relevance check.

**How to order them**
- By distance from the sentence that triggered them, answering in reading order, so that each answer lands where the question arose (QUD anchor idea; Clifton and Frazier). A QUD-style link (question, anchor sentence) per added passage is cheap to store and to audit.
- Among objections at the same point, put those that would make the reader stop first, then those that would make the case seem wrong, then missing definitions.
- Order by the reader's knowledge gap, not by importance to the writer. Raise a gap only after the reader has enough to see it (Loewenstein).

**When to stop**
- Stop on a fixed count, not on the reader's say-so: for example, two consecutive rounds with no objection from any of the readers, an adversarial reader included, plus a cap on rounds and on length growth per level (LCFO: expansion degrades into repetition).
- Add a check that the longer level makes the same case as the shorter level (entailment between levels) and does not add new claims that no objection asked for.
- Track repetition and drift per level (LCFO REP-3 style) and stop expanding when repetition rises.

**How to test that the simulated reader resembles a real one**
- Collect objections from 5 to 10 real readers (the intended audience) on the same one-paragraph level, tagging the sentence that triggered each. Compare with the simulated readers' lists: recall of human objections, precision (share of simulated objections a human also raised or endorsed when shown), and agreement on the stopping sentence. Generative Students gives a template: item-level correlation against real students (r = 0.72 against -0.16 for a random baseline) plus overlap lists.
- Include a random or generic-objection baseline that cannot see the text. If it matches the simulated reader's overlap with humans, the reader adds nothing.
- Run the KnowledgeGain test: compare real-reader comprehension questions after reading the loop's output against after reading a same-length text produced without the loop, and a same-length text that expanded points with detail instead of answers (the comparison I could not find in the literature). This is the one test that bears on the design's core claim.
- Measure leniency directly: have the reader review texts with planted gaps (a missing definition, a missing justification) and measure how many it flags. A reader that misses planted gaps cannot be trusted to stop the loop.
- Because inter-rater agreement in text-quality studies is low (STORM alpha 0.22 to 0.39), use pairwise preference with several raters and report the interval, not a single score.

### Bottom line
The design is a plausible synthesis with partial, indirect support. Its weakest link is the simulated reader's fidelity and leniency, and the evidence says to treat the reader as an instrument that must be calibrated, not trusted. Its most untested claim is that growth by answering questions beats growth by detail. A short human study that compares those two versions at equal length would settle more than any further literature search.

---

### Not found or not verified (list)
- Direct test that answering readers' actual questions improves ratings or understanding of expository text.
- Any verified study on RST elaboration versus reader outcomes.
- Verified effect sizes: Allen 1991, O'Keefe 1999, Rey 2012, Sundararajan and Adesope 2020, Harp and Mayer 1998, McNamara 1996, Kalyuga/Tetzlaff meta-analysis, Hamaker 1986, Costello et al. 2024.
- Inoculation theory meta-analysis, studies of where readers stop reading, a study of backfire from raising a reader's non-held objection in expository text.
- Human-versus-simulated overlap of objections on documents.
- Question-driven versus detail-driven lengthening comparison.
- Roberts, van Kuppevelt, Onea theory papers, Loewenstein 1994 and Kang 2009 primary text, LaToza 2010 primary text, Sillito 2008, Robillard 2009, Brooks 1983 primary text.

---

## Notes: Shape carving (digital painting), looked up 2026-12-21

Read from search result summaries only, pages not opened (unverified beyond the summaries).

- Proko, Scott Flanders, "Digital Shape Carving": fill a basic shape with a solid mid-tone gray to make a silhouette that is the foundation of the character, then carve into it; from simple greyscale silhouettes to a more complex colored piece. https://www.proko.com/lesson/digital-shape-carving-with-scott-flanders/notes and https://www.proko.com/course-lesson/shapecarving/notes
- Clip Studio, Julio Robledo, "The importance of the Silhouette when drawing in black-and-white": define the general shape first, then use an eraser to carve light and detail inside it; compared to whittling. https://www.clipstudio.net/how-to-draw/archives/166865
- Creative Bloq, Mark Molnar, "Paint a monster from a silhouette": block in the whole silhouette with a simple round brush, focusing on shape language, before refining. https://www.creativebloq.com/digital-art/how-start-painting-silhouette-41514797

Sequence the sources agree on: one solid silhouette of the whole first; then carve into it (eraser, negative space, light) to find the forms; then detail.

---

## Notes: Diffusion generation, looked up 2026-12-21

Read from search result summaries only, pages not opened (unverified beyond the summaries).

- Coarse first: early denoising steps set low-frequency layout, later steps set high-frequency detail. Stated reason: the forward process destroys fine detail first and broad structure last, so the reverse process recovers them in the opposite order. "Resolution Chromatography of Diffusion Models" https://arxiv.org/pdf/2401.10247 ; "Generate the Forest before the Trees" https://arxiv.org/pdf/2506.19391 ; DDPM, Ho et al. 2020 https://arxiv.org/pdf/2006.11239
- Described in these papers as a widely observed tendency, not a proven mechanism.
- Text diffusion models exist: they start from a rough version of the whole passage and refine it in steps, where standard language models add one token at a time, left to right. Google DeepMind, Gemini Diffusion https://deepmind.google/models/gemini-diffusion/ ; Inception Labs, Mercury https://arxiv.org/html/2506.17298v1
- Google's page says token-by-token generation "can be slow, and limit the quality and coherence of the output".

---

