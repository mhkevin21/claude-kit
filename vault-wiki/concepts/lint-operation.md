---
title: Lint Operation
type: concept
tags: [workflow, operations, maintenance]
created: 2026-06-29
updated: 2026-06-29
sources: ["001"]
---

# Lint Operation

One of the three core operations (with [[ingest-operation]] and [[query-operation]]). The
periodic health check that keeps the wiki trustworthy as it grows.

**Trigger:** on request, or periodically.

**Scan for:**
- **Contradictions** between pages.
- **Stale claims** superseded by newer sources.
- **Orphan pages** — no inbound links.
- **Missing pages** — concepts/entities referenced often but lacking their own page.
- **Missing cross-references** — pages that should link but don't.
- **Data gaps** — questions a quick web search could fill.

Then **propose** new questions to investigate and new sources to find. Append a `lint`
entry to [[index-and-log|log.md]].

This is how [[bookkeeping-is-the-bottleneck|bookkeeping]] stays honest — the LLM audits its
own maintenance.

## See also
- [[wiki-architecture]]
