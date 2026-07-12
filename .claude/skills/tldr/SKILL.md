---
name: tldr
description: >-
  Give the user a SHORT breakdown of ingested content — by default the most recent
  vault ingest, or a named source/page/video ("tldr", "tldr the last ingest",
  "tldr source 022", "tldr that video", "quick breakdown of <page>"). Chat-only:
  reads the vault, writes nothing. Use after any youtube-ingest or vault ingest
  to hand the user the gist without him opening Obsidian.
effort: low
---

# TLDR — short breakdown of ingested content

The user wants the gist of something already ingested, in under ~150 words, in chat.
This skill NEVER writes or edits files — it reads and reports.

## Resolve the target

1. No argument → latest ingest: `grep "^## \[" vault/log.md | tail -3`, take the most
   recent `ingest` entry.
2. Argument is a source id (`022`), a slug, a page name, or "that video" → find it via
   `vault/index.md` or `ls vault/wiki/sources/`.
3. If it was ingested THIS session, you already know the content — skip re-reading raw.

## Read (cheapest sufficient source)

- First choice: the source page in `vault/wiki/sources/<slug>.md` — it's already a summary.
- Only open `vault/raw/NNN-*` if the source page is missing or the user asks about a detail
  the summary lacks.

## Output — exactly this shape, in chat

```
**TLDR — <title>** (<source id, channel/author, duration or length>)

<One sentence: what this is and why the user should care.>

- <3–6 bullets: the claims/techniques that actually matter — concrete, no filler>

**For us:** <1–2 sentences: what it changes for the project / this workspace — or "nothing actionable".>
**Filed:** [[<source page>]] → touches [[<concept>]], [[<concept>]] (raw: NNN)
```

## Failure modes
- No `ingest` entries in `vault/log.md` → say so, ask the user what to TLDR.
- Target name matches more than one page → list the candidates, ask which one.
- Source page and raw file both missing → covered below: it was never ingested.

## Hard rules

- ≤150 words between the title line and "Filed". If the user wants more, he'll ask —
  offer "want the full breakdown?" only when the source is long (>30 min video, >5k words).
- No re-summarizing the whole wiki, no headers beyond the template, no file writes,
  no log entries.
- If the target was never ingested, say so and offer to ingest it — don't fake a TLDR
  from the title.
