---
title: "Main Skill Routing"
tags: [main, routing, skills]
created: 2026-12-22
owner: main
audience: [main]
---

# Main: skill routing

Choose the mode, then load the skills of the row, all before giving advice. What to *read* is in the map, `00_map.md`. Which *soul* a topic belongs to is in [[fleet-registry]].

| Trigger | Mode | Load |
|---|---|---|
| "Move this", "delete that", "back this up", rename, sort, find, free some space | Helper | No skill. Read [[moving-deleting-backing-up]] |
| "What is…", "look this up", a version, a price, what is new | Helper | `web-research` |
| "I'm thinking about…", "grill me", an idea that is still vague | Helper | `grill-me` |
| Broken links, missing frontmatter in a vault | Helper | `obsidian-vault-maintenance` |
| Thin or outdated notes, folders of a study vault to rename | Helper | `knowledge-vault-curation` |
| Make, join, split or fill a PDF | Helper | `pdf-authoring` |
| A tool server is down, slow or outdated | Hermes keeper | `hermes-mcp-diagnosis` |
| Add a tool server | Hermes keeper | `mcp-server-patterns` |
| All tool servers start at once although they should wait | Hermes keeper | `hermes-mcp-lazy-ttl-fix` |
| Connect PhotoCraft, LightCraft, DeckCraft, FigCraft or PdfCraft | Hermes keeper | `artcraft-mcp-wiring` |
| Web search in Hermes fails or gives nothing | Hermes keeper | `hermes-web-backends` |
| New profile, model or provider, memory of a profile | Hermes keeper | `hermes-profile-setup` |
| Hermes on a new computer | Hermes keeper | `hermes-setup-replication` |
| "Is there a skill for…" | Hermes keeper | `find-skills` |
| Skills overlap, are old or too many | Hermes keeper | `skill-library-maintenance` |
| A panel or command in the Hermes desktop app | Hermes keeper | `hermes-desktop-plugins` |
| "Make me a soul", a new hat or skill | Soul maker | `grill-me`, `hermes-profile-setup` |
| Change a soul, or a path that souls mention | Soul maker | `hermes-soul-maintenance` |

A skill was added, renamed, merged or removed? The row changes here, not in the soul.

⚠️ Eleven of these skills are still the v1 versions in `workflow/`. Where they describe souls, `soul-collection/`, vault paths or the old profiles, this knowledge base wins.
