---
title: Agent loop (reason → act → observe until done)
type: concept
tags: [ai, agents, verification, design-pattern]
created: 2026-07-06
updated: 2026-07-06
sources: ["025", "024", "027", "030"]
---

# Agent loop (reason → act → observe until done)

An agent loop is an AI that **reasons** about what to do, **acts**, **observes** the
result, and repeats until a **done-check** passes (source 025). Three design elements
(sources 025 + 027):

1. **An objective goal** — "until metric X ≥ Y" beats "until you're satisfied."
2. **Verification** — the observe leg, and the pillar that matters. The agent must check
   its work the way a user would: screenshots for visuals, tests for code, playthroughs
   for games ([[evidence-before-done]]). Judgment must be **external and countable**
   ("exactly 100 processed", "the XML builds") or the model self-grades "seems fine".
   *A loop is only as good as its done criteria and how it checks.*
3. **Per-cycle work scope** — fix the unit of work per pass ("one video per loop",
   "12 papers per session"). A 10,000-unit job is 100 loops × 100 units; without the
   split the model shortcuts (asked to read 1,200 papers, it skims titles).

**What loops buy:** not perfection — a far better first handoff (rough curve: ~65–70%
quality unverified vs ~92% with self-checking iteration). The human feedback cycle gets
outsourced to the agent. Source 027 adds: loops also buy **depth on subjective
analysis** — a failed 3-hour meeting analyzed 40+ times produced shallow takes early
and found the real failure around pass 30; iteration count is a quality lever for
knowledge work, not just code.

**Topologies** (simplest that works): **solo loop** (one session + a good prompt —
covers most tasks) → **maker–checker** (a second agent grades; upgrade a subjective
rubric into a dedicated, evaluated scorer — strongest when the grader is a different
vendor, [[cross-model-grading]]) → **manager + helpers** (fleet; rarely needed). Always
set a hard cap on passes/cost — a too-hard done-check loops forever — and pair it with
a live usage check ([[loop-budget-guards]]).

**Tool mapping (Claude Code, source 027):** clear checkable done criteria → `/goal`
(a separate cheap judge holds the goal prompt and must approve completion); ambiguous
criteria or cadence-based work → `/loop` (recurring re-prompt); `/batch` = parallel
spawn, expensive and rarely needed solo.

**Anti-hype:** 24/7 fleets fit full-time coders on shared codebases; for knowledge work,
cadence- and event-triggered loops (or an overnight 4–8h "chunky" run) are the honest
sweet spot.

## See also
- [[evidence-before-done]] · [[harness-engineering]] · [[fable-5-prompting-habits]]
- [[loop-budget-guards]] · [[cross-model-grading]]
- [[agent-loops-explained|source 025]] · [[effective-claude-code-agents-2026|source 024]]
  [[loop-engineering-in-practice|source 027]] · [[usage-guarded-agent-loops|source 030]]
