---
title: Every bug is a permanent upgrade (system evolution)
type: concept
tags: [ai, agents, process, feedback]
created: 2026-07-06
updated: 2026-07-10
sources: ["024", "041"]
---

# Every bug is a permanent upgrade (system evolution)

The fourth step of the director loop (source 024): after any failure, don't just fix the
instance — **upgrade the system** so that class of failure can't recur. The upgrade can
land anywhere in the AI layer: a new CLAUDE.md rule, a skill revision, a hook, a document
fed into planning. Done consistently, you "almost welcome bugs" — each one is training
data for the system (and an incident becomes a case study, like the runaway discount
email in [[prompts-are-not-permissions]]).

The proactive half: before failures happen, ask the agent **"how could this go wrong?"**,
engineer the breaking input, test it — and after any fix, *retest* (a fix that wasn't
re-verified is a guess). Empirical checks also dodge sycophancy: an edge case either
breaks or it doesn't; no room for the model to flatter you.

## See also
- [[corrections-feedback-loop]] · [[prompts-are-not-permissions]]
  [[evidence-before-done]]
- [[effective-claude-code-agents-2026|source 024]]
