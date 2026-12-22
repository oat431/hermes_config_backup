---
name: occupation-vault-authoring
description: "Use when an occupation is added, extended or checked in occupation-knowledge: how to get into a job, licence, admission, pay, career steps, which lineage it belongs to."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [occupation, career-guide, thailand, admission, licence, obsidian]
    related_skills: [career-path-overlay-authoring, career-coaching, web-research, curriculum-vault-authoring]
---

# Occupation Vault Authoring

`VAULTS_ROOT/occupation-knowledge` describes occupations under 13 old lineages of work. Readers include pupils and parents who decide with it, so a wrong rule does real harm.

**Elsewhere:** software roles from senior upwards → `career-path-overlay-authoring`. Advice on one's own career → `career-coaching`.

## 1. Before writing

1. Read the vault's `README.md`. It is the rule for folders, sections and links and is right where this page differs.
2. Read `07_HEALER/doctor/`, the model, and the family tree note of the lineage.
3. Agree on **one** occupation. Several wishes: propose an order and let the user choose. An empty lineage is no defect.
4. Which kind is it? It decides the structure:

| Kind | Example | Look for |
|---|---|---|
| Degree, then licence | Nurse, teacher | Council, exam, renewal |
| Longer study for the protected part | Psychologist | What one may do without it |
| One degree, several careers | Lawyer | The separate gate of each career |
| Many fields, licence for some | Engineer | Which fields are controlled |
| No licence | Agriculture, chef, trader | What employers look at instead |
| Entry by competition | Soldier, police | Doors, age, physical rules, each round |

## 2. Research

**Nothing current from memory.** Admission, licence, fees, pay and quotas come from a page that was opened. Where Thai facts live: `references/thai-official-source-map.md`.

- Law and council first, then the school itself, then the press. Tutoring sites are leads: they are often a round behind.
- ✅ opened and read. 🔎 only seen in a search summary. A site that refuses automatic reading stays 🔎, and the note says so.
- Two sources disagree: write both, follow the stricter one until it is settled. Unknown stays "unknown".
- Pay in parts: salary, allowances, extra work. Never one sum.
- Tables of ranks and equivalents are copied from an official table, never remembered.

## 3. Four notes

`00_overview.md`, `00_guide.md` (how to get in), `00_path.md` (how to grow) and `source.md`, from `templates/occupation-notes-skeleton.md`. Sections as in the README. Nothing beyond these four until they are solid.

- English text with the Thai terms, and a table of terms.
- Figures that change each round stand under a warning with year and source.
- No ranking of universities.
- The honest part belongs to it: hours, risks, who leaves and why.

## 4. Connect and check

- [ ] README row, lineage note, and the notes of other parents link to it
- [ ] Inside the vault `[[path/from/root|name]]`, because `00_overview` exists many times; `\|` inside tables
- [ ] Other vaults by GitHub address
- [ ] No link to a note that isn't written; planned notes as plain text
- [ ] Mermaid: `flowchart`, every label in quotes
- [ ] `check_vault_notes.py` from `curriculum-vault-authoring` runs clean over the folder
- [ ] Every figure has a line in `source.md` with a date

Report what is confirmed, what is only 🔎, and which statement somebody from the job should read. Nothing is committed unless the user asks.
