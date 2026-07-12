---
title: Loop budget guards (stop before the tokens run out)
type: concept
tags: [ai, agent-loops, cost, claude-code]
created: 2026-07-06
updated: 2026-07-06
sources: ["030", "027"]
---

# Loop budget guards (stop before the tokens run out)

An unattended [[agent-loop]] is a **token incinerator**: every cycle re-reads the whole
conversation and workspace state, so per-turn cost snowballs, and a loop that fails to
converge can eat the *weekly* limit right before real work needs it. Budget guards make
cost a **first-class stop condition** instead of something a human babysits.

## The mechanisms (sources 027 + 030)

1. **Per-cycle usage check (the guard):** after each cycle, a harness step asks "can we
   afford another pass?" against live usage; if the long-horizon budget is at risk, the
   loop stops itself and notifies the human (Discord/phone), who can override.
   Open-source reference implementation: `netwaif/usage-coach` + `netwaif/multi-agent-starter`
   (reads Claude Code / Codex / Antigravity usage via `steipete/CodexBar`).
2. **Know your two budgets:** Claude's **5-hour window is use-it-or-lose-it** — spend it
   freely, time big runs just before a reset; the **weekly limit needs pacing**. Opposite
   strategies; a coach that sees both beats a raw usage number.
3. **Keep cycle context small:** lower the auto-compact threshold (default ~83% → 30–50%)
   for long loops so each pass carries minimal history — or run the loop on a cheaper
   model (Sonnet) whose context turns over naturally.
4. **Hard caps stay:** max iterations / wall-clock caps ([[agent-loop]]) are the backstop
   when the goal can't converge at all.
5. **Two-layer safety net:** the automatic guard + a human reachable by notification
   hook — "not fire-and-forget; intervene only when pinged."

## See also
- [[agent-loop]] · [[cross-model-grading]] · [[effort-parameter]]
- [[usage-guarded-agent-loops|source 030]] · [[loop-engineering-in-practice|source 027]]
