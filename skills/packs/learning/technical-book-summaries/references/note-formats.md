# Note formats

The vault's own notes win over anything here. Use these when the folder is new.

## Study note (default)

```markdown
---
title: "Topic"
tags: [topic, book]
created: YYYY-MM-DD
source: "Book, Edition, Chapter N, PDF pp. X–Y; printed pp. A–B"
---

# Topic

> *Source: Book, Chapter N (pp. A–B).*

## Key Idea
What the chapter says and why it matters, in one paragraph.

## Main Concepts
### Concept
Explanation, an example, where it stops working.

## In Practice

## Connections
- [[Other-Note]]: how it connects

## Takeaway
One line.

## Sources
```

Useful layers for a note that will be read again: a few short quotes with pages, the key phrases in bold, and the whole idea in own words. The last one is never optional.

## By source type

| Type | Differences |
|---|---|
| **Tips and practices** | One `##` per tip group. Before-and-after tables. One memorable line, quoted |
| **Case study** | Context, first design, each decision and its cost, result, what transfers. Keep the order |
| **Catalogue** | Grouped tables, one exact definition each, a quick reference. No invented examples |
| **Algorithms** | Per algorithm: idea in one line, pseudocode, cost, why it is correct. A summary table: problem, algorithm, time, quality |
| **Engineering textbook** | `$$…$$` with the variables listed below, the book's equation number, tables for properties and conversions. Ends with a formula table and a conversion table |
| **Mathematics** | Formal statement, plain meaning, worked example, "In code" where it helps a programmer |
| **Software engineering** | Real code and configuration, broken and fixed side by side, comparison tables that end in "when to use which" |
| **Security** | Threat, attack and defence together, limits of the defence |
| **Standard or body of knowledge** | Numbered areas, terms as the standard defines them, clause numbers only when seen in the source |

## Merged note

Read all sources before writing. Find the thread that joins them, for example "exact methods, why they stop working, what to do instead", and build the note around it. End with a table that shows how the parts relate. Name the source chapter in each section.

## Document checklists

When a standard is turned into "which documents do I need": one table per phase with document, purpose, priority (must, nice, optional) and the standard it comes from, the usual owner of the phase above the table, a list of the standards at the end, and a link back to the full notes. A dash where no standard applies.

## Box drawings to Mermaid

| Drawing | Becomes |
|---|---|
| Tree or hierarchy | `flowchart TD` |
| V-model, pipeline | `flowchart LR` |
| Loop with states | `stateDiagram-v2` |
| Messages between parties | `sequenceDiagram` |
| Two-by-two grid | A normal table |

Quote labels that contain brackets or slashes: `A["name (detail)"]`. Search for `┌└├│─` afterwards; folder trees inside code fences may stay.
