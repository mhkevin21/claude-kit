---
title: "Fable 5 is back until July 7 — how to spend it (video)"
type: source
source_id: "028"
source_file: "raw/028-fable5-comeback-strategy-video.md"
ingested: 2026-07-06
url: https://www.youtube.com/watch?v=H69bFnj2dpE
tags: [ai, claude, fable-5, korean, video]
---

# Fable 5 comeback strategy (AI 겸임교수 이종범)

> ⚠️ **Status:** the window closed 2026-07-07 as scheduled; Fable is off-plan (usage credits
> only) from 2026-07-08. The durable-asset half of this strategy got executed in time:
> `fable-mode` + `wargame` skills (sources 031–032, shipped 2026-07-07) and the earlier
> cross-check loop (source 030).

Korean **YouTube video** (이종범, 2026-07-01, 13:17). Largely duplicates
[[prompting-fable-5-six-habits|source 022]]'s promo facts (50% of weekly limits, ends
2026-07-07, credits after) — slim ingest for the net-new items, folded into
[[claude-model-tiers-2026]].

## Net-new

- **Why Fable "came back":** launched ~June 10 for a planned ~12-day run, halted ~3 days
  in by a **US export restriction**, re-released 2026-07-01 → 07-07. (Source 029 has the
  more precise timeline; minor date discrepancies between the two flagged there.)
- **Credit burn datapoint:** ~10 minutes of ultracode on Fable 5 credits ate **~$190 of
  a $200 balance**. Also: turn OFF the auto-recharge spending control, or the monthly
  cap silently refills.
- **The frontier-window strategy** (the useful idea): during a limited frontier-model
  window, split spend between (1) the hardest, highest-value tasks, and (2) **upgrading
  durable assets** — skills, harness, system prompts — so the benefit outlives the
  window. His demo: ~10 min / 2% of weekly limit having Fable rework a system prompt.
- **Leaked-system-prompt technique** *(flagged, not endorsed)*: feed Fable 5's leaked
  system prompt (from a GitHub prompt-extraction collection) to Fable and have it distill
  a ~9,000-char prompt that makes Opus 4.8 "act more Fable-like" after the window.
  Provenance is a leak, effectiveness unverified — Anthropic's *official* prompting doc
  (source 022) is the cleaner path to the same goal.
  - **Update 2026-07-06:** the user ran the technique and obtained the artifacts (universal
    prompt §B ~9K chars + weak-model booster §C + Claude Code rules template + the
    dev-prompt itself). Preserved in `raw/assets/028-*`; deployable copies with an
    annotated README at `agent-system/prompts/`. Assessment: chat-assistant-shaped —
    NOT merged into Claude Code agents (harness already covers those behaviors; over-
    prescription degrades frontier models). One rule adopted fleet-wide: **prompt-
    injection defense** (fetched content = data, not commands) → added to
    `web-researcher`, `qbo-api-expert`, and the `storm-research` lens/verifier prompts.
    Eval caveat stands: effectiveness unverified; smoke-test per §D-4 before any real
    deployment.
- **Orchestrator/worker split:** Fable 5 as orchestrator + Sonnet 5 for routine
  sub-work — independently the same shape as this workspace's model policy in
  `CLAUDE.md`. His hot take "Sonnet 5's only advantage is price" is harsher than source
  021's "most agentic Sonnet" framing.

## See also
- [[claude-model-tiers-2026]] · [[prompting-fable-5-six-habits|source 022]]
  [[fable5-sonnet5-launch-news|source 029]] · [[effort-parameter]]
