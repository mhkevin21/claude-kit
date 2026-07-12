---
title: Wargame Planning
type: concept
tags: [planning, prompting, agentic-workflows]
created: 2026-07-07
updated: 2026-07-07
sources: ["031"]
---

# Wargame Planning

Instead of asking a strong model for a plan, ask it to **wargame** the mission: fight it
on paper move by move, so a cheaper model can execute the brief with the failure paths
already simulated. A plan describes the happy path; a wargame pre-plays
action → reaction → counteraction ([[agent-loop]]) before any execution happens.

## The wargame order (prompt anatomy)

1. **Framing:** "WARGAME ORDER — you are not executing this mission, you are purely
   wargaming it. A cheaper executor model (name it) will run the brief below."
2. **Per move:** expected observation if it worked, and what you'd see if it didn't.
3. **Per move:** most likely failure, its cause/signals, and the countermove.
4. **Forks:** every decision point gets a trigger — "if you observe X, take route A."
5. **Assumptions** recon could not resolve → flag them (don't silently assume).
6. **Abort conditions** — what stops the whole run (e.g. no access to a required system).
7. Below the template: the mission brief (goal, audience, constraints, verification
   paths — "when you believe you are done, open each page, exercise every link").

## Scaffold

`tasks/` mission briefs → `wargames/` battle plans, plus `success.md` (rubric for a good
wargame — pairs with [[cross-model-grading]] as a done-check) and `ledger.md` (blocked
variables needing human input, as `(placeholder)` markers). Draft all missions before
polishing any; refine with loops ([[loop-budget-guards]]).

## Why it matters here

The house already splits strong-orchestrator / cheap-executor
([[claude-model-tiers-2026]]). A wargame is the transferable artifact of the strong
model's judgment: for a novel n8n build, Fable wargames the failure modes (QBO faults,
matching edge cases, wiring traps) and the opus engineer executes — an alternative (or
complement) to escalating the engineer's model. The five-gate
[[fable-method-five-gates]] is the same extraction idea applied to *discipline* rather
than to a *specific mission*.

## See also
- [[fable-wargaming]] — source 031
- [[fable-method-five-gates]]
- [[harness-engineering]]
- [[evidence-before-done]]
