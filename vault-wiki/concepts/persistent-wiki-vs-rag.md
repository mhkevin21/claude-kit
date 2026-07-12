---
title: Persistent Wiki vs RAG
type: concept
tags: [knowledge-management, llm, architecture]
created: 2026-06-29
updated: 2026-07-06
sources: ["001", "023"]
---

# Persistent Wiki vs RAG

The central distinction of the [[llm-wiki-idea|LLM Wiki pattern]].

**RAG (retrieval-augmented generation):** you upload documents; at query time the LLM
retrieves relevant chunks and generates an answer. Knowledge is **re-derived from scratch on
every question**. Nothing accumulates. Synthesizing five documents means finding and
piecing together fragments every time. (NotebookLM, ChatGPT file uploads, most RAG systems.)

**Persistent wiki:** the LLM **compiles knowledge once** into a structured, interlinked
markdown layer between you and the raw sources — then keeps it current. Cross-references
already exist, contradictions are already flagged, the synthesis already reflects everything
read.

| | RAG | Persistent Wiki |
|---|---|---|
| When knowledge is assembled | Every query | Once, at ingest |
| Accumulation | None | Compounds over time |
| Cross-references | Re-found each time | Maintained, persistent |
| Contradictions | Rediscovered | Flagged once, recorded |
| Infra | Embeddings / vector DB | Plain markdown + [[index-and-log|index]] |

> Source 023 adds the failure mode that makes this concrete: **chunked vector retrieval
> breaks aggregation questions** ("summarize the meeting", "which week was highest") because
> the model only sees fragments — whole-file reads win whenever full context matters. Vectors
> still earn their keep for point lookups in huge corpora, i.e. level 3 of
> [[second-brain-levels]]; a wiki's untyped backlinks are likewise not yet a knowledge graph
> (level 4).

## See also
- [[ingest-operation]] — how knowledge gets compiled in
- [[bookkeeping-is-the-bottleneck]] — why "maintained" is the hard part
- [[memex]] — the 1945 ancestor of this idea
- [[second-brain-levels]] · [[context-vs-connections]]
