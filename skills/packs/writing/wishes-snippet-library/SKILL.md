---
name: wishes-snippet-library
description: "Use when writing, checking or choosing a wish snippet: luck, love, health, gacha blessing, runes, Latin, Pali, Thai."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [writing, wishes, folklore, verification]
    related_skills: [creative-writing, wiki-lore-research, web-research]
---

# Wishes Snippet Library

Short ritual wishes to copy into a chat, in `oralita_md/wishes/`. All eleven files exist (`01-Luck` to `10-Journey`, and `11-Format-Library`). Most requests are now "find me one" or "check this one".

**A wish for a real occasion of a real person** (birthday, condolence) is something else: `creative-writing` with the vault's `04-Wishing-Note-Guide.md`.

## Choosing one

1. Occasion and person: whom, how close, which language would please them?
2. Open the file of that type, start at its **Quick-Pick Map**.
3. Give one, at most two, in a code block with only the wish. Under it: meaning and where it comes from.
4. Read the file's **Misuse Notes** first. A line from a funeral poem is not a farewell for a holiday.

## The rule above all

**Nothing invented is sold as old.** These lines go to friends under the user's name.

| Mark | Means |
|---|---|
| `[VERIFIED: source]` | Found in the text itself, with work and line |
| `[craft]` | Written by us. Welcome, as long as it says so |
| `[modern esoteric]` | A modern meaning, for example of a rune |
| `[UNVERIFIED]` | Not found. Stays out of the file, and is reported |

How to verify, which sources work, and the long list of famous false quotes: `references/phrase-verification.md`. **Read the list before trusting a popular phrase.**

## Form of a type file (agreed; keep it)

1. Frontmatter, links to the overview and the neighbours, occasion tags, Quick-Pick Map.
2. Six sections: Old Norse, Latin, Ancient Greek, Sanskrit (with Pali), Thai, English. Section 1 may be "words and lore" when no rune text fits.
3. Three to five snippets each. Better three good ones.
4. **The code block holds only the wish.** Below it, in italics: `*Translit:*`, `*EN:*`, `*Source:*`. The copy button must give exactly what is pasted.
5. Thai wishes only in the Thai section. A Thai word in a note or in the Quick-Pick Map is fine. For elders, the polite form.
6. An example put together, **Misuse Notes**, sources with how they were checked.
7. No long dash (—) anywhere. Colon for a gloss, comma for an aside, full stop between sentences. The short dash stays in number ranges.
8. The overview is linked with its path, `[[wishes/00_overview]]`; the bare name exists many times in the vault.

## Writing or extending a file

1. Read the overview and one finished file.
2. Collect candidates per language, then verify every one. Two rounds work well: Norse, Latin and Greek; then Sanskrit, Pali and Thai. As parallel helpers only if the user agrees; give each a time limit and "not finished = `[UNVERIFIED]`".
3. Build only from what was verified. **A missing transliteration stays missing.**
4. Run the checker, then tick the overview.
5. Report: path, the best finds, the false quotes caught, what was left out. Thai lines wait for Panomete's ear.

```bash
python <skill-folder>/scripts/check_wishes.py <vault>/wishes
```

It checks dashes, Thai wishes outside their section, code fences, bare overview links, and code blocks that carry a source line. It can't judge whether a quote is real.

## Respect

- Prayers and blessings that people live by (Pali blessings, mantras, Sak Yant, novenas) are marked as prayers and never used as a joke or a lucky charm.
- **No promises.** "May the runes favour you", not "this gets you the five-star".
- Health wishes comfort; they don't advise.
- Never gacha humour in condolence.

## Practical

- Thai in web addresses and file names breaks in the Windows shell. Look things up with Python, and use English file names.
- After a rewrite, open the file and count the code fences.
