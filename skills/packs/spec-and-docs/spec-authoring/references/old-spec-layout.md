# The old numbered layout

Some projects still use folders `01_requirement` to `07_pm`, numbered by document type (SWEBOK order). The shared template folder it came from is gone; the finished projects are the examples. Keep the layout inside those projects. **New projects use the kit.**

## What the numbers mean, and where each goes in the kit

| Old | Document | Kit |
|---|---|---|
| 011 | Business objectives | `B1-Product-Brief` |
| 012 | User stories | `SRS-NN` §2 |
| 013 | Acceptance criteria | `SRS-NN` §2, under each story |
| 014 | Stakeholder analysis | `B1` stakeholders, `SRS-NN` §1 |
| 015 | Definition of done | `SRS-00` §5, additions in `SRS-NN` §5 |
| 021 | Architecture decisions | One `ADR-nnnn` file per decision |
| 022 | API specification | `SDD-00` §5 for conventions, `SDD-NN` §3, and OpenAPI as the source |
| 023, 024 | Schema, ERD | `SDD-00` §3, `SDD-NN` §2 |
| 025, 029 | Architecture document, overview | `SDD-00` |
| 026, 027, 028 | Wireframes, prototype, style guide | `UX-NN` with links to frames; `UX-00` §4 |
| 031 | Developer guide | `AGENTS` and the repo README |
| 032 to 036 | Build, dependencies, commits, standards, review | `CON-01` to `CON-06` |
| 041, 042 | Test plan, test cases | `TP-00`, `TP-NN` |
| 043 to 045 | Defects, regression, coverage | `TR-NN` |
| 051, 052 | Pipeline, deployment | `O1-Release-and-Deployment` |
| 053, 054 | Release notes, operations manual | `O3-CHANGELOG`, `O2-Runbook` |
| 061, 062 | Security report, standards | `SEC-00`, `SEC-NN` |
| 071, 072 | Risk register, meeting minutes | `B2-Project-Plan`; decisions go to an ADR or `SRS` §6 |

## Rules inside the old layout

- Folder names are singular: `01_requirement`, `meeting_minute`.
- The number is the **document type**, not a counter. In `03_construction` only, a repo tag follows: `031_BE_README.md` and `031_FE_README.md` share 031.
- Keep the template's file name, so links stay valid.
- Frontmatter: `document_type, version, status, author, created, last_updated, project_name, project_id, classification, tags, standard_ref`.
- Links between documents: `[[022_API_specification]]`.
- Meeting notes live inside the project.
- A spec kept inside a repository sits in `.agents/spec/`, with `000_spec_index.md` in front: reading order, status, and the numbered assumptions `A1`, `A2`, … that code comments refer to. Keep those numbers when you move it.

## Moving a project to the kit

1. Inventory: list the files, note what is real and what is still template text.
2. Group stories into features and give each its `F-NN`. This is the real work: agree on the list before moving anything.
3. Copy the text section by section with the table above. Rewrite IDs once, with an old-to-new list.
4. Mark unknowns `TBD`; don't invent to fill the new sections.
5. Check against the code, then remove the old files only when Panomete says so.
