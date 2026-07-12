---
title: Evidence before "done" (make it prove it)
type: concept
tags: [ai, prompting, agents, verification]
created: 2026-07-06
updated: 2026-07-06
sources: ["022", "024", "025"]
---

# Evidence before "done" (make it prove it)

"Done and working" is a **claim, not a fact.** The habit: require the model to point at
the verifiable result — a test run, a diff, a rendered output, a QBO record — before
accepting completion. Canonical line (habit 4 of [[fable-5-prompting-habits]]):

> "Before you tell me something is done, point to the result that proves it. Only
> report work you can show evidence for. If something isn't verified, say so plainly
> instead of guessing."

Anthropic's testing (per source 022): this one line **nearly eliminated** fabricated
status reports in long agentic runs — *where the model has real tool results to cite.*
In a plain no-tools chat it's an honesty habit, not a proven safeguard; on high-stakes
work, verify yourself or have a fresh session check the work against the original ask.

The goal state is trust-through-baked-in-verification: like a colleague whose work you
still spot-check but no longer babysit, because the loop (run → check → fix → re-check)
happens before anything reaches you.

## See also
- [[fable-5-prompting-habits]] · [[negative-prompting]] · [[corrections-feedback-loop]]
- [[agent-loop]] · [[every-bug-a-permanent-upgrade]] · [[cross-model-grading]]
- [[prompting-fable-5-six-habits|source 022]]
