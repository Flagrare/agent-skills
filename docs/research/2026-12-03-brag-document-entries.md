# Brag-document entries that stand alone

Research behind `plugins/flagrare/lib/career/resumancer-writer.md`, the instructions Sonnet follows when it turns a career note into a Resumancer entry.

## Sources

- Julia Evans, [Get your work recognized: write a brag document](https://jvns.ca/blog/brag-documents/) (2019).
- Lucas Faria, [O meu template para brag documents](https://newsletter.nagringa.dev/p/o-meu-template-para-brag-documents) (Na Gringa, 2024). The template itself is for paid subscribers; only the free preview was read. It frames the brag document as the record of progress behind a promotion packet, and cites the Julia Evans post.
- `/flagrare:brag-doc` in this repo: the seven shifts (outcome first, quantify, own it, amplification apart from building, judgment, learning) and its vocabulary lists.

## Findings used

- An entry says why the work mattered, what the author did, and what effect it had, even an indirect one (Evans).
- Impact can be non-numeric: an audit passed, a user kept, a problem caught before launch (Evans).
- Entries are accurate, not promotional: the work as good as it was (Evans).
- Entries must read well months later without the original context, so context is never cut to save length (Evans; the user's own feedback on the first mirrored entries).
- Reviews, unblocking and answering others are their own category of work, named as such (Evans' collaboration section; brag-doc's amplification).

## Decisions

- No word cap. A first version capped entries at 80 words and sentences at 20; the entries lost the context that made them make sense, which was the original complaint.
- No labels ("Skill:", "This is amplification"). A trial run showed Sonnet appending them; the kind of work shows in the prose.
- No invented lessons or aftermath. A trial run showed Sonnet adding "I came away with a clearer picture of..." to facts that said nothing about learning.
