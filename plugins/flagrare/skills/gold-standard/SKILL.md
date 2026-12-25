---
name: gold-standard
description: Find the first-class way to do a technical thing before designing it, so the design follows the spec and the leading platforms instead of being made up, and the user is asked only what is really theirs to decide. For areas where a right way already exists (sign-in, sessions, tokens, cookies, cryptography, file serving, uploads, email delivery, rate limits, retries, caching, backups, accessibility, payments plumbing, time zones, CORS and CSP), it reads the primary sources (the spec or best current practice, the official docs of the libraries in use, and how two or three leading platforms with the same shape of problem do it), sorts every open choice into "the standard says", "the standard allows several" or "business decision", audits the code the change touches against what it found, catalogs the sources with /flagrare:research-catalog, and hands off to /flagrare:one-for-all or /flagrare:atdd-plan. Use before designing or recommending in such an area, whenever the user names a product, platform or spec as the reference ("do it like Substack", "per the RFC", "how does Stripe do it"), and when the user says "gold standard", "industry standard", "best practice", "how is this normally done" or "is there a right way to do this". Lighter than /flagrare:benchmark, which surveys a whole field for costly product-design problems.
---

# Gold standard

> **No em-dashes.** Nothing this skill writes may contain an em-dash; use a comma, colon, or parentheses instead. See `/flagrare:write-docs`.

Most technical choices are not open questions. How long a sign-in link lives, where a session token is kept, what a file response's headers say, how a retry backs off, who a token may be used for: a spec answers them, the library in use documents its own answer, and the platforms that solved the same problem have converged on one. Designing these from first principles produces a homemade version with the holes the standard was written to close. Asking the user produces a question they cannot answer any better than the spec, and it costs them the time to say so.

This skill finds the standard first. It reads the primary sources, says what they settle, and leaves the user only the choices that are really theirs.

**It is not the design.** It ends with what the sources settle, what they leave open, and what the code does today. The design belongs to `/flagrare:one-for-all` (no ticket) or `/flagrare:atdd-plan` (a ticket).

## When to use, and when not

- **Use it** before designing or recommending in an area with a first-class way to do it: authentication and sessions, tokens and cookies, password and code flows, cryptography and secrets, file serving and uploads, email delivery and DNS records, rate limits and retries, caching and HTTP headers, backups and restores, accessibility, payment plumbing, dates and time zones, CORS and content security policy, data retention and deletion.
- **Use it, always**, when the user names a product, platform or spec as the reference. "Do it like Substack" means read Substack's documentation, and then the documentation of the products most like it, before saying anything about how it works.
- **Skip it** for a business decision with no technical standard (pricing, copy, which feature first), a bug with a clear cause, or a choice that is cheap to change later.
- **Use `/flagrare:benchmark` instead** when the problem is a product-design problem the field solves in several competing ways and the choice is costly to reverse (sync conflicts, permissions models, search ranking).

## Step 1: Name the choices

Read the code the change touches and write down every choice the change has to make, one line each, in plain words: "how long the sign-in token lives", "which host the browser is sent back to", "who may use the session". Take every fact from the code, the issue and the docs; never ask the user for one. This list is what the sources are read against, so a choice missing here is a choice made by accident later.

## Step 2: Read the primary sources

For each choice, find what settles it, in this order:

1. **The spec or best current practice**: IETF RFCs and BCPs, W3C and WHATWG standards, OWASP cheat sheets and ASVS, NIST special publications, the platform's own security guidance. Cite the section, not the document.
2. **The official docs of the libraries in use**, at the version the lockfile pins, and their source code where the docs are silent. A library that already implements the standard decides how the standard is reached in this codebase.
3. **How two or three leading platforms with the same shape of problem do it**: their official docs, engineering posts and help pages. When the user named a reference product, it is the first of these, then the products most like it. When an automated read is refused (403, a bot challenge, a sign-in wall), read the page in the browser; never fill the gap from memory.

Keep only what a page you read shows. Mark anything else unverified, and never let an unverified claim settle a choice. When sources disagree, keep both and say which is primary.

## Step 3: Sort every choice

Each choice lands in exactly one class:

| Class | What it means | What happens |
|---|---|---|
| **The standard says** | A spec or the library in use settles it | Follow it, cite it, ask nobody |
| **The standard allows several** | The sources accept more than one answer | Pick the recommended default, one line on why, ask nobody |
| **Business decision** | The answer depends on what the product wants, not on correctness | Put it to the user with the options the sources allow and a recommendation first |

Only the third class reaches the user, in one round, with the sources' options as the choices. A question about the first two classes is a lookup the agent skipped.

## Step 4: Audit the code against it

Compare what the code the change touches does today with what the sources say, choice by choice. Every deviation is a finding: name the file and line, what the source says, and what breaks because of the gap. Findings in the change's scope go into its plan; findings outside it are filed as issues the way the repo files them, after a search for duplicates. A deviation the change would copy or extend is the most important kind, because the change is about to make it bigger.

## Step 5: Catalog and hand off

Run `/flagrare:research-catalog` with the sources that settled a choice, before anything goes back to the user. Then hand off, passing the sheet below as context: to `/flagrare:atdd-plan` when a ticket exists and the business decisions are answered, to `/flagrare:one-for-all` when there is no ticket. Their acceptance tests should prove the standard's rules (an expired token is refused, a token for another host is refused), not only the happy path.

## The sheet

What this skill produces, kept short:

```
Gold standard: <area>, for <change>

| Choice | Settled by | Class | Our code today |
|---|---|---|---|
| <choice> | <source, section> | standard says / allows several / business | matches / <file:line> deviates: <how> |

Business decisions for the user: <each with the options the sources allow, recommendation first>
Findings: <deviations, each in the plan or filed as an issue>
Catalog: <path>
```

## Anti-patterns

- **Designing from memory in an area with a standard.** A homemade token scheme, retry loop or header set reinvents the holes the standard closes.
- **Asking the user a question the standard answers.** "Should the token expire after a minute or an hour?" has a cited answer; ask only what is theirs to decide.
- **Hearing "like Substack" and describing Substack from memory.** Read the product's own docs first, then the products like it, in the browser if automated reads are refused.
- **Reading a write-up instead of the source.** A blog post about an RFC is not the RFC; a summary of a library is not its docs at the pinned version.
- **Stopping at the happy path.** Standards exist mostly for the failure cases (a stolen token, a lapsed domain, a replay); read the security considerations sections.
- **Researching without auditing.** Knowing the standard and not checking the code against it leaves the deviation that is already there.

## Field-tested

Built after a session that asked the user, again and again, technical questions the specs already answered, then proposed a design that cut a feature the user had pointed to in a reference product, without having read that product's documentation. The user had to point out that naming a reference means its docs get read first. Once the reference product's help pages, three comparable platforms, two identity providers and the OAuth specs on audience restriction were read, the answer was standard and kept the feature: give each site a token that works only for that site. The same reading found a second hole the questions had never reached.

## Flow position

```
/flagrare:gold-standard          <- THIS SKILL (a technical area with a right way)
     |  sources read, choices sorted, code audited, catalog written
     v
/flagrare:one-for-all  or  /flagrare:atdd-plan
     |
     v
[implementation] -> /flagrare:wrap-up
```

`/flagrare:benchmark` is the heavier sibling for product-design problems the field solves in several competing ways.
