---
title: STORM Research Method + Free Skill (video)
type: source
source_id: "026"
source_file: "raw/026-storm-research-method-video.md"
ingested: 2026-07-06
url: https://www.youtube.com/watch?v=Tj3018n5MVg
tags: [ai, research, agents, claude-code, skills]
---

# STORM Research Method + Free Skill (video)

[[nate-herk]] video (2026-06-29, 12 min) presenting a Claude Code skill built on the
[[storm-method|STORM]] idea: instead of one research prompt, run a topic through **five
expert lenses** (practitioner, academic, skeptic, economist, historian), map where they
contradict each other, synthesize one HTML briefing, then **adversarially verify every
citation against its primary source** before delivering. He gives the skill away free;
the user downloaded it the same week (preserved at `raw/assets/026-storm-research-SKILL.md`
+ `026-storm-research-report-template.html`).

## Key claims

- **Perspective diversity kills blind spots.** Each lens finds holes the others miss;
  the pipeline also names the **missing 6th lens** — the perspective none of the five
  covered — so the reader can spin a V3 with it. The panel is author-built, so
  convergence is a strong hypothesis, **not** field consensus (the skill discloses this).
- **Pipeline = 4 chained prompts** packaged as a skill: lenses (parallel subagents) →
  contradiction map (inline) → HTML synthesis from a fixed template → adversarial peer
  review + per-citation verification (~4–6 verifier subagents; sources end **confirmed /
  corrected / demoted** with an honest tally banner). Findings carry 1–10 reliability
  scores ranked by an evidence hierarchy (peer-reviewed > official data > survey >
  analogy > preprint) — same spirit as [[evidence-before-done]].
- **vs Claude's built-in deep research:** his one-off comparison ran ~12 agents vs 100+,
  was faster, avoided rate limits, and Codex (as third-party judge) preferred the STORM
  briefing on evidence quality, source diversity, and actionability. Anecdote, n=1,
  creator-motivated — treat as plausible, not proven.
- **"25% more organized than the next best method"** — his gloss of the Stanford STORM
  paper's peer-reviewed result (outline/organization metric). Unverified against the
  paper itself.
- **[[subagents-vs-agent-teams|Subagents ≠ agent teams]]:** subagents are hub-and-spoke
  (only talk to the main session); agent teams can debate each other until consensus —
  more powerful for decisions, notably more expensive.
- Meta-advice: the specific five lenses matter less than the principle — **borrow
  subject-matter expertise you don't have** by instantiating it as a council of agents,
  and tailor lenses/reader-context to your own business.

## Why it matters here

The workspace already uses perspective-diverse verification (Workflow-tool review
patterns, `deep-research` skill, `web-researcher` agent with mandated cross-checking).
What's new and adoptable: the **fixed persona panel + contradiction map + missing-Nth-lens
+ per-citation verdict tally** as a repeatable, template-consistent briefing for business
decisions (supplier choices, tooling buys, market questions) — cheaper and more
predictable than wide dynamic fan-outs.

**Implementation:** installed as `.claude/skills/storm-research/` on 2026-07-06 (the user chose
the tailored variant): pipeline + template verbatim, plus house defaults — lens/verifier
subagents pinned to `sonnet` per the CLAUDE.md model policy, reader defaults to
the user/the project with a "what the project should do differently" close, and an explicit
tool-choice rule vs `deep-research` / `web-researcher`.

## Open questions

- Does the Stanford paper's metric support the "25% more organized" framing?
- Overlap policy: when to reach for `storm-research` vs the built-in `deep-research`
  skill vs a plain shortlist-style lookup.

## See also
- [[storm-method]] · [[subagents-vs-agent-teams]] · [[nate-herk]]
  [[evidence-before-done]] · [[agent-loop]] · [[harness-engineering]]
