---
name: occupation-vault-authoring
description: Use when authoring notes in the occupation-knowledge vault.
tags: [obsidian, career, occupation, vault, research, knowledge-base]
version: 1.0
author: "career-coach"
license: "MIT"
metadata:
  hermes:
    tags: [obsidian, career, occupation, vault, research, knowledge-base]
    related_skills: [career-coaching, obsidian]
---

# Occupation Vault Authoring

Fill and extend `~/knowledge_base/occupation-knowledge/` — a career knowledge vault organized by the 13 lineages of work. Every occupation lives under exactly one lineage with three core notes (overview / guide / path) plus a source register. The vault's own README and HANDOFF define the layout and migration state; this skill is the procedure and the pitfalls for adding content without breaking its conventions.

## When to Use

- User asks to fill or extend an occupation folder in the occupation-knowledge vault (e.g. firefighter, soldier, security guard, study notes)
- User asks which occupations a lineage contains or what to write first in a lineage
- User asks to research and write career-guide content (entry paths, licensing, salaries, career ladders) into an Obsidian vault

## Procedure

### 1. Load the vault's conventions before writing anything
- Read `README.md` (lineage layout, folder shape, linking conventions) and `HANDOFF.md` (migration state, migration tools, linkcheck baseline).
- Open one already-filled occupation folder (e.g. `07_HEALER/nurse/`) and mirror its file names, frontmatter keys, section order, and bilingual tone. It is the template of record.

### 2. Propose scope before writing (standing user preference)
- For a lineage with no occupation folders, list the candidate occupations mapped to the family-tree branches and recommend a fill order (richest public career data first), then let the user pick.
- Fill ONE occupation per session unless told otherwise; never mass-fill a lineage unprompted. Numbered study notes come after the user has seen the core set.

### 3. Research before writing
- Every current fact — entry exams, qualifications, salary schedules, promotion rules, quotas — must come from web research with sources kept for the register; nothing goes in from memory.
- Search with `hermes_tools.web_search`; fetch pages with the searxng MCP's `web_url_read` (via tool_search → tool_call): HTML→markdown and PDF text extraction both work. Pages over ~5 MB are rejected (find a mirror or summary page); very large results (e.g. Wikipedia articles) spill to a cache file that `read_file`/`execute_code` can page through.
- Prefer official sources: agency/ministry sites, acts and regulations, academy or exam-board announcements. Secondary sources (exam-prep sites, finance blogs) are acceptable for compiled tables only when labeled secondary in the register. Where each kind of Thai official fact lives (salary schedules, rank tables, program lengths, intake criteria) is mapped in `references/thai-official-source-map.md`.

### 4. Create the folder and write the notes
Skeleton for all four notes: `templates/occupation-notes-skeleton.md`.

- **00_overview.md** — what the occupation is: regulator and legal framework, rank/level systems, Thai/English terminology table, education-pathway mermaid, reading paths. Future study notes are listed as plain-text "Status: planned" items.
- **00_guide.md** — Part A, how to get in: one section per entry door (qualification + exam tables, timeline). Round-sensitive criteria live behind a warning block telling the reader to verify against the official announcement.
- **00_path.md** — Part B, how to grow: ladders and promotion rules, salary table with its named legal source, work settings and specializations, international comparison, honest life-in-the-job notes.
- **source.md** — source register: official vs secondary sections, "Last Verified" table, unverified or conflicting figures marked as such.

### 5. Wire and verify before reporting done
- Update the README lineage-table row and link the folder from the lineage family-tree note (and from its entry-stub section when one exists).
- Run the linkcheck: `cd <vault> && PYTHONIOENCODING=utf-8 py -3 .migration/linkcheck.py .` — the unresolved count must equal the baseline recorded in HANDOFF.md; any broken link from new files is fix-before-deliver.
- Confirm the files and edits exist on disk before claiming completion.

## Pitfalls

- Path-qualify wikilinks from the vault root for repeated filenames (`00_overview`, `00_guide`, `00_path`, `source`) — bare names resolve ambiguously across occupations.
- Escape alias pipes on table rows (`[[target\|alias]]`) or Obsidian splits the cell.
- Never wikilink a note that does not exist yet; planned notes are plain-text list items, because every dangling link erodes the linkcheck baseline the whole vault relies on.
- Entrance criteria, physical standards, salaries, and quotas change every intake round: each such figure carries a verify-against-announcement warning and a dated register row; when two conflicting numbers circulate in secondary sources, state both and rule the stricter one.
- Transcribe equivalency or translation tables (military/police ranks across services, credential mappings) from an official table source, never from recall — a recalled mapping produces plausible-but-wrong rows that neither the writer nor the reader can spot.
- Cross-check program lengths and organizational facts against the institution's own site: exam-prep resellers and study-guide blogs recycle stale numbers (wrong durations, superseded curricula), and their copy is what search returns first.
- Quote mermaid labels whenever they contain parentheses, colons, or slashes — unquoted special characters break diagram rendering in Obsidian.
- Run the vault's migration scripts with `py -3` (the MSYS default python lacks Windows long-path support); keep new paths short under `13_SCRIBE_AND_RECORD_KEEPER/software_engineer/`, which is already near the 260-char Windows limit.

## Related Skills

- `career-coaching` — its new-job-titles reference maps titles to occupations and work domains when deciding what belongs in a lineage.
- `obsidian` — generic vault reading and editing mechanics.