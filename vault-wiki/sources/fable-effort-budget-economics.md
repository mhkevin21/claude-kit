---
title: Fable Effort & Budget Economics (thread summary)
type: source
source_id: "035"
source_file: "raw/035-fable-effort-budget-thread.md"
ingested: 2026-07-08
tags: [ai, cost, claude, effort, fable-5]
---

# Fable Effort & Budget Economics (thread summary)

A launch-thread consensus summary on budgeting Fable 5 under subscription plans. Core claim:
**effort mostly multiplies thinking/output tokens, and output is the expensive side ($50/M out
vs $10/M in)** — so raising effort raises spend on the pricey token class. High effort "only
pays off on problems that are genuinely beyond Opus."

## Key claims

- **Medium is the right default effort** for Fable on a budget (thread consensus + "wider
  testing"). ⚠️ Contradiction-in-tension with source 022 (Anthropic guidance: *high* as
  Fable's default) — see [[effort-parameter]] for the reconciliation: high = quality default,
  medium = budget-sane default on plan limits.
- **Burn-rate datapoints:** Fable solo at default effort ≈ a full 5-hour session; 3 parallel
  agents ≈ ~2 hours; heavy multi-agent workflows ≈ ~45 minutes. Consistent with the ~$190/10min
  API-side burn datapoint from source 028.
- **Pro-plan facts:** included window = 50% of the weekly cap; Claude Code UI says Fable "uses
  your limits ~2x faster than Opus"; no absolute per-tier numbers published — Settings → Usage
  is the only source of truth. Realistic Pro budget ≈ 1–2 serious Fable sessions/day.
- **The trap is casual chat** — Fable feels identical to Opus in conversation and silently
  eats the week.
- **Quota-efficient pattern** (credited to "diavelguru"): *Fable defines and diagnoses, a
  cheaper model implements, Fable reviews* — and keep the artifacts (specs, backlogs, skills)
  so value outlives the promo window. This is already the project's architecture
  (, [[wargame-planning]]).
- The compiled companion page (fable-week.vercel.app) was already **404 on 2026-07-08** — its
  "verified budget math" and "five highest-leverage uses" were never captured.

## Why it matters here

Directly informed the 2026-07-08 review of the house [[effort-parameter|effort policy]]: the
main session is the biggest effort-spend center (longest transcripts × highest frequency), so
the recommendation is default medium with per-task bumps (pending the user's confirmation — the
saved default was high as of 2026-07-08). See [[model-effort-for-workflow-dev]].

## See also
- [[multi-vendor-dev-pipeline]] (source 034, pasted together)
- [[effort-parameter]] · [[model-effort-for-workflow-dev]]
- [[loop-budget-guards]] · [[fable5-comeback-strategy]]
