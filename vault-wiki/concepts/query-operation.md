---
title: Query Operation
type: concept
tags: [workflow, operations]
created: 2026-06-29
updated: 2026-06-29
sources: ["001"]
---

# Query Operation

One of the three core operations (with [[ingest-operation]] and [[lint-operation]]).

**Trigger:** the human asks a question against the wiki.

**Flow:**
1. Read [[index-and-log|index.md]] first to locate relevant pages, then drill in. Fall back
   to raw sources only when the wiki lacks detail.
2. Synthesize an answer **with citations** (link pages / source ids used).
3. Pick the output form that fits: prose, comparison table, [[marp]] deck, matplotlib
   chart, Obsidian canvas.
4. **File good answers back** into the wiki as new pages so explorations compound rather
   than vanishing into chat history.

The key insight: a comparison, analysis, or discovered connection is itself valuable
knowledge — it should be captured the same way an ingested source is.

## See also
- [[persistent-wiki-vs-rag]] — why query reads the compiled wiki, not raw chunks
- [[index-and-log]]
