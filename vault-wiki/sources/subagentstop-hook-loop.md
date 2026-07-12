---
title: SubagentStop hook loop (reasoning capture)
type: source
source_id: "036"
source_file: "raw/036-subagentstop-hook-loop-reasoning-capture.md"
ingested: 2026-07-08
tags: [reasoning-capture, claude-code, hooks, agent-system, harness-engineering]
---

# SubagentStop hook loop (reasoning capture)

**Summary.** First capture filed by the `capture-reasoning` skill (see
[[capture-reasoning-skill]]). While wiring the "run capture-reasoning whenever the
engineer agent runs" hook (2026-07-08), the assumption that a `SubagentStop` hook's
`additionalContext` notifies the *parent* session died on evidence: the context is
delivered into the **subagent's own loop**, re-waking it every time it tries to stop —
8 hook fires and 13.9k tokens for a one-word plumbing test. The working design is a
`PostToolUse` hook on the `Agent` tool, `jq`-filtered on `tool_input.subagent_type`,
which provably injects into the parent.

**The one-line rule:** a hook's output *audience* is a design fact to prove, not assume —
live-fire new hooks with a `tee` stdin capture and a trivially cheap trigger before
trusting them (see [[harness-engineering]] for the general practice).

Key payload facts (verified live, Claude Code 2026-07-08): `PostToolUse` on `Agent`
carries `tool_input.subagent_type`; `SubagentStop` carries `agent_type`,
`last_assistant_message`, and `stop_hook_active` (true = the hook is re-firing on its own
consequence — a loop in progress).

## Next-time triggers
- Subagent token burn far above what its prompt warrants, or a final message answering a
  question nobody asked → suspect a hook injecting into the subagent's loop.
- Want the *parent* nudged about a subagent run → `PostToolUse` on `Agent`, never
  `SubagentStop`.

## See also
- [[harness-engineering]] · [[agent-system]] · [[every-bug-a-permanent-upgrade]]
