---
name: spec-authoring
description: "Use when writing or updating a spec: SRS, brief to spec package, RFP or challenge, old spec to migrate."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [spec, srs, kit, requirements, traceability, interview-challenge]
    related_skills: [requirements-elicitation, spec-driven-design, grill-me]
---

# Spec Authoring

Write specs that someone who missed the conversation, person or agent, can build from. Finding out what is wanted is `requirements-elicitation`; designing how is `spec-driven-design`.

## Which layout

| Situation | Use |
|---|---|
| New project | **The kit:** `VAULTS_ROOT/document_template/25_Merge_Documents`. Start at its `00_Merge-Documents-Index.md` |
| Project already has `docs/01_requirement/011_…` files | Keep that layout. Meaning of the numbers: `references/old-spec-layout.md` |
| Moving old specs to the kit | Same reference, mapping table. Agree on it first |
| Code is finished, a talk is next | `references/presentation-spec-variant.md` |
| Asked for a design only, no code | `references/design-only-proposal.md` |
| Hiring challenge | The workflow below, plus `references/interview-challenge-playbook.md` |

## The kit in one minute

- `XX-00` is the index and the rules for all features. `XX-NN` is one feature, complete.
- The same number everywhere: feature 03 is `SRS-03`, `SDD-03`, `UX-03`, `TP-03`.
- **The tier (T1 to T7) decides what to write.** Delete sections tagged above it. T1: brief and `AGENTS`. T2 adds SRS. T3 adds `SDD-00` and, with a UI, UX. T4 adds a design and a test plan per feature.
- One owner per file, named in `owner_persona`. I edit only files the current hat owns, and comment on the rest.
- IDs carry the feature (`US-03.2`, `AC-03.2.1`, `NFR-03.1`), never change, and are never reused. A dropped feature stays listed as `withdrawn`.
- Three features or fewer at T1 to T3: one `SRS.md` with a heading per feature is enough.

## Workflow

1. **Read everything first:** source, README, brief, existing specs, notes, templates. For a file on GitHub, the raw address works when page extraction doesn't.
2. **Frame before writing.** Show a short table, "the source says → I read it as", the tier, and the list of files to write.
3. **Ask only what changes several documents.** One or two forks, through `grill-me`, each with a recommendation. Everything smaller becomes a numbered assumption.
4. **Write.** From an interview: one document, then "review or continue?". From a written source: the whole package, then review.
5. **Check** with the list below, then report: files, counts, decisions, assumptions, open questions, and the order to read them in.

## Writing rules

- Fill the frontmatter completely: dates from the clock, version, status `Draft`. No `[placeholder]` left behind. A section that doesn't apply is removed, or gets one line on why.
- Tables for structured facts, short sentences for reasons.
- Real numbers from the source or from Panomete. Otherwise `TBD` with an owner.
- Every assumption once, in one table with its reason; elsewhere cite it: `(A7)`.
- Required work first, extras last, so a bonus can never block the delivery.
- Constraints written in meeting notes (framework, states, fields) are binding, not suggestions.
- Link related documents. A `[[link]]` must point at a file that exists.

## Diagrams

| For | Use |
|---|---|
| Architecture, data flow | Mermaid `flowchart` with `subgraph` per layer. Solid line: data. Dashed: cross-cutting (auth, metrics) |
| Folder tree | `treeView-beta`, or a plain code block |
| Dependencies, order of work | `flowchart LR`, coloured by priority |
| Decision path | `flowchart TD`, not a table |
| Stakeholders | `quadrantChart` |
| Data model | `erDiagram`; in kit files follow the template |

Never `mindmap` for a tree, never boxes drawn in ASCII. Quote every label that has brackets or slashes. A `.drawio` file is `drawio-diagrams`.

## Checks before "done"

- Every story traces to a goal, and every criterion to a story and a test (or "test: not written yet").
- Counts in summaries equal what is really listed. Count with a command, not by eye.
- Names, ports and terms match across files, and match the glossary.
- Nothing required from the source is missing: go back through it line by line.
- After code exists: compare with the repo (dependencies, models, routes, config), and correct the spec or report the gap. A spec that lies is worse than none.

## Changing a spec that is already in use

Follow `references/spec-change-control.md`. One change usually touches four to six places, and the count nobody updated is the usual source of confusion.

## Pitfalls

- **Too much for the size.** A hobby project with a T5 document set gets abandoned. A challenge reviewer mostly reads the README.
- **Too little:** dropping a section because the project is small, without saying so.
- **Template worship.** The template serves the project. Mostly unfilled means the wrong template.
- **Files on disk aren't proof.** List the folder and open one.
- **Editing a table by replacing a row** when adding one. It deletes data without a word.
- **Specs that describe secrets.** Name the variable, never the value.
