# Lists of standard documents

Six bodies of knowledge and UX are already worked through: `VAULTS_ROOT/swe-knowledge/document-template/00_Essential Document/`, one file each for BABOK, PMBOK, SWEBOK, SEBoK, CyBOK, DMBOK and UX/UI, plus an overview. Look there first.

## A new source

1. Read the whole source, chapter by chapter. Note what each part **produces**: outputs, named documents, records.
2. Sort out what isn't a document: activities, techniques, results of tools. What to look for in which source is in the skill `document-audit`, `references/bok-comparison.md`.
3. One file per source, with these four columns:

   | Column | Content |
   |---|---|
   | Document | `**SRS** (Software Requirements Specification)` |
   | Description | One sentence: what it records |
   | Priority | 🔴 Must Have, 🟡 Nice to Have, 🟢 Optional |
   | ISO/IEEE Reference | The standard that covers it, or `—`. Never the chapter number of the source |

4. One section per phase or knowledge area. The owner goes into a line under the heading, `> **Owner:** BA / PM`, **not** into a column: that made the tables too wide.
5. Sort each table: 🔴, 🟡, 🟢, then by name.

   ```bash
   python scripts/sort_priority_tables.py <file>            # shows what would change
   python scripts/sort_priority_tables.py <file> --write
   ```

6. Add it to the overview: number of sources, table, comparison column, links.

**Priority:** 🔴 only if the source treats it as a foundation and leaving it out does real damage. When in doubt 🟡. It is a judgement about the source, not a rule for every project. For projects, the tier decides.
