---
title: Harness engineering (chained sessions & deterministic orchestration)
type: concept
tags: [ai, agents, architecture, claude-code]
created: 2026-07-06
updated: 2026-07-09
sources: ["024", "036", "037"]
---

# Harness engineering (chained sessions & deterministic orchestration)

Two related ideas from source 024:

**The harness** is everything wrapped around the model: the system prompt, tools, and the
layer you build yourself (CLAUDE.md, skills, hooks, MCP/CLIs). Claude Code *is* a
harness; your `.claude/` directory is the part you own.

**Harness engineering** is building workflows that orchestrate *multiple* agent sessions
to do work no single session can hold (see [[dumb-zone]]): plan → implement → execution
report → validate/review, each stage a fresh session connected by **handoff documents**.
The viral base case is the **Ralph loop** (one session writes the phase list; successive
sessions each take a phase and write a handoff for the next). The refinement (Cole's
Archon) is **deterministic orchestration**: *build the model into a workflow* rather than
letting the model drive — "pick when the AI works in a workflow." Make the
non-deterministic thing as deterministic as possible; fully deterministic is impossible.

Supporting points: subagents shine at research/context-extraction but communicate poorly
for deep multi-step work; agent teams (debate panels, adversarial devil's-advocate
reviews) are good for forming consensus, too unrefined and token-heavy for building;
skill + CLI beats MCP servers on token efficiency for tool access.

## Hook output targeting (source 036, learned the hard way)

Part of owning the harness is knowing **which loop each hook's output feeds** — and that is
a fact to prove, not assume. A `SubagentStop` hook's `additionalContext` goes to the
*subagent*, re-waking it in a stop loop (8 fires on a one-word test); to nudge the *parent*
session about a subagent run, hook `PostToolUse` on the `Agent` tool and filter
`tool_input.subagent_type` with `jq`. Standing practice for any new hook: pipe-test with
synthetic stdin, then live-fire with a `tee -a` stdin capture and a trivially cheap trigger
before trusting it. Full trace: [[subagentstop-hook-loop]].

## See also
- [[dumb-zone]] · [[agent-loop]] · [[sub-workflow-pattern]] · [[builder-generates-json]]
- [[effective-claude-code-agents-2026|source 024]] · [[cole-medin]] · [[subagentstop-hook-loop]]
- [[reddit-agentic-setup-thread|source 037]] — community version: pre-validation gates (env/branch/deps) + step plans + per-step validation; [[docs-as-agent-memory]]
