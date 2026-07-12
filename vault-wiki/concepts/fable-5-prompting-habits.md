---
title: Fable 5 prompting habits (the six)
type: concept
tags: [ai, claude, prompting, fable-5, agents]
created: 2026-07-06
updated: 2026-07-06
sources: ["022"]
---

# Fable 5 prompting habits (the six)

The core shift: **smarter model, lighter touch.** Older models needed long rulebooks;
Fable-class models follow one clear instruction, so piling on rules now *hurts*. Each
habit below is a single paste-able sentence (full versions in source 022's lesson,
`raw/assets/022-prompting-fable-5-lesson.html`). Five are any-model habits, one (#5) is
Fable-specific.

| # | Habit | One-line version | Scope |
|---|-------|------------------|-------|
| 1 | Give it the why | "I'm working on [bigger task] for [who]. They need [X]. With that in mind: [request]." | any model |
| 2 | Tell it what NOT to do | "The deliverable is your assessment. Report and stop — don't fix/send/delete until I say go." | any model — [[negative-prompting]] |
| 3 | Let it act once it has enough | "When you have enough information to act, act. Recommend, don't survey." | any model |
| 4 | Make it prove it | "Before you say done, point to the result that proves it." | any model — [[evidence-before-done]] |
| 5 | Don't ask it to show its reasoning | Delete standing "explain your reasoning" lines; read the thinking output instead. | **Fable-specific** — [[fable-opus-safety-fallback]] |
| 6 | Say less, not more | "Lead with the outcome, keep it simple, pause only when the work truly needs me." | any model |

**Habits 2 + 3 are one dial (eagerness), not two rules.** Too eager (fixing before
asked) → apply #2. Stalling (re-checking, option-surveying) → apply #3. Never both in
the same prompt.

**#1 and #6 are not in tension:** the *why* is real signal the model can't guess — add
it. The *rulebook* is procedure it already follows — cut it.

## Caveats (from the lesson, worth keeping)

- **Prove-it is a safeguard, not a guarantee** — the "nearly eliminated" result comes
  from tool-grounded agentic runs; in a plain chat treat it as an honesty habit.
- **Keep a human yes on anything irreversible** — external sends, spending, deletions.
  (the project already encodes this: mandatory human approval before any payment,
  .)
- **The reasoning fallback is invisible** on consumer surfaces — see
  [[fable-opus-safety-fallback]].

## See also
- [[prompting-fable-5-six-habits|source 022]] · [[effort-parameter]]
  [[claude-model-tiers-2026]] · [[model-effort-for-workflow-dev]]
- [[agent-loop]] · [[every-bug-a-permanent-upgrade]]
