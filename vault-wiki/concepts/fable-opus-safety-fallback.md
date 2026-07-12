---
title: Fable → Opus safety fallback
type: concept
tags: [ai, claude, fable-5, safety, model-selection]
created: 2026-07-06
updated: 2026-07-06
sources: ["021", "022"]
---

# Fable → Opus safety fallback

Fable 5 runs a **safety check** on requests before answering. If a request trips it —
anything resembling hacking, dangerous biology, or **asking the model to reveal its own
private reasoning** — Fable steps aside and **Opus 4.8** answers instead. Ordinary
coding/debugging/security questions can occasionally get caught.

## The mechanics (sources 021 + 022, reconciled)

| Surface | Behavior when tripped | Do you see it? |
|---|---|---|
| Claude app / Claude Code | Silent handoff to Opus 4.8 | **No** — no on-screen note |
| Raw API, fallback **off** (default) | Explicit refusal (`stop_reason: "refusal"` on a 200) | Yes |
| Raw API, fallback **on** (`server-side-fallback`, opt-in per source 021) | Opus 4.8 answers, response **clearly marked** | Yes |

- **Cost:** you pay whichever model answers — Opus 4.8 is **half** Fable's price, so a
  handoff costs *less*, not more. A request refused before generating is free.
- **Frequency:** source 021's article put it at **<5% of sessions**.
- Background: Fable 5 and Mythos 5 share the same underlying model; Fable is the
  generally-available variant *with* dual-use safety measures — the fallback is part of
  that posture. (Source 022's video garbles this as "a lesser model of Mythos 5.")

## How to avoid tripping it

1. **Delete standing "show/explain your reasoning" lines** — especially in system
   prompts, skills, and saved instructions (habit 5 of [[fable-5-prompting-habits]]).
   Read the thinking output instead of making the model narrate.
2. Keep security-adjacent questions plainly worded.
3. For genuine cyber/bio work, start on Opus 4.8 rather than bouncing off Fable.

## See also
- [[fable-5-prompting-habits]] · [[claude-model-tiers-2026]] · [[effort-parameter]]
- [[prompting-fable-5-six-habits|source 022]] · [[sonnet5-opus48-fable5-decision-guide|source 021]]
