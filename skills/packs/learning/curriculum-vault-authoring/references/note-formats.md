# Topic note formats

The spec in the vault wins. These are the shapes in use.

## Frontmatter

```yaml
---
tags: [subject, level, topic]
source: "<official document and revision>"
created: YYYY-MM-DD
updated: YYYY-MM-DD
course_codes: ["ว311"]
standards: ["ว2.1 ม.5/1-4"]
outcomes: []
strand: "<Thai name, for subjects with strands>"
---
```

`standards` is the claim that counts. Write a range only if the note teaches every number in it.

## By subject

| Subject | Sections |
|---|---|
| **ป.1–ม.3, any subject** | Title in both languages, short introduction, 1 Grade Band Breakdown, content sections, terms Thai–English, cross-links |
| **ม.4–ม.6 science** | 1 Course Coverage, 2 Key Terminology, 3 Key Concepts, 4 Common Problem Types with worked solutions, 5 Cross-Links |
| **Social studies** | As the first row, with people, dates (พ.ศ. and CE), places and Thai examples. No formulas |
| **Arts, health, careers** | As the first row. Safety where tools, food or bodies are involved, and one thing to make |
| **ภาษาไทย: skills and grammar** | All in Thai: definition, เนื้อหาตามช่วงชั้น, tables, examples, ความรู้ที่เชื่อมโยง |
| **ภาษาไทย: literature** | By period, one folder each with an overview. Per work: about it, content, short key passage with modern Thai, literary devices, values, old words |
| **World literature** | About the work, plot by part with a spoiler line, themes, short quotes only |
| **Computing** | As its level, with code that was run |

Old Thai classics are free of copyright. Modern works and translations are not: quote briefly.

## Formulas

- One backslash before a command: `\frac`, `\times`. Two backslashes only as a line break inside `aligned`, `array` or `cases`.
- Display formulas: `$$…$$`, also inside table cells. A `|` inside a table formula breaks the row: use `\mid` or `\vert`.
- Chemistry: `$\ce{2H2 + O2 -> 2H2O}$`.
- If a formula stays fragile, plain text is better: `(x₁+x₂)/2`.
- Repairing with search and replace: once, on a copy, then look at the result. A second run damages what was right.

## Diagrams for mathematics

| Picture | Mermaid |
|---|---|
| Factor tree, kinds of numbers | `flowchart TD` |
| Number line, probability scale | `flowchart LR` |
| Quadrants | `quadrantChart` with `quadrant-1` to `quadrant-4`; the y-axis runs from bottom to top |
| Dependencies between topics | `flowchart TD` |
| History | `timeline`, no `\|` at the end of a line |

- Quote labels: `A["f(x)"]`. No `1.` at the start of a label, no bare `&`.
- Column arithmetic stays as a code block. Tables stay tables.
- A diagram that was not rendered or parsed is called "not checked".
