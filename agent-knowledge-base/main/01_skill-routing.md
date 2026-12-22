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
| Broken links, thin or outdated notes, "is this vault in order?" | Helper | `vault-audit` |
| Rename, move, split or tag many notes | Helper | `vault-reorganising` |
| Odd characters, too many dashes, leftover markup in notes | Helper | `note-cleanup` |
| Write a note, or the README of a vault | Helper | `note-authoring` |
| A diagram shows an error | Helper | `mermaid-check` |
| Make, join, split or fill a PDF | Helper | `pdf-authoring` |
| Find, write or change a document template | Helper | `document-templates` |
| A tool server is down, slow or outdated | Hermes keeper | `hermes-mcp-diagnosis` |
| Add a tool server; too many processes; all of them start at once | Hermes keeper | `hermes-mcp-setup` |
| Connect PhotoCraft, LightCraft, DeckCraft, FigCraft or PdfCraft | Hermes keeper | `artcraft-mcp-wiring` |
| Web search in Hermes fails or gives nothing | Hermes keeper | `hermes-web-backends` |
| New profile, model or provider, memory of a profile, retire a profile | Hermes keeper | `hermes-profile-setup` |
| Hermes on a new computer; save live skills to the repository | Hermes keeper | `hermes-setup-replication` |
| "Is there a skill for…", a new skill, skills that overlap or are old | Hermes keeper | `skill-library-maintenance` |
| Anything else about Hermes itself: settings, themes, a panel in the desktop app | Hermes keeper | The skill "hermes-agent". It ships with Hermes and isn't in our library |
| "Make me a soul", "is this soul good?", install a soul | Soul maker | `soul-creator`, `grill-me` |
| A path changed that souls or skills mention | Soul maker | `soul-creator` |
| A new hat | Soul maker | `soul-creator`, `skill-library-maintenance` |

A skill was added, renamed, merged or removed? The row changes here, not in the soul.
