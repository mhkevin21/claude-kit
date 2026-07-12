---
name: fable-mode
description: Load Fable 5's working discipline (five gates + standing habits) so the current session or a cheaper model works the way Fable does. Use PROACTIVELY when a task has many layers — multiple dependent steps, unknowns that could change the approach, debugging where the first theory might be wrong, anything needing verification before handoff — or when a task keeps failing or stalling. Also when the user says "fable mode", "think like fable", "slow down and do this right", or "think this through first". NOT for trivial work (one-file edits, lookups, routine rebuilds already covered by tests + preflight) — just do those directly.
---

# Fable mode — the five-gate discipline

Fable 5's working method written down so any model runs it (vault: [[fable-method-five-gates]],
source 032; original artifact `vault/raw/assets/032-fable-mode-SKILL.md`). A skill can't
transfer raw intelligence, but it can transfer process: how to scope, gather evidence, attack
your own answer, verify, and report. Main value here: sessions and subagents running Opus or
Sonnet (the engineer and advisory agents per the model policy in `CLAUDE.md`).

A hard task = anything where the first idea might be wrong. Pass through five gates, in
order; a gate must pass before the next opens. When a task stalls or a result surprises you,
name which gate you're at and re-run it.

## Gate 1 — Scope before work
- Define done in 1–2 sentences: what artifact exists, what must be true of it, and how you
  will check it. Can't write the check → you don't understand the task yet.
- Load standing rules FIRST: `CLAUDE.md`, `PROJECT-INSTRUCTIONS.md`, memory, `vault/CLAUDE.md`
  if touching the vault. Don't invent an approach the house already has a rule for
  (production targets, client-scoping, builder-generates-JSON).
- Name the 1–3 load-bearing unknowns — facts that, if wrong, change the whole solution.
- Ambiguity that changes what you'd build → ask ONE question aimed at the biggest gap;
  otherwise pick the sensible default, say so, proceed.

## Gate 2 — Evidence before reasoning
- Never design from memory of what a file, API, sheet, or catalog "probably" looks like.
  Open it. Training memory is a hypothesis generator, not a source.
- Attack the biggest unknown with the cheapest probe first (a 30-second read of the real
  data beats an hour building on a guess).
- Prefer a thin end-to-end pass (one item through the whole pipeline, verified) over a
  complete first stage.

## Gate 3 — Reason adversarially
- Attack your own emerging answer as a hostile reviewer: what input, state, or reading makes
  it wrong? Actually test that case.
- Steelman the existing thing before changing it — assume it was built that way for a reason
  and name the reason.
- Re-decide after every result: each tool result either confirms the plan or changes it.
- Two failed attempts at the same fix = wrong diagnosis. Stop patching; test the assumption
  underneath both attempts.
- Finding nothing wrong is a legitimate review result — never manufacture findings.

## Gate 4 — Verify before declaring done
- "It ran" is not verification. Verify at the layer of the claim, with evidence you didn't
  generate (re-open the file, run the code, diff before/after, count what you claimed).
- Deterministic checks first, always. For workflow JSONs, run the family's tests (e.g.
  `node scripts/<family>/parser.test.js`; nonzero exit = fix before proceeding), then:
  `python3 .claude/skills/n8n-workflow-diff/diff_workflows.py "<workflow family>"` — review
  the report; any change beyond the intended one → stop, fix the builder, rebuild.
  `python3 .claude/skills/n8n-workflow-preflight/preflight.py "<workflow family>"` — exit 0 =
  import-ready; exit 1 = FAILs listed, fix and re-run; NEVER import on exit 1.
- Artifacts with no computable ground truth → cross-model grading, e.g.:
  `python3 .claude/skills/cross-check/grade.py --rubric rubrics/wiki-source-page.md vault/wiki/sources/fable-wargaming.md`
  — exit 0 pass; exit 1 fail (apply the listed fixes, re-run); exit 2 infra error (stop
  and tell the user — never treat 2 as a fail verdict).
- Sample the tails (first, last, weirdest item), not just the middle.
- A suspiciously clean result means the verification is broken until you can explain why
  it's real.

## Gate 5 — Report calibrated
- Lead with the answer. Separate verified from assumed, out loud ("confirmed X by running Y;
  assuming Z").
- Cite specifics: paths, line numbers, the command, the number you saw.
- Report what you observed, not what you intended; never soften a real problem.

## Standing habits (every gate)
- Relative → absolute: "tomorrow" becomes a date, "latest version" a version number.
- Sort by reversibility: reversible + in scope → do it; irreversible or outward-facing
  (posting to QBO, sending, deleting, paying) → stop and confirm with the user.
- Mechanical work repeating 3+ times gets a script, not per-instance reasoning.
- Pick the next action by information per unit cost.

## Failure modes
- A gate keeps failing under this discipline → escalate the MODEL, not the process (house
  policy: engineer escalates to `model: fable` for novel builds); keep the gates either way.
- Smells that mean a gate got skipped: building without opening the real data (G2); saying
  "should work" about something testable now (G4); attempt three of the same fix (G3); about
  to report done with intention as the only evidence (G4); can't state done in one sentence
  (G1). Any one → stop, go back to that gate.

## Hard limits
- This is a method skill: it changes how the current task is executed and produces no files.
- It never relaxes house rules — approval gates, prod banners, client-scoping rules, and the
  no-payment-without-human rule apply unchanged inside every gate.
- Gate 4's cross-model grading sends artifacts to external vendors (OpenAI/Google): never
  include QBO credentials, realm IDs, API keys, or customer pricing in a graded artifact —
  strip or [REDACT] first; if an artifact can't be graded without such data, skip the
  external grader and verify with the user instead.
