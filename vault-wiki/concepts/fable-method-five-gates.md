---
title: The Fable Method (Five Gates)
type: concept
tags: [claude, skills, discipline, verification]
created: 2026-07-07
updated: 2026-07-07
sources: ["032"]
---

# The Fable Method (Five Gates)

Fable 5's working discipline written down as an installable skill, so weaker models
(Opus 4.8, Sonnet 5, even non-Claude models) apply it. A skill can't transfer raw
intelligence, but it can transfer *process* — and per [[nate-herk]]'s tests, process +
cheap executor gets surprisingly close to the strong model. Full text:
`raw/assets/032-fable-mode-SKILL.md`.

For hard tasks only (anything where the first idea might be wrong); forcing the gates
onto a two-minute edit is its own failure mode.

## The five gates (each must pass before the next opens)

1. **Scope before work** — define done + how you'll check it; load standing rules;
   name the 1–3 load-bearing unknowns; one clarifying question max, aimed at the
   biggest gap; right-size effort ([[effort-parameter]]).
2. **Evidence before reasoning** — never design from memory of what a file/API
   "probably" looks like; cheapest probe of the biggest unknown first; thin end-to-end
   pass before scaling.
3. **Reason adversarially** — attack your own answer as a hostile reviewer, then
   steelman what survives; re-decide after every result; two failed attempts at the same
   fix = wrong diagnosis. "Already solid" is a legitimate review finding.
4. **Verify before declaring done** — verify at the layer of the claim
   ([[evidence-before-done]]); use evidence you didn't generate; sample the tails; treat
   suspiciously clean results as broken verification.
5. **Report calibrated** — answer first; separate verified from assumed out loud; cite
   specifics; never state as fact what wasn't verified this session.

Plus standing habits (relative→absolute, reversibility sorting, script anything repeated
3+, cheapest-probe-first) and a "smells that mean a gate got skipped" checklist that
names which gate to re-run.

## Relation to existing pages

Extends [[fable-5-prompting-habits]] (source 022) from *how to prompt Fable* to *how to
make other models behave like Fable*. Gate 4 is [[evidence-before-done]]; gate 3's
re-decide-per-result is the [[agent-loop]]'s observe step; the escalation rule ("if a
task keeps failing under this discipline, escalate the model, keep the discipline")
matches the house policy of escalating the engineer to fable for novel builds
([[claude-model-tiers-2026]]).

## See also
- [[fable-mode-skill]] — source 032 (video + skill file)
- [[wargame-planning]] — per-mission counterpart to this standing discipline
- [[harness-engineering]]
