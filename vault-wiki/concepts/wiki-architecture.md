---
title: Wiki Architecture (Three Layers)
type: concept
tags: [architecture, knowledge-management]
created: 2026-06-29
updated: 2026-07-07
sources: ["001", "033"]
---

# Wiki Architecture — Three Layers

From [[llm-wiki-idea]]. The system separates into three layers with clear ownership.

1. **Raw sources** (`raw/`) — curated source documents. **Immutable**; the source of
   truth. The LLM reads but never edits them.
2. **The wiki** (`wiki/`) — LLM-generated markdown: source summaries, entity pages,
   concept pages, the [[overview]]. The LLM owns this layer entirely.
3. **The schema** ([[CLAUDE.md]]) — the rules and workflows that make the LLM a disciplined
   maintainer instead of a generic chatbot. Co-evolved by human + LLM over time.

The boundary that matters most: **raw is immutable, wiki is LLM-owned, schema is shared.**

## How it maps to operations
- [[ingest-operation]] moves knowledge from layer 1 → layer 2 under rules from layer 3.
- [[query-operation]] reads layer 2 (falling back to layer 1) to answer.
- [[lint-operation]] keeps layer 2 internally consistent.

## Flat vs structured (source 033)

Let the wiki's folder depth fit its data, not a template: a homogeneous corpus (e.g.
meeting transcripts) works best *flat* — one level, trivially sweepable by the AI — while
a heterogeneous one earns subfolders (this vault's sources/entities/concepts). Don't
force structure early; reorganize when a batch ingest makes the flat form unwieldy. The
same source also scales the pattern outward: several topic-scoped wikis under one
top-level CLAUDE.md acting as a router ([[karpathy-llm-wiki-video]]).

## See also
- [[division-of-labor]]
- [[index-and-log]]
- [[second-brain-levels]] — this architecture is "level 2" of the five-level ladder, by design
