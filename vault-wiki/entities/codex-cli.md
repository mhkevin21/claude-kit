---
title: Codex CLI
type: entity
tags: [tool, openai, codex, cross-vendor]
created: 2026-07-08
updated: 2026-07-08
sources: ["030", "034", "035"]
---

# Codex CLI

OpenAI's coding agent CLI, installed on this machine and running on **the user's ChatGPT Business
plan** — a quota pool entirely separate from the Claude subscription. Currently used in one
house role: the **grader** in [[cross-model-grading]] (the `cross-check` skill), always in a
**read-only sandbox**, for text/code and (via `-i`) vision.

## Potential second role: implementer (from source 034)

The [[multi-vendor-dev-pipeline]] uses GPT-5.3-codex-high as the *implement* stage — a
cheaper-vendor executor consuming zero Claude allowance. Adopting that here would mean:

- **Sandbox change:** implementation needs `--sandbox workspace-write` (grading is read-only
  today) — a deliberate escalation, scoped to the workspace.
- **House rules travel in the prompt:** Codex knows none of CLAUDE.md's rules (banner, shared
  credential IDs, never overwrite a known-good JSON, Tony-only). The prompt/brief must carry
  them — which is exactly what a [[wargame-planning|wargame brief]] or source-034-style
  "optimized prompt" is for.
- **Gates unchanged:** tests/sim + `n8n-workflow-diff` + `n8n-workflow-preflight` still gate
  every import; preflight already checks creds, banner, repFilter, wiring — the safety net is
  executor-agnostic.
- **Data exposure:** an executor sees the whole workspace (including any sensitive names, prices, account ids),
  unlike graders, which are fed only the artifact (house rule: never feed graders
  credentials/pricing). Whether that's acceptable on ChatGPT Business data terms is the user's
  call, and the boundary should be decided before first use.

## Usage budget (researched 2026-07-08, web-researcher)

This machine's login is plan type **`team`** (= ChatGPT Business). Key facts, mostly relayed
via aggregators citing OpenAI's rate card (the primary help.openai.com pages 403'd — verify
in a logged-in browser before hard budgeting):

- **Business = Plus tier for Codex** (no multiplier): top reasoning model ~**15–80 local CLI
  messages per rolling 5-hour window**, mid tier ~20–100, mini tier ~60–350; a separate
  rolling 7-day weekly cap stacks on top (exact Business figure unverified). Pro $100/$200
  seats get 5x/20x — Business does not.
- **Overflow is currently free:** Business flexible-pricing usage beyond the included
  allowance is free **through 2026-08-06**, then draws from a paid workspace-credit pool
  (~$0.04/credit implied). The pilot window is effectively risk-free until then.
- Metering changed ~2026-04-09 to reasoning-time/token-based — burn is variable; community
  reports: a small task ≈ 2–4% of a weekly allowance, a ~2K-line multi-file task ≈ 25%.
  One unresolved community claim says Business gets *less* reasoning time than Plus.
- The pool is **shared** with the `cross-check` grader calls and possibly other seats in the
  org workspace. Check remaining usage with **`/status` inside a Codex CLI session** or
  Codex Settings → Usage.
- Fit for the executor pilot: 3–10 moderate tasks/week is comfortable at the low end /
  cheaper model tiers, borderline at the high end on the top reasoning model — so route
  routine mechanical edits to the mid/mini tier and measure `/status` before/after the
  first runs.

## See also
- [[cross-model-grading]] · [[multi-vendor-dev-pipeline]] · [[wargame-planning]]
- [[fable-effort-budget-economics]]
