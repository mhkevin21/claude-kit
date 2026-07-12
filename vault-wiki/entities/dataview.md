---
title: Dataview
type: entity
tags: [tool, software, obsidian-plugin]
created: 2026-06-29
updated: 2026-06-29
sources: ["001"]
---

# Dataview

An [[obsidian|Obsidian]] plugin that runs queries over page **frontmatter**. If wiki pages
carry consistent YAML frontmatter (the `tags`, `type`, `created`, `sources` fields defined
in [[CLAUDE.md|the schema]]), Dataview can generate dynamic tables and lists — e.g. "all
`type: source` pages sorted by date," or "all concepts tagged `#workflow`."

This is why the schema mandates frontmatter on every page: it makes the wiki queryable
without extra work.

## Example query
````
```dataview
TABLE ingested, tags FROM "wiki/sources" SORT ingested DESC
```
````

## See also
- [[marp]] · [[index-and-log]]
