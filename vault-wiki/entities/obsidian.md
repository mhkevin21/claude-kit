---
title: Obsidian
type: entity
tags: [tool, software]
created: 2026-06-29
updated: 2026-06-29
sources: ["001"]
---

# Obsidian

The markdown editor used to read and browse this wiki. In the [[llm-wiki-idea]] metaphor,
**Obsidian is the IDE**: the human browses pages, follows `[[wikilinks]]`, and watches the
graph while the LLM edits files on the other side.

## Why it fits the wiki
- **Wikilinks** (`[[page]]`) — the native link format this wiki uses.
- **Graph view** — the best way to see the wiki's shape: hubs vs orphans (see
  [[lint-operation]]).
- **Plugins** — [[marp]] (slides), [[dataview]] (frontmatter queries).
- **Web Clipper** — browser extension that converts web articles to markdown; the fastest
  way to get sources into `raw/`.
- Vault = a plain folder of markdown, so it doubles as a git repo.

## This vault
Open `your vault folder` as the vault root (Open folder as vault).

## Setup notes
- **Local images:** Settings → Files and links → Attachment folder path = `raw/assets/`;
  bind "Download attachments for current file" to a hotkey (e.g. Ctrl+Shift+D).

## See also
- [[qmd]] · [[dataview]] · [[marp]]
