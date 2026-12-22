---
title: "Agent Knowledge Base Index"
tags: [agent-kb, index, moc]
created: 2026-12-21
---

# Agent knowledge base: index

## For every agent (`_common/`)

| Read | For |
|---|---|
| [[safety-rules]] | Secrets, destructive commands, shared services. **Every session** |
| [[working-rules]] | How Panomete likes to work. **Every session** |
| [[vault-conventions]] | Before writing any note |
| [[writing-style]] | Before writing anything longer than a reply |
| [[environment]] | Machines, shell, time zone |
| [[paths]] | Where the vaults are |
| [[fleet-registry]] | Which soul for what, and the close calls. Before a handoff that isn't obvious |
| [[life-vault]] | Private papers: what it is, and what may not leave it. For `selfhood`, `praeceptor`, `sanctuarium` |

## Per agent

| Agent | Map: what to read | Routing: what to load | State |
|---|---|---|---|
| `main` | `main/00_map.md` | `main/01_skill-routing.md` | Draft, 2026-12-22 |
| `operator` | `operator/00_map.md` | `operator/01_skill-routing.md` | Draft, 2026-12-21 |
| `designer` | `designer/00_map.md` | `designer/01_skill-routing.md` | Draft, 2026-12-21 |
| `manager` | `manager/00_map.md` | `manager/01_skill-routing.md` | Draft, 2026-12-21 |
| `auditor` | `auditor/00_map.md` | `auditor/01_skill-routing.md` | Draft, 2026-12-21 |
| `worker` | `worker/00_map.md` | `worker/01_skill-routing.md` | Draft, 2026-12-22 |
| `selfhood` | `selfhood/00_map.md` | `selfhood/01_skill-routing.md` | Draft, 2026-12-22 |
| `artificium` | `artificium/00_map.md` | `artificium/01_skill-routing.md` | Draft, 2026-12-22 |
| `praeceptor` | `praeceptor/00_map.md` | `praeceptor/01_skill-routing.md` | Draft, 2026-12-22 |
| `sanctuarium` | none yet | `sanctuarium/01_skill-routing.md` | Soul drafted 2026-12-22; notes follow with its skills |

## Rules of this folder

1. Every item has **one owner** and lives in that agent's folder. Others link to it.
2. No natural owner? It goes in `_common/`.
3. File names are unique across the whole folder, apart from each agent's `00_map.md` and `01_skill-routing.md`.
4. A card fits on one screen. If it grows into a lesson, it belongs in a learning vault.
5. New item: propose owner and audience, and ask Panomete first.
6. A skill is added, renamed, merged or removed: its row in `01_skill-routing.md` changes with it. Agents propose the row; Panomete decides.
