---
title: Index and Log
type: concept
tags: [navigation, operations]
created: 2026-06-29
updated: 2026-06-29
sources: ["001"]
---

# Index and Log

Two special files that let the LLM (and you) navigate the wiki as it grows. They serve
different purposes.

**`index.md` — content-oriented.** A catalog of every page, grouped by category
(Overview, Sources, Entities, Concepts), each with a link + one-line summary. Updated on
every [[ingest-operation|ingest]]. Read **first** during a [[query-operation|query]] to find
relevant pages, then drill in. Works at moderate scale (~100 sources, hundreds of pages)
**without embedding-based RAG** — see [[persistent-wiki-vs-rag]].

**`log.md` — chronological.** Append-only record of what happened and when (ingests,
queries, lints). Consistent header prefixes make it greppable:

```
grep "^## \[" log.md | tail -5     # last 5 entries
```

Entry format: `## [YYYY-MM-DD] <type> | <title>`, where type ∈ {ingest, query, lint, schema}.

When the wiki outgrows the index's reach, add a real search engine — see [[qmd]].

## See also
- [[ingest-operation]] · [[query-operation]] · [[lint-operation]]
