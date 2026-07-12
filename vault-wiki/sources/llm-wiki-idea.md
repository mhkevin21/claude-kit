---
title: The LLM Wiki Idea
type: source
source_id: "001"
source_file: "raw/001-llm-wiki-idea.md"
ingested: 2026-06-29
tags: [meta, knowledge-management, llm]
---

# The LLM Wiki Idea

**Summary.** The seed document for this entire vault. It proposes building a personal
knowledge base where an LLM incrementally maintains a persistent, interlinked markdown wiki
that sits between you and your raw sources — compiling knowledge once and keeping it
current, rather than re-deriving it on every query like [[persistent-wiki-vs-rag|RAG]] does.

## Key claims
- Knowledge should **compound**: each source is integrated into the existing wiki, not just
  indexed for later retrieval. See [[persistent-wiki-vs-rag]].
- The system has **three layers** — raw sources, the wiki, the schema. See [[wiki-architecture]].
- The human curates and questions; the LLM does all maintenance. See [[division-of-labor]].
- The hard part of knowledge bases is **bookkeeping**, which LLMs make near-free. See
  [[bookkeeping-is-the-bottleneck]].
- Three operations drive everything: [[ingest-operation]], [[query-operation]],
  [[lint-operation]].
- Navigation via [[index-and-log]] scales to ~100 sources without embedding-based RAG.
- Intellectual ancestor: the [[memex]] (Vannevar Bush, 1945).

## Tooling mentioned
[[obsidian]] (the IDE) · [[qmd]] (search) · [[marp]] (slides) · [[dataview]] (frontmatter
queries) · Obsidian Web Clipper · git.

## Why it matters
This is the spec we are implementing. Every convention in [[CLAUDE.md|the schema]] traces
back to a choice described here. When in doubt about how the wiki should behave, this is the
reference.

## Open questions
- What domain(s) will this wiki actually cover? (Currently meta-only — it documents itself.)
- Do we want `qmd` search wired in now, or wait until the wiki grows past the index's reach?
- Image handling: needed, or will sources be mostly text?
