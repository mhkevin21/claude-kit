---
title: "How to Build Effective Claude Code Agents in 2026 (podcast, Cole Medin)"
type: source
source_id: "024"
source_file: "raw/024-effective-claude-code-agents-video.md"
ingested: 2026-07-06
url: https://www.youtube.com/watch?v=RzLV8sfFdMM
tags: [ai, claude-code, agents, harness, security, video]
---

# How to Build Effective Claude Code Agents in 2026

A **podcast episode** ([[nate-herk]] interviewing [[cole-medin]], 2026-06-18, 1:08:12) +
the 14-page companion guide the user attached
(`raw/assets/024-effective-claude-code-agents-guide.pdf`). The densest of the three
June-2026 ingests: how to *direct* coding agents instead of "prompting and praying."

## What it says

- **The director loop: plan → build → verify → evolve.** Spend more time planning than
  building; the plan is one markdown spec (goal, success criteria, validation strategy,
  integration points). "Sandwich the delegation between planning and validation" — the
  human is heavy at both ends, absent in the middle. Cole skips plan mode in favor of a
  custom planning skill (more control), and has the agent interview him first
  (grill-me-style) to kill assumptions.
- **Verification = prove it as a user would** ([[evidence-before-done]]): render the
  diagram to PNG and look at it; drive the website with a browser; build a
  slow-the-frame-rate harness so the agent can play the game. Reviewing its own code is
  not verification.
- **The [[dumb-zone]]**: models degrade long before the advertised context limit (his
  feel: Opus ≈250k of 1M; Opus 4.7 ≈200k; Sonnet 4.6 ≈100–125k). Needle-in-haystack
  worsens mid-context. Corollaries: don't front-load context (the 20-MCP-servers
  anti-pattern), let skills disclose procedures on demand, hand off before the zone.
- **[[harness-engineering]]**: for tasks bigger than one clean session, chain sessions —
  plan → implement → execution report → validate/review — each starting fresh, connected
  by handoff documents (the Ralph loop is the viral base case). His Archon tool inverts
  control: *build the model into a workflow* instead of letting it drive — "pick when the
  AI works in a workflow." Subagents are for research/context-extraction; agent teams are
  promising but unrefined and token-heavy (good for debate-panel consensus, not deep dev).
- **[[prompts-are-not-permissions]]**: "anything the agent can read or touch, assume it
  *will*." Three levels of false security: told it not to → blocked the command → but it
  can write a script that does it. Real incident: an agent misread a task list and
  emailed a discount code to the entire list. Enforcement belongs in hooks / scoped keys
  / infrastructure, not prompts.
- **[[every-bug-a-permanent-upgrade]]**: after any failure, upgrade the *system* (rule,
  skill, hook, doc) so that class of failure can't recur — to the point you almost
  welcome bugs.
- Anti-sycophancy: don't ask the model's *opinion*; ask it to explain, or to test
  empirically ("how could this go wrong?" → engineer the breaking input → fix → retest).
- Top features: **skills** #1 (skill + CLI beats MCP for token efficiency), hooks
  (security + memory extraction; "Claude Code dreaming" nightly log-distillation),
  subagents. "Intent engineering" = give the why — independently corroborates habit 1 of
  [[fable-5-prompting-habits]] (he cites the same Anthropic prompting doc as source 022).

## Why it matters here

- **The B2B quote-generation example is nearly our business**: assembly-line agents
  (research inventory → compare vendor prices → draft PDF) with a margin check as final
  validation. Nate's own agency *failed* this build by underscoping — evidence for our
  heavy-planning, deterministic-first approach.
- **the project already practices the core ideas at the workflow level**: deterministic
  orchestration is our [[sub-workflow-pattern]] + [[builder-generates-json]]; system
  evolution is our [[corrections-feedback-loop]] + memory files; verification is the
  totals sanity check + preflight/diff skills. This source *names* the principles and
  extends them to the agent layer.
- The runaway-email incident is the cautionary tale for why our agents advise but never
  touch prod, and why payment approval stays human ().

## Flags

- Dumb-zone figures are practitioner feel, not benchmarks (both hosts converge on ~250k
  for Opus, which is weak corroboration at best).
- "Agent teams", "routines", "dispatch/dynamic workflows" are product-surface names that
  move fast; treat specifics as June-2026-dated.

## See also
- [[dumb-zone]] · [[harness-engineering]] · [[every-bug-a-permanent-upgrade]]
  [[prompts-are-not-permissions]] · [[evidence-before-done]]
- [[agent-loops-explained|source 025]] · [[prompting-fable-5-six-habits|source 022]]
  [[cole-medin]] · [[nate-herk]]
