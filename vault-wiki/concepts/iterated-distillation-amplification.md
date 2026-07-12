---
title: Iterated Distillation & Amplification (IDA)
type: concept
tags: [ai-forecasting, technique, training]
created: 2026-06-29
updated: 2026-06-29
sources: ["007"]
---

# Iterated Distillation & Amplification (IDA)

The second March-2027 breakthrough (with [[neuralese]]) that yields [[agent-series|Agent-3]] as
a superhuman coder in [[ai-2027|AI 2027]].

**The loop:**
1. **Amplification** — given model M0, spend far more compute to get higher-quality answers:
   let it think longer, run many copies in parallel, use tools, and curate the best results.
   Call this expensive system Amp(M0).
2. **Distillation** — train a new model M1 to imitate Amp(M0)'s outputs faster and cheaper.
   M1 should be smarter than M0. **Repeat.**

**Precedent:** AlphaGo used this shape — Monte-Carlo Tree Search + self-play as amplification,
RL as distillation — to reach superhuman Go. IDA had previously worked mainly on
**easily-verifiable** tasks (math, coding) where ground truth is available; the scenario's leap
is models getting good enough at judging **subjective** quality to apply IDA broadly.

In the scenario this lets OpenBrain "keep distilling what Agent-3 can conclude after a lot of
thinking into single steps," compounding into the [[intelligence-explosion]].

## See also
- [[neuralese]] · [[takeoff-milestones]] · [[ai-2027]]
