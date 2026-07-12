---
name: grill-me
description: Interview the user relentlessly about a plan, design, or topic, checkpointing every answer to a brainstorm file so nothing is lost. Use when the user wants to stress-test a plan, get grilled on a design, run a brainstorm or discovery session, extract what's in his head into a doc (client quirks, pricing logic, process nuance), or says "grill me". Not for a quick one-off answer or a final polished deliverable with no back-and-forth — just answer directly instead.
---

# Grill Me

Relentlessly interview the user about every aspect of the topic until you reach shared
understanding. Walk down each branch of the decision tree, resolving dependencies one by
one. The real goal is to **extract what's in his head into a durable, organized markdown
file** so nothing is lost as context fills up.

(Origin: Matt Pocock via Nate Herk, ingested as vault source 023 — original in
`vault/raw/assets/023-grill-me-skill-original.md`.)

## The capture file is the whole point

Long interviews fill up context. If you hold answers only in your head, you will
eventually misremember, conflate, or drop something. So you **checkpoint to disk after
every single answer**. The file, not your context, is the source of truth. Never make
the user ask you to save progress.

## Setup (do this BEFORE the first question)

1. **Create the capture file** at `brainstorms/{YYYY-MM-DD}-{topic-slug}.md` — e.g.
   `brainstorms/2026-07-06-invoice-retry-policy.md` (create the
   `brainstorms/` folder at the workspace root if it doesn't exist). Every brainstorm
   capture lives here — one predictable home, regardless of topic. Do NOT scatter
   captures into project folders. If a session later produces a polished deliverable (a
   plan, a spec), that artifact can move to `docs/` or the relevant project folder, but
   the raw capture always stays in `brainstorms/`.
2. **Create the file immediately** with a header: title, date, the goal of the session,
   and an empty "Open flags" section.
3. **Tell the user where you're saving**, in one line. Then ask Q1.

## The checkpoint rule (non-negotiable)

After EVERY answer, BEFORE you ask the next question:
- Append a structured entry to the capture file: the question topic, the key facts and
  decisions from the answer (in the user's words where the wording matters), and any flags
  (things he couldn't answer plus who/what can).
- Update or correct earlier entries if a later answer changes them.
- Only then ask the next question.

Never batch multiple answers into one write. Checkpoint one answer at a time.

## Hard limits

- Captures stay **local** — the brainstorm file (and later `vault/`) only. Never sent to
  an external service or API as part of this skill.
- Never record credentials, API keys, or secrets in the capture file, even if the user
  states them while answering.

## If something goes wrong

- Can't write to `brainstorms/` (permissions, disk) → tell the user, ask where to save instead.
- A later answer contradicts an earlier entry → reconcile it in the file now, don't let
  both stand.

## Interview method

- Ask **one question at a time**. For each, provide your **recommended answer** (your
  best inference from the workspace, vault, and memory) so the user can simply confirm,
  correct, or redirect.
- Resolve dependencies in order: settle the upstream decision before the ones that
  depend on it.
- If a question can be answered by **reading the repo, vault, or a doc**, do that
  instead of asking. Only surface what's net-new.
- When the user **can't answer** something, capture it as a flag with the right owner
  (the client? the accountant? vendor docs?) and move on. Don't stall.
- Keep going until the user says done or every branch is covered. Offer a completeness
  backstop near the end ("anything we haven't touched?").

## At the end

- Do a final read of the capture file for contradictions or gaps and reconcile them.
- Give the user a short recap: what's captured, what's still flagged, the suggested next step.
- **Offer to ingest the capture into the vault** (`vault/` per its CLAUDE.md) if the
  content is evergreen — client quirks, pricing logic, and process nuance belong in the
  wiki, not just in a brainstorm file. Volatile/one-off material stays in `brainstorms/`.
