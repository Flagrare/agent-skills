# Research: What the Resumancer CLI and MCP offer for copying career entries in

- **Slug:** `2026-12-03-resumancer-cli-and-mcp`
- **Date:** 2026-12-03
- **Status:** complete
- **Triggered by:** Copying the career skills' entries into Resumancer, and whether a backfill can keep each entry's real date
- **Informed:** [`/flagrare:career`](../../plugins/flagrare/skills/career/SKILL.md), [`lib/career/backup.py`](../../plugins/flagrare/lib/career/backup.py)

## Question

Can entries be created with a past date, in bulk, or through an MCP server instead of the CLI? Does any of it leave the machine?

## Sources

### [resumancer.com](https://resumancer.com)
- **Type:** vendor homepage
- **Accessed:** 2026-12-03
- **Relevance:** high
- **What this contributed:** The free CLI keeps everything in a local SQLite database (`~/.resumancer/data/resumancer.db`) and works offline. Sync is "coming soon" and paid. The web app is in closed beta. Shown commands: `build`, `impact`, `goal`, `reflection`, `--public`, `--commit`, `branch create`, `export --json`. No date flag and no import command.

### [resumancer.com/docs](https://resumancer.com/docs) and [resumancer.com/mcp](https://resumancer.com/mcp)
- **Type:** vendor docs
- **Accessed:** 2026-12-03
- **Relevance:** high
- **What this contributed:** Both pages sit behind a sign-in for closed-beta testers, so the MCP server's tools and parameters could not be read.

### [cli.resumancer.com/cli/latest-version](https://cli.resumancer.com/cli/latest-version) and [resumancer.com/changelog](https://resumancer.com/changelog)
- **Type:** vendor version endpoint and changelog
- **Accessed:** 2026-12-03
- **Relevance:** medium
- **What this contributed:** Latest CLI is 1.0.0-beta.70. The changelog stops at beta.69 and mentions no date or import feature.

### Local CLI 1.0.0-beta.20, tried in a scratch HOME
- **Type:** first-hand test
- **Accessed:** 2026-12-02
- **Relevance:** high
- **What this contributed:** Entries take the current time, with no option to change it. An empty message opens `$EDITOR` and waits. `--` before the message keeps a leading `-` from being read as a flag. `export --json` prints the JSON and then an update notice on the same stdout. The CLI's only network calls are the update check to `cli.resumancer.com`.

### Local CLI 1.0.0-beta.70 and its MCP server, tried in a scratch HOME
- **Type:** first-hand test
- **Accessed:** 2026-12-03
- **Relevance:** high
- **What this contributed:** `resumancer mcp` is a local stdio MCP server. Its `add_entry` tool takes `content`, `type`, `tags`, `branch`, `public`, `commit_hash` and `created_at` (Unix ms) to backdate, and stores backdated entries with source `backfill`. A refused entry comes back as `{"error": ...}` inside a normal result. 100 entries took about a second. Separately, `export --json` cuts its output at 64 KB when stdout is a pipe, because the CLI exits before the pipe drains. Writing to a file gets all of it.

## Synthesis

Send entries through `resumancer mcp`, which keeps each entry's real date. Fall back to the CLI, with the date in the text, only for versions without it. Read `export --json` from a file, not a pipe, until the CLI flushes stdout before it exits.
