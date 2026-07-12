---
title: Docs as Agent Memory
type: concept
tags: [memory, agentic-workflow, context-management]
created: 2026-07-09
updated: 2026-07-09
sources: ["033", "037"]
---

# Docs as Agent Memory

Agentic coding tools have no real "memory" — they read files and treat them as truth. So the most durable memory system is **plain documentation in the repository, actively maintained by the agent itself**: architecture decisions, conventions, do-not lists, domain knowledge, split into small files an orchestration index points at, so the agent loads only what the task needs. Community consensus (source 037) is that this consistently outlives vector databases, MCP memory servers, and dedicated memory frameworks, whose coordination overhead and query-time LLM calls never pay for themselves.

## Selection criteria for any memory system (source 037, u/thameema)

1. **Capture the model's output**, not just user prompts — the answers hold the useful information.
2. **No LLM call at query time** — recall must be cheap and fast (file read, FTS, grep).
3. **Supersede stale facts** rather than accumulate: "stale context confidently retrieved is worse than no memory."

## Failure mode

Drift/context rot: docs that stop being maintained become confidently-wrong memory. The fix is making doc maintenance part of the agent's job (update the doc in the same turn as the change), not a separate human chore.

## See also
- [[persistent-wiki-vs-rag]]
- [[memex]]
- [[harness-engineering]]
- [[reddit-agentic-setup-thread]]
