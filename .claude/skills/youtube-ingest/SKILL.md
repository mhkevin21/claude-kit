---
name: youtube-ingest
description: >-
  Extract a YouTube video's transcript + metadata, then ROUTE the content: file
  it into the Obsidian vault (vault/) as a proper ingest when it's knowledge
  worth keeping, and/or turn it into a concrete implementation in this workspace
  when it teaches an agentic-system / workflow / Claude Code / n8n improvement
  we can use. Use whenever the user drops a YouTube link or says "watch this video",
  "ingest this video", "what does this video say", "build what this video
  describes", "add this video to the vault". Accepts any YouTube URL or 11-char
  video id. Not for non-YouTube sources (articles, PDFs, other video platforms)
  — use the normal research/vault-ingest flow for those.
effort: medium
---

# YouTube ingest & route

The user gives a YouTube link; you extract what it says, decide what it's FOR, and act.
Never just summarize into chat and stop — the point is that the content lands somewhere
(vault page, or working change in this workspace).

## Step 1 — Fetch

```bash
python3 .claude/skills/youtube-ingest/fetch_youtube.py "<url>" -o <scratchpad>
```
Concrete: `python3 .claude/skills/youtube-ingest/fetch_youtube.py "https://www.youtube.com/watch?v=RzLV8sfFdMM" -o /tmp/yt-ingest`

- Writes `<scratchpad>/yt-<videoid>.md`: metadata + description + transcript in
  timestamped ~1-min paragraphs. Never downloads media.
- Prefers manual captions over auto-generated; language preference `en,ko`
  (override with `--langs`).
- yt-dlp metadata occasionally trips YouTube's bot check; the script already falls
  back to oEmbed (title/channel only). Missing upload date/duration is fine — proceed.

## Failure modes
| Exit | Meaning | Action |
|---|---|---|
| 2 | couldn't extract an 11-char video id from the input | ask the user for a valid YouTube URL or id |
| 1 | no transcript in any preferred language (manual or auto) | browser fallback (below), or ask if Description-only is enough |
| 0 | transcript written, metadata may be partial | proceed to Step 2 |

On exit 1: open the video with the claude-in-chrome browser tools, expand the description
→ "Show transcript" panel, and read it with `get_page_text`; if that also fails, tell the user
the video has no captions and ask whether a Description-only ingest is enough.

## Step 2 — Read & classify

Read the whole transcript, then classify the content (both A and B can apply):

- **A. Knowledge** — concepts, analyses, tutorials, industry/AI/business material worth
  keeping. → Vault ingest (Step 3).
- **B. Actionable for this workspace** — agentic-system design, Claude Code
  skills/agents/hooks/memory patterns, n8n techniques, LLM pipelines, QBO/invoicing
  automation ideas. → Vault ingest **and** implementation (Step 4).
- **C. Neither** (entertainment, off-topic, too shallow to keep) — say so, give the user a
  3-bullet gist, and file nothing unless the user insists.

## Step 3 — Vault ingest (route A and B)

Follow `vault/CLAUDE.md` (read it first — it is the schema) exactly as for any source:

1. Copy the fetched markdown to `raw/NNN-<slug>.md` (next zero-padded id; check
   `ls vault/raw/`). The transcript file IS the raw source; never edit it after.
2. Write `wiki/sources/<slug>.md` (source-page frontmatter: `source_id`, `source_file`,
   `ingested`, plus `url` of the video).
3. Create/update `wiki/concepts/` and `wiki/entities/` pages, cross-link both directions,
   flag contradictions with existing pages instead of overwriting.
4. Update `vault/index.md` and append an `ingest` entry to `vault/log.md`.
5. In your reply, give the user the key takeaways (2–5 bullets) and list the pages touched.

## Step 4 — Implementation (route B only)

1. Extract the concrete technique(s) the video teaches, and restate each as "what would
   change in THIS workspace" (a new skill/agent/hook, a matching-engine tweak, an n8n
   pattern, a prompt/memory convention…).
2. **Small & reversible** (new skill or agent file, a doc, a scratchpad prototype, a
   config tweak that doesn't touch live systems): implement it directly, then show the user
   what you built and how to try it.
3. **Big changes — ASK FIRST**: anything touching QBO production or live n8n workflows,
   changes to standing rules in `CLAUDE.md` (client-scoping, prod-target…), new external
   services/credentials/paid APIs, or rewrites of existing known-good workflows. Present
   a short plan with the tradeoffs and wait for the user's OK.
4. House rules still apply: workflow changes go through the family's builder script with
   a VERSION bump, then `n8n-workflow-diff` + `n8n-workflow-preflight` before import.
   Delegate to the project agents (`n8n-workflow-engineer`, `matching-strategist`,
   `qbo-api-expert`) when the idea lands in their lane.
5. Cross-link: the vault source page from Step 3 should mention what was implemented
   (e.g. "implemented as `.claude/skills/<name>/` on YYYY-MM-DD").

## Notes

- Long videos: transcripts of 2h+ talks can be 100k+ chars — read in chunks; don't skip
  the tail (Q&A often has the best material).
- Korean-language videos are expected (suppliers, K-biz content); ingest in the original
  language and write wiki pages in English with Korean terms preserved where they matter.
- Playlists/channels: fetch one video at a time; ask the user before batch-ingesting more
  than 3 (vault convention is one source at a time, human-in-the-loop).
