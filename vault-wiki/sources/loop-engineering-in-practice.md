---
title: "루프 엔지니어링 — why an Anthropic engineer stopped writing prompts (video)"
type: source
source_id: "027"
source_file: "raw/027-loop-engineering-video.md"
ingested: 2026-07-06
url: https://www.youtube.com/watch?v=1wLolYJCBsE
tags: [ai, agent-loops, claude-code, korean, video]
---

# Loop engineering in practice (달비의 작업실)

Korean **YouTube video** (달비의 작업실, 2026-06-30, 13:29). Largely corroborates
[[agent-loops-explained|source 025]] (same Boris Cherny "I don't prompt anymore, I design
loops" starting point) — ingested for its **net-new practical layer**, folded into
[[agent-loop]] and [[loop-budget-guards]].

## Net-new beyond 025

- **A third loop design element:** besides external judgment and a completion condition,
  fix the **per-cycle work scope** ("one video per loop", "12 papers per session"). Big
  jobs = 10,000 won of work → 100 loops × 100 won; without the split, the model shortcuts
  (told to read 1,200 papers, it skims titles + first 50 chars).
- **External judgment must be countable** — "exactly 100 analyzed" or "the Premiere XML
  actually builds" — precisely to stop self-graded "this seems fine" ([[evidence-before-done]]).
- **`/loop` vs `/goal` decision rule:** clear, checkable done criteria → `/goal` (a
  separate cheap judge agent — Haiku — holds the original goal prompt and approves/denies
  completion; the main agent cannot stop until the judge clears it). Ambiguous done
  criteria or cadence-based work → `/loop` (cron-style re-prompt). `/batch` = parallel
  spawn; expensive, rarely worth it for solo knowledge work.
- **Auto-compact as a loop cost lever:** lowering Claude Code's auto-compact threshold
  (default ~83% → 30–50%) keeps loop context perpetually small, so each cycle stays
  cheap; or just run loops on Sonnet. → [[loop-budget-guards]].
- **Loops buy depth on *analysis*, not just code iteration:** a 3-hour failed sales
  meeting analyzed 40+ times — early loops gave shallow takes; around loop 30 it found
  the real failure ("this was a discovery meeting and you pitched solutions first, with
  no discovery questions"). Iteration count as a quality lever for subjective work.
- **Session-archaeology loops:** "find which past session did the subtitles right" → one
  session analyzed per cycle → update the skill → permanent fix
  ([[every-bug-a-permanent-upgrade]]).
- Counterpoint flagged, not endorsed: "starving smart models of tokens makes them dumb" —
  aimed at mid-task token-pinching, not at per-task model tiering (so not a contradiction
  of the [[effort-parameter]]/tiering approach).

## See also
- [[agent-loop]] · [[loop-budget-guards]] · [[agent-loops-explained|source 025]]
- [[usage-guarded-agent-loops|source 030]]
