---
name: document-templates
description: "Use when a document template has to be found, written, changed or added to the template library, or a list of standard documents is wanted."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [templates, documents, template-library, standards, bok]
    related_skills: [document-audit, spec-authoring, mermaid-check, iso-standards-compliance-review]
---

# Document Templates

The library `VAULTS_ROOT/document_template` holds over 350 templates. **So the first question is never "how do I write one?" but "which one is there already?"**

| Wanted | Go to |
|---|---|
| Specs of a software project | `spec-authoring`. It uses the kit in folder `25_Merge_Documents` |
| One document type at full length | Find it (below) |
| A template that doesn't exist | Write one (below) |
| Which documents does a project of this size need? | Folder `23_Project_Size`, one list per tier. Nothing more |
| "Which documents does <body of knowledge> name?" | `references/document-catalogues.md` |
| Is the library complete, clean, correct? | `document-audit` |
| A change to many templates | `references/changing-the-library.md` |

## Find

1. `_governance/TEMPLATE-INDEX.md` in the library: every template with its tier.
2. Search for other names too: postmortem and root cause analysis, vision and product brief, runbook and operations manual.
3. Several templates for one idea? `source_of_truth` in the header names the leading one.

**Copy it into the project, then fill it in.** Never fill in the one in the library. Delete sections that don't apply, and say in one line why. A short document that is true beats a complete one full of brackets.

## Write a new one

1. **Is it needed?** Often it is a section of another document, a list in the tracker, or something a tool produces. Then say that instead.
2. **Research** what belongs in it: two good sources, and the standard if one really covers it. Name the edition you looked at.
3. **Header:** copy it from a neighbour in the same folder, so that every field of the current schema is there. Ask for the tier and when it applies if that isn't clear.
4. **Body:** `references/section-patterns.md` has the usual sections for each kind (plan, report, specification, register, strategy, assessment).
5. **One first.** Show it, wait for the judgement, then the rest in groups. Panomete sets the pace.
6. Regenerate the index and the tier lists, or say that it is still to be done. They are made from the headers and are never edited by hand.

## Rules for the content

- **Placeholders only**, in single brackets: `[Project Name]`, `[YYYY-MM-DD]`, `[X%]`. No invented companies, amounts or people: an agent that fills in the template takes them for facts.
- **No double brackets around a placeholder.** `[[X]% faster]` becomes a broken link.
- **Keep the method:** scales, weights, limits, formulas and formats for IDs are content, not examples.
- **Links** with hyphens: `[[Business-Case]]`. A "Related Documents" section at the end.
- **Tables** for things that are compared or tracked, sentences for reasons.
- **Diagrams** in Mermaid, `flowchart` and never `mindmap`; heat maps as a table with 🔴🟠🟡🟢. No drawings made of characters. Quote labels that contain brackets, colons or slashes → `mermaid-check`.
- **No product names** where a kind of tool is meant.
- **What and how stay apart:** business requirements say what is needed, a software specification says how the system answers it.

## Common Mistakes

| Mistake | Instead |
|---|---|
| A new template because the name wasn't found | Search for other names and the index |
| "Must have" on everything | Tier and condition decide |
| Counting by hand | Count the files |
| Citing a summary in the vault as the standard | Name the standard, its edition and the part |
| Saying "done" for a group | Compare the list with the files on disk, one by one |

## Finished When

- [ ] It opens in Obsidian without a broken link or diagram
- [ ] Every value to fill in is a placeholder
- [ ] The header has every field its neighbours have
- [ ] Index and tier lists are regenerated, or that is named as open
