# Brag-document entries that stand alone

Research behind `plugins/flagrare/lib/career/resumancer-writer.md`, the instructions Sonnet follows when it turns a career note into a Resumancer entry.

## Sources

- Julia Evans, [Get your work recognized: write a brag document](https://jvns.ca/blog/brag-documents/) (2019).
- Lucas Faria, [O meu template para brag documents](https://newsletter.nagringa.dev/p/o-meu-template-para-brag-documents) (Na Gringa, 2024). The user supplied the full article and the template document. The template is a monthly page with four prompts: key accomplishments and their impact on the company (impact can be mentoring, a talk or an architecture proposal, not only business results), key challenges and the approach taken to solve them, what would make the author perform better, and areas of focus for next month, plus a status and comments section for the manager. At promotion time the whole document is summarized.
- `/flagrare:brag-doc` in this repo: the seven shifts (outcome first, quantify, own it, amplification apart from building, judgment, learning) and its vocabulary lists.

## Findings used

- An entry says why the work mattered, what the author did, and what effect it had, even an indirect one (Evans).
- Impact can be non-numeric: an audit passed, a user kept, a problem caught before launch (Evans).
- An entry names the challenge and the approach to solving it, not only the accomplishment (Faria).
- The template's monthly prompts (what would make me better, next month's focus, the manager's status) are reflections and plans, not entries about a piece of work, so the writer does not produce them.
- Entries are accurate, not promotional: the work as good as it was (Evans).
- Entries must read well months later without the original context, so context is never cut to save length (Evans; the user's own feedback on the first mirrored entries).
- Reviews, unblocking and answering others are their own category of work, named as such (Evans' collaboration section; brag-doc's amplification).

## Decisions

- No word cap. A first version capped entries at 80 words and sentences at 20; the entries lost the context that made them make sense, which was the original complaint.
- No labels ("Skill:", "This is amplification"). A trial run showed Sonnet appending them; the kind of work shows in the prose.
- No invented lessons or aftermath. A trial run showed Sonnet adding "I came away with a clearer picture of..." to facts that said nothing about learning.
