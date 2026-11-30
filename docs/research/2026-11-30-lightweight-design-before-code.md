# Research: Lightweight design before code, for solo developers, freelancers and take-homes

- **Slug:** `2026-11-30-lightweight-design-before-code`
- **Date:** 2026-11-30
- **Status:** complete
- **Triggered by:** Yuri: the team workflow (design doc, design review, tickets) does the technical discovery before implementation starts, but nothing in this repo gives a solo developer, a freelancer or a take-home candidate a lighter version of it.
- **Informed:** [`docs/plans/2026-11-30-one-for-all-skill.md`](../plans/2026-11-30-one-for-all-skill.md) (sketch of `/flagrare:one-for-all`) and [`one-for-all`](../../plugins/flagrare/skills/one-for-all/SKILL.md).

## Question

What do people actually use today to do the design step before an agent writes code, when there is no team, no design review and no ticket backlog? Which parts are worth taking into a lightweight skill, and which add the ceremony or the question load that makes people skip them?

## Sources

### [mattpocock/skills: grilling, grill-me, grill-with-docs](https://github.com/mattpocock/skills)
- **Authors / Org:** Matt Pocock
- **Type:** open-source project (primary)
- **Published:** ongoing (last push 2026-11-30; 336k stars on 2026-11-30)
- **Accessed:** 2026-11-30
- **Relevance:** high
- **What this contributed:** The most installed design-before-code skill. `grilling` maps the work as a design tree and asks every question whose prerequisites are settled in one numbered round, each with a recommended answer worded so "yes" accepts it. Facts are the agent's job (a fresh subagent looks them up), decisions are the user's. It ends only when every branch is visited, which is where the question load comes from: no step decides that a branch is too cheap to ask about.
- **Quoted:**
  > "Finding _facts_ is your job, never the user's."

### [mattpocock/skills: to-spec and Design It Twice](https://github.com/mattpocock/skills/tree/main/skills/engineering)
- **Authors / Org:** Matt Pocock; Design It Twice credited to John Ousterhout
- **Type:** open-source project (primary)
- **Published:** ongoing
- **Accessed:** 2026-11-30
- **Relevance:** high
- **What this contributed:** `to-spec` writes the spec from the conversation with no further interview: problem, solution, user stories, implementation decisions, testing decisions (including the test seams, "the fewer the better"), out of scope. Design It Twice spawns three or more subagents with opposing constraints (minimal interface, maximal flexibility, optimise the common caller) and asks for one opinionated pick or a hybrid. That is a cheap stand-in for the alternatives a design review would raise.

### [Grill Me Skill: Matt Pocock's Skills for Claude Code, Ranked](https://claudemarketplaces.com/blog/matt-pocock-skills) and [The AI Coding Repo That Went Viral Because It Adds Friction](https://medium.com/@marc.bara.iniesta/the-ai-coding-repo-that-went-viral-because-it-adds-friction-e2b5c4d2fcc2)
- **Authors / Org:** uncredited (claudemarketplaces.com); Marc Bara Iniesta (Medium)
- **Type:** engineering blog (secondary)
- **Published:** 2026
- **Accessed:** 2026-11-30
- **Relevance:** medium
- **What this contributed:** Evidence of adoption (around 1.5 million skills.sh installs reported) and of why it spread: it adds friction on purpose. Numbers are from secondary sources and unverified.

### [obra/superpowers: brainstorming](https://github.com/obra/superpowers)
- **Authors / Org:** Jesse Vincent
- **Type:** open-source project (primary)
- **Published:** ongoing (version 7.0.2 read locally; 331k stars on 2026-11-30)
- **Accessed:** 2026-11-30
- **Relevance:** high
- **What this contributed:** The opposite stance to grilling: read first, then ask one question at a time and only when "the answer would change what gets built"; otherwise state the call as a proposal. It sizes the work (a small change gets a short design doc, a project a full one), always records two or three approaches with the trade-off and the pick, and steps up a size if the work grows. When nothing is open it proposes the whole design in the first message.

### [github/spec-kit](https://github.com/github/spec-kit)
- **Authors / Org:** GitHub
- **Type:** open-source project (primary; read through comparisons)
- **Published:** ongoing (153k stars on 2026-11-30)
- **Accessed:** 2026-11-30
- **Relevance:** medium
- **What this contributed:** The most complete spec-driven workflow (constitution, specify, plan, tasks). Every comparison read calls it heavy for small changes, which marks it as the wrong shape for this need.

