---
title: Claude model tiers (mid-2026)
type: concept
tags: [ai, cost, claude, model-selection, reference]
created: 2026-07-01
updated: 2026-07-07
sources: ["021", "022", "028", "029"]
---

# Claude model tiers (mid-2026)

> ⚠️ **Status 2026-07-08:** the subscription promo ended 2026-07-07 as scheduled — **Fable 5 is
> usage-credits-only on Claude plans** until Anthropic brings it back ("as soon as possible" per
> their blog). Practical frontier for plan usage until then: **Opus 4.8**. Fable rows below
> describe API/credit access, not plan access. House response: `wargame` + `fable-mode` skills
> preserve its process ([[wargame-planning]], [[fable-method-five-gates]]).

As of mid-2026 Anthropic's frontier is a **price-segmented ladder**, not one flagship — three tiers
shipped within five weeks, spanning a 5× price range. Choosing between them is a two-step routine:
set the [[effort-parameter|effort level]] the task needs, then pick the model that's cheaper in
practice at that level.

| Tier | Model | Price ($/MTok in-out) | Launched | Positioning |
|---|---|---|---|---|
| Balanced default | **Sonnet 5** | $2/$10 intro → **$3/$15** standard | 2026-06-30 | most agentic Sonnet; the everyday default |
| Correctness | **Opus 4.8** | **$5/$25** (Fast Mode ~2.5×) | 2026-05-28 | hardest coding, big refactors, verification |
| Frontier | **Fable 5** | **$10/$50** (2× Opus 4.8) | 2026-06-09 | long-horizon planning; lead grows with task length |

Intro pricing for Sonnet 5 runs through **2026-08-31**, then standard $3/$15 applies. (Prices here
match the `claude-api` skill reference; Haiku 4.5 at $1/$5 remains the cheap tier below Sonnet.)

## Decision matrix

- **High-volume triage / classification / routing** → Sonnet 5 · low effort.
- **Day-to-day coding & multi-step automation** → Sonnet 5 · medium (the sweet spot).
- **Correctness-critical / hundred-thousand-line refactors** → Opus 4.8 · high/max.
- **Multi-day reasoning & strategy** → Fable 5 (reserve the 2× price for genuine long horizons).
  Source 022's heuristic: Fable is the right reach for only **~5–15% of tasks**. On Claude plans a
  promo allowed Fable at no extra cost up to 50% of weekly limits, **ending 2026-07-07**; after
  that, usage credits. Fable also silently hands safety-tripped requests to Opus 4.8 — see
  [[fable-opus-safety-fallback]].

## The export-control interruption (why Fable "came back")

Fable 5 and Mythos 5 were **US export-controlled ~2026-06-12**, ≈3 days after the 06-09
launch — non-US use suspended mid-promo. The US Commerce Secretary announced the lift on
**2026-06-30** ("worked closely with Anthropic to analyze and approve Fable 5"), producing the
7/1–7/7 comeback window (sources 028/029; 028 dates the halt 06-15 — minor discrepancy, both
agree ≈3 days post-launch). Two practical notes from the window:

- **Credits burn fast:** one datapoint — ~10 min of ultracode on Fable credits consumed ~$190
  (source 028). Turn off auto-recharge spending controls.
- **Frontier-window strategy** (source 028): during a limited frontier window, split spend
  between the hardest high-value tasks and **upgrading durable assets** (skills, harness,
  prompts) so the benefit outlives the window. Cleaner than the circulating leaked-system-prompt
  trick (have Fable distill its leaked prompt for Opus) — unverified and Anthropic's official
  prompting doc covers the same ground ([[fable-5-prompting-habits]]).

Sonnet 5 corroboration (source 029): Terminal-Bench ~67 → **~80** (4.6 → 5), within ~2 points
of Opus 4.8 at under half the price; one same-task anecdote ran Sonnet 2 min vs Opus 20 min at
~7× the cost with visually similar output — consistent with the [[effort-parameter]] crossover
table.

## The per-token-vs-per-task trap

Sonnet 5 is unambiguously cheaper **per token**, but the updated tokenizer emits **~30% more tokens**
for the same text, and at higher effort it takes more turns — so on Artificial Analysis's blended
Intelligence Index it came in **higher cost per task** ($2.29 vs Opus 4.8's ~$1.99) at standard
pricing. The inversion is **effort-dependent**, not a fixed property: at low/medium effort Sonnet 5
stays genuinely cheaper. See [[effort-parameter]] for the crossover table.

> ⚠️ The $2.29-vs-$1.99 figure is **one lab's blended-effort snapshot**, not a universal — treat it
> as a directional signal, benchmark your own workload. "Dynamic Workflows" (article's label for
> Opus 4.8's plan-and-fan-out) is marketing branding, not an API feature.

## Guardrails that move the economics

- **Batch API** halves the rate (latency-tolerant work).
- **Prompt caching** bills cache reads at **~0.1×** base input across all three tiers — dominates the
  cost of any agent that re-reads a large system prompt or catalog.

## See also
- [[effort-parameter]] · [[sonnet5-opus48-fable5-decision-guide]]
