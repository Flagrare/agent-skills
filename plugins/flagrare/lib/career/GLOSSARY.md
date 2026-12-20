# Career skills glossary

The career skills (`/flagrare:promotion`, `/flagrare:impact-scan`, `/flagrare:opportunity-scan`, `/flagrare:career`) and the Career Board use the plain names below in anything the user reads: digests, summaries, the promotion map's markdown, the board. The technical names stay in file shapes, script output and code.

Clarity comes first, and the user still learns the terms their company uses. The first time a term appears in a digest or summary, give its plain meaning in a few words, and add the company's own word in parentheses when the user will hear it at work (for example "your written case (the promotion packet)"). After that, use the plain name.

| Say this | Not this | What it means |
|---|---|---|
| Senior behaviors (or "<target level> behaviors") | rubric rows | The behaviors on the company's ladder for the level the user is going for. Each one is a line managers rate against. |
| Senior behaviors not shown yet | open rubric rows | Behaviors the promotion map marks partial or not started. |
| Met | assessment target `meets` | The work already shows the behavior the way the ladder describes it, with proof. The skill's reading, for the user and their manager to check. |
| The bar | `process.bar` | The company's rule for how long the user must already meet the next level before a promotion takes effect. |
| Exceeding at your level | assessment current `exceeds` | Behaviors where the work already goes beyond what the current level asks. |
| Proof | evidence | Something the user did that shows a behavior, with a link. Every logged contribution counts as proof. |
| Behaviors with little proof | rows with thin evidence | Behaviors with fewer than 3 pieces of proof. |
| Your written case | packet | The document the manager takes into the promotion decision. |
| How your written case would read today | packet readiness | Each section of that document rated strong, some proof, or no proof yet. |
| Strong / some proof / no proof yet | strong / thin / empty | Packet section states. |
| Promotion committee | calibration | The meeting where managers and directors review promotion cases together. |
| The project you own | initiative, active initiative | One piece of work the user owns end to end, agreed with their manager. |
| Proposed projects | candidates, proposals | Problems a scan found that the user could own. Nothing is theirs until they keep one and their manager agrees. |
| Kept, not started | proposed (status) | A proposed project the user kept but hasn't taken to their manager yet. The board lists it under "Also proposed" while they own another one. |
| Lots of answering, nothing owned | balance warning | Many replies to other people's work in the last 30 days and no project the user owns. Entries about the user's own projects don't count toward it. |
| Your own work, your project | streams, own-work | Work the user started: PRs they wrote, docs they drive, and the meetings and threads about them, grouped into one project and logged as one entry with its story. |
| You're already building this | building | A proposed project the user is already doing. It still becomes the project they own only after their manager agrees. |
| Check first | verify first | The one check that makes a draft safe to send. |
| Promotion map | map | The sourced document `/flagrare:promotion` keeps: target, process, calendar, the behaviors, people, the written case. |
| People who haven't seen your work yet | unseen people | People in the decision who have no first-hand context on the user's work. |
| Your lever | user_lever, lever | What in the user's own work moves a metric (the systems they own, the screens they build). A metric with no lever in their seat belongs to another team. |
| Ladder comparison | ladder, bands | The company's levels next to other companies' levels, matched by what each level is expected to do, not by title. |
| Company priorities | priorities | The themes and metrics leadership watches, each with its owner team. |
| Recognition | bonuses | Thanks peers gave the user in the company's recognition tool. Proof someone saw the work, and a source of peer-feedback picks. |
| Ranking score, "15 of 18" | score, rank, weights | How a proposed project ranks: 0 to 2 on eight questions, with moving a company metric counting double. Zero on that one makes it a fix, not a project. |
| The bet | hypothesis | "We believe X will Y because Z": what a proposed project expects to change, set before building. |
| Baseline | baseline, before value | The number today, with where it came from and when it was taken. |
| Check | after check, follow-up | Measuring again with the same query, 2 and 6 weeks after launch, and saying whether the bet worked. |
| Confidence level | confidence, certainty | How sure a number or claim is: direct (a source says it), supported (several sources agree), inferred (a reasonable reading), speculative (a guess), unknown (searched, not found). |
| Win with no number | unmeasured log entry | A contribution in the log that has no measurement yet. |

Row ids (`scope.proactive-discovery`), file names and statuses like `handed_off` are code: they belong in item blocks, logs and files, never in a table cell or a sentence written for the user. Each behavior's plain name is its `label` in the promotion map.