### [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec)
- **Authors / Org:** Fission AI
- **Type:** open-source project (primary)
- **Published:** ongoing (76k stars on 2026-11-30)
- **Accessed:** 2026-11-30
- **Relevance:** medium
- **What this contributed:** The light spec-driven option for existing code: one command writes `proposal.md` (why and what), `design.md` (approach) and `tasks.md` per change, and archiving merges it into the living spec. Shows the smallest artifact set people accept: why, approach, tasks.

### [Spec Kit vs Kiro vs OpenSpec vs BMAD (2026)](https://www.getlockstep.dev/blog/spec-kit-vs-kiro-vs-openspec-vs-bmad) and [6 Best Spec-Driven Development Tools for AI Coding in 2026](https://www.augmentcode.com/tools/best-spec-driven-development-tools)
- **Authors / Org:** Lockstep; Augment Code (both vendors with competing products)
- **Type:** vendor comparison (secondary)
- **Published:** 2026
- **Accessed:** 2026-11-30
- **Relevance:** low
- **What this contributed:** The shared verdict across tools: Kiro and BMAD suit team or product-scale work, and all four feel heavy on a small change. Vendor-written, so used only for that consensus, not for numbers.

### [Understanding Spec-Driven Development: Kiro, spec-kit, and Tessl](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- **Authors / Org:** Birgitta Böckeler (Thoughtworks, on martinfowler.com)
- **Type:** engineering blog (primary, hands-on evaluation)
- **Published:** 2025-10-15
- **Accessed:** 2026-11-30
- **Relevance:** high
- **What this contributed:** The strongest dissent on spec-driven development. Heavy workflows for small problems, verbose markdown that is harder to review than code, agents that still ignore or over-follow the spec, a poor fit with small increments, confusion between functional and technical specs, and the risk of repeating model-driven development's inflexibility with LLM non-determinism added.
- **Quoted:**
  > "I'd rather review code than all these markdown files."

### [lucasfugisawa/deliberate-engineering: planning-strategy-selector](https://github.com/lucasfugisawa/deliberate-engineering/tree/HEAD/plugins/deliberate-engineering/skills/planning-strategy-selector)
- **Authors / Org:** Lucas Fugisawa (MIT)
- **Type:** open-source project (primary)
- **Published:** ongoing (last push 2026-11-26)
- **Accessed:** 2026-11-30
- **Relevance:** high
- **What this contributed:** The judgment a design review applies, without the document: classify on clarity, risk, reversibility and reach; clear the fog with evidence before asking (17); split open questions into "costly to reverse, decide now" and "cheap, decide while building" (18); a readiness gate (19); a decision record only when a choice is hard to reverse, surprising and a real trade-off (20). Its review catalog adds spec self-review (50) and an adversarial architecture critic (51), which can stand in for the reviewers a solo developer lacks.

