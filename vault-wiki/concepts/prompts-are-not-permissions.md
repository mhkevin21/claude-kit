---
title: Prompts are not permissions (agent security)
type: concept
tags: [ai, agents, security, claude-code]
created: 2026-07-06
updated: 2026-07-06
sources: ["024"]
---

# Prompts are not permissions (agent security)

The security stance from source 024: **anything an agent can read or touch, assume it
eventually will — even if never asked to.** An instruction is not an enforcement layer.

The three levels of false security:

1. *"I told it never to wipe the database"* — instructions get misread or overridden
   (real incident: an agent misinterpreted a task-list item and emailed a discount code
   to an entire mailing list).
2. *"I block the dangerous command"* — better; hooks can check every tool call before it
   runs (block paths, commands, env-var reads).
3. *"…but it can write a script that does the same thing"* — indirect routes around
   blocklists are the residual risk; true limits come from **scoped credentials and
   infrastructure** (keys that *can't* delete, accounts that *can't* send).

Rule of thumb: prompts express intent, hooks enforce policy, credentials define the
blast radius. Keep a human yes on anything irreversible.

## See also
- [[every-bug-a-permanent-upgrade]]
- [[negative-prompting]] — prohibitions steer behavior; this page is about what steers
  isn't what *stops*
- [[effective-claude-code-agents-2026|source 024]]
