---
title: Frozen-execution replay as triage
type: concept
tags: [testing, debugging, n8n, agents, method]
created: 2026-07-10
updated: 2026-07-10
sources: ["038"]
---

# Frozen-execution replay as triage

When a pipeline's live behavior disagrees with expectations and the causes are entangled,
**freeze the entire execution surface** — inputs, external API responses, and ground-truth
outputs (e.g. the human's real QBO invoices) — and rebuild every failure deterministically
offline. In this house that means extracting n8n `execution_data` (SQLite, flatted format;
technique in `scripts/tony-chris/fixtures_0702/extract_fixtures_0702.js`) plus a read-only
QBO fetch via a throwaway workflow, frozen as a `fixtures_MMDD/` set with a provenance
`meta.json`.

Once every failing line can be re-run in milliseconds against ground truth, each
discrepancy decomposes into exactly one of three bins:

1. **Real code bug** — fix it, add the phrasing as a test.
2. **Missing data/pin** — seed an override or ask the user for a tab alias.
3. **Replay-environment artifact** — the *test* is the defect (e.g. asserting
   byte-identity between an LLM-ranker-on live run and an LLM-off replay). Rewrite the
   assertion against ground truth; never "fix" the code to satisfy it.

Corollary (proved on TC v33, source 038): any fix that ADDS index keys or match tiers must
be replayed against **all** frozen history, because new keys can hijack previously-correct
matches (a short key like `10s` being a substring of a longer one like `abc10s`). The remedy is a specificity guard on the new tier, not a
revert — reverting throws away the real fix along with the regression.

This is the after-the-fact sibling of [[wargame-planning]] (which pre-simulates failure
paths) and the concrete instrument for [[evidence-before-done]] on invoice work: the
replay IS the evidence. Applied by [[tc-v33-replay-triage]]; see also
[[price-sheet-resolver]], [[every-bug-a-permanent-upgrade]].
