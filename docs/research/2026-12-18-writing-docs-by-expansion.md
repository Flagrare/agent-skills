# Research: writing docs with an LLM by expanding in levels

- **Slug:** `2026-12-18-writing-docs-by-expansion`
- **Date:** 2026-12-18
- **Status:** complete
- **Triggered by:** A plan for a new doc-writing skill. The bet behind it: a closed loop that expands a document over several iterations, with a quality gate after each one, beats writing it all at once.
- **Informed:** nothing yet. The skill is not designed.

## Question

Three tracks, one researcher each:

1. What do frontier labs and AI tooling companies do to get a model to write technical docs, and how do they write docs for models to read?
2. What does the academic literature say for and against the bet?
3. Does "fractal writing" exist, what survives of the Snowflake Method, where does the same idea appear in other fields, and who is trying it with LLMs?

## Short answer

- Planning before writing is well supported (STORM, DOC, Re3, Kellogg 1988).
- A gate helps only when its feedback comes from outside the writer and names what failed and where. The writer's own free-form critique does not help and can hurt (Huang et al., TICK, RefineBench).
- Long chains of edits lose content and drift (DELEGATE-52, Gooding et al.), so the number of passes should be small.
- "Outline, then fill in sections separately" gives disjoint documents (LangChain). "A complete document at every level" is argued for (Diátaxis, Kniberg) but nobody was found testing it with an LLM on technical docs.
- Nobody was found comparing level-by-level expansion against one-shot writing by a current frontier model, at matched cost. The bet is untested, not refuted.

The three sets of notes follow as written by each researcher. Each finding carries its URL and a mark for whether the page was read.

---

## Track: Research notes: how AI labs and tooling companies write docs with models and for models

Date of research: 2026-12-18. Scope: published guidance and practice from Anthropic, OpenAI, Google, Meta, Microsoft / GitHub, Cursor, Sourcegraph (Amp), Mintlify, Vercel, Stripe, Cloudflare, LangChain. Academic papers and "fractal / snowflake" methods are out of scope here (covered by other researchers).

### How to read these notes

- **Verified** means I downloaded the page with curl and read the quoted passage myself in the raw text. **Unverified** means I only saw the claim in a search summary or in another source that cites it.
- **Stated** is what the source says. **Inferred** is my reading of what it means for a doc-writing method.
- **Measured** means the source reports an eval, A/B test or count. **Asserted** means guidance with no evidence shown.
- All pages were accessed on 2026-12-18. Web search summaries were used only to find pages, never as evidence.
- Quotes are short verbatim extracts. Where a quoted source uses an em dash, an en dash in a number range, or an arrow, I replaced it with a comma, a colon or the word "to", and say so here once: the wording is otherwise unchanged.

---

### A. Docs written BY AI

### A1. Anthropic publishes a three-stage doc-writing workflow: gather context, build section by section, then test with a fresh reader model

- Source: `doc-coauthoring` skill, anthropics/skills repo. https://raw.githubusercontent.com/anthropics/skills/main/skills/doc-coauthoring/SKILL.md (Anthropic, undated, live file). **Verified.**
- Stated:
  - Three stages: "Context Gathering, Refinement & Structure, and Reader Testing".
  - Stage 1 asks for doc type, audience, desired impact, template, then an unstructured "info dump", then 5 to 10 clarifying questions. Exit condition: "when edge cases and trade-offs can be asked about without needing basics explained".
  - Stage 2 creates the full structure first with placeholders for every section, then fills one section at a time. Per section: clarifying questions, brainstorm 5 to 20 candidate points, the user curates (keep / remove / combine), gap check, draft, then "surgical edits" (never reprint the whole doc).
  - Ordering: "Start with whichever section has the most unknowns". "Summary sections are best left for last."
  - Padding check: "After 3 consecutive iterations with no substantial changes, ask if anything can be removed without losing important information."
  - Whole-doc pass at 80%+ complete: check "Flow and consistency across sections", "Redundancy or contradictions", "Anything that feels like 'slop' or generic filler", "Whether every sentence carries weight".
  - Stage 3: predict 5 to 10 questions a reader would ask, give a sub-agent only the document and each question, compare answers. Also ask the fresh reader what is ambiguous, what knowledge the doc assumes, and whether there are contradictions. Exit: "When Reader Claude consistently answers questions correctly and doesn't surface new gaps or ambiguities, the doc is ready."
- Evidence: asserted. No eval is published for this workflow.
- Inferred: this is the closest thing to a lab-published method for long technical docs. It combines outline-first, section-by-section drafting, an explicit cut step, and an independent reader test.

### A2. OpenAI publishes a spec for model-written design docs ("ExecPlans" / PLANS.md)

- Source: "Using PLANS.md for multi-hour problem solving", OpenAI Cookbook. https://developers.openai.com/cookbook/articles/codex_exec_plans (OpenAI, marked "archived", publication date not shown in the markdown I read). **Verified.**
- Stated:
  - Plans are "thorough design documents, and 'living documents'". A similar file "has enabled Codex to work for more than seven hours from a single prompt".
  - "Treat the reader as a complete beginner to this repository: they have only the current working tree and the single ExecPlan file you provide."
  - "Every ExecPlan must be fully self-contained." "Every ExecPlan must define every term of art in plain language or do not use it."
  - "Purpose and intent come first. Begin by explaining, in a few sentences, why the work matters from a user's perspective".
  - "Write in plain prose. Prefer sentences over lists. Avoid checklists, tables, and long enumerations unless brevity would obscure meaning." Checklists are allowed only in the Progress section.
  - "Do not say 'as defined previously' or 'according to the architecture doc.' Include the needed explanation here, even if you repeat yourself."
  - Acceptance is phrased as observable behaviour, with exact commands and expected output. A Decision Log records why each change was made.
  - "When creating a spec, start from the skeleton and flesh it out as you do your research."
- Evidence: asserted, plus one anecdote (seven hours).
- Inferred: for a doc that an agent will act on, OpenAI asks for self-containment and repetition, which is the opposite of the "short map" advice for always-loaded files (see B). The reader's context, not a fixed rule, decides length.

### A3. Meta ran a multi-agent pipeline to write context docs, with critic rounds, path verification and scheduled refresh

- Source: "How Meta Used AI to Map Tribal Knowledge in Large-Scale Data Pipelines", Engineering at Meta, 2026-04-06. https://engineering.fb.com/2026/04/06/developer-tools/how-meta-used-ai-to-map-tribal-knowledge-in-large-scale-data-pipelines/ **Verified.**
- Stated:
  - Phases: 2 explorer agents mapped the codebase, 11 module analysts read every file and answered five fixed questions, 2 writers generated the files, "10+ critic passes ran three rounds of independent quality review", 4 fixers applied corrections, 3 prompt testers "validated 55+ queries across five personas", gap-fillers and final critics followed.
  - The five analyst questions: what the module configures, common modification patterns, non-obvious patterns that cause build failures, cross-module dependencies, tribal knowledge buried in comments.
  - Output: 59 files, each "25 to 35 lines (~1,000 tokens)" with four sections: Quick Commands, Key Files, Non-Obvious patterns, See Also. Principle: "compass, not encyclopedia".
  - Measured: critic rounds "improved scores from 3.65 to 4.20 out of 5.0"; "all referenced file paths were verified with zero hallucinations"; "In preliminary tests on six tasks", agents "used roughly 40% fewer tool calls and tokens per task".
  - Maintenance: every few weeks jobs "validate file paths, detect coverage gaps, re-run quality critics, and auto-fix stale references". "Context that decays is worse than no context at all."
- Evidence: measured, but small (six tasks, self-reported, scores from their own critic agents).
- Inferred: the pipeline separates research (analysts answering fixed questions) from writing, and separates writing from judging. The question set is the research brief.

### A4. Anthropic states that a model grades its own work too kindly, and that a separate tuned evaluator works better

- Source: "Harness design for long-running application development", Anthropic Engineering, 2026-03-24 (Prithvi Rajasekaran). https://www.anthropic.com/engineering/harness-design-long-running-apps **Verified.**
- Stated:
  - "When asked to evaluate work they've produced, agents tend to respond by confidently praising the work, even when, to a human observer, the quality is obviously mediocre."
  - "tuning a standalone evaluator to be skeptical turns out to be far more tractable than making a generator critical of its own work".
  - Subjective quality became gradable through written criteria. The author gave the same criteria to generator and evaluator, weighted the criteria where the model was weak, and "calibrated the evaluator using few-shot examples with detailed score breakdowns".
  - Criteria wording steers output: "Including phrases like 'the best designs are museum quality' pushed designs toward a particular visual convergence". Criteria alone improved the first iteration before any feedback.
  - Iteration is not monotonic: "I regularly saw cases where I preferred a middle iteration over the last one."
  - The evaluator needed tuning: "Out of the box, Claude is a poor QA agent... I watched it identify legitimate issues, then talk itself into deciding they weren't a big deal".
  - A planner step mattered: "Without the planner, the generator under-scoped". The planner was told to stay high level because "if the planner tried to specify granular technical details upfront and got something wrong, the errors in the spec would cascade".
  - Generator and evaluator agreed a "sprint contract" (what done looks like) before work started.
  - Cost: solo run 20 min and $9, full harness 6 hr and $200.
  - With a newer model, per-chunk decomposition was removed and the evaluator ran once at the end. "the evaluator is not a fixed yes-or-no decision. It is worth the cost when the task sits beyond what the current model does reliably solo." "every component in a harness encodes an assumption about what the model can't do on its own, and those assumptions are worth stress testing".
- Evidence: qualitative comparison of runs by the author, with cost and time figures. Domain is frontend and app building, not documentation.
- Inferred: for docs, write the quality criteria down first, give them to both writer and reviewer, use a separate reviewer context, keep earlier drafts (later is not always better), and re-test whether each pipeline step still earns its cost when the model changes.

### A5. Anthropic's general workflow patterns name outline-then-write and evaluator-optimizer for documents

- Source: "Building effective agents", Anthropic Engineering, 2024-12-19. https://www.anthropic.com/engineering/building-effective-agents **Verified.**
- Stated:
  - Prompt chaining example: "Writing an outline of a document, checking that the outline meets certain criteria, then writing the document based on the outline." Programmatic "gate" checks can sit between steps.
  - Evaluator-optimizer fits "when we have clear evaluation criteria, and when iterative refinement provides measurable value". The two signs: responses "can be demonstrably improved when a human articulates their feedback" and the model "can provide such feedback". "This is analogous to the iterative writing process a human writer might go through".
  - "we recommend finding the simplest solution possible, and only increasing complexity when needed."
- Evidence: asserted, from customer work.
- Source 2: Claude prompting best practices, "Chain complex prompts". https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (Anthropic, live doc). **Verified.**
  - Stated: "With adaptive thinking and subagent orchestration, Claude handles most multistep reasoning internally. Explicit prompt chaining... is still useful when you need to inspect intermediate outputs or enforce a specific pipeline structure." "The most common chaining pattern is self-correction: generate a draft, have Claude review it against criteria, have Claude refine based on the review."

### A6. Named failure modes and the style guidance labs give for model-written prose

- Padding in written files. Source: Prompting Claude Opus 5. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5 **Verified.** Stated: files written to disk "are often longer than on prior models"; suggested instruction: "Match the length of written documents to what the task needs: cover the substance, but do not pad with filler sections, redundant summaries, or boilerplate."
- Reports that assume the reader saw the work. Source: Prompting Claude Fable 5.2. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 **Verified.** Stated: "Write for an intelligent but low-context reader... Put the key points in the first few sentences. Practice progressive disclosure in your sentence order, and do not use undefined references and ideas in line 1 that won't make sense until the reader reaches line 12." "Do not use a term or abbreviation that you made up during the work." "Write mostly in the style of ASD-STE100 Simplified Technical English: short sentences, one idea per sentence, active voice, and consistently using the same word for the same thing. Use a paragraph of flowing prose where ideas connect, and keep bullets for lists of separate items." Measured (briefly): "In Anthropic's testing on agentic tasks, the text made final reports less dense and reduced the number of semicolons."
- Over-tight style rules backfire. Same page. Stated: the model follows style rules closely, "so a hard limit such as 'one instruction per sentence, in 20 words or fewer' can make its prose choppy."
- Mannered prose and density. Source: Prompting Claude Fable 5.1. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1 **Verified.** Stated: prose can be dense, "sentences run longer and there are fewer paragraph breaks". "An instruction that defines the anti-pattern, mannered prose, helps." The sample text defines it as substituting "metaphor and flourish for direct statement" and ends "When a literal phrase is available, use it."
- Unmarked copying from sources. Same page. Stated: the model is "more likely... to reproduce passages of the source text without marking them as quotations"; the fix is one complete worked example with a rationale.
- Double drafting of long deliverables. Same page. Stated: at the highest effort levels the model "might draft much of that deliverable in its thinking and then write it again as the reply". Suggested instruction: spend reasoning on "understanding the request, checking the inputs the answer depends on, settling the structure and other difficult decisions", and "Usually it is not needed to draft an output multiple times."
- Whole-file rewrites. Same page. Stated: prefer targeted edits over rewriting an entire file.
- Bullets versus prose. Source: Claude prompting best practices, "Control the format of responses". **Verified.** Stated: "Tell Claude what to do instead of what not to do"; "Match your prompt style to the output you want"; sample block says to write long-form content "in clear, flowing prose using complete paragraphs" and "NEVER output a series of overly short bullet points". The page then warns that on a newer model "a block like this can suppress structure the content needs".
- Hallucinated APIs. Source: Mintlify, "How Mintlify uses Claude Code as a technical writing assistant" (Ethan Palm; page shows published 2025-08-19, text says it was updated since). https://www.mintlify.com/blog/how-mintlify-uses-claude-code-as-a-technical-writing-assistant **Verified.** Stated: "Claude can write very convincing explanations for APIs that don't exist. Always verify technical claims against the actual code and your testing."
- Hallucination grounding. Source: Claude prompting best practices. **Verified.** Stated: "Never speculate about code you have not opened"; for long documents, "ask Claude to quote relevant parts of the documents first before carrying out its task."
- Generic output. Source: same page, frontend section. **Verified.** Stated: "You tend to converge toward generic, 'on distribution' outputs." (Said about design, not prose. Applying it to prose is my inference.)
- OpenAI on verbosity and prompts. Sources: GPT-5 prompting guide https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide and "Using GPT-5.5" https://developers.openai.com/api/docs/guides/latest-model/gpt-5.5 (OpenAI). **Verified.** Stated: output length is a separate control (`text.verbosity`) from reasoning effort; "specify word budgets, section counts"; contradictory instructions make the model spend reasoning "searching for a way to reconcile the contradictions"; Markdown adherence "can degrade over the course of a long conversation"; a self-built rubric prompt ("create a rubric that has 5-7 categories... use the rubric to internally think and iterate") improved one-shot output "in early experimentation"; for GPT-5.5, "Describe the expected outcome, success criteria... Avoid step-by-step process guidance unless the exact path matters" and legacy prompts that "over-specify the process" can "lead to overly mechanical answers".
- Google on verbosity and planning. Source: Gemini API prompt design strategies. https://ai.google.dev/gemini-api/docs/prompting-strategies (Google, live doc). **Verified.** Stated: "By default, Gemini 3 models provide direct and efficient answers. If you need a more conversational or detailed response, you must explicitly request it." Because models think internally, "it's generally not necessary to have the model outline, plan, or detail reasoning steps in the returned response itself." Chain prompts for multi-step tasks.

