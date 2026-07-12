---
title: How I Make Opus Think Like Fable (fable-mode skill)
type: source
source_id: "032"
source_file: "raw/032-fable-mode-skill-video.md"
ingested: 2026-07-07
url: https://www.youtube.com/watch?v=XTBWVVcF3Pk
tags: [claude, skills, model-routing, fable-5]
---

# How I Make Opus Think Like Fable (fable-mode skill)

Video ([[nate-herk]], 9:59, 2026-07-07) + artifact: the actual **fable-mode SKILL.md**
(saved at `raw/assets/032-fable-mode-SKILL.md`, from his free Skool community). Thesis:
"you can't keep the model's intelligence, but you can keep its process" — extract Fable
5's working discipline into a skill so Opus 4.8 / Sonnet 5 run it after Fable leaves
subscriptions.

## Key claims

- **The model isn't the moat.** Karpathy with Sonnet 3.7 beats a beginner with Fable 5;
  instruction quality, systems, and loops dominate raw model choice.
- **Empirical (his tests):** dynamic workflows with a Fable orchestrator produced ~equal
  results whether the sub-agents were Fable, Opus, or Sonnet — at wildly different cost.
  Likewise Opus-orchestrator + Haiku scouts ≈ same result at ~3× cheaper. Strong model
  plans/verifies, cheap models execute. This directly confirms the house agent model
  policy ([[claude-model-tiers-2026]], [[model-effort-for-workflow-dev]]).
- **From the leaked Fable system prompt:** partial recognition from training ≠ current
  knowledge (verify); a prompt implying a file exists doesn't mean it does (check);
  address an ambiguous query before asking, one clarifying question max; effort scales
  with task class ([[effort-parameter]]).
- **Higher effort isn't always better:** xhigh/max can overthink, second-guess, and
  produce worse output than high — matches the house effort policy's "engineer stays at
  high" reasoning.
- **The fable-mode skill:** five gates — scope → evidence → adversarial reasoning →
  verify → calibrated report — plus standing habits (see [[fable-method-five-gates]]).
  Treat Fable "like a retiring senior engineer packaging up its knowledge for the junior
  cohort," and have it distill its own best sessions into skills.
- **Model routing table:** give Claude a table of available models with cost /
  intelligence / taste scores so it can delegate appropriately (incl. to Codex or local
  models). *We already run this* — the agent model policy in the project CLAUDE.md is
  exactly such a table.

## Relation to this system

Overlaps heavily with existing practice ([[fable-5-prompting-habits]],
[[evidence-before-done]], the model policy). The genuinely new artifact is the
**installable five-gate skill** — a candidate for `.claude/skills/` so the discipline
survives the session model dropping back to Opus, and so opus/sonnet subagents can carry
it. Sibling of [[wargame-planning]] (source 031): wargames extract Fable's judgment per
*mission*; fable-mode extracts it as standing *discipline*.

## Implementation

Implemented as the `fable-mode` skill (`.claude/skills/fable-mode/SKILL.md`) on
2026-07-07 — house-adapted (gate 1 loads this workspace's standing rules; gate 4 routes
to the deterministic gates + cross-check with data-sharing limits). Adopted after
cross-model grading: Codex 100/100 (adopt/skip) + 96/100 (skill quality), Gemini 100/100
([[cross-model-grading]]).

## See also
- [[fable-method-five-gates]] — the concept page
- [[fable5-comeback-strategy]] — same "keep the process, not the model" motivation
- [[nate-herk]]
