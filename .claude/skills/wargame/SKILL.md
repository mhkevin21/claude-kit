---
name: wargame
description: Write a WARGAME brief (not a plan) for a hard mission before execution — every move with expected observations, likely failures + countermoves, fork triggers, flagged assumptions, and abort conditions — so a cheaper executor (the opus n8n-workflow-engineer, a sonnet agent, or a future session) can run it with the failure paths pre-simulated. Use when the user says "wargame this", "battle plan", "wargame order", or before handing a NOVEL/design-heavy build to the engineer (new automation family, wiring restructure, new parser/matching logic with no test coverage yet). NOT for routine rebuilds (version bumps, node patches, aliases — hand those straight to the engineer) and NOT a replacement for diff/preflight/tests, which still gate every import.
---

# Wargame — pre-simulated battle plans for hard missions

A plan assumes the happy path; a wargame fights the mission on paper move by move
(action → reaction → counteraction) so execution survives contact with reality (vault:
[[wargame-planning]], source 031). The strong session model does the wargaming; a cheaper
model does the executing — same split as the house model policy, with the wargame as the
handoff artifact.

## When to run it

- A build that would otherwise trigger the engineer's `model: fable` escalation (novel
  automation family, wiring restructure, untested parser/matching logic). Wargame first,
  then hand the brief to the engineer on its default opus — escalate the model only if
  execution still stalls.
- Any mission with 2+ load-bearing unknowns that the user wants runnable later or by a cheaper
  model.

## Produce

Write `wargames/<yyyy-mm-dd>-<mission-slug>.md` with exactly these sections:

1. **Mission brief** — goal, constraints, who executes it (name the model/agent — tailor
   the brief to that executor's documented behavior).
2. **Recon** — what was actually opened/read to ground this (files, sheets, API docs).
   No move may rest on unopened data.
3. **Moves** — numbered. Each move states: the action; expected observation if it worked;
   what you'd see if it didn't; most likely failure with its signals; the countermove.
4. **Fork triggers** — every decision point as "if you observe X → take route A, else B".
5. **Assumptions & blocked inputs** — anything recon could not resolve, as
   `(placeholder)` markers plus an "inputs needed from the user" list. Never silently assume.
6. **Abort conditions** — what stops the whole run (e.g. missing access, a standing-rule
   conflict, totals that don't reconcile).
7. **Verification paths** — the deterministic checks that prove done, as runnable
   commands with their exit handling. Concrete example for an n8n workflow build
   (substitute the mission's own family/paths):
   `node scripts/<family>/parser.test.js` and the family's other `*.test.js` /
   `sim_*.js` (all green, nonzero exit = fix before proceeding), then
   `python3 .claude/skills/n8n-workflow-diff/diff_workflows.py "<workflow family>"`
   (review: any change beyond the intended one → fix the builder and rebuild), then
   `python3 .claude/skills/n8n-workflow-preflight/preflight.py "<workflow family>"`
   (exit 0 = import-ready; exit 1 = fix the listed FAILs and re-run — never import
   on exit 1).

Depth control: 2–3 scenarios per juncture, second/third-order consequences at most. Draft
the whole mission before polishing any move; refine in a second pass.

## Handoff

Pass the wargame path in the Agent-tool prompt (e.g. to `n8n-workflow-engineer`): "Execute
the mission in `wargames/<file>`. Follow its fork triggers; stop on any abort condition;
report which moves matched their expected observations." If a fork fires that the wargame
didn't cover, the executor stops and reports rather than improvising past it.

## Failure modes

- Executor keeps stalling despite the wargame → the wargame missed a load-bearing unknown;
  update the brief (don't patch live), then consider the model escalation per house policy.
- A blocked-input placeholder survives to execution time → abort condition; ask the user.
- Wargame grows past ~2 pages of moves → scope is too big; split the mission.

## Hard limits

- Wargaming is NOT executing: this skill writes the brief only — no builder runs, no QBO
  calls, no n8n imports happen from inside it.
- House rules apply unchanged at execution time: builder scripts + VERSION bump, diff +
  preflight before import, production banner on new automations, client-scoping rules, human approval
  before any payment.
- Wargame files carry no credentials, realm IDs, or customer pricing — reference
  `PROJECT-INSTRUCTIONS.md` by name instead.
