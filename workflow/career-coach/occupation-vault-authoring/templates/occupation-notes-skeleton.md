# Occupation Folder Skeleton

Copy-and-modify for each new occupation. File names and frontmatter keys are fixed by vault convention; section content follows the occupation. Mirror an existing folder (e.g. `07_HEALER/nurse/`) when in doubt.

## Folder shape

```
NN_LINEAGE/<occupation>/
├── 00_overview.md
├── 00_guide.md
├── 00_path.md
├── source.md
└── 01_Topic.md ... (numbered study notes, added later)
```

## 00_overview.md

```markdown
---
title: "<Occupation>: Overview"
tags:
  - overview
  - <occupation>
  - career
source: "<regulator; act; academy>"
created: YYYY-MM-DD
profession: "<Thai name> (<English>)"
degree: "<entry degree or 'none'>"
duration: "<training duration>"
---

# <Occupation> — <Thai name>

> **"<short quote from an authoritative source>"** — attribution

> **Part of:** [[NN_LINEAGE/NN_lineage-name|<Lineage>]] — <one line on the branch's theme>.

## What Is This?
<2-3 paragraphs: definition, employer/regulator, legal framework with act names.>

## Structure
<Rank/level/qualification tables — the profession's ladder of titles.>

## Lines of Work (สายงาน)
| line | what they do | where | — one table.

## Education Pathway
```mermaid
flowchart TD
    A["..."] --> B["..."]
```
(Quote every mermaid label; special characters break unquoted labels.)

## Key Terminology
| Thai | English | Notes |

## Reading Paths
- <audience>: [[NN_LINEAGE/<occupation>/00_guide|guide]] → ...

## Study Notes (planned)
> Status: planned — plain text only, no wikilinks until written.

---
> **Related Careers:** [[.../00_overview|...]] (path-qualified from vault root)
```

## 00_guide.md (Part A — how to get in)

```markdown
---
title: "<Occupation>: Career Guide"
tags: [<occupation>, university-guide, career-paths, salary]
source: "<exam board; announcements>"
created: YYYY-MM-DD
domain: "Career Guide"
prerequisites: ["[[NN_LINEAGE/<occupation>/00_overview|<Occupation> - Overview]]"]
---

# <Occupation>: Career Guide

> How to grow once you are in: [[NN_LINEAGE/<occupation>/00_path|<Occupation> career path]]

> **⚠️ เกณฑ์ทุกตัวเปลี่ยนได้ทุกรอบ** — figures follow the latest published round; verify against the full official announcement + annexes before applying.

## Part A: The <N> Doors In
| Door | who | education | age | first rank | ceiling | (overview table)

### 1 | <Door name>
<Qualification table + exam structure table + timeline table + what candidates fail on.>
```

## 00_path.md (Part B — growth)

```markdown
---
title: "<Occupation>: Career Path"
tags: [<occupation>, career-paths, promotion, salary]
source: "<act; promotion rules; international bodies>"
created: YYYY-MM-DD
domain: "Career Path"
prerequisites: ["[[NN_LINEAGE/<occupation>/00_overview|<Occupation> - Overview]]"]
---

# <Occupation>: Career Path

> How to get in: [[NN_LINEAGE/<occupation>/00_guide|<Occupation> career guide]]

## Part B: Growing Inside the Profession
### 7 | The Ladders        (mermaid + tables)
### 8 | Promotion Rules    (named rule documents; time-in-rank table; shortcuts; conditions)
### 9 | Salary             (table with legal source; note any rank-vs-pay quirks; allowances)
### 10 | Work Settings & Specializations
### 11 | International Comparison
### 12 | Life in the Job — honest notes (what you get, what you trade)
```

## source.md

```markdown
# <Occupation> Sources

> **Purpose:** central reference for all source links used in the <occupation> notes.
> **How to use:** verify periodically; update when sources change. Round-sensitive criteria change every intake — the official announcement is always the authority.

## Official Sources
| Source | Description | URL |

### Laws / rules cited in the notes
| Law/Rule | What it grounds |

## Exam & Recruitment Summaries (secondary — official announcement rules)
> ⚠️ <name> is a private prep site — numbers may drift; cross-check every figure.

## Salary Data | Ranks & Structure | International
| Source | Description | URL |

## Last Verified
| Item | Date | Verified By |
```

## Wiring (after the four notes exist)

1. README lineage table: replace the `—` in the lineage row with `<occupation>`.
2. Family-tree note (`NN_lineage-name.md`): add a one-line link to `[[NN_LINEAGE/<occupation>/00_overview|<occupation>]]` at the branch section, and to `00_guide` from its "How people enter it" stub.
3. Run the linkcheck and compare against the HANDOFF baseline.
