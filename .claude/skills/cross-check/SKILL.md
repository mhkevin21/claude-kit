---
name: cross-check
description: >-
  Have a DIFFERENT vendor's model grade an artifact against a rubric file —
  Codex (OpenAI) grades text/code/markdown, Gemini (Google) grades images, PDFs
  and rendered visuals. Use when the user says "cross-check this", "have codex/gemini
  grade it", "second opinion on this file", when an agent-loop needs an
  independent done-check for an artifact with no deterministic ground truth, or
  before shipping a visual/report artifact. Skip it when a deterministic check
  already exists (tests, preflight, sim/reference-PDF diff) — run that instead.
  Exit code is loop-composable: 0 pass, 1 fail, 2 infra error.
---

# Cross-check — cross-model grading

One model making AND grading its own work drifts toward "seems fine". This skill sends
the grading to a different vendor with a written rubric (vault: [[cross-model-grading]],
source 030). Graders run **read-only** — they judge, never modify.

## Run it

```bash
python3 .claude/skills/cross-check/grade.py --rubric rubrics/<rubric>.md <artifact>...
```
Concrete: `python3 .claude/skills/cross-check/grade.py --rubric rubrics/diagram-readability.md "diagrams/<workflow name> v5.html"`

- `--grader auto` (default): text/code → **codex**; image/PDF/SVG artifacts → **gemini**
  if a `GEMINI_API_KEY` is configured, otherwise **codex vision** (`-i` attachments;
  PDFs are rasterized page-1 via macOS `sips`). Override with `--grader codex|gemini`.
  Everything runs on the user's ChatGPT Business plan when no Gemini key exists.
- `--out verdict.json` saves the structured verdict; stdout prints per-criterion
  PASS/FAIL + evidence + fixes.
- Exit **0** = pass, **1** = fail (iterate on the fixes), **2** = infra error (CLI not
  logged in / timeout / no parseable verdict) — in a loop, retry on 1, STOP and report
  on 2. Never treat 2 as a fail verdict.

## Rubrics

- Live in `rubrics/` (workspace root). Start from `rubrics/TEMPLATE.md`; example:
  `rubrics/wiki-source-page.md`.
- MUST/SHOULD criteria; overall pass = all MUSTs. Make criteria countable; put
  intentional quirks under "Known intentional deviations" so the grader doesn't
  fail deliberate choices.
- Writing a new rubric IS the setup cost — it amortizes across every future run.

## When NOT to use this

- **A deterministic check exists** → use it instead (sim + reference PDFs for
  invoice runs, preflight for workflow JSONs, tests for code). Cross-model grading is
  for artifacts WITHOUT computable ground truth: report/diagram layout, wiki pages,
  slide decks, thumbnails, prose.
- Never feed graders sensitive data: no QBO credentials, no `PROJECT-INSTRUCTIONS.md`
  credential table, no customer pricing beyond what the artifact itself requires —
  these prompts leave for OpenAI/Google.

## Auth & plans (one-time, the user does these)

- **Codex** (ChatGPT **Business** plan): `codex login` — browser OAuth; pick the
  Business workspace if prompted. Business limits are comfortable for grading calls
  and the occasional second-opinion review; still don't use codex for bulk generation
  (that's Claude's job here).
- **Gemini**: via **AI Studio API key** (`GEMINI_API_KEY` in `~/.gemini/.env`; auth
  type `gemini-api-key` in `~/.gemini/settings.json`). Note: Google retired the free
  Code Assist OAuth tier for this CLI (2026 — "migrate to Antigravity"), so
  "Login with Google" does NOT work without a paid Code Assist license; the key is
  the supported path. Free-tier key limits are fine for grading; vision included.
- Status check: `codex login status` · `gemini -p "say ok" --approval-mode plan`.

## Notes

- Model override: `--model` passes through (e.g. `--model gemini-2.5-flash` for cheap
  visual checks). Default models are each CLI's default.
- Quota spread is a feature: grading load lands on the OpenAI/Google plans, not the
  Claude weekly limit ([[loop-budget-guards]]).
- Both graders miss things — final review stays human on anything the user ships.
