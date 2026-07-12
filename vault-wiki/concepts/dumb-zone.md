---
title: The dumb zone (context degradation before the limit)
type: concept
tags: [ai, claude-code, context, agents]
created: 2026-07-06
updated: 2026-07-06
sources: ["024"]
---

# The dumb zone (context degradation before the limit)

Practitioner term (source 024, Cole Medin): the stretch of an LLM's context window —
well before the advertised limit — where the model starts missing things that would be
obvious with a fresh context: bad lines of code, skills it forgot to use, instructions
lost mid-conversation. The needle-in-a-haystack weakness (strong recall at the start and
end of context, weak in the middle) amplifies as the window fills.

**Reported onsets (feel, not benchmarks):** Opus ≈250k tokens of its 1M window (both
hosts independently converge here), Opus 4.7 ≈200k, Sonnet 4.6 ≈100–125k. Smaller model →
earlier zone.

## Corollaries

1. **A 1M window is not 1M of *usable* attention** — the false sense of security is the
   trap.
2. **Don't front-load context.** The classic anti-pattern: 20 MCP servers injecting
   ~20k tokens of tool definitions each before work starts, then blaming the model.
   Skills done right are the cure — procedures disclosed when needed, not dumped upfront.
3. **Hand off before the zone**, don't push through it: summarize state to a document and
   start a fresh session ([[harness-engineering]]); sidecar questions go to a separate
   conversation (`/btw`) instead of diluting the main context.

## See also
- [[harness-engineering]] · [[effort-parameter]]
- [[effective-claude-code-agents-2026|source 024]]
