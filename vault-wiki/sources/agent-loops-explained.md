---
title: "Finally. Agent Loops Clearly Explained. (video)"
type: source
source_id: "025"
source_file: "raw/025-agent-loops-video.md"
ingested: 2026-07-06
url: https://www.youtube.com/watch?v=EuzYhzB0vbI
tags: [ai, agents, agent-loops, verification, video]
---

# Finally. Agent Loops Clearly Explained.

A **YouTube video** ([[nate-herk]], 2026-06-19, 14:33) + two attached artifacts that are
themselves the demo: the beginner guide the loop *built*
(`raw/assets/025-agent-loops-beginner-guide.html` — its own V7 output) and the 45-source
audit behind it (`raw/assets/025-agent-loop-source-audit-report.html`). This is the video
source 022 pointed to at its close. Defines [[agent-loop|agent loops]] plainly and
deflates the "24/7 agent fleets or you're falling behind" hype.

## What it says

- **A loop = reason → act → observe, repeated until a done-check passes.** Two pillars:
  an **objective goal** and **verification** (how it knows it's done and iterates). "Loop
  engineering is replacing yourself as the person who prompts the agent."
- **Loops don't buy perfection — they buy a much better first handoff** (his curve:
  ~65–70% unverified first pass → ~92% with self-checking iterations).
- **A loop is only as good as its done criteria.** "Until you're satisfied" is weak;
  "until metric X ≥ Y" is strong (his Abbey Road run: average score ≥9 or hard cap 8
  passes). Verification tooling must match the artifact: screenshots for visuals, tests
  for code, playthroughs for games.
- **Three topologies**: solo loop (one session + good prompt — covers most tasks),
  maker–checker (a second agent grades), manager + helpers. Demos: thumbnail scoring
  (27 min), three.js plane (37 min), Abbey Road HTML recreation (V7, screenshot-verified
  each pass).
- **Anti-hype**: most tasks don't need fleets; cadence/event-triggered agents beat 24/7
  loops unless you're a full-time coder on a shared codebase; 12-hour runs mostly weren't
  useful to him — overnight chunky loops (4–8h) occasionally are. Always cap cost/passes.
- Subjective scoring is the weak point — a dedicated, evaluated scorer subagent is the
  upgrade path. (Matthew Berman's "Loop Library" catalogs reusable `/goal` loops.)

## Why it matters here

- Names the pattern our invoice pipeline already uses deterministically: parse → sanity
  check (totals = the objective done-check) → human approval. The agent-loop framing
  matters for *build-time* work — e.g. the Tony/Chris perfect-invoice diffing sessions
  were manual maker–checker loops; a `/goal`-style loop with "sim output matches the 20
  reference PDFs" as the done criteria is the automatable version.
- Grounds habit 4 of [[fable-5-prompting-habits]]: [[evidence-before-done]] is exactly
  the observe/verify leg of the loop.
- The attached beginner guide doubles as a worked example of loop output quality (V7,
  45 sources audited).

## See also
- [[agent-loop]] · [[evidence-before-done]] · [[harness-engineering]]
- [[prompting-fable-5-six-habits|source 022]] · [[effective-claude-code-agents-2026|source 024]]
- Extended by [[loop-engineering-in-practice|source 027]] (per-cycle scope, /loop vs /goal)
  and [[usage-guarded-agent-loops|source 030]] (budget guards, cross-model grading)
- [[nate-herk]]
