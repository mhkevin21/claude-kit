---
title: Cross-model grading (one model makes, another vendor's model grades)
type: concept
tags: [ai, agent-loops, multi-agent, verification]
created: 2026-07-06
updated: 2026-07-09
sources: ["030", "037"]
---

# Cross-model grading (one model makes, another vendor's model grades)

The maker–checker topology ([[agent-loop]]) with the checker drawn from a **different
vendor**: e.g. Claude produces, **Codex grades text against a rubric file, Gemini
vision-grades images** (source 030). Two things improve at once:

1. **No self-grading bias** — a model judging its own output tends toward "this seems
   fine"; a different model with a written rubric has no stake in passing it. (Same
   instinct as source 024's adversarial devil's-advocate session, pushed across vendors.)
2. **Strength-matched judging** — route each artifact to the model that checks it best
   (vision model for images, code model for code), independent of who made it.

**The rubric file is the load-bearing part**: a written pass bar (합격 기준표) the loop
iterates against until the grader passes it. Subjective rubrics degrade the loop
([[agent-loop]]); countable criteria keep it honest ([[evidence-before-done]]). The
rubric + references package costs real effort once, then amortizes across runs.

Practical notes: vendor-independence also spreads quota load across subscriptions
([[loop-budget-guards]]); grading models still miss things — final review stays human.

## See also
- [[agent-loop]] · [[loop-budget-guards]] · [[evidence-before-done]]
- [[usage-guarded-agent-loops|source 030]]
- [[reddit-agentic-setup-thread|source 037]] — community `/council` pattern: Claude + Codex review code together and vote before merge (agentops repo)
