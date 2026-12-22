---
name: doc-localization
description: "Use when a team document needs a Thai version to read, answer or forward, with an optional Word file. The original stays the master and all numbers, codes and commands stay the same."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [localization, thai, documentation, docx, team]
    related_skills: [kien-thai, thai-translation-pipeline]
---

# Doc Localization

A Thai copy of a working document for people who cannot comfortably use the English one. Books and essays go to `thai-translation-pipeline`.

## Rules

- **A copy, not a replacement.** Same folder, same name plus the language: `03_questions_th.md`. The original is the master.
- **Same numbering.** Q-6 stays Q-6, so answers can be matched.
- **Unchanged:** product codes, file names, commands, settings, test numbers, tags such as `[BLOCKING]`. Technical teams mix Thai and English; only the prose around the terms is translated.
- **Status visible:** answered or open, and who answers where.
- **Interpretation is marked.** If a sentence can be read two ways, say which way was taken.
- **Tone:** neutral and polite, as the team writes. Style rules: `kien-thai`.

## Steps

1. Read the whole document and the other files of its set.
2. Write the Thai version next to it.
3. Update the set: index, links in both directions, and totals ("ทั้ง 19 ข้อ", "19 questions") wherever they appear.
4. Word file, when it will be forwarded:

```bash
uv run --with python-docx python scripts/md_to_docx.py "<source.md>" "<output.docx>" "Leelawadee UI"
```

The script writes headings, lists, quotes, bold and code, and sets the font for Thai as well as for Latin letters. **It does not build tables:** a document with tables goes through Hermes' own `microsoft-office` skill.

5. Open the Word file again: numbering, content, Thai font, no stray signs.

Any later change in the text means a new Word file. Sending it to somebody is a separate step that needs the user's yes.

## Done when

- [ ] Every numbered item exists in both versions
- [ ] Index and totals are right
- [ ] The Word file was opened after the last change
