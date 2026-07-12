---
title: Ingest Operation
type: concept
tags: [workflow, operations]
created: 2026-06-29
updated: 2026-06-29
sources: ["001"]
---

# Ingest Operation

One of the three core operations (with [[query-operation]] and [[lint-operation]]). Defined
in [[llm-wiki-idea]] and codified in [[CLAUDE.md|the schema]].

**Trigger:** the human drops a source into `raw/` and says "process this."

**Flow:**
1. Read the full source.
2. Discuss key takeaways (2–5 bullets); surface anything that contradicts existing pages.
3. Save the raw file as `raw/NNN-slug.ext` (immutable afterward).
4. Write a summary page in `wiki/sources/`.
5. Create/update relevant entity and concept pages; add cross-references both ways.
6. Flag contradictions instead of overwriting.
7. Update [[index-and-log|index.md]].
8. Append an entry to [[index-and-log|log.md]].

A single source commonly touches **5–15 pages** — that's the point. Default to one source
at a time, human-in-the-loop; batch only on request.

## See also
- [[wiki-architecture]] — ingest moves knowledge from layer 1 → 2
- [[division-of-labor]]
