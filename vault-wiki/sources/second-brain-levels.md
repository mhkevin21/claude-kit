---
title: "Every Level of a Claude Second Brain Explained (video)"
type: source
source_id: "023"
source_file: "raw/023-second-brain-levels-video.md"
ingested: 2026-07-06
url: https://www.youtube.com/watch?v=DTCyvo6cC54
tags: [ai, second-brain, knowledge-management, claude-code, video]
---

# Every Level of a Claude Second Brain Explained

A **YouTube video** ([[nate-herk]], 2026-06-17, 30:59) + the slide deck the user attached
(`raw/assets/023-second-brain-levels-presentation.html`) and the creator's **grill-me**
skill (`raw/assets/023-grill-me-skill-original.md`, originally Matt Pocock's). Lays out a
**five-level ladder** for AI second brains ([[second-brain-levels]]) and argues the goal
is the *lowest* level that kills your pain, not level five.

## What it says

- The five levels, keyed to the question each answers: **L1** CLAUDE.md-as-router +
  folders (exact-word lookup) → **L2** LLM wiki (topic clustering, indexes, backlinks) →
  **L3** semantic search (meaning-based recall) → **L4** knowledge graph (typed
  relationships: *works-at*, *endorsed-by*) → **L5** always-on autonomous (Gbrain-style
  cron sync). Different folders of one project can sit at different levels.
- **Design storage from the retrieval question backwards** ("the hoop determines the
  ball"): how data will be asked for determines how to store it.
- **Chunked vector search breaks aggregation**: "summarize the March 5 meeting" over 20
  chunks misses content; "which week had the highest sales" read from one chunk gets the
  wrong week. Whole-file markdown reads beat chunks when full context matters — vectors
  win only for point lookups in huge corpora ([[persistent-wiki-vs-rag]]).
- A wiki's backlinks ≠ a knowledge graph: see-also links carry no relation *type*; graphs
  encode how things relate, and can be *lighter* to traverse than reading whole pages.
- [[context-vs-connections]]: ingest only evergreen data; volatile data (Slack, email,
  CRM) stays out — the brain gets a **lookup order** to fetch it live (his: OTA file →
  wiki → ClickUp).
- The bigger bottleneck is usually **extraction, not retrieval** — getting what's in your
  head into files at all; his fix is the grill-me interview skill.
- The creator himself sits at **level 2** (the Karpathy-style LLM wiki — the same pattern
  as this vault, [[llm-wiki-idea]]); he doesn't run knowledge graphs day-to-day.
- Caveats he flags: everything ingested goes to Anthropic (use local models for client
  data you can't share); a team second brain is a change-management problem, not a tech
  problem.

## Why it matters here

- **Validates this vault's architecture**: our vault *is* his level 2, and his "haven't
  felt a pain big enough to move up" matches our state. The level ladder gives us
  language for *when* to reconsider: routing whiffs → L3; relationship-chain questions →
  L4. Til then, [[wiki-architecture|boring markdown is beautiful]].
- **Implemented 2026-07-06:** the **grill-me** skill installed as
  `.claude/skills/grill-me/` (adapted: captures to `brainstorms/`, offers vault ingest of
  finished captures). Use it to extract the user's head-knowledge (client quirks, pricing
  logic, process nuance) into durable files — the stuff no repo or transcript records.
- His always-on-agent + Gbrain pairing note is a future pointer if
  an always-on layer is ever wanted (it isn't, currently).

## See also
- [[second-brain-levels]] · [[context-vs-connections]] · [[persistent-wiki-vs-rag]]
- [[llm-wiki-idea|source 001]] · [[agent-loops-explained|source 025]] · [[nate-herk]]
