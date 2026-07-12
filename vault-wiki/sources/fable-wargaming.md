---
title: Wargaming with Fable 5 (Do THIS Before You Lose Access)
type: source
source_id: "031"
source_file: "raw/031-fable-wargaming-video.md"
ingested: 2026-07-07
url: https://www.youtube.com/watch?v=nuwlyQXrADg
tags: [claude, prompting, planning, fable-5]
---

# Wargaming with Fable 5

Video (Mark Kashef, 13:58, 2026-07-05). With Fable 5 about to leave subscriptions, don't
burn the remaining window on builds or plain plan files — have Fable **wargame** your
hardest projects so cheaper models (Opus 4.8, GPT, open-source) can execute them later.
The companion prompt kit ("Wargame Kit") is free on his Gumroad.

## Key claims

- **A plan ≠ a wargame.** A plan assumes linearity and blue skies. A wargame fights the
  mission on paper move by move: every move states its **expected observation** (what you
  see if it worked / didn't), its **most likely failure + signals + countermove**, every
  fork gets an **if-you-observe-X trigger**, unresolvable assumptions get **flagged**, and
  the file ends with **abort conditions**. This is the [[agent-loop]]'s
  action → reaction → counteraction, pre-simulated.
- Grounding: Anthropic's own guidance that with a model this capable, the bottleneck is
  the orchestrator's **unknowns** (unknown knowns = tacit knowledge, unknown unknowns) —
  use the strong model to surface those, not to write linear plans (see
  [[fable5-comeback-strategy]], which made the sibling argument: spend the window on
  durable assets).
- **Tell the wargame who will execute it.** "A cheaper executor model will run the brief
  below" — and optionally tailor the brief to that model's documented behavior.
- Scaffold: a folder with `tasks/` (mission briefs), `wargames/` (output battle plans),
  `success.md` (what counts as a successful wargame), `ledger.md` (blocked items — any
  variable the wargame couldn't resolve gets a placeholder and a "inputs needed to
  unblock" entry). Draft ALL missions first, then `/loop` refinement passes over them —
  breadth before polish.
- You decide simulation depth: second/third/fourth-order consequences, 2–3 scenarios per
  juncture — don't let it wargame forever.

## Relation to this system

- We already run the counterpart pattern: strong model orchestrates, cheap models
  execute ([[claude-model-tiers-2026]], the agent model policy). The wargame is the
  missing artifact **between** them: Fable-simulated failure paths handed to the opus
  engineer, instead of escalating the engineer's model.
- [[usage-guarded-agent-loops]] and [[loop-budget-guards]] cover the loop mechanics this
  reuses; [[evidence-before-done]] matches its "verify before reporting" clause.

## Implementation

Implemented as the `wargame` skill (`.claude/skills/wargame/SKILL.md`) + `wargames/`
folder + a wargame-first note in the engineer-escalation policy (project `CLAUDE.md`) on
2026-07-07 — adopted after cross-model grading: Codex 100/100 (adopt/skip rubric) +
94/100 (skill-quality rubric), Gemini 100/100 ([[cross-model-grading]]).

## See also
- [[wargame-planning]] — the concept page
- [[mark-kashef]]
- [[fable5-comeback-strategy]] — sibling "spend the window well" strategy (source 028)
