---
title: "Sonnet 5 vs Opus 4.8 vs Fable 5: Which to Use When"
type: source
source_id: "021"
source_file: "raw/021-sonnet5-opus48-fable5-decision-guide.md"
ingested: 2026-07-01
tags: [ai, cost, claude, model-selection, clippings, off-domain-ish]
---

# Sonnet 5 vs Opus 4.8 vs Fable 5: Which to Use When

A **web clipping** (Digital Applied, published 2026-06-30) arguing that picking a Claude model in
mid-2026 is a two-axis decision, and that the second axis — **effort level** — moves real cost far
more than the model choice does. Relevant here because the project runs a Claude **cloud-matching**
option () and routes coding/upkeep work across model tiers
(), so "which model + which effort" is a live question.

## What it says

- **Three concurrent frontier tiers** (a menu, not one flagship), spanning a 5× price range:
  - **Sonnet 5** — balanced default. $2/$10 per MTok intro (through **2026-08-31**), $3/$15 standard.
    Launched 2026-06-30. "Most agentic Sonnet yet."
  - **Opus 4.8** — correctness workhorse. $5/$25 (Fast Mode ~2.5× at $10/$50). Launched 2026-05-28.
    Article ties it to "Dynamic Workflows" (plan → fan out hundreds of subagents → verify vs a test
    suite). *(Branding per the article; see flag below.)*
  - **Fable 5** — frontier tier. $10/$50 (2× Opus 4.8). Launched 2026-06-09. Edge grows with task
    **length/complexity**, not throughput.
- **The cheapest per-token model is not the cheapest per-task model.** Two things are both true:
  Sonnet 5's per-token price is ~40–60% of Opus 4.8's, yet the updated tokenizer emits **~30% more
  tokens** for the same text, and **Artificial Analysis** measured Sonnet 5 at a *higher* cost per
  task (**$2.29 vs Opus 4.8's ~$1.99**, ~15% higher) on their Intelligence Index at standard pricing.
- **Effort is the primary cost dial; model choice is secondary.** Sonnet 5 and Opus 4.8 share five
  effort levels — **low, medium, high, xhigh, max** — that replaced the manual `budget_tokens`
  param (now a 400 on both). Per Artificial Analysis's GDPval-AA, **max effort ≈ 6× the turns of
  low** — dwarfing the ~2× per-token gap between the two models.
- **Breakeven matrix:** low/medium effort → **Sonnet 5** is genuinely cheaper; high → *benchmark it*
  (crossover zone); xhigh/max → **Opus 4.8** cheaper per task for comparable quality. Intro pricing
  widens Sonnet 5's edge until 2026-08-31.
- **Benchmarks** (mixed sources, some vendor-stated): SWE-bench Pro — Sonnet 4.6 58.1 / **Sonnet 5
  63.2 / Opus 4.8 69.2** / Fable 5 80.3 (vendor-stated). Terminal-Bench 2.1, GDPval-AA v2, and HLE
  put Sonnet 5 and Opus 4.8 in a near-tie on knowledge work — Opus's edge is concentrated on the
  hardest coding.
- **Decision matrix:** high-volume triage/classification → Sonnet 5 · low; day-to-day coding →
  Sonnet 5 · medium; correctness-critical / big refactors → Opus 4.8 · high/max; long-horizon
  planning → Fable 5.
- **Two guardrails:** the Batch API halves rates; **prompt caching** bills cache reads at **1/10th**
  of base input across all three tiers.
- **Watch-outs:** (1) GDPval-AA v1 vs v2 are different scales — don't plot across launches; (2)
  safety classifiers change the answer set — Sonnet 5 can return `stop_reason: "refusal"` (HTTP 200);
  Fable 5 can auto-defer a tripped request to Opus 4.8 (article: <5% of sessions).

## Why it matters here

- **Refreshes .** That page carried a "verify pricing before use" caveat; this
  source supplies dated 2026 numbers that match the `claude-api` reference — so the caveat can narrow
  to the *per-task* figures (which are lab-specific), not the sticker prices.
- **Reframes the "should I use Haiku?" question.** The matching engine's cloud option only picks
  among 3–5 pre-filtered candidates (), i.e. **low effort** — exactly the
  regime where the cheap-per-token model wins. This source is evidence *for* the existing
  Haiku-4.5-at-low-effort choice, and warns against reflexively cranking effort.
- Introduces [[effort-parameter]] and [[claude-model-tiers-2026]] as reusable wiki concepts.

## Key verified claims (vs the `claude-api` skill reference)

These matched the authoritative skill docs, so the wiki treats them as **verified**, not just
article-claimed:

- Effort levels `low|medium|high|xhigh|max`; `budget_tokens` → **400** on Sonnet 5 / Opus 4.8. ✓
- Sonnet 5 intro **$2/$10 through 2026-08-31**, standard **$3/$15**; Opus 4.8 **$5/$25**; Fable 5
  **$10/$50**. ✓
- New tokenizer ≈ **+30% tokens** for the same text (Sonnet 5 vs Sonnet 4.6). ✓
- Sonnet 5 / Fable 5 refusals surface as `stop_reason: "refusal"` on a 200. ✓
- Prompt-cache reads ≈ **0.1×** base input. ✓

## Open questions / flags

- **"Dynamic Workflows"** is the article's (Anthropic-marketing) label for Opus 4.8's plan-and-fan-out
  behaviour; it is **not** a term in the `claude-api` reference. Treat as branding, not an API feature.
- **Per-task cost ($2.29 vs $1.99)** is **one lab's blended-effort snapshot** at standard pricing on
  their own methodology — not a universal cost of running Sonnet 5. Don't quote it as a fixed fact.
- **Fable 5 auto-defer to Opus 4.8** — the article presents this as automatic; on the API the
  Opus-4.8 fallback is **opt-in** (`server-side-fallback` parameter), though consumer surfaces ship
  with it on. Nuance worth keeping if we ever call Fable 5 directly.
- Benchmark figures (esp. Fable 5's 80.3 SWE-bench Pro) are **vendor-stated / secondary-press**, not
  independently audited.

## See also
- [[effort-parameter]] · [[claude-model-tiers-2026]]
- [[prompting-fable-5-six-habits|source 022]] — the prompting side of the same family; corroborates
  and refines the auto-defer flag ([[fable-opus-safety-fallback]])
