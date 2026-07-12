---
title: Fable 5 + Karpathy's LLM Wiki (video)
type: source
source_id: "033"
source_file: "raw/033-karpathy-llm-wiki-video.md"
ingested: 2026-07-07
url: https://www.youtube.com/watch?v=hQvwMj7IJe4
tags: [knowledge-management, llm-wiki, obsidian]
---

# Fable 5 + Karpathy's LLM Wiki (video)

Video ([[nate-herk]], 14:35, 2026-07-03). A 5-minute walkthrough of building
[[llm-wiki-idea|Karpathy's LLM knowledge base]] with Claude Code + [[obsidian]].
**This vault IS that system** (source 001 is the same gist; same raw/ → wiki/ → schema
layers, same index/log bookkeeping) — so this source is mostly external validation, with
a few genuinely new operational ideas.

## What's new relative to our vault

- **Flat vs structured wikis:** let the structure fit the data. His meeting-transcript
  wiki stays *flat* (everything at one level, easiest for the AI to sweep); his YouTube
  wiki grew subfolders (concepts/tools/techniques/comparisons). Don't force folders early
  — reorganize when a batch ingest makes the flat form unwieldy. Noted on
  [[wiki-architecture]].
- **Multiple wikis, one router:** he runs several topic-scoped wikis (YouTube brain,
  meetings brain) inside one AI-OS project, with the top-level CLAUDE.md acting as a
  **router** telling agents which wiki to search for what. Scales the
  [[context-vs-connections]] lookup-order idea to many vaults.
- **Wiki → audience-facing HTML:** because the wiki is just markdown, have the model
  render it into a clickable HTML site for humans (he found Fable notably better than
  Opus at "make this non-overwhelming for a beginner" taste judgments).
- **Cross-source connection as the payoff:** ingesting the Fable 5 system card + an
  OpenAI announcement, the wiki flagged that the two labs' benchmark comparisons used
  different baselines/harnesses — the kind of link two separate summaries would miss.
  This is [[persistent-wiki-vs-rag]] earning its keep.
- Portability: markdown files mean any agent (Codex, local models) can consume
  the same wiki — echoes [[second-brain-levels]]' "stay at the lowest level that works."

## See also
- [[llm-wiki-idea]] — source 001, the same gist this video implements
- [[wiki-architecture]] · [[ingest-operation]] · [[index-and-log]]
- [[second-brain-levels]] — source 023, same creator, the surrounding framework
