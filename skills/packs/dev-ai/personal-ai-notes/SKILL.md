---
name: personal-ai-notes
description: "Use when writing or fixing a note in Panomete's personal AI series: numbering, house style, sources, links."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [ai, notes, obsidian, vault, writing, series]
    related_skills: [web-research, ai-feature-evals]
---

# Personal AI Notes

Notes for Panomete about AI topics, in `VAULTS_ROOT/oralita_md/personal/ai/`. **The vault is public.** The general vault rules are in `AGENT_KB_ROOT/_common/guides/rules/vault-conventions.md`; this is what differs here.

## The series

- `NN_kebab-case.md` in reading order, with the year in the name when the topic ages fast. `00_overview.md` is the front door.
- Every note has the tag `ai-series`.
- **New notes get the next number.** Existing ones are never renumbered.
- There is no conclusion, on purpose: the field moves. The overview says so.
- Notes about making the series, such as reading lists, are part of the numbering too.

**Adding one:** write it, then add it to the overview (chain diagram, table, connections), and add a line to the closest existing note.

Renumbering is rare and invasive: `git mv`, every link in the vault, also from outside the folder and in full GitHub addresses, then the check. Ask first.

## Style

- **Characters:** no long dashes, typographic arrows or box drawing. Write ` - `, `->`, `!=`. In a table, "no" instead of a dash. **Emoji stay;** Panomete likes them.
- **Frontmatter:** `title`, `date`, `author`, `tags`, `status: living`. The notes so far say `author: LLMOps 🦙`. Keep that until Panomete picks a new name.
- **Opening:**

```markdown
> **Your question:** …
> **Short answer:** …
> **Verification:** web-checked YYYY-MM-DD, …
```

- **Body:** numbered sections, tables, a clear verdict. Labels: ✅ Standard, 🟢 Emerging, 🟡 Niche. A "Skeptic's corner" for doubts.
- **End:** related notes, sources with the date they were checked, a one-line footer.
- **No section "Thai Speaker Traps".** Panomete had it removed.
- Explain what each command does.
- `[[links]]` to notes in this vault; other vaults as a path in code style.

## Steps

1. Read the overview and the nearest notes. Maybe the answer belongs in one of them.
2. Check the facts today (`web-research`), at the first source. Models, prices, tools and policies change monthly.
3. Write it.
4. Check it:

```bash
python scripts/check_ai_note.py ~/knowledge_base/oralita_md/personal/ai <note>.md
```

It reports forbidden characters, links without a note, broken tables and missing frontmatter. Older notes have findings already; clean only what you were asked to.

5. Show it, and mention `git diff`. The vault may be saved and published automatically within minutes, so nothing private goes in, not even for a moment.