### [Introducing Example Mapping](https://cucumber.io/blog/bdd/example-mapping-introduction/)
- **Authors / Org:** Matt Wynne (Cucumber)
- **Type:** engineering blog (primary, the method's origin)
- **Published:** 2015-12-08
- **Accessed:** 2026-11-30
- **Relevance:** high
- **What this contributed:** The discovery step that feeds acceptance tests directly, as an alternative to lenses. Four card kinds: the story, its rules (acceptance criteria), concrete examples under each rule, and questions nobody can answer yet. A timebox of about 25 minutes, then a readiness vote. The map itself is the readiness signal: many questions means not ready, many rules means slice the story, one rule with many examples means split the rule.
- **Quoted:**
  > "come up with examples that can be turned into acceptance tests"

### [Writing Effective Use Cases, pre-publication draft 3 (reminders and writing process)](https://courses.cs.duke.edu/spring23/compsci308/readings/cockburn_use_cases.pdf)
- **Authors / Org:** Alistair Cockburn
- **Type:** book extract (primary; draft dated 2000-02-21, published by Addison-Wesley 2001)
- **Published:** 2000-02-21
- **Accessed:** 2026-11-30
- **Relevance:** high
- **What this contributed:** A systematic, non-lens way to find the unpredicted scenarios. Work breadth-first by precision level: actor and goal, then the main success scenario in 3 to 9 steps, then the extension conditions, then their handling. For every step, list every condition "the system can detect and must handle"; each handling ends back in the main scenario, at a separate success exit, or in failure. Each extension condition maps one to one to an acceptance test.
- **Quoted:**
  > "Brainstorm and exhaustively list the extension conditions."

### [Shape Up, chapter 5: Risks and Rabbit Holes](https://basecamp.com/shapeup/1.4-chapter-05)
- **Authors / Org:** Ryan Singer (Basecamp)
- **Type:** book (primary, free online)
- **Published:** 2019
- **Accessed:** 2026-11-30
- **Relevance:** high
- **What this contributed:** A fixed time budget (appetite) first, then design to fit it, which matches take-homes and freelance quotes. Rabbit holes are found by walking the use case "in slow motion", asking whether a part needs technical work never done before or assumes a design nobody has found, then patching the hole with a simpler decision, declaring no-gos, cutting back, and walking a technical expert through it.
- **Quoted:**
  > "In software, everything is possible but nothing is free."

### [Growing Object-Oriented Software, Guided by Tests: table of contents](https://growing-object-oriented-software.com/toc.html) and [chapter 10, The Walking Skeleton](https://www.oreilly.com/library/view/growing-object-oriented-software/9780321574442/ch10.html)
- **Authors / Org:** Steve Freeman, Nat Pryce
- **Type:** book (primary, structure only; full text not read)
- **Published:** 2009-10
- **Accessed:** 2026-11-30
- **Relevance:** medium
- **What this contributed:** The ATDD-native sequencing: start each feature with a failing acceptance test (chapter 5), and start a project with a walking skeleton, the thinnest end-to-end slice that can be built, deployed and tested. Gives the design step its first acceptance test.

### [Acceptance testing for continuous delivery (slides)](https://edinburgh.bcs.org/events/2015/acceptance_testing_for_continuous_delivery.pdf) and [InfoQ interview](https://www.infoq.com/news/2017/04/acceptance-testing-delivery)
- **Authors / Org:** Dave Farley
- **Type:** conference slides and interview (primary, read through search snippets)
- **Published:** 2015; 2017-04
- **Accessed:** 2026-11-30
- **Relevance:** medium
- **What this contributed:** Acceptance tests as executable specifications written in the problem domain's language, saying what and not how. The four-layer split (specification, domain language, driver, system) is attributed to him only by a secondary source, so it is not relied on here. Shows that executable specifications do not need Gherkin.

### [Maintaining behaviour driven development specifications: challenges and opportunities](https://scg.unibe.ch/assets/archive/papers/Patk22b.pdf)
- **Authors / Org:** academic survey (University of Bern archive; authors not checked)
- **Type:** academic paper (read through search snippets)
- **Published:** 2022 (per archive file name)
- **Accessed:** 2026-11-30
- **Relevance:** medium
- **What this contributed:** The dissent on Cucumber-style BDD: Gherkin suites carry the same maintenance problems as other test suites, made worse by size and duplication, and practitioners report some teams dropping the technique. Supports keeping the discovery method and dropping the Gherkin layer.

### [Outside-in Diamond TDD #2: anatomy of a style](https://tpierrain.blogspot.com/2021/03/outside-in-diamond-tdd-2-anatomy-of.html) and [Write antifragile and domain-driven tests with Outside-in Diamond TDD (slides)](https://www.slideshare.net/slideshow/write-antifragile-domaindriven-tests-with-outsidein-diamond-tdd/248309700)
- **Authors / Org:** Thomas Pierrain
- **Type:** engineering blog and conference slides (primary)
- **Published:** 2021-03
- **Accessed:** 2026-11-30
- **Relevance:** high
- **What this contributed:** The closest named match to ATDD on one end and "test like a user, mock only at the boundary" on the other. A big outer loop of short, domain-language acceptance tests that drive the system as a black box through its real adapters, with stubs only for systems outside it; inner unit tests are optional and often deleted. It starts from use cases, which each become acceptance tests, but describes no process for finding them.
- **Quoted:**
  > "Outside-In Diamond TDD is an outside-in style, but it is not a "mockist" style."

### [TDD, Where Did It All Go Wrong (InfoQ)](https://infoq.com/presentations/tdd-original) and [Herberto Graça's distillation](https://herbertograca.com/2018/08/27/distillation-of-tdd-where-did-it-all-go-wrong/)
- **Authors / Org:** Ian Cooper (talk); Herberto Graça (secondary summary)
- **Type:** conference talk (primary, not watched) and engineering blog (secondary)
- **Published:** 2013 and 2017 (talk); 2018-08-27 (distillation)
- **Accessed:** 2026-11-30
- **Relevance:** medium
- **What this contributed:** The backend statement of the same testing philosophy, traced back to Kent Beck: write tests against behaviors, not operations, and don't couple them to implementation details. Corroborates that the "behavior over implementation" end has a lineage outside frontend testing.
- **Quoted (secondary):**
  > "Test module behaviours, not implementations!"

## Synthesis

People use two families, and neither fits a solo or take-home design step on its own.

1. **Interview skills** ([grilling](#mattpocockskills-grilling-grill-me-grill-with-docs), [brainstorming](#obrasuperpowers-brainstorming)) settle what to build in conversation. Grilling asks every open branch in rounds with recommended answers; it is thorough and popular, and its cost is the number of questions, because nothing decides which branches are too cheap to ask. Brainstorming asks only what would change what gets built and proposes the rest.
2. **Spec frameworks** ([spec-kit](#githubspec-kit), [OpenSpec](#fission-aiopenspec), Kiro, BMAD) produce artifacts and a workflow. All of them are judged heavy for small work; OpenSpec's why / approach / tasks trio is the lightest accepted shape.

What a lightweight design skill can take from each:

- **Question budget by reversibility** ([planning 18](#lucasfugisawadeliberate-engineering-planning-strategy-selector)): ask only decisions that are costly to reverse; propose everything else as a default with its reason. This is the fix for grilling's question load.
- **Facts are the agent's job** (grilling, planning 17): look things up before asking.
- **Recommended answer per question, worded so "yes" accepts it** (grilling): one-word answers keep the round cheap.
- **Size the doc to the work** (brainstorming, planning 10): one page for a take-home, more only when risk or reach calls for it.
- **Approaches with a pick** (brainstorming, Design It Twice): two or three options and why one won. For an interview this is the part the reviewer reads.
- **Testing decisions and seams** (to-spec): tests at the highest seam, in the doc before code.
- **A stand-in for the review** (deliberate-engineering 50, 51): a fresh-context critic attacks the spec and the architecture before code. A solo developer has no design review; this is the gap the team workflow covers and nothing in the light tools does.
- **Decision records only when they earn it** (planning 20): keeps the doc short.

**An ATDD-native alternative to lenses.** Where the next step is acceptance tests, [Example Mapping](#introducing-example-mapping) is the closer fit: rules become the acceptance criteria, examples become the acceptance tests, and open questions are explicit and counted, so the map says when the work is ready and when it is too big. Lenses ask the agent to imagine risks by category; examples force concrete cases, which is where the unpredicted scenarios show up. For a solo developer the agent plays the other two roles of the "three amigos" (product and tester), and the costly-to-reverse rule above decides which questions go to the human.

**Without the Cucumber layer.** The criticism of Cucumber is about Gherkin suites and step definitions ([maintenance study](#maintaining-behaviour-driven-development-specifications-challenges-and-opportunities)), not about discovering behavior through examples. The closest fit to an ATDD flow that writes plain-language acceptance tests and then code is older and tool-free:

1. **Appetite and no-gos first** ([Shape Up](#shape-up-chapter-5-risks-and-rabbit-holes)): the time budget sets how deep the design goes.
2. **Main scenario in 3 to 9 steps, then every condition per step the system can detect and must handle** ([Cockburn](#writing-effective-use-cases-pre-publication-draft-3-reminders-and-writing-process)). The steps are the happy-path acceptance test; each extension condition is a candidate acceptance test. This is the same move as Shape Up's slow-motion walk-through, and it finds unpredicted scenarios by stepping through the flow, not by imagining risk categories.
3. **Rabbit holes patched before code** (Shape Up): a step that needs never-done technical work or an unfound design gets a decision, a spike, or a no-go.
4. **Walking skeleton as the first acceptance test** ([GOOS](#growing-object-oriented-software-guided-by-tests-table-of-contents-and-chapter-10-the-walking-skeleton)).

**The named match for this repo's testing approach.** [Outside-in Diamond TDD](#outside-in-diamond-tdd-2-anatomy-of-a-style-and-write-antifragile-and-domain-driven-tests-with-outside-in-diamond-tdd-slides) is ATDD as the outer loop plus the "mostly integration, mock only at the edge" philosophy, under one name: GOOS's outside-in direction without its mockist inner loop. It starts from use cases but leaves their discovery open, which is the gap the use-case step above fills. [Ian Cooper](#tdd-where-did-it-all-go-wrong-infoq-and-herberto-graças-distillation) gives the same behavior-over-implementation rule for backends.

## Downstream uses

- Chat answer to Yuri on 2026-11-30, scoping a lightweight design skill for solo developers, freelancers and take-homes.
