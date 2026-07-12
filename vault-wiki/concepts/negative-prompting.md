---
title: Negative prompting (tell it what NOT to do)
type: concept
tags: [ai, prompting, agents]
created: 2026-07-06
updated: 2026-07-06
sources: ["022"]
---

# Negative prompting (tell it what NOT to do)

Explicitly stating what the model must **not** do — because a more capable model acts
on its own more readily (drafting the email, refactoring around the one-line fix,
"helpfully" cleaning up things you didn't ask about). The boundary sentence that saves
you starts with "do not."

Canonical form (habit 2 of [[fable-5-prompting-habits]]):

> "When I'm describing a problem or asking a question, the deliverable is your
> assessment. Report what you find and stop. Don't fix, send, edit, or delete anything
> until I say go. Do the simplest thing that works, and skip cleanup I didn't ask for."

Anthropic's own Fable 5 system prompts use this pattern heavily ("Don't add features.
Don't do this. Do the simplest thing that works"). The creator notes the technique has
*gotten more effective* as models improved — earlier models followed positive
specificity better than prohibitions; current ones respect prohibitions well.

**It's half of a dial:** negative prompting reins in over-eagerness; its counterpart
("act once you have enough") unsticks over-planning. Pick per situation, never both at
once.

## See also
- [[fable-5-prompting-habits]] · [[evidence-before-done]]
- [[prompting-fable-5-six-habits|source 022]]
