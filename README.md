# Claude Agent Kit

A personal, portable collection of Claude Code skills, agents, prompts, and an
AI/agent-methodology knowledge wiki — extracted and sanitized from a production
automation workspace (all client names, credentials, account IDs, and pricing removed).

## What's here

### `.claude/skills/` — 9 method skills

| Skill | What it does |
|---|---|
| `fable-mode` | Five-gate working discipline (scope → evidence → adversarial reasoning → verify → calibrated report) for hard/layered tasks or cheaper models |
| `wargame` | Pre-simulate a hard mission's failure paths into an executable brief a cheaper executor can run |
| `capture-reasoning` | After a hard solve, distill the dead ends + pivotal insight into permanent notes |
| `cross-check` | Have a different vendor's model (Codex/Gemini) grade an artifact against a rubric — loop-composable exit codes |
| `storm-research` | Multi-perspective research briefing: 5 expert lenses → contradiction map → verified report |
| `grill-me` | Relentless one-question-at-a-time interview that checkpoints every answer to disk |
| `youtube-ingest` | Fetch a YouTube transcript, route it: knowledge → vault ingest, actionable → implement, noise → gist only |
| `session-handoff` | Structured end-of-session summary so a fresh agent can continue seamlessly |
| `tldr` | ≤150-word chat-only breakdown of the latest ingest |

### `.claude/agents/`

- `web-researcher` — web research agent with cross-verification habits and an
  outbound-privacy rule (never put private names/prices/IDs into search queries).

### `prompts/`

- `universal-assistant-system-prompt-kr.md` — universal Korean assistant system prompt
  with a weak-model booster section.
- `claude-code-rules-template-kr.md` — generic CLAUDE.md starter template for new projects.

### `vault-wiki/` — 68 knowledge pages (Obsidian-compatible)

Interlinked wiki notes on agent methodology and AI strategy:

- **concepts/** (38) — agent loops, harness engineering, effort economics, model tiers,
  wargame planning, frozen-replay triage, evidence-before-done, negative prompting,
  second-brain levels, persistent-wiki-vs-RAG, STORM method, AI-2027 concepts, and more.
- **entities/** (12) — tools and people referenced by the concepts (Obsidian, Codex CLI,
  Dataview, Marp, notable AI YouTubers, AI-2027 authors…).
- **sources/** (18) — distilled source notes (videos, threads, papers) the concepts cite.

Open `vault-wiki/` as (or inside) an Obsidian vault — `[[wiki-links]]` resolve between
pages. A few links point to pages that stayed behind in the source workspace; Obsidian
shows them as unresolved, which is harmless.

## Install into a project

Copy `.claude/` into any project root (or merge into an existing `.claude/`). Skills
autoload in Claude Code; the agent goes to `.claude/agents/`. Some skills reference
project structure (a `vault/`, `rubrics/`, `wargames/` folder) — create those or adapt
the paths on first use.

## Provenance

Extracted 2026-07-10. Sanitization: company/client names, QBO realm + credential IDs,
customer item codes, prices, and personal paths removed; company-specific "Relevance"
sections stripped from wiki pages; four company-domain expert agents excluded entirely.
