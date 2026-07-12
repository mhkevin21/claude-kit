---
title: Effort — the primary cost lever
type: concept
tags: [ai, cost, claude, model-selection]
created: 2026-07-01
updated: 2026-07-08
sources: ["021", "022", "035"]
---

# Effort — the primary cost lever

On current Claude models, **`output_config.effort`** (`low | medium | high | xhigh | max`) is the
single dial that moves real spend the most — more than which model you route to. It replaced the old
manual `thinking.budget_tokens` parameter, which now returns a **400** on Sonnet 5 / Opus 4.8 / 4.7
(and Fable 5). Higher effort → more thinking, more tool calls, more conversational turns.

## Why it dominates cost

Per Artificial Analysis's GDPval-AA (via [[sonnet5-opus48-fable5-decision-guide]]), **max effort ≈
6× the conversational turns of low effort**. That 6× swing dwarfs the ~2× per-token price gap between
Sonnet 5 and Opus 4.8 — so the reflexive habit of leaving effort at a high default while agonising
over model choice usually has it backwards. **Set effort to what the task needs first, then pick the
cheaper model at that level.**

## The effort → model crossover

| Effort | Cheaper in practice | Best-fit work |
|---|---|---|
| low | Sonnet 5 | triage, classification, routing, simple extraction |
| medium | Sonnet 5 | day-to-day coding, multi-step automation |
| high | *benchmark it* | crossover zone — token growth starts eating the per-token gap |
| xhigh | Opus 4.8 | correctness-critical coding |
| max | Opus 4.8 | hardest refactors; effort, not model, dominates cost here |

(Sonnet 5's edge widens under its intro pricing through 2026-08-31. `xhigh` was added on the Opus 4.7
line; not all older models accept `max`.)

**Fable 5 extends the ladder downward too** (source 022): Anthropic's guidance for Fable is **high as
the default**, xhigh for capability-sensitive work, low/medium for routine — and the video's
chart-reading claims **Fable 5 @ low ≈ Opus 4.8 @ xhigh/max quality at lower cost** (creator claim,
not lab-verified). If that holds, "cheapest model at the effort the task needs" sometimes means the
*priciest* model at *low* effort — benchmark before relying on it.

## Why effort is the budget dial (source 035)

Effort mostly multiplies **thinking/output tokens**, and output is the expensive token class
(**$50/M out vs $10/M in** on Fable) — so effort raises spend on exactly the wrong side of the
meter. Launch-thread burn datapoints: Fable solo at default effort ≈ a 5-hour session; three
parallel agents ≈ ~2 hours; heavy multi-agent workflows ≈ ~45 min. On plan limits Fable draws
**~2x faster than Opus** (Claude Code's own UI wording), and no absolute per-tier numbers are
published — Settings → Usage is the only ground truth.

> ⚠️ Contradiction (022 vs 035): Anthropic says **high** is Fable's default; the budget thread
> says **medium** is the right default. Reconciliation: high is the *quality-first* default
> (API, cost-insensitive), medium is the *plan-limit* default — reserve high+ for problems
> that have actually beaten Opus, per [[fable-effort-budget-economics]]. House application:
> the "define → implement → review" split () spends session effort
> only at the judgment joints; see also [[model-effort-for-workflow-dev]].

## See also
- [[model-effort-for-workflow-dev]] · [[claude-model-tiers-2026]]
- [[fable-5-prompting-habits]]
