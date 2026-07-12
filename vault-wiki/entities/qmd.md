---
title: qmd
type: entity
tags: [tool, software, search]
created: 2026-06-29
updated: 2026-06-29
sources: ["001"]
---

# qmd

A local search engine for markdown files, suggested in [[llm-wiki-idea]] as the wiki's
search layer once it grows past what [[index-and-log|index.md]] can handle.

## Features
- Hybrid **BM25 + vector** search with **LLM re-ranking**, all **on-device**.
- **CLI** — the LLM can shell out to it.
- **MCP server** — the LLM can use it as a native tool.

## When to add it
Not yet needed. At small/moderate scale the [[index-and-log|index]] is enough (see
[[persistent-wiki-vs-rag]] — the pattern avoids embedding infra until necessary). Revisit
when queries start missing relevant pages the index doesn't surface. A simpler hand-rolled
search script is also an option.

## See also
- [[obsidian]] · [[index-and-log]]
