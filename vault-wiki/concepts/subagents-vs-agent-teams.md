---
title: Subagents vs Agent Teams
type: concept
tags: [ai, agents, architecture, cost]
created: 2026-07-06
updated: 2026-07-06
sources: ["026"]
---

# Subagents vs Agent Teams

Two multi-agent topologies with different power and cost profiles (source 026,
[[nate-herk]]):

- **Subagents — hub-and-spoke.** One main session spawns workers; workers report back
  to the hub and **cannot talk to each other**. The hub does all cross-worker synthesis
  (e.g. the [[storm-method]] contradiction map happens in the main session, not between
  the lens agents). Cheaper, predictable, and sufficient whenever the workers' outputs
  are independent contributions to a synthesis.
- **Agent teams — peer-to-peer.** Agents can also talk to *each other*: debate, rebut,
  and converge on a consensus before reporting. Strictly more powerful for
  decision-shaping (arguments actually meet), and notably more expensive — every
  exchange between peers is more agent turns.

**Default rule: subagents until proven insufficient.** Use a team/debate topology only
when the *interaction itself* is the value — e.g. stress-testing a decision where each
side must answer the other's strongest objection, not just file independent briefs.
Echoes the house pattern of picking the lowest rung that works
([[second-brain-levels]]) and structuring delegation deterministically
([[harness-engineering]]).

This workspace is hub-and-spoke throughout: the main session orchestrates
the project agents and Workflow-tool fan-outs; adversarial
pressure is injected by *prompting* independent verifiers (refute-this framing), not by
letting agents debate.

## See also
- [[storm-method]] · [[harness-engineering]]
  [[storm-research-method]] (source)
