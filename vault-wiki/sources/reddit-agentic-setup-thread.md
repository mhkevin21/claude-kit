---
title: "Reddit: What's your agentic AI setup? (r/ClaudeCode)"
type: source
source_id: "037"
source_file: "raw/037-reddit-agentic-setup-thread.md"
ingested: 2026-07-09
tags: [agentic-workflow, memory, orchestration, community-survey]
---

# Reddit: "What's your agentic AI setup?" (r/ClaudeCode, June 2026)

A community survey thread (u/Durdinss + 8 substantive replies) on which agentic-coding setups actually survive long-term use. The unanimous answer: **simple file-based systems outlive frameworks** — repo docs as source of truth, small scoped steps, deterministic validation gates, and plain markdown as memory. Ingested while the user was evaluating a Claude-Pro-orchestrator + Codex-Pro-executor subscription split; notably, *nobody* in the thread runs such a split, and the thread's lessons are about process, not plans.

## Key claims

1. **Docs-as-source-of-truth beats memory frameworks.** OP: AGENTS.md + 10–30 split docs, read selectively per task. Four commenters independently agree; one (mxriverlynn): agents "don't really do memory — they read files and assume they are the truth," so keep in-repo docs *actively maintained by the agent itself* to avoid drift. See [[docs-as-agent-memory]].
2. **Harden before executing.** Pre-validation of env/branch/deps/services before the agent starts, then a step plan (`step_plan.json`), one step at a time, validation per step — the same shape as [[harness-engineering]] and our diff+preflight gates.
3. **Small models suffice under good process.** OP reaches for big models only on architecture, major refactors, and async/concurrency-heavy changes — supports the project's [[model-effort-for-workflow-dev]] policy (cheap default, escalate for novel builds).
4. **Multi-model adversarial review.** agentops' `/council` has Claude and Codex review code together and vote before merge — the community version of [[cross-model-grading]].
5. **Memory-system litmus tests** (thameema): capture model output not just prompts; no LLM call at query time; supersede stale facts — "stale context confidently retrieved is worse than no memory."
6. **Complexity must pay rent** (Joseph-MTS_LLC): demo-impressive frameworks die on coordination overhead; what survives is git + hooks + directory conventions. Worktrees-per-workstream for parallel agents.

## See also
- [[docs-as-agent-memory]]
- [[harness-engineering]]
- [[cross-model-grading]]
- [[codex-cli]]
- [[multi-vendor-dev-pipeline]]
