---
title: "Usage-guarded agent loops with cross-model grading (video)"
type: source
source_id: "030"
source_file: "raw/030-usage-guarded-agent-loops-video.md"
ingested: 2026-07-06
url: https://www.youtube.com/watch?v=0ScISw3Wuv8
tags: [ai, agent-loops, multi-agent, cost, korean, video]
---

# Usage-guarded agent loops — Claude builds, Codex/Gemini grade (AI 치트키)

Korean **YouTube video** (AI 치트키, 2026-07-01, 23:53). Judged (by this wiki's
maintainer, at ingest) the most substantial of the 7/6 Korean batch: it tackles head-on
the problem the other loop sources only acknowledge — the creator's framing is that
**an unattended loop is a token incinerator** — and demonstrates **cross-vendor
grading**. Open-source: `github.com/netwaif/multi-agent-starter`, `netwaif/usage-coach`,
`steipete/CodexBar`.

*Net-new vs the wiki: everything under "What it says" except the loop failure-mode list
(first bullet), which corroborates sources 025/027; the guard, coach, two-budget
insight, cross-model grading, and rubric-file pattern were all new to the vault.*

## What it says

- **The four loop failure modes:** convergence failure (impossible goal → days of
  burn), fuzzy done criteria ("until satisfied"), wrong initial assumptions (searching
  the living room for keys lost in the bedroom), and **cost** — each cycle re-reads the
  whole conversation + code state, so per-turn tokens snowball; a runaway loop exhausts
  the weekly limit right before real work needs it.
- **Usage coach:** reads live usage across Claude Code / Codex / Antigravity and turns
  numbers into advice. Key insight: Claude's **5-hour limit is use-it-or-lose-it**
  (spend it freely; time big runs just before a reset), while the **weekly limit needs
  pacing** — two budgets with opposite strategies. → [[loop-budget-guards]]
- **The usage guard:** after *every* loop cycle the harness asks the coach "can we
  afford another cycle?" — if the weekly budget is at risk, the loop stops itself.
  Vendor-independent, toggleable per run. Demo: guard tripped on Gemini quota mid-run,
  Discord alert to the phone, human overrode and continued.
- **Two-layer safety net:** automatic guard + human-on-the-phone (notification hook →
  remote-control into the session). Framing: not overnight fire-and-forget — kick off
  before going out, glance at the phone, come home to finished work.
- **Cross-model grading** ([[cross-model-grading]]): Claude produces; **Codex grades
  text against a rubric file; Gemini vision-grades images**. The creator's argument:
  a different vendor avoids self-grading bias, and each model's strength gets used
  where it's strongest (plausible, consistent with source 024's adversarial-review
  advice; not independently benchmarked).
- **The input package is the real work:** goal-prompt file (commander), brief, **rubric
  file (합격 기준표 — the pass bar the loop iterates against)**, references folder, design
  links. Expensive to prepare once, then reused per run — same shape as this project's
  `docs/TONY-CHRIS-VERIFY-LOOP.md` (reference PDFs + expected-deviations = the rubric).
- **Honest demo:** 8 YouTube-video deliverables in ~1 hour (vs his stated 1–2 days
  manual); the thumbnail and one image still needed human redo; final review stays
  human. He claims loops on a base subscription are viable *because* the guard stops
  overruns (his own demo ran on Max, upgraded for demo-schedule reasons — so the
  base-plan claim is asserted, not demonstrated).

## Why it matters here

- Directly upgrades the planned Tony/Chris verify loop: iteration caps (already in the
  doc) + a usage check before expensive outer passes = the same two-layer idea.
- The rubric-file pattern names what our reference-PDF + expected-deviations design
  already is — reusable for any future loop (parser regressions, report formatting).

## See also
- [[loop-budget-guards]] · [[cross-model-grading]] · [[agent-loop]]
- [[agent-loops-explained|source 025]] · [[loop-engineering-in-practice|source 027]]
