---
title: Second-brain levels (the five-level ladder)
type: concept
tags: [second-brain, knowledge-management, architecture, ai]
created: 2026-07-06
updated: 2026-07-06
sources: ["023"]
---

# Second-brain levels (the five-level ladder)

A maturity ladder for AI second brains (source 023). Each level answers a different
retrieval question; **the right level is the lowest one that kills your pain**, and
different folders of one system can sit at different levels.

| Level | Mechanism | The question it answers |
|---|---|---|
| 1 | CLAUDE.md as router + folders | "Find the file by exact word/name" |
| 2 | LLM wiki (indexes, backlinks) | "Pull everything on a topic together" |
| 3 | Semantic search (vectors) | "I search with different words than I wrote" |
| 4 | Knowledge graph (typed relations) | "Trace the chain from X back to A" |
| 5 | Always-on autonomous (cron sync) | "Never think about ingestion at all" |

Two design principles ride along:

- **Reverse-engineer from the retrieval question** — how data will be asked for
  determines how to store it ("the hoop determines the ball"). A meeting you'll want
  *summarized* must live as one whole file, not 20 vector chunks; a thousand rules you'll
  want *point-looked-up* chunk fine.
- **Extraction before retrieval** — before blaming recall, check whether the knowledge
  ever left your head. (The grill-me interview skill exists for this.)

Upgrade signals: re-explaining your setup → fix L1 routing; 30+ notes you forget the
contents of → L2 wiki; whiffing on notes you *know* exist → L3; relationship-chain
questions → L4; syncing multiple always-on agents → L5. Level 5's risk is unbounded
ingestion — [[context-vs-connections|noise]] — and losing curation control.

## See also
- [[second-brain-levels|source: second-brain-levels (023)]] · [[context-vs-connections]]
- [[persistent-wiki-vs-rag]] · [[wiki-architecture]] · [[memex]]
