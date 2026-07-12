---
name: capture-reasoning
description: After a HARD problem gets solved, distill the reasoning that solved it — the dead ends, the pivotal observation, the generalized method — and file it permanently, full trace into the Obsidian vault (raw source + wiki pages per vault/CLAUDE.md) plus one distilled line into CLAUDE.md's "Hard-won reasoning" index. STANDING RULE (the user 2026-07-08): run PROACTIVELY, without asking, at the end of any turn where a hard solve was verified — hard = a hypothesis died on evidence, the root cause wasn't where the symptoms pointed, a novel technique/pattern was invented, or the fix contradicts the intuitive default. Also when the user says "capture that", "save that reasoning", "record the approach", "don't lose that thought process", or names a past solve to capture retroactively. NOT for routine work (version bumps, lookups, alias adds, first-idea-worked fixes) — git history and family memory already keep those.
effort: high
---

# Capture reasoning — keep the thought process, not just the fix

A solved problem leaves a diff in git, but the *reasoning* — which hypotheses died, what
evidence killed them, the observation that cracked it — evaporates at `/clear`. This skill
files that trace while it is still in context. The payoff compounds under the house model
policy: Fable escalations are metered (off-plan from 2026-07-13), so a library of captured
Fable-grade reasoning is what lets opus/sonnet sessions, the engineer, and future wargame
briefs reuse insight instead of re-deriving (or failing to re-derive) it.

Relationship to siblings: `wargame` pre-simulates failure paths *before* a novel build;
this skill preserves what actually happened *after* a hard solve. `fable-mode` Gate 5
reports calibrated; this is the persistence step Gate 5 doesn't do. `session-handoff` is
session-scoped state; captures are permanent knowledge.

## The bar — run or skip

Run when the just-finished solve has **at least one** of:

1. **A hypothesis died on evidence** — you (or a subagent) believed X, tested it, and the
   result forced a different theory.
2. **Root cause ≠ symptom location** — the fix landed somewhere other than where the error
   pointed (e.g. the "matching bug" that was really a pagination cap in the QBO fetch).
3. **A novel technique** — a pattern, probe, or tool-use trick invented here that would
   transfer to other problems.
4. **The fix contradicts the intuitive default** — the obvious approach is wrong in a way
   the next session would plausibly repeat.

Skip when none apply: routine rebuilds, config/alias adds, fixes where the first theory
held. When skipping something borderline, say so in one clause ("not capturing — first
hypothesis held") so the user can override.

Timing: run at the end of the SAME turn the solve was verified in, while the full trace is
in context. If the solve happened in a cleared/older session, run **retroactive mode**
(below).

## What to capture — the template

Write the capture as a standalone markdown doc. Every section earns its place; the dead
ends and the turn are the parts git can't record — never thin them out.

```markdown
# <One-line problem statement>

- **Date solved:** YYYY-MM-DD (absolute, never "today")
- **Area:** <family/system — e.g. weekly invoice run, multi-vendor intake, cross-check infra>
- **Solved by:** <model + context — e.g. Fable 5 main session / opus engineer + fable escalation>
- **Fix landed in:** <commit / workflow version / file — pointer, not paste>
- **Hard because:** <which of the 4 bar criteria hit, one line each>

## The problem
What was broken/needed, observable symptoms, why it mattered.

## Dead ends
One entry per disproven hypothesis — this is the most valuable section:
- **Believed:** <the theory> → **Tested by:** <the probe> → **Killed by:** <the evidence>.

## The turn
The specific observation or question that cracked it, and what prompted looking there.

## The fix
Brief — what changed and why it works. Link the artifact; don't duplicate the diff.

## Verification
How we proved it was actually right (test, diff vs reference, live-run evidence).

## The reusable method
The generalized lesson, stated so it applies BEYOND this instance. If it only restates
the fix, it isn't generalized yet — rewrite it.

## Next-time triggers
- "When you see <symptom X>, suspect <cause Y> before <the obvious theory>."
(1–3 concrete trigger→suspicion pairs. These are what future sessions will match on.)
```

## Where it goes — three writes, in order

### 1. Vault — the full trace (per `vault/CLAUDE.md`, read it first if not loaded)

1. Next source id: `ls vault/raw/ | grep -E '^[0-9]{3}' | sort | tail -1` → NNN+1.
2. Save the capture doc as `vault/raw/NNN-<slug>-reasoning-capture.md` (immutable after).
3. Write the source page `vault/wiki/sources/<slug>.md` (source-page frontmatter,
   `tags: [reasoning-capture, ...]`) summarizing it, linking affected entities/concepts.
4. **Dedup before creating concept pages:** grep `vault/wiki/concepts/` for the topic. If a
   concept page already covers the method (e.g. `evidence-before-done.md`), UPDATE it — add
   this source id and the new trigger pairs — instead of creating a near-duplicate. Only
   genuinely new methods get a new concept page.
5. Update `vault/index.md`; append to `vault/log.md`:
   `## [YYYY-MM-DD] ingest | Reasoning capture: <title>`.

### 2. CLAUDE.md — one distilled line (never the full trace)

Append to the **"Hard-won reasoning"** index section in `CLAUDE.md` (create it above
"## Notes & memory" if missing; remove the "*(no captures yet)*" placeholder on first use):

```
- **<Short title>** — <one-sentence reusable rule, usable without opening the vault>.
  (source NNN → [[<wiki-source-page>]], YYYY-MM-DD)
```

Exception: if the lesson is really a *convention change* (how we build here), it belongs in
the matching existing CLAUDE.md section (standing rules / workflow conventions) instead —
put it there, and the index line just points to it. Never both in full.

### 3. Report

Close with a 2–3 line chat confirmation: capture title, the one-sentence rule, and the
three paths written (raw source, wiki page, CLAUDE.md line). No prose dump — the user can
`tldr` the ingest.

## Retroactive mode

When the user names a past solve that's no longer in context: reconstruct from `git log -p`,
workflow version history, `docs/`, `vault/sessions/`, and memory. Mark the capture
`- **Provenance:** reconstructed YYYY-MM-DD from <sources>` and label anything inferred
rather than observed. Thin evidence → capture what's solid, list the gaps as open
questions on the wiki page, and say so in the report.

## Rules

- **Redaction:** captures may later be cross-check graded by external vendors — never
  include QBO credentials, realm IDs, API keys, or customer pricing. Reference indirectly
  ("the REAL cred per PROJECT-INSTRUCTIONS.md") or `[REDACT]`.
- **Pointers over pastes:** the repo keeps the code; the capture keeps the path to it.
  Link commits/versions/files instead of embedding diffs.
- **Absolute everything:** dates, version numbers, file paths — no "latest", no "recently".
- **Subagent solves count:** if the engineer or an advisory agent did the solving, the main
  session captures it from the agent's report. Engineer runs are hook-covered (2026-07-08): a
  PostToolUse hook on the Agent tool in `.claude/settings.local.json` injects this reminder on
  every `n8n-workflow-engineer` call, and the engineer's delivery contract requires a
  `Reasoning trace:` section (dead ends) in its report. For advisory agents, ask for dead ends
  in the task brief when a hard solve is anticipated. Do NOT re-implement this as a
  SubagentStop hook — its additionalContext feeds the SUBAGENT, not the parent, and re-wakes
  the agent in a stop loop (vault: [[subagentstop-hook-loop]]).
- **Quality check (optional, big captures only):** grade the wiki source page with
  `cross-check` against `rubrics/wiki-source-page.md` before closing out.
