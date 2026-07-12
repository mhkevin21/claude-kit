---
title: Bookkeeping Is the Bottleneck
type: concept
tags: [knowledge-management, rationale]
created: 2026-06-29
updated: 2026-06-29
sources: ["001"]
---

# Bookkeeping Is the Bottleneck

The core rationale for why the [[llm-wiki-idea|LLM Wiki pattern]] works.

The tedious part of a knowledge base is **not** the reading or the thinking — it's the
bookkeeping: updating cross-references, keeping summaries current, noting when new data
contradicts old claims, maintaining consistency across dozens of pages.

Humans abandon wikis because **maintenance cost grows faster than value**. The graph gets
big, every new fact should touch many pages, and nobody keeps up.

LLMs invert this: they don't get bored, don't forget to update a cross-reference, and can
touch 15 files in one pass. Maintenance cost drops to **near zero**, so the wiki stays
maintained — which is exactly what makes it valuable.

This is why [[division-of-labor]] assigns *all* maintenance to the LLM, and why the
[[lint-operation]] exists: to keep the bookkeeping honest as the wiki grows.

## See also
- [[persistent-wiki-vs-rag]]
- [[memex]] — Bush's unsolved problem was precisely "who does the maintenance"
