---
title: STORM Method (multi-perspective research)
type: concept
tags: [ai, research, agents, methodology]
created: 2026-07-06
updated: 2026-07-06
sources: ["026"]
---

# STORM Method (multi-perspective research)

Stanford research method (STORM ≈ *Synthesis of Topic Outlines through Retrieval and
Multi-perspective question asking*): instead of researching a topic with one prompt/one
angle, simulate **several distinct expert perspectives**, let them research independently,
then exploit their **disagreements** — because each angle finds holes the others miss.
Popularized for Claude Code by [[nate-herk]] as a free skill (source 026).

## The pipeline (as packaged in the skill)

1. **Five lenses in parallel** — practitioner, academic, skeptic, economist, historian;
   each does real web research and returns a fixed shape: core position, 3–5 evidence
   bullets with URLs, and "the one thing only this lens would say" (≤400 words).
2. **Contradiction map** (inline, no agents) — direct conflicts, strongest vs weakest
   evidence, the single resolving question, universal agreement (the load-bearing
   finding), and **the blind spot no lens covered → the "missing 6th lens."**
3. **Synthesis** into a fixed HTML template — findings ranked by reliability (1–10,
   scored on an evidence hierarchy: peer-reviewed > official data > survey > analogy >
   preprint), supported-by/challenged-by chips per finding, claim-safety guide
   (assert / caveat / avoid).
4. **Adversarial verification** — self-review for bias, then one verifier subagent per
   citation cluster checks claims against **primary sources**; report is edited to fix,
   downgrade, or demote, with an honest tally (`X fabricated, Y corrected, Z demoted`).
   Kin to [[evidence-before-done]]: no unverified claim ships.

## Why it works

- Persona diversity ≈ structured coverage: the lenses are orthogonal *questions*
  (how does it work in practice / what does rigorous evidence say / what's the steelman
  against / who profits / what historical pattern fits), not five rephrasings.
- Disagreement is signal: contradictions locate the weakest evidence and the most
  valuable open question, instead of averaging them away.
- Bounded fan-out (~10–12 agents) keeps cost/latency predictable vs wide dynamic
  fan-outs (100+ agents) that hit rate limits — a [[harness-engineering]] point:
  deterministic structure beats unbounded delegation.
- Caveat: an author-built panel agreeing is a hypothesis, not independent consensus.

## Tailoring levers

Swap or add lenses for the domain (e.g. a customer/frontline lens — the video's own
missing-6th example), bake in reader context ("this is my business; end every briefing
with what *we* should do differently"), keep the template fixed for consistency.

## See also
- [[storm-research-method]] (source) · [[subagents-vs-agent-teams]]
  [[evidence-before-done]] · [[harness-engineering]] · [[agent-loop]]
