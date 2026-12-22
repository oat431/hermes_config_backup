---
name: career-path-overlay-authoring
description: "Use when a career path or role map is written or extended in a vault: senior, staff, manager, specialist. Describes the judgement a role needs and links to existing notes for the basics."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [career-path, engineering-roles, overlay, obsidian]
    related_skills: [curriculum-vault-authoring, educational-content-authoring, occupation-vault-authoring]
---

# Career Path Overlay Authoring

Notes on what a role **does differently**: judgement, ownership, decisions, influence. The basics already stand in the knowledge vaults and are linked, not written again. This skill writes the map. Advice on somebody's own career is another matter and belongs to a career adviser.

## Where they live

`VAULTS_ROOT/occupation-knowledge/<lineage>/<occupation>/`. Every occupation has `00_guide.md` (how to get in) and `00_path.md` (how to grow). The software engineer has numbered role folders:

```text
NN_Role/
  00_overview.md            the role and its capability areas
  01_Capability_Area/
    00_overview.md          topics, status, links to the basics, self-check
    01_Topic.md
```

Other occupations have only the four starting notes: `occupation-vault-authoring`.

Read the vault's README, the occupation's overview and one finished area before writing. Many roles exist already; extend them.

## 1. The role

Answer three questions: what does this role own that the one before did not, which decisions are new, how far does its influence reach. Then name six to nine capability areas.

- **Growing in scope** (senior, staff, principal): system, then team, then organisation.
- **Specialist** (reliability, security, data, quality): five to seven areas of depth in one field. "Owns a system" is not special; "designs service objectives and spends the error budget" is.
- **Roles with similar names** and the shared core: `references/role-map.md`.

### A new role?

Only with the user's yes, and only if all three hold: real postings ask for it, its core differs from the nearest existing role, and there is enough to say for its own folder. Otherwise it becomes one area inside that role. Write the boundary to the neighbour into its overview. If hardly anybody hires for it in Thailand, say so.

## 2. The overlay test

| Sentence | Verdict |
|---|---|
| "A requirement is a property that …" | Duplicate. Link to the note |
| "Interviews and workshops are techniques for …" | Duplicate |
| "Before choosing a technique, ask whether the problem is the right one" | Overlay |
| "Say what you are choosing not to do" | Overlay |

If it explains **what** something is, link. If it explains **when, why and at what cost**, write.

## 3. Write

Templates for both kinds of note: `templates/capability-notes.md`.

- Mid-level and senior approach side by side.
- Two to four ways to decide: a table, a matrix, a short list of questions.
- **An exercise on the reader's current project** in every topic.
- Three to five links to the basics. A topic without them is probably a duplicate.
- Common mistakes of people new to the role.
- Length follows the content. No padding to reach a number of lines.

**One schema per role.** Adding to an existing role: copy the frontmatter and headings of its neighbours, even if the template here is newer.

Claims about salaries, demand or what "companies expect" need a source and a date.

**Order:** one area, the user's review, then the rest. For a whole role, two areas per writer, with the exact file list and the checked link targets, as in `educational-content-authoring`.

## 4. Check

- [ ] Exactly the planned files; other role folders untouched
- [ ] Links resolve, also the ones into other vaults (written as addresses or paths)
- [ ] Every topic has a decision aid, an exercise and links to the basics
- [ ] Role overview, path note, status **and counts** agree with the folder; neighbours link back
- [ ] `00_overview` and other repeated names are linked with their path
- [ ] A closed gap is marked in the role's `audit.md` with date and how; the finding itself stays

The script in `curriculum-vault-authoring` does the mechanical part. Nothing is committed unless the user asks.
