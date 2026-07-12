---
title: "How Anthropic Engineers Actually Prompt Fable 5 (video + lesson)"
type: source
source_id: "022"
source_file: "raw/022-prompting-fable-5-video.md"
ingested: 2026-07-06
url: https://www.youtube.com/watch?v=vcU85OrwuV0
tags: [ai, claude, prompting, fable-5, video, clippings]
---

# How Anthropic Engineers Actually Prompt Fable 5

A **YouTube video** (Nate Herk | AI Automation, 2026-07-01, 10:44) plus a companion
**interactive lesson page** the user attached (`raw/assets/022-prompting-fable-5-lesson.html`,
links index `raw/assets/022-readme-links.md`). Both distill Anthropic's official
"Prompting Claude Fable 5" doc into **six prompting habits**. Five are any-model habits;
one is Fable-specific. The lesson page is the cleaner artifact — each habit ships as a
paste-able sentence, with an "instead of" anti-pattern and three honest caveats.

## The six habits ([[fable-5-prompting-habits|concept page]])

1. **Give it the why** — one line of intent beats piled-on detail; context lets the model
   connect the task to the right information instead of guessing.
2. **Tell it what NOT to do** — [[negative-prompting]]; capable models act more readily,
   so the boundary sentence ("report and stop; don't fix/send/delete until I say go")
   is what saves you.
3. **Let it act once it has enough** — stop over-planning; "when you have enough
   information to act, act." Creator says he barely uses plan mode anymore.
4. **Make it prove it** — [[evidence-before-done]]; require pointing at verifiable
   results before accepting "done". Anthropic testing: one line "nearly eliminated"
   fabricated status reports in long agentic runs.
5. **Stop asking it to show its reasoning** *(Fable-specific)* — a standing "explain your
   reasoning" line can trip Fable's safety check and silently hand the task to Opus 4.8
   ([[fable-opus-safety-fallback]]).
6. **Say less, not more** — a short instruction steers as well as a rulebook; last year's
   over-detailed prompt can actively hurt. Not a contradiction with #1: add the *why*
   (real signal), cut the *procedure* (redundant).

**The eagerness dial:** habits 2 and 3 are one dial, not two rules — #2 reins in an
over-eager model, #3 unsticks a stalling one. Don't paste both into the same prompt.

## Other claims (video)

- Fable 5 pricing **$10/$50 per MTok** ("double Opus") — matches
  [[claude-model-tiers-2026]] (already reference-verified via source 021).
- **Promo:** Fable 5 usable on Claude plans up to **50% of weekly limits** at no extra
  cost; promotional period **ends 2026-07-07** (i.e., tomorrow as of ingest).
- Heuristic: you realistically need Fable for only **~5–15%** of tasks; using it for
  everything is overkill.
- Effort guidance for Fable 5 (video, citing Anthropic): **high as default**, xhigh for
  capability-sensitive work, low/medium for routine — and **Fable 5 @ low ≈ Opus 4.8 @
  xhigh/max quality at lower cost** (creator's chart-reading; treat as claim). Folded
  into [[effort-parameter]].

## Why it matters here

- The habits are directly applicable to this workspace's agent
  system — agent definitions, skills, and CLAUDE.md files are exactly the "system
  files" the video says to bake these into.
- **Implemented 2026-07-06:** (a) audited `.claude/`, `agent-system/`, `CLAUDE.md`,
  `PROJECT-INSTRUCTIONS.md` for standing show-your-reasoning lines (habit 5) — **clean,
  none found**; (b) added an [[evidence-before-done]] line (habit 4) to the four project
  agents (`invoice-run-triage`, `matching-strategist`, `n8n-workflow-engineer`,
  `qbo-api-expert`). A "say less" trim of CLAUDE.md/agent prompts (habit 6) was proposed
  to the user, not applied.

## Flags

- The transcript calls Fable "a lesser model of Mythos 5" — loose: per Anthropic, Fable 5
  and Mythos 5 **share the same underlying model**; Fable adds safety measures for
  dual-use capabilities, Mythos is gated to approved orgs.
- The lesson's caveat says a tripped API request gets "an explicit refusal", while its
  fallback section says the API response is "clearly marked" — both consistent with
  source 021's finding that API-side fallback is **opt-in** (`server-side-fallback`):
  without it you get the refusal, with it a marked Opus answer. The video glosses over
  the opt-in nuance. Reconciled on [[fable-opus-safety-fallback]].
- Creator monetizes heavily (sponsor segment, affiliate links); the prompting content
  itself traces to Anthropic docs (links preserved in `raw/assets/022-readme-links.md`).

## See also
- [[fable-5-prompting-habits]] · [[negative-prompting]] · [[evidence-before-done]]
  [[fable-opus-safety-fallback]]
- [[sonnet5-opus48-fable5-decision-guide]] (source 021 — the cost/effort side of the
  same model family) · [[effort-parameter]] · [[claude-model-tiers-2026]]
- [[agent-loops-explained|source 025]] — the "agent loops" video this one points to at
  its close (ingested 2026-07-06)
- [[nate-herk]]