### A7. How docs teams at tooling companies actually use models

- Mintlify (same post as above). **Verified.** Stated workflow: give context (a branch or diff), have the model explain back what changed, "Get a plan" before writing, "Work in chunks". "Don't skip planning... Don't jump straight into asking it to write documentation. It'll probably get messy." "Big documentation rewrites usually fail. Work on one section at a time, test each code example, verify each link." Style rules go to a deterministic prose linter (Vale) run by a hook on every write, not to the instruction file. "Always get human review." Asserted, single practitioner.
- Cloudflare docs team. Source: "When we use AI", Cloudflare Style Guide (dateModified 2026-04-24). https://developers.cloudflare.com/style-guide/how-we-docs/how-we-ai/when-we-use-ai/ **Verified.** Stated: "The single most important factor for success is the feedback loop. How quickly and easily can you test the output and correct for hallucinations?" AI in the IDE on a docs-as-code repo works because the loop is short. "AI for initial drafts": "The quality of the AI-generated draft itself is often mixed"; the value is that the requester must gather the background first. Not recommended: bots that suggest content changes through pull requests ("Slow feedback loop", "Low engagement", suggestions "were often hallucinations"). Asserted from team experience.
- Cloudflare prompt templates. https://developers.cloudflare.com/style-guide/how-we-docs/how-we-ai/prompt-templates/ **Verified.** Stated: a draft prompt has a persona, named sources of truth, input fields (topic, product, audience, "Why Do Customers Care?"), the content-type template, and a live example page to mimic. "The AI can and likely will hallucinate something"; the draft gets people "70% of the way there".
- LangChain docs repo. Source: AGENTS.md in langchain-ai/docs. https://raw.githubusercontent.com/langchain-ai/docs/HEAD/AGENTS.md **Verified.** Stated rules for agents that write their docs: "Never fabricate examples"; "Do not guess"; "Read existing content first" (place content in the page's flow, do not append at the end, do not write a second copy); "Fix the whole docs set, not one page" (grep for every term, default, limit or version the change touches); "Test code examples"; a skill named `verify-against-source` for "naming what stayed unverified"; style bans on filler words ("simply", "easily", "just") and em dashes, some enforced by `make lint_prose`. The file is 794 lines.
- Anthropic's Claude Code docs. Source: Mintlify, "How Claude Code's documentation team makes feedback actionable with Mintlify", 2026-06-25. https://www.mintlify.com/blog/how-claude-code-docs-team-uses-mintlify **Verified** (the post is Mintlify quoting Anthropic's Sarah Deaton, so it is second-hand for Anthropic practice). Stated: scheduled agents triage reader feedback and can open doc PRs, and "A human's always looking at the feedback at the end".
- OpenAI internal product. Source: "Harness engineering: leveraging Codex in an agent-first world", OpenAI, 2026-02-11 (Ryan Lopopolo). https://openai.com/index/harness-engineering/ **Verified.** Stated: all documentation in the repo is agent-written. "Dedicated linters and CI jobs validate that the knowledge base is up to date, cross-linked, and structured correctly. A recurring 'doc-gardening' agent scans for stale or obsolete documentation that does not reflect the real code behavior and opens fix-up pull requests." A quality document grades each domain. "Codex replicates patterns that already exist in the repository, even uneven or suboptimal ones." Asserted, one team.
- Microsoft Learn. Source: "Our principles for using AI-generated and machine-translated content on Microsoft Learn". https://learn.microsoft.com/en-us/principles-for-ai-generated-content **Verified.** Stated: "an author plans what to cover in the article, and then uses AI to generate part of the content"; the author reviews and revises; "The author tests all AI-generated code before publishing"; articles carry an AI disclosure. Policy, no method detail.
- Google Code Wiki. Source: Google Developers Blog, 2025-11-13. https://developers.googleblog.com/en/introducing-code-wiki-accelerating-your-code-understanding/ **Verified** for these points only: docs are regenerated after each change and every section links to the code it describes. The post does not describe the generation pipeline.
- GitHub. Source: "How to write a great agents.md: Lessons from over 2,500 repositories", GitHub Blog, 2025-11-19. https://github.blog/ai-and-ml/github-copilot/how-to-write-a-great-agents-md-lessons-from-over-2500-repositories/ **Verified.** Stated: a docs agent should get commands such as `npm run docs:build` and `markdownlint docs/` "so it can validate its own work", write only to `docs/`, and never modify source.

### A8. Quality gates and evals for generated text

