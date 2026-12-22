---
name: document-audit
description: "Use when auditing a set of documents or templates: what is missing, wrongly prioritised, duplicated, badly sourced, or falsely marked as fixed."
version: 2.1.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [document-audit, templates, evidence, traceability, auditor]
    related_skills: [checklist-audit, iso-standards-compliance-review, privacy-regulatory-research, vault-audit]
---


# Document Audit

Judge a set of documents, a catalogue of "required" documents, or a template folder, with evidence for every claim.

**Core idea:** the practice matters, the separate file usually doesn't. Traceability can live in a tracker, a decision in an issue, a status in a dashboard. Ask "does this happen, and can someone see it?" before "is there a file called that?"

## When to Use

- "Is this document list complete?", "do we need all of these?"
- Templates that will be used to write real documents, especially by an AI agent
- An earlier audit says everything is fixed

One checklist → `checklist-audit`. Section by section against an ISO or IEEE standard → `iso-standards-compliance-review`. Proofreading is neither.

## Rules

1. **Read only.** The result is a report. Changes come later, after a yes.
2. **Every finding has a place:** file and line, or "not found in <section>, also looked for <other names>".
3. **Every number comes from a count.**
4. **Note `git status` before and after,** so old changes aren't blamed on the audit.

## 1. Set the limits

Name the target, the sources it's measured against, and what counts as a document here: do code, tests, dashboards and tracker records count too?

## 2. Take stock

List everything: headings, table rows, labels, priorities, cited sources. Count per priority. Compare the counts with what the overview claims. Mark rows that are really an activity, a tool or a record rather than a document.

## 3. Compare with the sources

For each source, separate four things: activities, inputs and results, techniques, and the situations it applies to. A body of knowledge such as SWEBOK describes practice. It almost never says "you must have this file". What to look for in each of them (BABOK, PMBOK, SEBoK, CyBOK, DMBOK, SWEBOK): `references/bok-comparison.md`.

## 4. Look for five kinds of problem

| Kind | Ask |
|---|---|
| **Missing** | Is the idea missing, or just the name? Search for other names first (postmortem and RCA, vision and BRD) |
| **Wrong weight** | "Must have" for everyone, or only for some systems, sizes or laws? |
| **Double** | The same thing twice, or a part of the other, a later stage, a process and its record? Only the first is a real duplicate |
| **Badly sourced** | Does that standard cover this subject, in which edition, and is it a standard at all? |
| **Broken** | Links, paths, totals that contradict each other |

Details and the usual suspects: `references/catalog-audit.md`. For template folders, including leftover example data: `references/template-set-audit.md`.

## 5. Judge the weight on three axes

- **Practice:** what has to happen?
- **Form:** a document, a record in a tool, generated, or part of another document?
- **Applies to:** everyone, most, only when …, only in one field?

That settles most arguments about "essential". Recovery evidence is essential for a live service and pointless for a prototype.

## 6. Don't believe "fixed"

An earlier report with ✅ on every line is a list of claims. Turn each into something a search can prove, run them all in one go, and report **confirmed**, **partly** (with the files), or **open**. Partial fixes are common. Repeating a false "fixed" makes it official.

If totals contradict each other, don't correct the number by hand. Have it generated from what's on disk.

## 7. Report

1. What was looked at, how many, and the main finding in one sentence
2. Missing
3. Wrong weight
4. Double, with how they relate
5. Source corrections
6. Files changed: none

Match the words to the evidence: "not named", "partly covered", "only when …". For a large rebuild, the result is a plan with the decisions Panomete has to make, not edits to the originals.

## Common Mistakes

| Mistake | Instead |
|---|---|
| Treating a body of knowledge as a required file list | Practice first, file second |
| Calling every overlap a duplicate | Name the relationship |
| A summary in the vault cited as the standard | Say it's a summary; check the edition at the source |
| Rewriting the catalogue as the answer | Findings, then a decision |
| Adding documents because they exist somewhere | What decision or risk does this one serve? |

## Finished When

- [ ] Someone else could repeat every count
- [ ] Missing ideas and missing names are kept apart
- [ ] Each source correction says what the standard really covers
- [ ] The originals are unchanged
