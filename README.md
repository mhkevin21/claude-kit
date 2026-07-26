# Claude Agent Kit

A personal, portable collection of Claude Code skills, agents, prompts, and an
AI/agent-methodology knowledge wiki — extracted from a private workspace, with all
identifiers, credentials, and business-specific content removed.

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

### `.claude/statusline.py` — multi-vendor usage status line

A single status line showing how much of each vendor's plan you have left, so you
find out you are near a cap before a request fails rather than after:

```
Fable 5 │ 🧠 118k/1M (12%) │ 💰 $4.12 │ ⏱ 1h04m
Claude   5h ██████░░░░ 53%   wk █░░░░░░░░░  6%   Fable █░░░░░░░░░  9%   ⟳ 5h in 2h27m · wk in 2d06h
Codex    5h ███░░░░░░░ 27%   wk ░░░░░░░░░░  4%   ⟳ 5h in 1h12m
Gemini   api █░░░░░░░░░  6%   (14/250 req)   cli 3/1000   ⟳ day in 7h41m PT
```

Each vendor exposes its usage differently, so each row is sourced differently:

- **Claude** — live plan utilization from Anthropic's OAuth usage endpoint (the same
  numbers `/usage` shows), including the 5-hour window, the weekly window, and any
  per-model weekly cap, each with a reset countdown. The OAuth token is read locally,
  sent only to `api.anthropic.com`, and never written anywhere; responses cache 60s.
- **Codex** — the rate-limit percentages the OpenAI backend returned on the last
  request, recovered from the newest `~/.codex/sessions` rollout file. Handles the
  exhausted-and-out-of-credits shape, where the newest record carries no percentages.
- **Gemini** — counted locally, because Google publishes no remaining-quota API on any
  auth path and has no weekly window at all (only per-minute and per-day). The two
  daily buckets are tracked separately because they are genuinely different
  allowances: `api` is the API key the MCP server below spends (250/day on the free
  tier), `cli` is the Gemini CLI's own personal-account quota (1000/day free, 1500 on
  AI Pro, 2000 on Ultra). Both are lower bounds.

Requires Python 3.9+. Wire it up in `~/.claude/settings.json`:

```json
"statusLine": { "type": "command", "command": "python ~/.claude/statusline.py", "refreshInterval": 60 }
```

### `.claude/mcp-servers/gemini-mcp.js`

A dependency-free MCP stdio server exposing an `ask_gemini` tool — a second opinion
from a different model family for cross-checking code, designs, or reasoning. Speaks
JSON-RPC 2.0 directly over stdin/stdout, so it needs Node and nothing else. The API
key comes from `GEMINI_API_KEY` in the environment and is never hardcoded. Every call
is appended to `~/.gemini/claude-mcp-usage.jsonl`, which is what feeds the `api`
counter in the status line above — those requests are invisible to the Gemini CLI's
own logs, so without this they go unmetered.

Register it in your **user-level** `~/.claude/settings.json`:

```json
"mcpServers": { "gemini": { "type": "stdio", "command": "node",
  "args": ["~/.claude/mcp-servers/gemini-mcp.js"],
  "env": { "GEMINI_API_KEY": "..." } } }
```

> **Do not put the key in a project-level `.claude/settings.json`.** Project settings
> get committed, and that is exactly how API keys end up in public repositories. Keep
> it in `~/.claude/settings.json` or export `GEMINI_API_KEY` from your shell profile.
> The bundled `.gitignore` covers the usual offenders, but it cannot protect a file in
> someone else's repo.

Note that prompts sent through this tool — including any code pasted inline — go to
Google under your API key.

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

`statusline.py` and `mcp-servers/` are the exception: they are user-level, not
per-project. Put them in `~/.claude/` and register them in `~/.claude/settings.json`
once, as shown above, rather than copying them into each project.

## Provenance

Extracted 2026-07-10 from a private workspace. All identifiers, credentials, account
references, and business-specific content were removed; domain-specific material was
excluded rather than rewritten.