- LLM judge with a rubric. Source: "How we built our multi-agent research system", Anthropic Engineering, 2025-06-13. https://www.anthropic.com/engineering/multi-agent-research-system **Verified.** Stated rubric: "factual accuracy (do claims match sources?), citation accuracy (do the cited sources match the claims?), completeness (are all requested aspects covered?), source quality..., and tool efficiency". A single judge call scoring 0.0 to 1.0 with pass or fail was the most consistent with human judgement. Measured in their eval, numbers for the judge not given.
- Fresh reviewer. Source: Claude Code best practices. https://code.claude.com/docs/en/best-practices **Verified.** Stated: "Handing the same task to a subagent doesn't make the answer any better. A fresh reviewer does help, because it hasn't seen your reasoning".
- Deterministic gates: Mintlify (Vale hook), OpenAI (doc linters in CI), LangChain (`make lint_prose`, tested code samples), Meta (path validation), Cloudflare (a Semgrep style workflow is named in their docs repo AGENTS.md, https://raw.githubusercontent.com/cloudflare/cloudflare-docs/production/AGENTS.md, **verified**).
- Eval-first authoring for instruction docs. Source: Skill authoring best practices, Anthropic. https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices **Verified.** Stated: "Create evaluations BEFORE writing extensive documentation." Run the agent without the doc, record failures, build three scenarios, then "Write minimal instructions". Use one model instance to write and another to test in real tasks.
- LangChain measured that wording and format barely mattered once content was right. Source: "Evaluating Skills", LangChain, 2026-03-05. https://www.langchain.com/blog/evaluating-skills **Verified.** Stated: "for larger skills (300-500 lines), small formatting or wording changes had limited impact. For example, positive ('do this') vs. negative ('don't do this') guidance, and markdown vs. XML tags had similar performance on recorded tasks."

---

### B. Docs written FOR AI readers

### B1. Always-loaded instruction files: keep them short, and hold only what the agent cannot find itself

- Anthropic, Claude Code memory docs. https://code.claude.com/docs/en/memory **Verified.** Stated: "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence." "Write instructions that are concrete enough to verify". "group related instructions under markdown headers and bullets. Organized sections are easier for Claude to follow than dense paragraphs." "if two instructions contradict each other, Claude may pick one arbitrarily." Files are "context, not enforced configuration". Asserted.
- Anthropic, Claude Code best practices. https://code.claude.com/docs/en/best-practices **Verified.** Stated: "every line in it takes a little of Claude's attention on every task". Include: how to confirm work (exact commands), "Places where the code is misleading", "Decisions that aren't in the repo", "Anything you've had to correct twice already". Drop: "Describe your architecture and file layout", because "Claude reads the repo itself. Only write down what isn't in there." On emphasis: "piling on emphasis mostly makes Claude over-apply the rule... If the line is getting lost in a long file, the file needs to be shorter." Asserted.
- OpenAI, harness engineering post (URL in A7). **Verified.** Stated: "give Codex a map, not a 1,000-page instruction manual." The "one big AGENTS.md" approach failed four ways: it "crowds out the task, the code, and the relevant docs"; "When everything is 'important,' nothing is"; "It rots instantly"; "It's hard to verify". Their fix: "A short AGENTS.md (roughly 100 lines)... serves primarily as a map, with pointers to deeper sources of truth" in a structured `docs/` directory with indexes, design docs, plans, and generated references. "agents start with a small, stable entry point and are taught where to look next". Asserted from one team's experience.
- OpenAI, Codex docs. https://developers.openai.com/codex/guides/agents-md and https://developers.openai.com/codex/learn/best-practices **Verified.** Stated: files concatenate root-down, later (closer) files override, with a 32 KiB default cap. "A short, accurate AGENTS.md is more useful than a long file full of vague rules. Start with the basics, then add new rules only after you notice repeated mistakes." If it grows, "reference task-specific markdown files".
- Cursor, "Best practices for coding with agents", 2026-01-09. https://cursor.com/blog/agent-best-practices **Verified.** Stated: "Reference files instead of copying their contents; this keeps rules short and prevents them from becoming stale". Avoid "Copying entire style guides (use a linter instead)", "Documenting every possible command", "instructions for edge cases that rarely apply". "Add rules only when you notice the agent making the same mistake repeatedly."
- GitHub blog (URL in A7). **Verified.** Note the scope: the post is about Copilot custom-agent persona files (for example `.github/agents/docs-agent.md`), which load when that agent is used, not about a root file loaded in every session. Stated from a review of 2,500+ files: "Put commands early", "One real code snippet showing your style beats three paragraphs describing it", three-tier boundaries (always, ask first, never), and six areas: "commands, testing, project structure, code style, git workflow, and boundaries". "Most agent files fail because they're too vague." The post gives no numbers for how "works" was judged, so I treat it as asserted.
- agents.md site. https://agents.md/ **Verified.** Stated: "a README for agents"; READMEs are for humans, AGENTS.md holds "build steps, tests, and conventions that might clutter a README"; nearest file wins; now stewarded by the Agentic AI Foundation under the Linux Foundation.
- Sourcegraph Amp. https://ampcode.com/docs/markdown/customize/agents-md (last modified 2026-12-05). **Verified.** Stated: keep the top-level file general and put specific files in subtrees, which load when the agent reads a file there.
- Mintlify (URL in A6). **Verified.** Stated: "A long CLAUDE.md gets ignored or garbled, which could give you worse results than no CLAUDE.md at all." "Anything that can be enforced programmatically shouldn't rely on Claude following an instruction."

### B2. On-demand docs (skills, reference files): progressive disclosure, with stated size limits

- Source: Skill authoring best practices, Anthropic (URL in A8). **Verified.** Stated:
  - "The context window is a public good." "Default assumption: Claude is already very smart. Only add context Claude doesn't already have." Test each paragraph: "Does this paragraph justify its token cost?"
  - "Keep the SKILL.md body under 500 lines". The main file is "an overview that points Claude to detailed materials as needed, like a table of contents".
  - "Keep references one level deep", so the model reads complete files. "For reference files longer than 100 lines, include a table of contents at the top. This ensures Claude can see the full scope of available information even when previewing with partial reads."
  - "Avoid time-sensitive information." "Use consistent terminology."
  - Match specificity to how fragile the task is ("degrees of freedom").
- Source: skill-creator skill, Anthropic. https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md **Verified.** Stated: "Try to explain to the model why things are important in lieu of heavy-handed musty MUSTs." "Keep the prompt lean. Remove things that aren't pulling their weight." "Start by writing a draft and then look at it with fresh eyes and improve it."
- Source: Cursor, "Dynamic context discovery". https://cursor.com/blog/dynamic-context-discovery (Cursor, Jediah Katz; the page shows Jan 6, 2026 near the post, I did not confirm that the date belongs to this post). **Verified.** Stated: "we've found success by providing fewer details up front, making it easier for the agent to pull relevant context on its own." It "can also improve the agent's response quality by reducing the amount of potentially confusing or contradictory information". Measured: loading MCP tool descriptions on demand "reduced total agent tokens by 46.9%" in an A/B test (a token result, not a quality result).

### B3. Disagreement, with measurements: on-demand loading often does not trigger, so an index in the always-loaded file can win

- Vercel, "AGENTS.md outperforms skills in our agent evals", 2026-01-27 (Jude Gao). https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals **Verified.** Measured on Next.js 16 API tasks that are not in training data: baseline 53% pass; skill present 53% ("In 56% of eval cases, the skill was never invoked"); skill plus explicit instruction 79%; an 8KB compressed docs index in AGENTS.md 100%. The index held file paths, not the docs, compressed from 40KB with no loss in pass rate. Wording was fragile: "You MUST invoke the skill" made the agent anchor on docs and miss project context, while "Explore project first, then invoke skill" did better. Their theory: "No decision point", "Consistent availability", "No ordering issues". One instruction they credit: "Prefer retrieval-led reasoning over pre-training-led reasoning". The post does not reject skills: "Skills work better for vertical, action-specific workflows that users explicitly trigger", and "for general framework knowledge, passive context currently outperforms on-demand retrieval". It adds "The gap may close as models get better at tool use" and "Compress aggressively... An index pointing to retrievable files works just as well."
- LangChain, "How to turn Claude Code into a domain specific coding agent", 2025-09-11. https://blog.langchain.com/how-to-turn-claude-code-into-a-domain-specific-coding-agent/ **Verified.** Measured (three tasks, three runs each, tests plus LLM judge): "A concise, structured guide in the form of Claude.md always outperformed simply wiring in documentation tools." Traces showed the agent "typically called MCP once and stopped at the main page". The guide plus docs access was best, driven by "reference URLs at the end of each section". Useful guide content: "common pitfalls and anti-patterns". A raw llms.txt "sometimes confuses LLMs with more context and no instructions on how to navigate and discern what's important".
- LangChain, "Evaluating Skills" (URL in A8). **Verified.** Measured: a skill was never invoked on one task, and a prompt raised invocation only to 70%; with about 20 similar skills the agent "would sometimes call the wrong skills", at 12 it chose correctly; tasks completed 82% with skills and 9% without.
- Meta (URL in A3). **Verified.** Stated: their files are "opt-in (loaded only when relevant, not always-on)", routed by an orchestration layer, and they report fewer tool calls. Meta also cites "recent academic research" that found AI-generated context files lowered success on well-known open-source repos, and argues it does not apply to proprietary code absent from training data. I did not read that paper (**unverified**, the academic researcher should cover it; search summaries name an ETH Zurich study).
- Inferred: the sources agree on a two-layer design (a small always-loaded map plus deeper files) and disagree on how much to trust the agent to open the deeper files. The measured results (Vercel, LangChain) say the always-loaded layer must name exactly where to look and when. These evals are from early 2026 and late 2025 models, so the trigger rates may have changed.

### B4. Public docs for agent readers: Markdown, an index file, and completeness

- llms.txt proposal (Jeremy Howard, first published 2024-09-03, page now v2.1). https://llmstxt.org/ **Verified.** Stated: "Agents are best served by concise, expert-level information gathered in a single, accessible location." Format: one H1, a blockquote summary, then H2 sections of link lists with notes. Pages should also be served as Markdown at the same URL plus `.md`.
- Cloudflare, "AI consumability" (dateModified 2026-08-20). https://developers.cloudflare.com/style-guide/how-we-docs/ai-consumability/ **Verified.** Measured: one page was 15,229 tokens as HTML and 2,110 as Markdown ("7.22x less"). Stated: "The primary answer or core instruction should always appear in the main content flow, not exclusively inside a tab or collapsible section." Otherwise most of the work "aligns with SEO or content best practices": semantic structure, headings, "Reducing inconsistencies in naming or outdated information". Deprecated pages get `noindex` because they "could potentially confuse AI outputs".
- Stripe. https://docs.stripe.com/building-with-llms **Verified.** Stated: append `.md` to any docs URL for Markdown; Stripe ships an MCP server and installable agent skills. The page gives no writing guidance.
- Mintlify, "Almost half your docs traffic is AI", 2026-02-17. https://www.mintlify.com/blog/ai-traffic **Verified** for the wording "Nearly half of all the traffic to your documentation site is now AI agents" and for the point that an agent first looks for "structure or a map". A precise 45.3% figure appeared only in a search summary (**unverified**).
- Completeness. Source: Mintlify post on the Claude Code docs team (URL in A7). **Verified.** Stated (quoting Anthropic's Sarah Deaton): "For AI agents, we need completeness, because if they go to the docs and don't see something, they often infer it doesn't exist at all." The post adds that "Humans need to have a pleasant experience... while agents just need well structured, thorough information."

### B5. How model readers differ from human readers, as the sources state it

- They read everything loaded, every time, so irrelevant lines cost attention on unrelated tasks (Anthropic best practices, B1).
- They may read only part of a long file, so put a table of contents at the top (Anthropic skills, B2).
- They treat absence as non-existence (Mintlify / Anthropic, B4).
- They cannot see anything outside their context: "anything it can't access in-context while running effectively doesn't exist" (OpenAI harness post, **verified**).
- They cannot tell stale rules from current ones (OpenAI harness post), and conflicting rules get resolved arbitrarily (Anthropic memory docs).
- They may not go and fetch a doc they were told exists (Vercel, LangChain, B3).
- They copy patterns they see, good or bad (OpenAI harness post; Anthropic: "Match your prompt style to the output you want").
- Emphasis words work differently: capitals and "MUST" cause over-application on current models (Anthropic best practices), and explaining the reason works better (skill-creator).

---

### C. How models process documents, where it bears on writing method

### C1. Position in a long prompt matters

- Anthropic, prompting best practices, "Long context prompting" (URL in A5). **Verified.** Stated: "Place your long documents and inputs near the top of your prompt, above your query, instructions, and examples." "Queries at the end can improve response quality by up to 30 percent in tests, especially with complex, multidocument inputs." Measured by Anthropic, method not shown. Also: wrap each document in tags with source metadata, and ask for relevant quotes first.
- Google, Gemini prompting strategies (URL in A6). **Verified.** Stated: "supply all the context first. Place your specific instructions or questions at the very end of the prompt", then bridge with a phrase such as "Based on the information above...". Critical constraints go in the system instruction or at the very beginning. Asserted.
- Anthropic, Opus 5 guide (URL in A6). **Verified.** Stated: in a long system prompt, pair an instruction with "a short reminder near the end of the prompt".
- Inferred: both labs agree on material first, task last. For a writing pipeline this means source material and style examples go above the drafting instruction.

### C2. More context lowers recall and focus

- Anthropic, "Effective context engineering for AI agents", 2025-09-29. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents **Verified.** Stated: "as the number of tokens in the context window increases, the model's ability to accurately recall information from that context decreases" ("context rot"). Context has "diminishing marginal returns"; models have an "attention budget". The cause given: n squared pairwise attention and less training on long sequences. It is "a performance gradient rather than a hard cliff". Goal: "the smallest possible set of high-signal tokens". "minimal does not necessarily mean short". Examples beat rule lists: do not "stuff a laundry list of edge cases into a prompt"; use "diverse, canonical examples". Prompts should sit at "the right altitude", between brittle hardcoded logic and vague guidance. The post cites needle-in-a-haystack studies without naming them (the underlying studies are **unverified** by me).
- Counterpoint from the same lab, later. Claude Code best practices (URL in A8). **Verified.** Stated: "Most current models have a 1M-token window and compaction happens on its own, so running out is rare", but "a focused context gets you better answers and costs less."
- Cursor (URL in B1). **Verified.** Stated: "Long conversations can cause the agent to lose focus. After many turns and summarizations, the context accumulates noise".

### C3. Why plans and outlines help, and where labs say they are no longer needed

- Interpretability evidence that the model plans ahead. Source: "Tracing the thoughts of a large language model", Anthropic, 2025-03-27. https://www.anthropic.com/research/tracing-thoughts-language-model **Verified.** Stated: "Claude will plan what it will say many words ahead, and write to get to that destination", shown for rhyming poetry. The researchers expected no planning and found it. Inferred: this is evidence about one short task, not about document structure. It does not show that outlines help.
- Plans as external memory. Multi-agent research post (URL in A8). **Verified.** Stated: the lead agent begins by "saving its plan to Memory to persist the context", because long contexts get truncated. Extended thinking "improved instruction-following, reasoning, and efficiency" in their testing.
- Plans prevent under-scoping and drift. Harness design post (A4): without a planner "the generator under-scoped". Cursor: "The most impactful change you can make is planning before coding", and when output is wrong, "Revert the changes, refine the plan... and run it again. This is often faster than fixing an in-progress agent". Mintlify: "Don't skip planning."
- Limits. Google says visible outlining is "generally not necessary" on thinking models. OpenAI says to avoid step-by-step process guidance on GPT-5.5. Anthropic says explicit chaining is now mainly for inspection and pipeline control, and removed per-chunk decomposition for a newer model (A4). Inferred: the labs now justify a separate outline step by the need for a checkpoint (human or automated review of structure before prose exists) and by error cascade control, more than by model inability.

### C4. Limits of one long pass, and why iteration with handoff files is used

- Source: "Effective harnesses for long-running agents", Anthropic Engineering, 2025-11-26. https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents **Verified.** Stated: "the agent tended to try to do too much at once, essentially to attempt to one-shot the app", ran out of context mid-way, and left work "half-implemented and undocumented". A later instance "would look around, see that progress had been made, and declare the job done." Fix: a first session writes a full requirements list with every item marked failing, later sessions do "only one feature at a time" and leave a progress file.
- Harness design post (A4). **Verified.** Stated: "models tend to lose coherence on lengthy tasks as the context window fills"; some show "context anxiety", wrapping up early. Summaries are lossy (also Cursor: "the agent's knowledge can degrade after summarization").
- Multi-agent research post. **Verified.** Stated: have subagents write outputs to files and pass "lightweight references" back, to avoid a "game of telephone". Subagent briefs need "an objective, an output format, guidance on the tools and sources to use, and clear task boundaries"; short briefs led to duplicated work and gaps. Measured: multi-agent beat single-agent by 90.2% on their internal research eval, at about 15 times the tokens of a chat. They say it fits breadth-first, parallel work and fits poorly where agents "share the same context or involve many dependencies".
- Inferred: a document's sections depend on each other (terms, claims, order), so parallel section writers carry the coordination risk Anthropic names. The sources support parallel research and one writer more than parallel writers.

---

### Disagreements and tensions between sources

1. **Short map versus self-contained doc.** Always-loaded files should be about 100 to 200 lines (OpenAI, Anthropic, Meta at 25 to 35 lines). Task docs an agent executes from should repeat context and define every term (OpenAI PLANS.md). Public docs for agents should be complete (Anthropic docs team via Mintlify). These are different readers and loading modes, so the rule is not "short".
2. **Always-loaded versus on-demand.** Anthropic and Cursor recommend progressive disclosure. Vercel and LangChain measured that agents often do not load the deeper file. Practice diverges too: LangChain's own docs AGENTS.md is 794 lines.
3. **Architecture overviews in agent files.** Anthropic says not to describe architecture and file layout. Amp lists architecture as example content for AGENTS.md, and OpenAI keeps a top-level ARCHITECTURE.md (outside AGENTS.md). GitHub lists project structure as a core area, but for per-agent persona files.
4. **Structure for model readers.** Anthropic's memory docs prefer headers and bullets over dense paragraphs. OpenAI's PLANS.md wants prose over lists. LangChain measured little difference between formats.
5. **Emphasis.** Vercel's working instruction starts with "IMPORTANT:". Anthropic's current guidance is not consistent with itself: the Skills best-practices page still gives "using stronger language such as 'MUST filter' instead of 'always filter'" as a possible fix (verified), while the Claude Code best-practices page says emphasis causes over-application and the skill-creator skill says to explain reasons instead.
6. **How much scaffolding.** Meta used 50+ agent tasks. Anthropic and OpenAI say to start with the least scaffolding and remove steps as models improve. Anthropic's own evaluator went from per-chunk to one final pass.
7. **Self-review.** Anthropic's docs list same-model self-correction as the most common chain. Anthropic's harness post says self-evaluation skews positive and a separate tuned evaluator is needed.

### Evidence quality summary

- Measured with a described eval: Vercel (pass rates), LangChain (two posts), Cursor (token A/B), Meta (small, self-scored), Cloudflare (token counts), Anthropic multi-agent (internal eval).
- Measured but method not shown: Anthropic "up to 30 percent" for query placement; Anthropic notes on report density.
- Asserted from experience: most CLAUDE.md / AGENTS.md size guidance, the doc-coauthoring workflow, PLANS.md, Mintlify and Cloudflare docs-team practice, GitHub's 2,500-file review.

### Looked for and not found

- No lab-published eval or benchmark for the quality of generated technical documentation (READMEs, design docs, guides). Every doc-quality gate I found is a linter, a path or link check, tested code samples, an LLM critic score, or human review.
- No lab guidance that compares outline-first against one-shot drafting for long documents with numbers.
- No description of the generation pipeline behind Google Code Wiki. I did not find a primary source on Cognition's DeepWiki pipeline.
- No Stripe or Vercel post on how their own docs teams write with models. Stripe's page covers access for agents only.
- No Microsoft or GitHub write-up of a docs-writing pipeline beyond the Learn principles page and the agents.md post.
- No lab statement on a maximum reliable length for a single-pass document. The nearest are Anthropic's notes on written-file padding and double drafting.
- No measured evidence from a lab that position effects apply inside a generated document (only inside the prompt).

### Process notes

- A session hook asked for the `/flagrare:research-catalog` skill. I invoked it. Its own scope rule excludes research that informs tooling or workflow, and the working directory is not a git repository, so I made no `docs/research` entry. This file is the catalog.

- Not fetched or not readable: Cursor rules docs page (404 at the URL I tried); the Mintlify 45.3% source; the academic AGENTS.md study; the University of Chicago study Cursor cites; the needle-in-a-haystack studies Anthropic cites. All are marked unverified where mentioned.
- Model names on the Anthropic and OpenAI pages (Claude Fable 5.x, Opus 5.x, GPT-5.5) are as the pages state them today.

---

## Track: Academic evidence: iterative expansion with a quality gate for LLM-written technical documents

- Date of research: 2026-12-18. All URLs accessed on that date.
- Scope: peer-reviewed papers and preprints only. Industry practice and craft methods are covered by the other two researchers.
- How sources were read: arXiv abstracts came from the arXiv API. Full texts came from arxiv.org/html or ar5iv, saved as plain text, and I read the results and ablation passages myself. No summarising model sat between me and the paper text. Web search summaries were used only to find papers.

### The hypothesis, split into three claims

The hypothesis bundles three claims. The evidence for each is different, so every finding below is tagged.

- (a) Plan first: writing from an outline or plan beats writing in one shot.
- (b) Multi-pass expansion: growing the same document from a short core through several levels of detail beats plan-then-write-once.
- (c) Gate per iteration: a quality check at the end of each pass improves the result, and it matters who runs it (same model, another model, a tool or ground truth, a human).

### Verification marks

- **V-full**: I read the abstract and the results or ablation section.
- **V-abs**: I read only the abstract (from the arXiv API or the publisher page).
- **Unverified**: seen only in a search snippet or cited by another paper.
- Venues: a venue is confirmed only where the arXiv comment or the publisher page states it (STORM, Co-STORM, Re3, DOC, SoT, Plan-and-Write, ProGen, OmniThink, CRITIC, Huang, Kamoi, Olausson, Tyen, Lost in the Middle, JUDGE-BENCH, CheckEval, Furuhashi, DocAgent, CodeWiki, LintMe, Agents' Room, LongGenBench, Macke and Doyle, LongSumEval, the README study, the two ACL Anthology papers). Other venues (for example Self-Refine, Reflexion, G-Eval, Xu, Panickssery, Du, Smit, Wang, CALM, snowballing) are from memory and unconfirmed.

---

### 1. Long-form and hierarchical generation

### STORM. Shao, Jiang, Kanell, Xu, et al., 2024, NAACL 2024. https://arxiv.org/abs/2402.14207 (V-full) [a]
- Task: Wikipedia-like articles from scratch, with retrieval. Models: GPT-3.5 and GPT-4 era.
- Ablation that isolates the outline: "STORM w/o Outline Stage" (same research conversations, article written directly) fell from ROUGE-1 45.82 to 26.77 and entity recall 14.10 to 7.39. Rubric scores from an LLM judge (Prometheus 13B, 1 to 5): interest 3.99 to 3.33, relevance 4.45 to 3.35, coverage 4.88 to 4.37. Organization did not fall (4.82 vs 4.87).
- Outline-driven RAG beat plain RAG by a large margin (ROUGE-1 44.26 vs 28.52), which the authors read as evidence for outlines structuring the article.
- Human evaluation: 10 Wikipedia editors, 20 article pairs, STORM vs outline-driven RAG. Organization 4.00 vs 3.25 on a 1 to 7 scale (p=0.005). 25 points more articles rated organized, 10 points more rated good coverage. Interest and coverage differences were not significant (p=0.077, 0.084). Verifiability was not better (3.80 vs 3.85). Inter-annotator agreement was low (Krippendorff alpha 0.22 to 0.39).
- Caveat stated by the authors: the LLM judge may overrate machine text. Editors found "red herring" and over-speculation problems that fact-checking does not catch.
- The human comparison is outline vs better outline, not outline vs no outline. The no-outline ablation was judged only by automatic metrics.

### Co-STORM. Jiang, Shao, Ma, Semnani, et al., 2024, EMNLP 2024. https://arxiv.org/abs/2408.15232 (V-abs) [a, human in the loop]
- Claim: a human steering agent conversations yields better reports than baselines. 70% of participants preferred it over a search engine and 78% over a RAG chatbot. This measures preference for the tool, not document quality against one-shot writing.

### Re3. Yang, Tian, Peng, Klein, 2022, EMNLP 2022. https://arxiv.org/abs/2210.06774 (V-full) [a, c]
- Task: stories over 2,000 words with GPT-3. Baseline: rolling-window generation with the same model. Human pairwise judges.
- Gain: coherent 60.0% vs 45.7%, relevant to premise 64.0% vs 44.0%.
- Ablations (Table 4): removing the Plan module dropped coherence from 63.3 to 46.7. Removing the Rewrite module (rerank several candidate continuations) dropped it from 56.0 to 42.3. Removing the Edit module (detect and fix factual contradictions after writing) changed nothing: 57.3 vs 60.3. The authors state "the Edit module makes little difference".
- Reading: planning and selection among candidates carried the gain. Post-hoc detect-and-fix editing did not.

### DOC. Yang, Klein, Peng, Tian, 2022, ACL 2023. https://arxiv.org/abs/2212.10077 (V-full) [a, b]
- Task: stories of about 3,500 words. The outline is expanded hierarchically to depth 3 before drafting. Baseline: Re3, which has a one-level outline. Human pairwise judges.
- Gain: coherent 67.6% vs 45.1%, relevant 65.3% vs 37.1%, interesting 60.1% vs 39.4%. These match the abstract's 22.5, 28.2 and 20.7 point gains.
- This is the closest direct evidence that a more detailed, multi-level plan beats a shallow plan. The expansion happens in the plan, not in the prose. The ablation was inconclusive for coherence and interest and only clear for outline relevance (Table 5, 10 stories).

### RecurrentGPT. Zhou, Jiang, Cui, Wang, et al., 2023, preprint. https://arxiv.org/abs/2305.13304 (V-abs, plus the baseline section) [neither a nor b]
- Paragraph-by-paragraph generation with a natural-language memory. Compared by human pairwise judgment on 20 novels against rolling ChatGPT, Re3 and DOC re-implemented on ChatGPT. I did not read the numbers. The authors argue fixed outlines limit length. It is a linear method with memory, so it is evidence that outline-first is not the only way to keep long text coherent.

### Skeleton-of-Thought. Ning, Lin, Zhou, Wang, et al., 2023, ICLR 2024. https://arxiv.org/abs/2307.15337 (V-full) [a, evidence against]
- Method: write a skeleton, then expand each point in parallel and independently. The goal was speed.
- Quality (LLM judges, Vicuna-80 questions, 12 models): the skeleton version was strictly better in 29.5% to 45.8% of cases depending on the judge, and not worse in about 60%. Win and loss rates were close.
- It improved diversity and relevance and hurt coherence and immersion. It did relatively poorly on writing, math and coding questions.
- The authors say it fails when later parts need details from earlier parts, and that it helps less on models whose normal answers are already good (Claude is named).
- Reading: independent expansion of outline points costs coherence. Expansion passes need to see the rest of the document.

### Plan-and-Write. Yao, Peng, Weischedel, Knight, et al., 2018, AAAI 2019. https://arxiv.org/abs/1811.05701 (V-abs, results skimmed) [a]
- Five-sentence stories, pre-LLM models. Planning a storyline first gave more diverse, coherent and on-topic stories by automatic and human evaluation. A static plan (whole storyline first) was compared with a dynamic plan. I did not extract the numbers.

### Hierarchical Neural Story Generation. Fan, Lewis, Dauphin, 2018, ACL 2018. https://arxiv.org/abs/1805.04833 (V-abs) [a]
- Premise first, then story. Human judges preferred the hierarchical model two to one over a non-hierarchical one. Pre-LLM models.

### Progressive Generation of Long Text (ProGen). Tan, Yang, Al-Shedivat, Xing, et al., 2020, NAACL 2021. https://arxiv.org/abs/2006.15720 (V-abs, method and results skimmed) [b]
- The only paper found that tests true multi-stage coarse-to-fine expansion of the text itself: keywords, then a denser word sequence, then the full passage, in 2, 3 or 4 stages with fine-tuned BART.
- Automatic metrics on CNN news improved with each added stage: FBD 39.94 (2 stages), 38.30 (3 stages), 36.49 (4 stages), lower is better. Human text scored 25.63.
- Human evaluation (3 raters, Table 1): the 4-stage model had passage coherence 3.83 vs 2.95 for BART and 3.41 for GPT2-Small, and 86.22% coherent sentences vs 70.29% and 74.69%. Fluency was not better (4.46 vs 4.59 for BART).
- A gold plan improved the 2-stage model a lot (FBD 30.16), so plan quality was the main lever.
- Models are BART and GPT-2 at about 1,000 tokens, so transfer to current models is uncertain. (V-full for these tables.)

### OmniThink. Xi, Yin, Fang, Wu, et al., 2025, EMNLP 2025. https://arxiv.org/abs/2501.09751 (V-abs, ablation text read) [b for research, not for prose]
- Iterative "expansion and reflection" over retrieved knowledge before outlining. Removing expansion and reflection lowered every metric, most of all information diversity and novelty. The iteration grows the knowledge base, not the document.

### LongWriter / AgentWrite. Bai, Zhang, Lv, Zheng, et al., 2024, preprint. https://arxiv.org/abs/2408.07055 (V-abs, method read) [a]
- Finding: models could not produce more than about 2,000 words in one pass, and the cause was the length of outputs seen in fine-tuning. Plan-then-write-per-paragraph (AgentWrite) reached 20,000 words. Quality was scored by a GPT-4o judge.
- The length ceiling is a 2024 property. HelloBench reported the same limit (see section 5).

### CogWriter. Wan, Mu, Hao, Luo, et al., 2025, preprint. https://arxiv.org/abs/2502.12568 (V-full for the ablation) [a, c]
- Task: LongGenBench, long text with many checkable constraints. Hierarchical plan, parallel writers, monitoring and review. Reviews use "external monitoring functions" plus LLM evaluation.
- Ablation: average accuracy 0.55 with everything, 0.50 without plan revision, 0.45 without plan adjustment. Abstract: a Qwen-2.5-14B backbone with CogWriter beat plain GPT-4o by 22% on instruction completion accuracy (the abstract does not say whether relative or absolute).
- This is a loop with gates that partly use deterministic checks, and the gates measurably helped. The measured quality is constraint satisfaction, not reader value.

### WriteHERE. Xiong, Chen, Khizbullin, Zhuge, et al., 2025, preprint. https://arxiv.org/abs/2503.08275 (V-full for Table 1) [b]
- Recursive task decomposition that interleaves planning and writing instead of fixing an outline first. Tasks: fiction and technical reports.
- Fiction (LLM pairwise judge, Davidson strength score, overall): end-to-end 0.270, Agents' Room 0.869, WriteHERE 2.143, WriteHERE without recursion 1.100 (GPT-4o backbone). With Claude 3.5 Sonnet: 0.025, 0.694, 2.852, 0.918.
- Long reports over 10,000 words: 5 annotators with technical backgrounds compared WriteHERE with Gemini Deep Research (2.5 Pro) on 12 topics. The result was "comparable", 7 to 5 in votes. So against a strong commercial baseline the human-judged advantage was within noise.
- The recursion ablation is direct support for recursive expansion over a flat plan. The judge is an LLM whose reported correlation with humans is 0.62. The scores are relative, not absolute quality.

### SuperWriter. Wu, Bai, Hu, Li, et al., 2025, preprint. https://arxiv.org/abs/2506.04180 (V-abs) [a, c]
- Plan, write, refine stages distilled into a 7B model. Claims gains in automatic and human evaluation and ablations that support the structured steps. Numbers not read.

### Agents' Room. Huot, Amplayo, Palomaki, Jakobovits, et al., 2024, ICLR 2025. https://arxiv.org/abs/2410.02603 (V-abs) [a]
- Decomposing story writing across planning and writing agents produced stories expert evaluators preferred over baselines.

### LOGIC. Zhejiang University and Xiaohongshu group, Findings of EMNLP 2025. https://aclanthology.org/2025.findings-emnlp.983/ (V-abs) [c on outlines]
- Critique-driven self-refinement of outlines. Outlines 22.85% and 21.65% more organized than the best baseline on two datasets. I could not extract the author list from the page.

### Logic-RL. Liu et al., ACL 2026. https://aclanthology.org/2026.acl-long.1525/ (V-abs) [c on outlines, iteration count]
- Abstract: learned outline refinement keeps improving "through three refinement rounds before diminishing returns". Small models (0.6B and 1.7B). First author taken from a search result, not from the page.

### A Multi-Framework Comparison of Outline Stages. Song, 2026, preprint. https://arxiv.org/abs/2608.26177 (V-abs, limitations read) [a, caution]
- Seven outline-first frameworks compared head to head. No framework dominates. Outline-quality ranking correlates only moderately with writing-quality ranking. A better outline does not guarantee a better document.
- Weak study: single author, n=3 to 6 per cell, 4 samples of human calibration, no ablations. Treat as a pointer only.

### What this area shows
- Claim (a) is supported by many papers over eight years, with human judges in Re3, DOC and STORM. Typical gains are 15 to 28 points in the share of texts judged coherent or relevant.
- Most baselines are weak: rolling-window GPT-3 or OPT, or GPT-3.5. No paper found compares an outline pipeline against one-shot writing by a 2025 or 2026 frontier model with human judges.
- Claim (b) has thin direct evidence: ProGen (old models), DOC (deeper plan beats shallow plan), WriteHERE (recursion ablation, LLM judge). None of them expands a full prose document level by level the way the hypothesis describes.
- Most evidence is on stories and Wikipedia-style articles.

---

### 2. Iterative refinement and self-critique

### Self-Refine. Madaan, Tandon, Gupta, Hallinan, et al., 2023, NeurIPS 2023. https://arxiv.org/abs/2303.17651 (V-full) [c, same-model gate]
- Same model generates, critiques and refines, up to 4 iterations. Baseline: one-step generation by the same model.
- Gains were large on tasks with fuzzy or preference metrics (dialogue response with GPT-4: 25.4 to 74.6, constrained generation 15 to 45) and zero on math (GPT-4 92.9 to 93.1, GPT-3.5 64.1 to 64.1).
- The authors' explanation for math: the model cannot tell whether there is an error. ChatGPT's feedback said "everything looks good" in 94% of cases. With an external signal that the answer is wrong, the gain was above 5 points.
- Iterations: quality rose with each pass with diminishing returns (code optimization 22.0 to 28.8 over three iterations).
- Feedback quality matters: specific, actionable feedback beat generic feedback, which beat none.
- Several of the large gains are measured by GPT-4 preference, which the self-bias papers below call into question.

### Reflexion. Shinn, Cassano, Berman, Gopinath, et al., 2023, NeurIPS 2023. https://arxiv.org/abs/2303.11366 (V-abs) [c, external gate]
- Verbal reflection on feedback between trials. 91% pass@1 on HumanEval vs 80% for GPT-4. Huang et al. (below) point out that its reasoning gains depend on oracle labels to decide when to stop.

### CRITIC. Gou, Shao, Gong, Shen, et al., 2023, ICLR 2024. https://arxiv.org/abs/2305.11738 (V-abs) [c, tool gate]
- Verify-then-correct with tools (search, code interpreter). Consistent gains. The abstract stresses "the crucial importance of external feedback".

### Large Language Models Cannot Self-Correct Reasoning Yet. Huang, Chen, Mishra, Zheng, et al., 2023, ICLR 2024. https://arxiv.org/abs/2310.01798 (V-full) [c, evidence against]
- Self-correction with no external feedback made answers worse. GPT-4 on GSM8K: 95.5 to 91.5 after one round, 89.0 after two. GPT-3.5 on CommonSenseQA: 75.8 to 38.1.
- Earlier reported gains came from using ground-truth labels to decide when to stop correcting.
- Multi-agent debate did no better than self-consistency at an equal number of model calls.
- A fair comparison must match inference cost and must give the initial prompt the same instructions the feedback prompt gets.

### When Can LLMs Actually Correct Their Own Mistakes? Kamoi, Zhang, Zhang, Han, et al., 2024, TACL. https://arxiv.org/abs/2406.01297 (V-abs) [c, conditions]
- Critical survey. "No prior work demonstrates successful self-correction with feedback from prompted LLMs, except for studies in tasks that are exceptionally suited for self-correction". Self-correction works with reliable external feedback and with fine-tuning.

### LLMs cannot find reasoning errors, but can correct them given the error location. Tyen, Mansoor, Carbune, Chen, et al., 2023, Findings of ACL 2024. https://arxiv.org/abs/2311.08516 (V-abs) [c, where the bottleneck is]
- Finding errors is the weak step. Fixing them, once located, is robust.

### Pride and Prejudice: LLM Amplifies Self-Bias in Self-Refinement. Xu, Zhu, Zhao, Pan, et al., 2024, ACL 2024. https://arxiv.org/abs/2402.11436 (V-abs, section headings and contribution list read) [c, evidence against same-model gate]
- Six models, translation, constrained generation, math. Models rate their own output above human ratings. The bias grows over self-refine iterations. Self-refine "can improve fluency and understandability but not quality". External feedback with accurate assessment and larger models reduce the bias.

### LLM Evaluators Recognize and Favor Their Own Generations. Panickssery, Bowman, Feng, 2024, NeurIPS 2024. https://arxiv.org/abs/2404.13076 (V-abs) [c]
- Models can recognise their own text, and self-recognition correlates linearly with self-preference after fine-tuning.

### Is Self-Repair a Silver Bullet for Code Generation? Olausson, Inala, Wang, Gao, et al., 2023, ICLR 2024. https://arxiv.org/abs/2306.09896 (V-full for key findings) [c, cost-matched]
- With cost counted, self-repair gains are modest and sometimes absent, even with unit tests as the error signal. GPT-4 on APPS: 10 initial samples plus 1 repair each gave 1.05 times the pass rate of plain sampling at equal budget. 2 samples plus 10 repairs each gave 0.97 times.
- The bottleneck is the model's own feedback. Feedback from a stronger model or from humans raised repair success substantially.
- Budget is better spent on diverse first drafts than on long repair chains.

### GPT-4 Doesn't Know It's Wrong. Stechly, Marquez, Kambhampati, 2023, preprint. https://arxiv.org/abs/2310.12397 (V-abs) [c, evidence against]
- Graph coloring. The model is no better at verifying than solving. The content of criticism made little difference. Gains came from a correct answer appearing among several tries and an external verifier recognising it.

### TICK and STICK. Cook, Rocktäschel, Foerster, Aumiller, et al., 2024, preprint. https://arxiv.org/abs/2410.03608 (V-full) [c, checklist gate]
- The model writes a YES/NO checklist from the instruction, evaluates its own answer against it, and refines.
- Checklist evaluation agreed with human preference more often than direct scoring (exact agreement 46.4% to 52.2%).
- On LiveBench (ground-truth scoring), one step of unstructured self-critique lowered scores: Command-R+ 32.0 to 23.7, GPT-4o 55.4 to 47.1. Checklist-based refinement raised them: 32.0 to 35.8 and 55.4 to 56.2.
- Iterations: "responses improve with a single iteration of STICK, but start to degrade thereafter" on LiveBench. On instruction-following benchmarks quality plateaued or regressed by the fourth iteration.
- Best-of-N selection with the checklist gave gains of similar size without any rewriting (+5.1 on InFoBench and +5.3 on WildBench in the introduction; the abstract gives +6.3 on WildBench).
- The gain for the stronger model was small (+0.8).

### RefineBench. Lee, Kim, Lee, Moon, et al., 2025, preprint (ICLR 2026 poster per search result, unverified venue). https://arxiv.org/abs/2511.22173 (V-full for key findings) [c, strongest recent evidence]
- 1,000 open-ended problems in 11 domains with checklist scoring. Frontier models tested include GPT-5 and Gemini 2.5 Pro.
- Self-refinement with no guidance: Gemini 2.5 Pro gained 1.8 points over five turns. DeepSeek-R1 lost 0.1. Proprietary reasoning models ranged from -0.8 to +2.6.
- Guided refinement, where the model is told which checklist items failed: large models reached above 90% by turn five. Claude Opus 4.1 reached 98.4% (+79.7 points).
- The bottleneck the authors name: the model "struggles to identify which aspects need to be corrected".

### Writing as a testbed for open ended agents. Gooding, Lopez-Rivilla, Grefenstette, 2025, preprint (Google DeepMind). https://arxiv.org/abs/2503.19711 (V-full) [c, drift]
- Gemini 1.5 Pro, Claude 3.5 Sonnet, GPT-4o revising documents autonomously over 10 steps, 5 edits per step, rated by humans.
- Models could not reliably filter their own good edits from bad ones. "Self-evaluation through prompting alone is insufficient".
- Heavy insertions caused semantic drift and lower human ratings even when each edit was executed correctly. A conservative editing style kept improvements stable.
- I did not extract a specific turning-point step from the figure.

### LLMs Corrupt Your Documents When You Delegate (DELEGATE-52). Laban, Schnabel, Neville, 2026, preprint (Microsoft Research). https://arxiv.org/abs/2604.15597 (V-abs, contribution list read) [b and c, evidence against long loops]
- 19 models, 52 domains, 20 chained editing interactions. Frontier models (Gemini 3.1 Pro, Claude 4.6 Opus, GPT 5.4) lost on average 25% of document content. The average over all models was 50%.
- Errors are sparse, severe and silent, and they compound. Degradation grows with document size, interaction length and distractor files. Agentic tool use did not help. Models did better in programmatic domains.
- Method note: it measures round-trip edits (an instruction and its inverse), not expansion passes.

### LLMs Get Lost In Multi-Turn Conversation. Laban, Hayashi, Zhou, Neville, 2025, preprint. https://arxiv.org/abs/2505.06120 (V-abs) [b, evidence against]
- Average 39% lower performance when a task is specified over several turns than in one turn, across six generation tasks. Models make early assumptions and over-rely on early attempts.

### Multi-agent debate and review
- Du, Li, Torralba, Tenenbaum, et al., 2023, ICML 2024. https://arxiv.org/abs/2305.14325 (V-abs). Debate improved reasoning and factuality.
- Smit, Duckworth, Grinsztajn, Barrett, et al., 2023, ICML 2024. https://arxiv.org/abs/2311.17371 (V-abs). Debate does "not reliably outperform" self-consistency and ensembling. It is sensitive to hyperparameters.
- Huang et al. above (V-full): no better than self-consistency at equal calls.
- Cemri, Pan, Yang, Agrawal, et al., 2025, preprint. https://arxiv.org/abs/2503.13657 (V-abs). Multi-agent gains on benchmarks "are often minimal". 14 failure modes in three groups, one of which is task verification.

### What this area shows
- A loop where the same model judges its own draft with an open-ended prompt gives no reliable gain on anything with a ground truth, and can make it worse. This held for 2023 models and still holds for GPT-5 and Gemini 2.5 Pro class models in RefineBench.
- The loop works when the feedback comes from somewhere more reliable than the writer's own open-ended judgment: a tool, a test, a ground truth, a stronger model, a human, or a concrete checklist.
- Models fix well once told what is wrong. They locate problems badly.
- When the feedback is generated by the writer, gains flatten or reverse after 1 to 4 refinement passes (Self-Refine, TICK, Logic-RL). When the feedback is accurate and located, models kept improving through five turns (RefineBench guided mode). The limit comes from feedback quality, not from the pass count as such.
- Repeated editing damages documents silently, and the damage compounds.

---

### 3. Automated evaluation of generated documents

### G-Eval. Liu, Iter, Xu, Wang, et al., 2023, EMNLP 2023. https://arxiv.org/abs/2303.16634 (V-abs)
- Rubric plus chain-of-thought plus form filling. Spearman 0.514 with humans on summarization, the best at the time, and still only moderate. The abstract flags a bias toward LLM-generated text.

### Large Language Models are not Fair Evaluators. Wang, Li, Chen, Cai, et al., 2023, ACL 2024. https://arxiv.org/abs/2305.17926 (V-abs)
- Changing the order of candidates flipped pairwise results: Vicuna-13B "beat" ChatGPT on 66 of 80 queries. Fixes: several evidence passes, swapping positions, human help on hard cases.

### Justice or Prejudice? (CALM). Ye, Wang, Huang, Chen, et al., 2024, ICLR 2025. https://arxiv.org/abs/2410.02736 (V-abs)
- 12 bias types quantified. Advanced models still show significant biases on specific tasks.

### LLMs instead of Human Judges? (JUDGE-BENCH). Bavaresco, Bernardi, Bertolazzi, Elliott, et al., 2024, ACL 2025. https://arxiv.org/abs/2406.18403 (V-abs)
- 20 datasets, 11 models. Agreement with humans varies widely by property and dataset. Conclusion: validate a judge against human judgments before using it.

### CheckEval. Lee, Kim, Kim, Cho, et al., 2024, EMNLP 2025. https://arxiv.org/abs/2403.18771 (V-abs)
- Binary checklist questions instead of Likert scores raised agreement between 12 evaluator models by 0.45 on average and lowered variance.

### Are Checklists Really Useful? Furuhashi, Nakayama, Kodama, Sugawara, 2025, EMNLP 2025. https://arxiv.org/abs/2508.15218 (V-abs)
- Selective checklist use tends to help pairwise comparison. Benefits for direct scoring are inconsistent. Many checklist items that correlate poorly with human scores still reflect human-written criteria, which points to inconsistency in the human scores.

### LongSumEval. Nguyen, Zhang, Zhang, Ding, et al., 2026, IEEE AITest 2026 (invited). https://arxiv.org/abs/2604.25130 (V-full for method and limitations) [c, question-answering gate]
- The gate asks questions generated from the source and checks whether the summary answers them (coverage), and checks question-answer pairs from the summary against the source (consistency). Failed items become the revision instructions.
- The QA metric agreed with human judgments better than QuestEval, QAEval and SummaQA on seven datasets, documents up to 27,000 words.
- Refinement raised coverage by up to 83.72% (the remainder of that sentence, on consistency, I did not capture).
- Caveat I infer from the method: the improvement is measured with the same QA metric that drives the loop. I found no human evaluation of the refined summaries. The authors say they studied only the first refinement iterations.
- This is the closest academic match to "can a reader answer questions from the document" used as a gate in a loop. The task is summarization with a source document as ground truth.

### Self-preference and length bias
- Panickssery et al. and Xu et al. (section 2) show self-preference.
- Verbosity Bias in Preference Labeling by Large Language Models. Saito, Wachi, Wataoka, Akimoto, 2023, preprint. https://arxiv.org/abs/2310.10076. Title and authors confirmed through the arXiv API. Abstract not read, so the claim that judges favour longer answers is **Unverified** here.

### Evals as gates inside a loop
- Direct studies: TICK/STICK, RefineBench, LongSumEval, CogWriter, DocAgent (section 4), Olausson.
- Two 2026 preprints on judge gates being gamed inside optimisation loops surfaced in search (arXiv 2611.40944 and 2609.02246). **Unverified**: seen in a search summary only, not read. Leads, not evidence.

### What this area shows
- LLM judges are usable but biased: position, self-preference, preference for machine text, and variance between runs and between judge models.
- Breaking a judgment into binary, concrete questions makes it more reliable and makes its output usable as revision instructions.
- A judge needs checking against human judgment on the actual task before it is trusted as a gate.
- No paper found validates a full-document quality gate for technical documentation against human readers.

---

### 4. Documentation specifically

### DocAgent. Yang, Simoulin, Qian, Liu, et al., 2025, ACL 2025 (Meta). https://arxiv.org/abs/2504.08725 (V-full) [a as ordering, c]
- Docstring generation with Reader, Searcher, Writer, Verifier agents, processing code in dependency order.
- Truthfulness (share of referenced code entities that exist, a deterministic check): DocAgent 95.74% (GPT-4o mini) and 88.17% (CodeLlama-34B). Plain chat with the code snippet: 61.10% and 68.03%. Fill-in-the-middle: 45.04%.
- Ablation: random processing order lowered LLM-judged helpfulness (Table 4: 3.88 to 3.44 with GPT-4o mini). The prose gives 3.69 for the same cell, an inconsistency in the paper.
- The Verifier loop was not ablated, so the paper does not show what the gate alone contributes. The gain it isolates is from building context in the right order.

### RepoAgent. Luo, Ye, Liang, Zhang, et al., 2024, EMNLP 2024 demo track (venue from memory, unverified). https://arxiv.org/abs/2402.16667 (V-abs)
- Repository-level documentation with global context. Claims effectiveness by qualitative and quantitative evaluation. Numbers not read.

### CodeWiki. Hoang, Le-Anh, Le, Bui, 2025, ACL 2026. https://arxiv.org/abs/2510.24428 (V-abs, evaluation limits and pilot summary read) [a, b]
- Hierarchical decomposition plus recursive agents for architecture-level docs in seven languages. 68.79% quality score vs 64.06% for DeepWiki, by an LLM-based rubric derived from the projects' official docs. A 4.73 point gain, judged by LLMs. A pilot human study (3 participants, 3 repositories) preferred CodeWiki in 7 of 9 assessments. Both systems are pipelines, so this does not compare against one-shot writing. I found no ablation heading for the hierarchical decomposition in the text.

### The Illusion of Agentic Complexity in README.md Generation. Saleh, Tesfay, Nguyen, Di Rocco, et al., 2026, ICSME 2026 (per the arXiv comment). https://arxiv.org/abs/2606.30524 (V-full for the answers to RQ1 and RQ2) [a, c, most on-topic]
- READMEs for repositories created after August 2025, generated with a 2025-generation model (LARCH was re-run on gpt-5.1).
- A single-agent pipeline matched the multi-agent pipeline on lexical quality with 86% fewer tokens and twice the speed.
- The multi-agent pipeline was more structurally consistent (98.2%). Single-agent output often omitted project dimensions.
- "Autonomous planning is identified as the primary pipeline bottleneck". Replacing the model-written plan with a short human-written plan gave the best quality of all configurations. That configuration was tested on a smaller dataset.
- Generated READMEs covered more of the content taxonomy than the human-written originals.
- Manual taxonomy analysis used N=20.

### Evaluating AGENTS.md. Gloaguen, Mündler-Sasahara, Müller, Raychev, et al., 2026, preprint (ETH Zurich). https://arxiv.org/abs/2602.11988 (V-full for the headline numbers) [outcome-based evaluation of docs]
- Measures documentation by whether a coding agent solves real tasks with it.
- v3 (read in full text): context files, both LLM-generated and developer-written, do "not generally improve task success rates" and raise inference cost by over 20% on average.
- Repository overviews, though popular and recommended by model providers, "are not helpful": agents did not find the relevant files faster with them. Instructions in the files were followed, which explains the extra cost.
- An earlier version (the ar5iv copy) gave figures of about -3% success for LLM-generated files and +4% for developer-written ones. Those figures are not in v3, so treat them as superseded.
- Reading: more documentation content is not automatically better for the reader, in this case an agent reader. The verified finding is "no benefit at higher cost", not "harm".

### Testing the Effect of Code Documentation on LLM Code Understanding. Macke, Doyle, 2024, Findings of NAACL 2024. https://arxiv.org/abs/2404.03114 (V-abs)
- Incorrect documentation greatly hinders a model's code understanding. Missing or incomplete documentation does not hurt significantly. Wrong is worse than absent.

### Software Documentation Issues Unveiled. Aghajani, Nagy, Vega-Márquez, Linares-Vásquez, Moreno, Bavota, Lanza, ICSE 2019. https://emadpres.github.io/pdfs/icse2019.pdf (V-full for abstract and category counts)
- 878 artifacts from mailing lists, Stack Overflow, issues and pull requests. Within content issues the counts are completeness 268, up-to-dateness 190, correctness 72.
- The most reported problems with human documentation are missing content and stale content, then wrong content.
- The 2020 follow-up with 146 practitioners (ICSE 2020) could not be fetched. **Unverified.**

### Categorizing the Content of GitHub README Files. Prana, Treude, Thung, Atapattu, et al., 2018, Empirical Software Engineering 2019 (venue from memory, unverified). https://arxiv.org/abs/1802.06997 (V-abs)
- 4,226 README sections from 393 repositories. "What" and "How" content is common. Purpose and status are often missing.

### Linting Style and Substance in READMEs (LintMe). Mynampaty, Josephine, Isaacs, McNutt, 2026, CHI 2026. https://arxiv.org/abs/2603.00331 (V-abs) [c]
- What a good README is varies by audience and context. Checks that combine programmatic operations (broken links) with LLM content checks (jargon) were approachable and flexible in a study with 11 users. Supports per-context checks that mix deterministic and LLM items.

### The Minimal Manual. Carroll, Smith-Kerker, Ford, Mazur-Rimetz, 1987, Human-Computer Interaction 3(2). https://doi.org/10.1207/s15327051hci0302_2 (V-full for results, read from a PDF copy)
- A manual cut to task-oriented essentials: learners needed 40% less learning time than with the commercial manual, started the system almost twice as fast, and skipped text 40% less often.
- Human evidence that a short, task-first document serves readers better than a complete one. It is about the reader's experience, not the writer's process.

### What this area shows
- Technical documentation has a ground truth, the code, and deterministic checks against it (do the named entities exist) separate good from bad pipelines sharply: 96% vs 61%.
- The most relevant README study found that the plan is the weak step when the model writes it, and that a short human plan fixed it.
- Outcome-based evaluation (can a reader, human or agent, do the task with the doc) exists and gives a different answer from rubric scores: repository overviews gave agents no benefit and cost more.
- I found no controlled study with human developers that compares one-shot and iterative LLM-written READMEs or design docs.

---

### 5. How models process documents

### Lost in the Middle. Liu, Lin, Hewitt, Paranjape, et al., 2023, TACL. https://arxiv.org/abs/2307.03172 (V-abs)
- Performance is highest when relevant information is at the start or end of the context and degrades in the middle, on multi-document QA and key-value retrieval. 2023 models. I did not check how far this persists in 2026 models.

### How Language Model Hallucinations Can Snowball. Zhang, Press, Merrill, Liu, et al., 2023, ICML 2024. https://arxiv.org/abs/2305.13534 (V-abs)
- A model commits to an early mistake and then generates false claims to justify it. ChatGPT and GPT-4 could identify 67% and 87% of those mistakes when asked separately.
- Supports checking the core before building on it. It also shows a model can recognise an error in a fresh context that it would not avoid mid-generation.

### LongGenBench. Wu, Hee, Hu, Lee, 2024, ICLR 2025. https://arxiv.org/abs/2409.02076 (V-abs)
- Ten models at 16K and 32K output tokens. All struggled to follow instructions through long outputs, and more so as length grew. The abstract names technical documentation as a motivating application.

### HelloBench. Que, Duan, He, Mou, et al., 2024, preprint. https://arxiv.org/abs/2409.16191 (V-abs)
- About 30 models. Most could not generate more than 4,000 words. Longer outputs showed repetition and quality loss. 2024 models.

### LLMs Get Lost In Multi-Turn Conversation and DELEGATE-52 (section 2)
- Early wrong turns persist across turns. Long edit chains corrupt content.

### Exposure bias
- I did not read a primary source on exposure bias in this session. The snowballing paper is the nearest verified evidence that early errors propagate in generation.

### What this area shows
- Three verified effects bear on method: early errors propagate, single-pass quality drops with output length (2024 models), and many-turn editing loses content.
- The first two favour a checked core and bounded sections. The third limits the number of passes. They pull in opposite directions, so pass count is a trade-off.

---

### 6. Cognitive-science roots

### Kellogg, 1988. Attentional overload and writing performance: effects of rough draft and outline strategies. Journal of Experimental Psychology: Learning, Memory, and Cognition. https://scholarsmine.mst.edu/psysci_facwork/284 (V-abs)
- Experiment 1: a written outline before drafting led to higher quality documents as rated by judges. Writing a rough draft first and polishing later "had no beneficial effect on writing quality".
- Experiment 2: a mental outline helped as much as a written one. The benefit came from separating planning from translating, not from the outline as a memory aid.
- This is the cleanest human parallel to the LLM findings: planning before drafting helps, and draft-then-revise does not by itself.

### Flower and Hayes, 1981. A Cognitive Process Theory of Writing. College Composition and Communication 32(4). (**Unverified**: not fetched. Known through CogWriter's citation.)
- The model describes planning, translating and reviewing as recursive processes under a monitor, not as linear stages. It is a descriptive theory. It does not test outline-first against linear drafting.

### Galbraith and Torrance, 2004. Revision in the context of different drafting strategies. In Revision: Cognitive and Instructional Processes. https://eprints.soton.ac.uk/337500/ (**Unverified**: page blocked. The claim comes from a search summary of the abstract.)
- Reported finding: a clear benefit for outline strategies over rough drafting, and the value of revision depends on the form of the first draft.

### Reigeluth, elaboration theory (1979 onward). (**Unverified**: sources not fetched.)
- The theory prescribes starting with an epitome and elaborating in layers. A search summary of English and Reigeluth (1996) says the theory "has had relatively little empirical research". I could not confirm either statement at the source.

### Carroll et al., 1987, The Minimal Manual (section 4, V-full)
- Reader-side evidence for short, task-first documents.

### Progressive disclosure
- No peer-reviewed empirical source was read in this session. Dropped.

### What this area shows
- Human research supports planning before drafting (Kellogg, verified at abstract level). It does not show that revision passes add quality by themselves.
- I found no human-writing study that tests multi-level top-down expansion against outline-then-draft. Elaboration theory is about sequencing instruction for learners, not about how a writer should produce text, and I could not verify its evidence base.

---

### Verdict on the hypothesis

### What supports it
- Planning before writing improves long documents. This is the best-supported part: human judges in Re3, DOC and STORM, an outline ablation in STORM, and Kellogg's experiment with human writers.
- A deeper, multi-level plan beat a shallow plan (DOC, human judges). Recursive decomposition beat a flat plan (WriteHERE ablation, LLM judge). Multi-stage coarse-to-fine beat two-stage on older models (ProGen).
- A gate with concrete, external or checklist feedback produces real gains: RefineBench (up to 98% with guided feedback), STICK, CogWriter, CRITIC, LongSumEval, Olausson with stronger feedback.
- Early errors propagate (snowballing, multi-turn), which argues for checking the core before expanding it.

### What cuts against it
- A gate run by the same model with an open-ended "critique this" prompt does not help and can hurt (Huang, Kamoi, Xu, TICK's Self-Refine baseline, RefineBench with frontier models).
- Post-hoc detect-and-fix added nothing in Re3. Rough-draft-then-polish added nothing for human writers in Kellogg.
- More passes is not better. Gains flatten or reverse within 1 to 4 iterations (TICK, Self-Refine, Logic-RL). Long edit chains lose content silently, about 25% for frontier models over 20 interactions (DELEGATE-52). Insertion-heavy revision drifts and lowers human ratings (Gooding et al.).
- Expanding outline points independently hurts coherence (Skeleton-of-Thought).
- Pipelines often do not beat simpler baselines at equal cost: single agent matched multi agent on README lexical quality with 86% fewer tokens (though with worse structural coverage), debate matched self-consistency, self-repair matched resampling.
- Baselines in the supporting literature are mostly weak or old. Skeleton-of-Thought noted that scaffolding helps less when the plain answer is already good. TICK's gain for GPT-4o was +0.8.
- More content can fail the reader: repository overviews gave coding agents no benefit at over 20% more cost (AGENTS.md study), wrong docs are worse than missing docs (Macke and Doyle), and a minimal manual beat a full one (Carroll).
- A better outline does not guarantee a better document (Song 2026, weak study).

### Under what conditions it holds
The hypothesis holds when all of these are true. This list is my inference from the papers above.
1. The document is long or structured enough that one pass loses the thread. For short documents written by a strong model, no verified evidence shows a gain.
2. The gate checks against something other than the writer's own impression: the code, a checklist of concrete questions, a different or stronger judge, or a human.
3. The gate returns located, specific failures, because models fix well and find badly.
4. The number of passes is small and each pass is constrained so it cannot rewrite or drop what already passed.
5. Each expansion pass sees the whole current document, not one outline point in isolation.
6. The comparison is fair on cost. Part of any measured gain may come from spending more tokens.

It is unsupported as stated in one respect: no study found tests level-by-level expansion of prose with a gate per level against one-shot writing by a current frontier model, with human readers, on technical documentation. The hypothesis is assembled from adjacent results.

### The transfer gap
- Evidence from stories and Wikipedia articles (Re3, DOC, STORM, WriteHERE) is carried over to technical docs by inference. Coherence of plot is not the same property as correctness against a codebase.
- Evidence that is directly about documentation: DocAgent, CodeWiki, the README study, the AGENTS.md study, Macke and Doyle, Aghajani, Carroll.
- Technical docs have an advantage the story literature lacks: a ground truth in the code. The self-correction literature says that is exactly the condition under which loops work.

### Design choices the evidence suggests
Each item names the evidence it rests on. All are inferences.
- **Who runs the gate.** Not the writer with a free-form critique. Prefer, in order: deterministic checks against the code (DocAgent's entity check, link and command checks as in LintMe), then a checklist of binary questions answered by a separate context or a different model (TICK, CheckEval, RefineBench), then a human for the plan. (Huang, Kamoi, Xu, Panickssery.)
- **What the gate checks.** Factual grounding first, because wrong is worse than missing (Macke and Doyle) and grounding is checkable (DocAgent). Then reader questions: generate the questions a target reader must be able to answer and test whether a fresh reader can answer them from the document alone (LongSumEval's design, AGENTS.md's outcome measure). Then a drift check that nothing which passed earlier was lost or changed (DELEGATE-52, Gooding et al.).
- **What the gate returns.** A list of failed items with locations, not a score. (RefineBench, Tyen, Self-Refine's feedback ablation.)
- **How many iterations.** Few when the gate is an LLM judgment: curves with self-generated feedback flatten or turn down by round 2 to 4 (Self-Refine, TICK, Logic-RL). With accurate, located feedback, RefineBench shows continued gains to turn 5, so fix rounds can continue while a reliable gate still reports failures. Each extra pass still carries the content-loss risk measured by DELEGATE-52. Two or three expansion levels with a stop-when-the-gate-passes rule is my inference, not a measured optimum.
- **Where to put the human.** At the plan. The README study found model planning was the bottleneck and a short human plan gave the best result. STORM's gain came from the pre-writing stage.
- **How to expand.** Additively and with the full document in view. Freeze what passed. Avoid parallel, isolated expansion of sections. (Skeleton-of-Thought, DELEGATE-52, Gooding et al.)
- **Consider selection instead of revision.** Generating a few candidates and choosing with the gate gave gains comparable to refinement in TICK, Re3's rerank step and Olausson, without the drift risk.
- **Guard against length as a goal.** Judges and pipelines reward coverage, and readers do not always. Include a gate item for "is this needed by the target reader". (AGENTS.md study, Carroll. Verbosity bias in judges is unverified here.)
- **Validate the gate itself.** Check the judge against human ratings on a sample of real documents before trusting it. (JUDGE-BENCH, Wang et al.)
- **Measure against a one-shot baseline at equal token budget.** Otherwise the method's benefit cannot be told apart from extra compute. (Huang, Olausson, the README study.)

---

### Looked for and not found
- A controlled comparison of one-shot vs iterative expansion for READMEs or design docs with human developer readers.
- Any study of design docs or architecture docs written by LLMs with human evaluation. CodeWiki is the nearest and is judged by LLMs.
- A study showing whether outline-first gains persist with 2025 to 2026 frontier models against a cost-matched one-shot baseline in long-form prose.
- An iteration curve for prose expansion passes (as opposed to refinement passes).
- A verified primary source for elaboration theory's empirical support, for progressive disclosure, and for Flower and Hayes (not fetched).
- A primary source on exposure bias for long generation (not searched in depth).
- Factual consistency metrics (FActScore, QAGS, QuestEval, SAFE): my title search for FActScore returned the wrong papers and I did not retry. They appear here only as LongSumEval's baselines. Not covered.

### Note on the research catalog
The session hook asks for `/flagrare:research-catalog`. That skill writes to `docs/research/` inside a project repository. The working directory is not a git repository and the task forbids repository changes, so no catalog file was created there. This notes file carries the same per-source credit, URL, access date and contribution, and can be copied into a catalog entry where the method is built.

---

## Track: Research notes: "fractal writing", its lineage, and who is trying it with LLMs

Date of research: 2026-12-18. Scope: method lineage and current practice. Frontier-lab practice and academic papers are covered by other researchers, so papers appear here only where they bear on questions 5 and 6.

### How to read the verification marks

- **verified**: I fetched the page on 2026-12-18 and read the extraction. The fetch tool answers through a small model, so quotes marked verified were extracted by that model from the live page. They are very likely right but were not all compared against raw HTML.
- **verified, raw text**: I also downloaded the page and matched the quote in the raw text.
- **unverified**: I saw it only in search results, in another source, or the fetch failed. Do not cite these without reading them.
- **Inference**: my own reading, not something a source says.

---

### 1. Does "fractal writing" exist as a term?

**Short answer.** Yes, but only loosely, and almost only in fiction. It is used as a description of the Snowflake family of novel-planning systems, not as a named method with an owner. I found no one using "fractal writing" for technical documentation, and no one defining it as "every level is a complete version of the whole".

| Use | Source | Mark |
|---|---|---|
| "Fractal writing systems": novel-planning systems that start from a one-sentence summary and expand repeatedly. The author is critical of the rigid version. | Patricia C. Wrede, "Fractal writing", pcwrede.com, 2026-04-01. https://pcwrede.com/pcw-wp/fractal-writing/ | verified |
| The Snowflake article itself uses the snowflake fractal as its picture. Ingermanson says "I write novels the same way I write software, using the 'snowflake metaphor'" and of the fractal, "For our purposes, it's just a cool sketch of a snowflake." | Randy Ingermanson, "The Snowflake Method For Designing A Novel". https://www.advancedfictionwriting.com/articles/snowflake-method/ | verified |
| "Writing is fractal" in a different sense: a technique learned at paragraph level can be scaled down to a sentence or up to a scene. This is about self-similar craft, not about expansion. | Sable Aradia summarizing Mary Robinette Kowal tweets of 2019-09-26, Goodreads blog, 2019-10-07. https://www.goodreads.com/author_blog_posts/18931902-writing-is-fractal-mary-robinette-kowal-s-guide-to-flash-fiction | verified |
| "Fractal prompting": prompts with self-similar nested instruction structure. About prompt structure, not document expansion. Warns that a constraint at the third nesting level "might as well not exist" and suggests "Three levels is probably the maximum." No experiments. | VelocityAI, dev.to, "Mar 5" (year not shown). https://dev.to/velocityai/fractal-prompting-self-similar-structures-at-different-scales-of-instruction-10fa | verified |
| `fractal-skills`: agent skills that keep layered AGENTS.md context files (root, folder, formerly file) for coding agents. "Fractal" means nested scope, not expansion. Notable rule: prose that restates code is deleted, and it ships a drift audit (`fractal-sync`). 1 star. | GitHub user yaukwan. https://github.com/yaukwan/fractal-skills | verified |

**Near-synonyms.**

- **Stretchtext** (Ted Nelson, coined 1970, described 1967): a hypertext form where the reader expands text in place to show more detail, so context stays visible. This is the reading-side version of the idea. Wikipedia, https://en.wikipedia.org/wiki/Stretchtext, verified.
- **Telescopic text** (Joe Davis, "I made tea"): a three-word sentence whose words expand into phrases on click. Seen in search results only. The site returned HTTP 500. unverified.
- **Semantic zoom**: "Generative AI makes text elastic. You control the level of detail by how you ask and how you steer it." A reading pattern, not a writing method. Lada Kesseler, Augmented Coding Patterns, undated. https://lexler.github.io/augmented-coding-patterns/patterns/semantic-zoom, verified.
- **Summary style** (Wikipedia's own editing guideline): the lead summarizes the article, each section summarizes a child article. See section 3. This is the closest long-running practice to "every level is a complete version", and it comes with sync rules.
- **"Hierarchical expansion"**: OpenCredo with Livy.ai, blog post of 2023-10-30, described in search results as "a technique for chaining together prompts to produce increasingly long pieces of text", inspired by an OpenAI post on staged summarization. The URL I had redirected to the OpenCredo home page, so I did not read it. unverified.
- **Multi-resolution "Planning Scaffold"**: see section 4, arXiv 2605.17064.

**Looked for, not found.** "Fractal outlining", "fractal documents", "recursive expansion" or "self-similar writing" as named methods for non-fiction or technical docs. A Snowflake adaptation for design docs, papers or documentation (one extended search, nothing).

---

### 2. The Snowflake Method

### What the steps are

Source: Ingermanson's own article (verified). Time estimates are his.

| Step | Output | Whole story or a part? (my classification) |
|---|---|---|
| 1 | One-sentence summary of the novel ("Take an hour") | Whole |
| 2 | One paragraph: setup, three disasters, ending | Whole |
| 3 | One-page summary sheet per major character | Part (a side document) |
| 4 | Each sentence of the paragraph becomes a paragraph: a one-page synopsis | Whole |
| 5 | One-page character synopses | Part |
| 6 | The one-page synopsis becomes four pages ("Take a week") | Whole |
| 7 | Full character charts | Part |
| 8 | Scene spreadsheet from the four-page synopsis | A list, not prose |
| 9 | Narrative description of each scene (optional, he no longer does it) | Part by part |
| 10 | First draft | Written scene by scene |

**Inference.** Only steps 1, 2, 4 and 6 are "the whole story at a coarser grain". After step 6 the method switches to a scene list and then to writing scenes one at a time. So Snowflake is fractal for four levels and then becomes ordinary outline-then-fill. The idea the person wants is the first half of Snowflake, carried all the way down.

### What the author claims

All from the article, verified:

- Design first is faster and better: "I've done it both ways and I strongly believe that doing it first is quicker and leads to a better result." He compares a designed draft at about 150 hours with a wandering one at 500, plus 100 hours for the design documents.
- It is not meant to be rigid: "decide what might work for you, and ignore the rest!"
- Going back is expected: "It's always okay at any stage of the design process to go back and revise earlier stages", and he calls it inevitable. "The design documents are not fixed in concrete."
- In an interview he is reported to answer "It doesn't" when asked how the method helps develop a concept (search result for creative-writing-now.com, unverified).

### Criticism from working writers

| Criticism | Source | Mark |
|---|---|---|
| The one-sentence summary is impossible before the story exists. "It doesn't work for me. At all." "I could hardly summarize the plot in one sentence when I didn't know what would go before, or after, this single incident." Her plots grow outward from an incident, so the summary can only be written after a scene outline. | Mary Catelli, "Snowflake and Me", Substack, 2026-11-30. https://writingandreflections.substack.com/p/snowflake-and-me | verified |
| Rigid, top-down, one-axis expansion. She rejects reducing fractal patterns "down to a rigid system of repeated expansion", says development needs switching between plot and character ("expanding and developing only the plot (or only the characters) isn't enough"), and that a seed idea "doesn't need more and more detailed versions of itself". Fractal development works for her only "if I approach it more loosely". | Patricia C. Wrede, 2026-04-01 (URL above) | verified |
| "can lead to analysis paralysis", "can sap the fun out of writing", "doesn't give a whole lot of direction for the actual events", "not much in the way of actual structure for a story". Pros: you know characters and plot well, you "can start with almost nothing". | Jordan McCollum, 2009-10-02. https://jordanmccollum.com/pros-cons-snowflake-method/ | verified |
| Planning "can't fix the need for multiple drafts of a book". Knowledge gained while writing "sometimes ... changes your story from beginning to end". Excess planning "feels like wheel spinning". | M. Giroux, 2012-07-24. https://mgirouxstories.wordpress.com/2012/07/24/why-the-snowflake-method-doesnt-work-for-me/ | verified |
| Same objection from professionals about a tool built on the same shape. Playwrights in the Dramatron study: "If I could program something to write a script, I wouldn't start with a log line", and a log line is often a summary written after the play exists. | Mirowski et al., "Co-Writing Screenplays and Theatre Scripts with Language Models", 2022. https://ar5iv.labs.arxiv.org/html/2209.14958 | verified (first 100k characters) |

I did not find Reddit or Absolute Write threads through search (two tries). The criticisms above are personal blogs plus one study.

### The kernel that survives (inference)

The criticisms attack three things, none of which is the expansion idea itself:

1. **The fixed starting point.** You must know the whole before you can state it in a sentence. For fiction that is often false. For technical documentation it is usually true or should be: if you cannot state what the document says in one sentence, the problem is upstream of writing.
2. **The fixed recipe.** Ten steps, prescribed sizes, character sheets on schedule.
3. **Planning as a substitute for drafting.** Expansion levels are still plans, and writers report that only prose reveals the problems.

What survives: a small complete statement of the whole is cheap to judge and cheap to change, each expansion is constrained by the level above, and errors of structure are found before detail is paid for. Ingermanson's own "go back and revise earlier stages" is part of the kernel, not a concession.

---

### 3. The same idea in other fields

Each entry: the core move, the stated reason, known failure modes, and what it adds.

### Stepwise refinement (Wirth, 1971)

- **Move.** "In each step, one or several instruction of the given program are decomposed into more detailed instructions." Quoted from the paper by Adrian Colyer, The Morning Paper, 2016-10-14, https://blog.acolyer.org/2016/10/14/program-development-by-stepwise-refinement/, verified as a secondary source. The exact sentence also appears in reprints found by search (unverified).
- **Reason.** Each step is a small set of design decisions. Defer "decisions which concern details of representation as long as possible."
- **Failure modes.** Wirth himself: students "must be taught to revoke earlier decisions and to back up, if necessary, even to the top." Wikipedia on top-down design (https://en.wikipedia.org/wiki/Top-down_and_bottom-up_design, verified, though that article flags some of its own claims as failing verification): top-down approaches "delay testing of the ultimate functional units of a system until significant design is complete."
- **Adds.** Each level is a set of decisions, and backing up to the top is part of the method. Also the warning: a refined program does not run until the last level, so refinement alone gives no feedback from reality.

### Pyramid Principle (Minto), BLUF, inverted pyramid

- **Move.** One governing point first, each level below supports the level above. Minto as quoted on a secondary page: "your thinking will be easy for a reader to grasp if you present the ideas organized as a pyramid under a single point." Stratrix, undated, no byline, https://www.stratrix.com/craft/pyramid-principle, verified as a secondary source. Minto's book itself not read.
- **The useful rule.** A summary point must be a claim that states what the ideas below it mean, not a topic label. "There are three reasons" is not a summary. A label cannot be wrong, a claim can be checked.
- **Failure modes** (same source). Topic labels used as support. False certainty: a tidy structure hides that a key claim rests on one weak model. Forcing a headline before the thinking is done. Answer-first backfiring with a hostile audience.
- **Inverted pyramid.** Most important first, least important last, so "readers can leave the story at any point and understand it" and editors can cut from the bottom. Wikipedia, https://en.wikipedia.org/wiki/Inverted_pyramid_(journalism), verified. The reader-can-stop claim is tagged citation needed there.
- **BLUF.** Not fetched. unverified.
- **Adds.** A test for each level: is every summary a checkable claim? And a property to aim for: any prefix of the document is itself a usable document.

### Wikipedia summary style

- **Move.** "The lead section of an article is itself a summary of the article's content." Each section summarizes a child article and links to it.
- **Reason.** "different readers have different needs"; "Many readers need just a quick summary of the topic's most important points (lead section)."
- **Sync rules, which are the valuable part.** Add new material to the child first, then update the parent summary. If the child changes a lot, rewrite the parent's summary. Watch for one subtopic getting undue weight.
- Source: https://en.wikipedia.org/wiki/Wikipedia:Summary_style, verified.
- **Adds.** The only tradition here with written rules for keeping levels consistent after edits.

### Progressive disclosure, layered docs, Diátaxis

- **Progressive disclosure.** Show the few key things first, defer the rest. Failure: "designs that go beyond 2 disclosure levels typically have low usability", and getting the split wrong. Jakob Nielsen, NN/g, 2006-12-03, https://www.nngroup.com/articles/progressive-disclosure/, verified. It is about interfaces, so the two-level limit is a caution, not a rule for documents.
- **Diátaxis.** The four-type framework is not about levels. But its workflow page states the complete-at-every-stage principle more clearly than any other source I found: a plant "is never finished", yet at every stage "it's always complete - there's never something missing from it", and documentation "can always be complete: useful to users, appropriate to its current stage of development, and in a healthy structural state and ready to go on to the next stage." It also says "don't try to work on the big picture" and "Good structure develops from within." Daniele Procida, https://diataxis.fr/how-to-use-diataxis/, verified, raw text for the "can always be complete" sentence.
- **Adds.** A definition of "complete" that a gate can use: useful to a reader, appropriate to its stage, structurally healthy, ready for the next stage. Note the tension: Diátaxis argues against top-down planning of the whole, in favor of small local improvements.

### Elaboration theory and the spiral curriculum

- **Elaboration theory (Reigeluth).** Start with the "epitome": "finding the simplest version of the task to teach and that is still representative of the entire task", then elaborate, with summarizers and synthesizers that "help the learner integrate contents elements into a meaninful whole". EduTech Wiki, https://edutechwiki.unige.ch/en/Elaboration_theory, verified. The zoom-lens analogy and the Wilson and Cole critical review appeared only in search results (unverified). Search results also said there is "relatively little empirical research on the theory" (unverified).
- **Spiral curriculum (Bruner).** A subject is "revisited at intervals, at a more sophisticated level each time". Wikipedia, https://en.wikipedia.org/wiki/Spiral_approach, verified.
- **Adds.** The epitome is not a summary. It is the simplest version that is still representative of the whole. That is a better target for level one than "a short abstract". Synthesizers are an explicit device for tying each new level back to the whole.

### Amazon narratives, Shape Up, README-driven development

- **Amazon PR/FAQ and six-pager.** Search results only: press release under one page, written first, and a reported failure of bloat where people assumed "more means better". unverified.
- **Shape Up.** Work must be shaped at the right level of abstraction. "When design leaders go straight to wireframes or high-fidelity mockups, they define too much detail too early." "When a project is defined in a few words, nobody knows what it means." "Work that's too fine, too early commits everyone to the wrong details." Shaped work is rough, solved and bounded. Basecamp, Shape Up chapter 2, https://basecamp.com/shapeup/1.1-chapter-02, verified.
- **README-driven development.** "Write your Readme first." Reason: you settle the interface before change is costly, and "A perfect implementation of the wrong specification is worthless." It is deliberately limited to one file so it cannot grow into a waterfall spec. Tom Preston-Werner, 2010-08-23, https://tom.preston-werner.com/2010/08/23/readme-driven-development.html, verified.
- **Adds.** Shape Up names the two ways a level can be wrong: too abstract to mean anything, or too detailed too early. "Rough, solved, bounded" is a usable gate for a coarse level. README-driven development adds a size cap as a defense against over-planning.

### Progressive summarization (Tiago Forte), the reverse direction

- **Move.** Compress in layers: captured notes, bold, highlight, own-words summary, remix. Each layer keeps the earlier ones.
- **Reason.** "You cannot compress something without losing some of its context." Compression buys discoverability, context keeps it understandable, so compress in small steps and keep every layer.
- **Failure modes.** Over-compressed notes that mean nothing later, and summarizing everything eagerly.
- Source: Forte Labs, 2017-12-27, updated 2023-05-16, https://fortelabs.com/blog/progressive-summarization-a-practical-technique-for-designing-discoverable-notes/, verified.
- **Adds.** Keep every level. Also a check that runs in reverse: summarize level N+1 and compare with level N.

### Iterative versus incremental, walking skeleton, tracer bullets

- **Patton.** Incrementing is "adding bricks to a wall". Iterating is building something expecting to change it. "Using a strategy of only incrementing means you more or less have to get it right the first time." Jeff Patton, 2008-01-21, https://www.jpattonassociates.com/dont_know_what_i_want/, verified. The Mona Lisa picture is in linked slides, not on the page. unverified.
- **Kniberg.** Delivering a tire, then a chassis, gives the customer nothing to use until the end and no feedback loop, which is "very risky". Skateboard, scooter, bicycle, car: each is a usable whole. "Think big, but deliver in small functionally viable increments." He admits the drawing oversimplifies. Henrik Kniberg, 2016-01-25, https://blog.crisp.se/2016/01/25/henrikkniberg/making-sense-of-mvp, verified (first 100k characters).
- **Tracer bullets.** A thin line of execution that runs end to end and is kept. "The more quickly you can get feedback, the less change you need to get back on target." Prototypes, by contrast, are for learning and are thrown away. Caveat from Hunt: full up-front specification can be cheapest when requirements are fully known and stable, which is rare. Hunt and Thomas interviewed by Bill Venners, Artima, 2003-04-21, https://www.artima.com/articles/tracer-bullets-and-prototypes, verified.
- **Walking skeleton (Cockburn).** Only secondary sources found, with conflicting wordings. unverified.
- **Adds.** The reason "complete at every stage" matters is feedback: a whole can be evaluated, a part cannot. Patton adds that the whole must be built expecting to change. Kniberg's point that the skateboard is a different artifact from the car matters for writing: a one-paragraph version is not the first paragraph of the long version.

### Gall's law

- "A complex system that works is invariably found to have evolved from a simple system that worked." "A complex system designed from scratch never works and cannot be patched up to make it work." John Gall, Systemantics, 1975, p. 71, via Wikipedia, https://en.wikipedia.org/wiki/John_Gall_(author), verified as a secondary source. Wikipedia also notes Gall's qualifier that "A simple system may or may not work", and that the law is now cited against over-architected systems built quickly by AI coding agents.
- **Adds.** The simple version must work, not merely exist. A one-sentence version that is vague is not a working simple system.

### Writers' practice outside fiction

- Josh Bernoff separates the plain outline (heads only, which he calls useless), the fat outline ("everything you intend to put in a chapter" in order), and the rough first draft. Use the rough draft when you do not yet know what you want to say, the fat outline when you know the message but not the organization. Bernoff, 2020-05-26, https://bernoff.com/blog/on-fat-outlines-and-shitty-first-drafts, verified.
- A Medium post by Marco Tulio Ribeiro, described in search results as saying a bad first draft "almost always reveals flaws in your outline", returned 403. unverified.

---

### 4. Who is trying this with LLMs (2024 to 2026)

**Short answer.** Many tools expand by levels. Almost all are for fiction, and almost all are Snowflake-shaped: a few whole-story levels, then a scene list, then scene-by-scene drafting. Gates between levels are mostly human review. A few have code-enforced or model-based gates. I found none that keeps a complete readable document at every level all the way down, and none for technical documentation.

| Who | What it does | Check between levels | Results, problems | Mark |
|---|---|---|---|---|
| **SnowMeth**, Joel Grus, 2025-07-23. https://joelgrus.com/2025/07/23/vibe-coding-2-snowmeth-an-ai-novel-writing-assistant/ | Walks the Snowflake steps with dspy and Gemini 2.5 Flash-Lite | Human only: "you can suggest changes at any time". He skipped prompt optimization. | Can AI write a novel this way? "The answer is: sort of!" No quality assessment. About 2 dollars of tokens. | verified |
| **snowflake-writer**, GitHub vagabondshun. https://github.com/vagabondshun/snowflake-writer | Claude Code skill, ten Snowflake steps, agents per step type, Python state manager | Advisory: a status command warns about missing prerequisites. "You can revisit and revise earlier steps at any time." | Only self-reported unit tests. No output evaluation. | verified |
| **The Expand Method**, Steph Pajonas, 2025-07-10. https://www.aiandauthorship.com/p/the-expand-method-from-seed-idea | Nine expansions in one chat: idea, hook and pitch, synopsis, character sheets, setting, outline, chapter breakdown, scene beats, skeleton draft, detailed draft | Human: "At each expansion stage, I remain in control of the final output." | "The biggest mistake authors make is getting too detailed too early." | verified |
| **Dramatron**, DeepMind, 2022 (older, but the best-studied) | Log line, then characters, plot, locations, then dialogue per scene | Human can edit or regenerate at each step | Authors claim "greater story coherence than 'flat' sequential text generation". 15 professionals found output formulaic, and because scene dialogue is generated in parallel "the dialogue not be consistent is jarring". Playwrights objected to starting from a log line. | verified (first 100k characters) |
| **CONCOCT / Pacing**, Wang, Yang, Liu, Klein, EMNLP Findings 2023. https://github.com/YichenZW/Pacing | Expands an outline "vaguest-first", with a trained concreteness evaluator that judges which of two events is more detailed | Yes, automated: the evaluator filters new outline items | "humans judge CONCOCT's pacing to be more consistent over 57% of the time" against a baseline hierarchical outliner | verified (README) |
| **Planning Scaffold**, Zierstek et al., arXiv 2605.17064, 2026-05-16. https://arxiv.org/abs/2605.17064 | Summarizes public-domain novels "at progressively finer levels", then trains a model to invert the hierarchy: prompt, increasingly detailed plans, book text | Not described in the abstract | Claims its model beats GPT-5.5 and Claude Opus 4.8 on writing quality. Protocol not in the abstract. | verified (abstract only) |
| **awesome-story-skills METHODS**, GitHub UnderleveledBuilder. https://raw.githubusercontent.com/UnderleveledBuilder/awesome-story-skills/main/METHODS.en.md | A survey of several hundred story-agent repos. Describes the common path "one-sentence premise → characters and setting → plot by act or volume → scenes → prose" and says "Many projects organize these layers with the Snowflake Method." | Lists stage gates ("If a required earlier output is missing or not confirmed, the next stage does not start"), a code-enforced gate in dsh-novel-forge ("code enforcement > prompt self-discipline"), chapter contracts checked by program with rewrite on failure, and separate writer and reviewer model families | See lessons below | verified (whole file, three fetches). The individual repos it lists were not opened. |
| **speckit-preset-fiction-book-writing**, GitHub adaumann. https://github.com/adaumann/speckit-preset-fiction-book-writing | Spec Kit adapted to novels: brief, structure, scene tasks. 26 commands, 29 stars | Not described on the repo page | A sample novel, no assessment | verified |
| **coherent-writing skill**, Eric Ma. https://www.typingmind.com/skills/ericmjl-coherent-writing | Not expansion. Five revision passes over a full draft: global argument, within-paragraph, section transitions, paragraph seams, final audit | Yes: the orchestrator re-reads the draft after each pass and confirms every reported change. "Do not dispatch the next pass against a stale draft." Word count must stay within 5% and no new points may be added. | None reported | verified (listing page, not the repo) |
| **Spec-driven development: Kiro, spec-kit, Tessl**, reviewed by Birgitta Böckeler, martinfowler.com, 2025-10-15. https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html | Level-by-level expansion toward code. Kiro: requirements, design, tasks. spec-kit: constitution, specify, plan, tasks, implement. | Human review per stage, plus checklists the AI itself interprets. The spec-kit README now also shows a converge step repeated until it reports `Converged` (https://github.com/github/spec-kit, verified). | A small bug became 4 user stories with 16 acceptance criteria: "like using a sledgehammer to crack a nut". Files were "repetitive, both with each other, and with the code that already existed". "I'd rather review code than all these markdown files." "I frequently saw the agent ultimately not follow all the instructions." | verified |
| OpenSpec, BMAD | Not checked | | | unverified |
| OpenCredo and Livy.ai "hierarchical expansion", 2023 | Prompt chain producing increasingly long text for scripts | Unknown | Unknown | unverified |

**Lessons reported by the story-agent survey** (verified, same METHODS file; the survey has no byline or date, and these are its summaries of other projects):

- "Scripts can't catch errors that build up over time." One project's full read-through "found 191 problems that five rounds of automated editing had missed."
- "Scanners are good for keeping fixed problems from coming back, not for finding problems."
- "Revising can make the draft drift further."
- "Constraints that are too rigid hurt the narrative." One author said their pipeline "over-constrained the LLM's narrative flexibility."
- "Reranking candidates may matter more than editing afterward" (its reading of the Re3 README).
- One benchmark author found that "most of one 'model difference' came from judge false positives and truncated chapters."
- Some projects are removing orchestration: "the simpler, the more stable; no complex orchestration."
- On model judges: "LLM reviewers told human writing from AI writing with only 12% accuracy."
- A layered revision order used by one project: "fix the narrative structure first, then paragraphs, then wording."

**Looked for, not found.** Any tool, repo, skill or post that generates technical documentation, specs or design docs by sentence, paragraph, page expansion with a check at each level. Three searches with different wording returned nothing relevant.

---

### 5. "Outline then fill in" versus "every iteration is a complete document"

### Does anyone make the distinction explicitly?

Yes, in other fields, clearly. In LLM writing, only indirectly.

- **Software.** Kniberg (tire versus skateboard) and Hunt and Thomas (tracer bullets) make exactly this distinction and give the same reason: only a whole can be used and evaluated, and early feedback is what keeps you on target. Patton makes a neighboring distinction (adding pieces versus reworking what exists) and says that only adding pieces means you must get it right the first time. The page I read does not itself argue for an early rough whole. All verified, section 3.
- **Documentation.** Diátaxis says documentation "can always be complete" at every stage. Verified, raw text.
- **Writing craft.** Bernoff calls the heads-only outline "useless" and separates it from artifacts that contain the actual content. Verified.
- **LLM writing.** I found no source that names the two approaches and compares them. The nearest evidence is about what goes wrong with fill-in:
  - LangChain, 2025-07-16: "Earlier versions of our research agent wrote sections of the final report in parallel with sub-agents." "It was fast, but ... the reports were disjoint because the section-writing agents were not well coordinated." Fix: research in parallel, then write the report in one pass. https://www.langchain.com/blog/open-deep-research, verified.
  - Cognition, Walden Yan, 2025-06-12: "Actions carry implicit decisions, and conflicting decisions carry bad results." Parallel workers act on "conflicting assumptions not prescribed upfront." https://cognition.com/blog/dont-build-multi-agents, verified.
  - Dramatron participants: parallel-generated scene dialogue was inconsistent. Verified.
  - A 2024 paper (arXiv 2410.06203) is described in search results as noting that section-by-section systems "usually require additional components to ensure the coherence or consistency of the entire document". unverified.

### Does anyone report which works better?

Not as a controlled comparison of these two approaches. What exists:

- LangChain's report is a before and after from one team, without numbers.
- Dramatron's authors claim hierarchy gives more coherence than flat sequential generation, which is a different comparison.
- Shen and Ying (section 6, item 1) found that in a reconstruction task two outline levels kept more of the original than one outline level. That is evidence about the number of planning levels, not about complete documents versus parts.
- Song, arXiv 2608.26177, 2026-08-13, compares 7 long-form frameworks at three granularities and finds "no single framework dominates", with outline rankings only moderately correlated with final writing rankings. https://arxiv.org/abs/2608.26177, verified (abstract page). This means a good plan level does not guarantee a good next level.

### Classification of what I found (inference)

Test: after each pass, does a complete readable document exist?

| Method or tool | Complete whole after every pass? |
|---|---|
| Snowflake steps 1, 2, 4, 6 | Yes |
| Snowflake steps 8 to 10, SnowMeth, snowflake-writer, Expand Method, Dramatron, most story agents | No. A plan, then parts written separately |
| STORM, Skeleton-of-Thought, early Open Deep Research | No. Outline, then sections, often in parallel (STORM and SoT from search results only, unverified) |
| Spec-driven tools | Partly. Each stage is a complete artifact of a different kind (requirements, design, tasks), not the same document at a finer grain |
| Stepwise refinement | No. The program runs only at the last level |
| Tracer bullets, skateboard MVP, Diátaxis, Wikipedia summary style | Yes |
| coherent-writing skill | Yes, but it revises at a fixed size and does not expand |

So the person's distinction is real, is well argued in software, and is mostly not applied in LLM writing tools. The combination "complete at every level, all the way down, with a gate per level, for technical docs" appears to be open ground. I cannot rule out private or unindexed work.

---

### 6. Arguments against the bet

1. **An intermediate level did not clearly help expansion, in the one measurement I found.** Shen and Ying, arXiv 2505.12572v2, 2025, compressed 40 novels to outlines and expanded them back, at the same overall compression. LLM-judged semantic similarity to the original (mean, with standard deviations near 0.2): one outline level 0.418; two levels, expanded through the intermediate outline, 0.578; two levels of compression but expanded directly from the global outline, skipping the intermediate one, 0.613. So this source cuts both ways: two levels beat one, and expanding through the middle level was no better than skipping it (the 0.578 versus 0.613 gap is well inside the spread). The authors' explanation is a hypothesis: section outlines "may be less necessary in expansion due to the global outline's context coverage." Limits: Chinese web novels, one model (Gemini 2.0 Flash), LLM judges, reconstruction rather than original writing, the tables have internal inconsistencies in their configuration labels, and the authors say it may fail on "intricate or nonlinear structures". https://arxiv.org/html/2505.12572v2, verified (two fetches). It does not test a gate between levels.
2. **Early errors get locked in.** Wirth required backing up "even to the top". Kent Beck on spec-driven development, quoted by Martin Fowler on 2026-01-08: writing the whole specification first "encodes the (to me bizarre) assumption that you aren't going to learn anything during implementation" that would change it. Fowler agrees. https://martinfowler.com/fragments/2026-01-08.html, verified. Giroux says the same of novels. Applied here: details discovered at page level will sometimes falsify the one-sentence level, and a forward-only loop cannot fix that.
3. **Padding.** Expansion tasks reward length. Laurence Tratt, "LLM Inflation", 2025-08-06: "It is very easy to use LLMs to turn short, simple content into something long and seemingly profound." https://tratt.net/laurie/blog/2025/llm_inflation.html, verified. Böckeler saw the same in spec tools: repetitive files and a tiny bug inflated to 16 acceptance criteria. A level that must be N times longer than the last will be filled whether or not there is N times more to say.
4. **Not everything decomposes by hierarchy.** Wrede: plot and character have to be developed by switching between them. Catelli: some works grow outward from one incident. Dramatron playwrights: the one-line summary is something you learn at the end. For technical docs the analogues are cross-cutting concerns, reference tables, and facts that only exist at fine grain (an error code list has no meaningful one-sentence version). Inference for the last sentence.
5. **The top level can be vacuous.** Stratrix on the pyramid: summaries that are topic labels pass as structure but say nothing, and a tidy pyramid creates false certainty. Shape Up: "When a project is defined in a few words, nobody knows what it means." Gall: "A simple system may or may not work."
6. **Drift between levels and after edits.** Thoughtworks Radar (November 2025, from search results, unverified) and Amelia Wattenberger at Augment, 2026-02-20: "A stale spec misleads agents that don't know any better." https://www.augmentcode.com/blog/what-spec-driven-development-gets-wrong, verified. Wikipedia needs explicit sync rules for the same reason. If earlier levels are kept, they must be updated or discarded.
7. **Gates are weaker than they look.** From the story-agent survey: automated checks missed 191 problems that one full read found, scanners prevent regressions but do not find problems, a model comparison turned out to be mostly "judge false positives and truncated chapters", and revision "can make the draft drift further". Böckeler: checklists are interpreted by the same AI and "I frequently saw the agent ultimately not follow all the instructions."
8. **Cost and review burden.** Every level is a full generation plus a full evaluation. Böckeler preferred reviewing code to reviewing the intermediate markdown. Human gates at every level reproduce that burden.
9. **Over-constraint.** The survey reports pipelines that "over-constrained the LLM's narrative flexibility", and projects moving back to simpler orchestration. LangChain moved writing back to one pass.
10. **The comparison the bet needs has not been run.** No source compares gated level-by-level expansion against a single pass by a current model with the same inputs, for technical documents. Inference: with long-context models, single pass is the baseline to beat, and the bet's advantage must come from the gate (catching structural errors while they are cheap), not from expansion itself.

---

### What this means for the design

All of this section is inference from the findings above.

### The kernel worth keeping

1. **A whole at every level.** Each iteration outputs a document a reader could use and stop at, not a plan plus parts. This is the tracer bullet and Diátaxis idea, and it is what the LLM tools mostly lack.
2. **The level above is a contract for the level below.** Expansion may add detail under a claim. It may not silently change the claim.
3. **Going back up is part of the loop.** When a level reveals that a higher level is wrong, the higher level is fixed first and the lower one regenerated from it. Wirth, Ingermanson, Beck and Wikipedia's sync rule all say this in their own terms. A forward-only loop is the version of Snowflake that writers reject.
4. **The gate is the point.** Expansion without a gate has thin and mixed evidence (Shen and Ying: more levels helped once and did not help once). The value is in judging a small whole before paying for a large one.

### What each neighbor contributes

| Neighbor | Contribution |
|---|---|
| Snowflake | The size ladder (sentence, paragraph, page) and "each sentence becomes a paragraph" as the expansion rule. Drop the fixed recipe and the switch to part-by-part drafting. |
| Wirth | Each level is a set of design decisions. Defer representation detail. Back up to the top when needed. |
| Minto | Every summary must be a checkable claim, not a label. |
| Inverted pyramid | Any prefix should stand alone. |
| Wikipedia summary style | Sync rules: change the detail, then re-derive the summary. Watch for undue weight. |
| Diátaxis | The definition of "complete" at a stage. |
| Elaboration theory | Level one is the simplest version still representative of the whole, not a teaser. |
| Shape Up | A level can fail by being too vague or too detailed too early. "Rough, solved, bounded." |
| README-driven development | A size cap prevents the plan from becoming waterfall. |
| Progressive summarization | Keep every level. Use compression as a check on expansion. |
| Patton, Kniberg, tracer bullets | Why wholes matter: feedback. The small whole is a different artifact, built expecting change. |
| Gall | The small version must actually work. |
| LangChain, Cognition | Do not write parts in parallel without shared context. One writer sees the whole. |
| Pacing (CONCOCT) | Expand the vaguest part first so the level has even grain. A trained or prompted "which is more concrete" judge is feasible. |
| coherent-writing skill | Verify between passes that the draft in hand is the one the checks ran on. Hold word count and "no new points" as invariants during revision passes. |

### What a gate between levels would need to check

Mapped to the failure modes found:

1. **Standalone completeness.** Can a reader with only this level act on it or understand the whole? (Diátaxis, Kniberg.)
2. **Claims, not labels.** Every sentence at coarse levels states something that could be false. (Minto, Shape Up "too abstract".)
3. **Fidelity upward.** Summarize this level back to the size of the previous one and compare. Flag claims in the parent that are missing or contradicted. (Forte, Wikipedia sync, Shen and Ying's distortion measure.)
4. **Justified novelty downward.** List what this level added. Each addition is either supporting detail under an existing claim, or a new claim. New claims force a decision: revise the parent, or remove. (Wirth's design decisions, Beck's learning point.)
5. **Information density.** Did new words bring new facts, or restatement? Allow a level to be shorter than its target, and allow the loop to stop when there is nothing more to add. (Tratt, Böckeler.)
6. **Even grain.** No section is far more detailed than its siblings. (CONCOCT, Wikipedia undue weight, Shape Up "too fine, too early".)
7. **Grounding.** New details trace to source material, not invention. Expansion from a short parent is exactly where a model fills gaps. (Shen and Ying, and the search-result description of the LCFO expansion benchmark, unverified.)
8. **Non-hierarchical content flagged.** Tables, enumerations and cross-cutting constraints are marked as attachments that enter at the level where they first make sense, not forced through the ladder. (Wrede, Catelli.)
9. **Gate reliability.** Do not let the same model interpret its own checklist unchecked. Use a different judge, require quoted evidence per finding, and sample with a full human read, since scripted checks miss accumulated errors. (Survey lessons, Böckeler.)
10. **A baseline.** Run a single-pass version with the same inputs and compare, since nobody has published that comparison. (Section 6, item 10.)

---

### Looked for and not found

- "Fractal writing" as a defined, owned method, or any use of it for technical documentation.
- A Snowflake adaptation for design docs, specs, papers or documentation.
- Any LLM tool or write-up doing sentence, paragraph, page expansion with a gate at each level for technical docs. Scope of that search: three web searches with different wording, the story-agent survey (read in full across three fetches; its non-fiction entries are documentaries and memoirs), and four GitHub repository searches that returned zero results (the queries were long, so that channel is weak evidence). "Found none" is the claim, not "none exists".
- A controlled comparison of "outline then fill" against "complete at every level" for LLM writing.
- Reddit or Absolute Write criticism of Snowflake (search did not surface it).
- Cockburn's own wording for the walking skeleton, Patton's Mona Lisa slides, Minto's book, the Amazon sources, BLUF, telescopictext.org (HTTP 500), the OpenCredo post (redirected), Ribeiro's Medium post (403), OpenSpec and BMAD. All left unverified above.

### Source credits

This file doubles as the research catalog for the session. The `/flagrare:research-catalog` skill asks for `docs/research/` in a project repo. The working directory is not a git repo and the task forbids changes outside this scratchpad, so nothing was written there. Every source used is cited inline above with author, date, URL and verification mark, accessed 2026-12-18.

---

