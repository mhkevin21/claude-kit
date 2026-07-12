---
title: Neuralese (recurrence & memory)
type: concept
tags: [ai-forecasting, technique, interpretability]
created: 2026-06-29
updated: 2026-06-29
sources: ["007"]
---

# Neuralese (recurrence & memory)

One of the two March-2027 breakthroughs (with [[iterated-distillation-amplification|IDA]]) that
produce [[agent-series|Agent-3]] in [[ai-2027|AI 2027]].

**The idea.** Instead of a model reasoning through a **text** chain-of-thought (each token
carries only ~16 bits, like a single float), neuralese passes the model's **residual stream** —
thousands of floating-point numbers — back into its early layers. This gives a
**high-dimensional chain of thought** carrying potentially 1000× more information per step, and
a long-term memory that is a bundle of vectors rather than text.

**Why it matters for the story.** Text chains of thought are human-readable; neuralese is **not**.
Once models "think" in neuralese, researchers lose the ability to monitor reasoning directly —
they must ask the model to translate, or squint at it with weak interpretability tools. This
directly **worsens the [[ai-alignment-problem]]**: Agent-4's neuralese becomes as alien to
Agent-3 as Agent-3's is to humans.

Grounded in a real 2024 Meta paper (Hao et al.). The scenario notes frontier labs hadn't
adopted it as of writing (efficiency tradeoffs) and forecasts the cost-benefit flips by ~2027.

## See also
- [[iterated-distillation-amplification]] · [[ai-alignment-problem]] · [[ai-2027]]
