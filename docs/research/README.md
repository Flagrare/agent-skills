# Research log

External research conducted for this project. Each entry credits the sources it leaned on and links forward to where the findings landed (specs, skills, docs). See the `/flagrare:research-catalog` skill for the workflow, or just open an entry to see the shape.

## Sessions

| Date | Topic | Triggered by | Informed |
|------|-------|--------------|----------|
| 2026-12-10 | [What people mean when they ask for more context](./2026-12-10-what-people-mean-by-context.md) | Asked to contextualize three times, an agent kept explaining the mechanism deeper | contextualize skill |
| 2026-12-18 | [Writing docs with an LLM by expanding in levels](./2026-12-18-writing-docs-by-expansion.md) | A bet that expanding a doc over gated iterations beats writing it at once | nothing yet |
| 2026-12-21 | [Why readers keep reading, and why a doc gets longer](./2026-12-21-why-readers-keep-reading.md) | A benchmark showed fractal-docs output was accurate but left out design reasons | fractal-docs (draft) |
| 2026-12-21 | [Text diffusion, and refining a rough whole](./2026-12-21-text-diffusion-and-refining-a-whole.md) | The idea of writing a doc the way a diffusion model makes an image | fractal-docs (draft) |
| 2026-12-03 | [Decision models (Jev) for the career entry pipeline](./2026-12-03-decision-models-for-career-entries.md) | entry types set by a rule; user suggested a Jev-like model | `lib/career/backup.py` (no decision model: Claude keeps the type) |
| 2026-11-30 | [Lightweight design before code](./2026-11-30-lightweight-design-before-code.md) | No lighter version of the team design workflow for solo developers, freelancers and take-homes | [one-for-all skill sketch](../plans/2026-11-30-one-for-all-skill.md) |
| 2026-11-24 | [How good design docs write their context section](./2026-11-24-design-doc-context-sections.md) | A TDD context that named a metric and a gap but no real case | tdd-writer skill |
| 2026-12-03 | [Resumancer CLI and MCP](./2026-12-03-resumancer-cli-and-mcp.md) | Copying career entries into Resumancer with their real dates | career skill, backup.py |
| 2026-12-03 | [Brag-document entries that stand alone](./2026-12-03-brag-document-entries.md) | How a career note becomes an entry that makes sense alone | career skill, resumancer-writer.md |
| 2026-11-24 | [Existing ASD-STE100 agent skills](./2026-11-24-ste100-skills-prior-art.md) | Looking for STE100 skills the writing skills could reuse | controlled-english skill |
| 2026-11-17 | [Building and maintaining evals for LLM features](./2026-11-17-building-and-maintaining-evals.md) | Yuri, after the Knochengeist answer evals: a reusable skill for creating and maintaining evals, with Braintrust as a reference | evals skill |
| 2026-09-30 | [What experts say gets software engineers promoted](./2026-09-30-what-gets-engineers-promoted.md) | Designing the career skills family | career skills design; promotion, impact-scan, career (balance warning) |
| 2026-09-30 | [How product engineering works at PostHog](./2026-09-30-posthog-product-engineering.md) | Designing `/flagrare:opportunity-scan` | career skills design; opportunity-scan proposal shape and decision-process rule |
| 2026-09-14 | [Open Code Review teardown: what our review skills should absorb](./2026-09-14-open-code-review-teardown.md) | Reading `alibaba/open-code-review` (Apache-2.0) to see what its review prompts solve that our skills leave to model judgement | pr-reviewer (shared subagent rules, evidenced drops, coverage, anchor fallback); implementation-review (shared subagent rules, coverage) |
| 2026-07-03 | [Prior art for a whole-document "human editor" prose-review skill](./2026-07-03-editorial-pass-prior-art.md) | Designing `/flagrare:editorial-pass` (whole-document editorial reading + agent-noise deletion categories) | editorial-pass skill |
| 2026-06-11 | [Kent Dodds' testing philosophy, generalized across languages and layers](./2026-06-11-kent-dodds-testing-philosophy.md) | Strengthening test-proposing/reviewing skills on e2e necessity + behavior-over-implementation | testing-philosophy skill; atdd-plan, implementation-review, tdd-writer, wrap-up |
| 2026-06-11 | [Claude Code `/goal` as an anti-stall mechanism for multi-step skills](./2026-06-11-claude-code-goal-anti-stall.md) | Diagnosing why `/flagrare:work-prep` / `/flagrare:intake` stop before clarifying questions | intake & work-prep `/goal` step |
| 2026-05-28 | [Boots (boot.dev's AI tutor) as a reference for Socratic-mode skill design](./2026-05-28-boots-ai-tutor-design.md) | Designing `/flagrare:tutor`, an on-demand Socratic tutoring skill | tutor skill spec, tutor `SKILL.md`, pr-reviewer voice spec |
| 2026-05-23 | [UI smoke testing best practices](./2026-05-23-ui-smoke-test-best-practices.md) | Designing the UI half of `/flagrare:smoke-test` | smoke-test skill (UI branch) |
| 2026-05-23 | [Backend smoke testing best practices](./2026-05-23-backend-smoke-test-best-practices.md) | Designing the backend half of `/flagrare:smoke-test` | smoke-test skill (backend branch) |

## Adding a session

When external research informs a design decision (vendor docs, papers, blog posts, podcasts, open-source repos), the `/flagrare:research-catalog` skill produces a file in this directory and a row in this table. Run it before the synthesis goes back to the requester, and remember to cross-link from the spec or code that consumed the findings.
