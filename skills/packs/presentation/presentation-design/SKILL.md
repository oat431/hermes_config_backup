---
name: presentation-design
description: "Use when slides are planned, designed or built as PowerPoint, from notes, a document or an idea. Covers the story, one idea per slide, brand rules, building with Python and checking the result."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [presentation, pptx, slides, design, brand]
    related_skills: [deckcraft-decks, slidev, educational-content-authoring]
---

# Presentation Design

The story first, then slides that carry it, then a file that was opened and looked at.

## Which tool

| Situation | Tool |
|---|---|
| New PowerPoint with a designed look | This skill: python-pptx with `scripts/deck_kit.py` |
| DeckCraft is wanted, or many slides driven by commands | `deckcraft-decks` |
| Slides in Markdown, live code, a talk in the browser | `slidev` |
| Small edit to a file that exists, or a company template | Hermes' own `microsoft-office` skill |

## 1. Agree

- Who listens, what they should do or understand afterwards, how many minutes.
- Presented live, or read alone? A deck for reading may hold more text.
- **Branded or neutral?** For a brand: which files hold its rules. Never guess the colours.
- Language, and where the file goes.

## 2. Outline before design

One line per slide, the title being the statement the slide proves:

| # | Title as a statement | Evidence on the slide | In the notes |
|---|---|---|---|
| 3 | Caching cut waiting time by 40% | Before and after chart | How it was measured |

- **One idea per slide.** A title that needs "and" is two slides.
- "Performance" is a topic. "Caching cut waiting time by 40%" is a statement.
- Details go into the speaker notes. Every content slide has notes.
- Numbers come with a source. A number I cannot trace is not used.
- **20 slides or more: show the outline and wait for a yes.** For shorter decks, show it and go on, unless the user wants to look first.

Notes or a vault as the source: `references/from-notes.md`.

## 3. Design

**With a brand, its rules decide everything.** Read them at build time and take each colour from the file. For the user's own brand: `VAULTS_ROOT/oralita_md/personal/brand/`, starting with `06_deck-infographic.md`, then `03_style-guide.md`, and `05_data-viz.md` for charts. It allows nine slide types and forbids gradients, shadows, emoji icons and stock images. The brand wins over every suggestion below.

**Neutral decks:**

- One dark or light base, one strong colour, one supporting colour. Colour has a meaning, or it is left out.
- Two fonts at most. Titles from 32 pt, body from 20 pt (24 pt for a room).
- About 40 words per slide at most, or one visual.
- Shape the content instead of listing it: comparison as two columns, order as steps, exact values as a table, one number large. A short list is fine when it is a list.
- Same places on every slide for title, footer and page number.
- Good contrast; colour is never the only signal.

Component choices and layout numbers: `references/components.md`.

## 4. Build

One script per deck, kept next to the file, so a change is a new run:

```python
from deck_kit import Deck
deck = Deck(palette={"bg": "1B1717", "text": "CAC9C9", "primary": "1FB854"}, font="Sarabun")
s = deck.slide("Caching cut waiting time by 40%", notes="Measured over two weeks …")
deck.columns(s, [("Before", ["…"]), ("After", ["…"])])
deck.save("out.pptx")
```

- Copy `scripts/deck_kit.py` next to the script, or add its folder to the path. Colours above are an example; read the real ones.
- Python needs `python-pptx`. Hermes' own environment has it.
- Positions are **inches**. A slide is 13.333 × 7.5. Calculate with plain numbers and convert at the end.
- Fonts must exist on the machine that shows the deck, or the layout moves. Thai needs its own font setting, which the kit writes.
- Long decks: one function per section in one script. Copying slides between files loses pictures and charts.

## 5. Look at it

```bash
python scripts/check_deck.py out.pptx --expect 12 --max-words 40 --min-size 18
deckcraft-cli render out.pptx --all --scale 1 render
```

The first counts slides, notes, words, small text and shapes outside the slide. The second draws every slide as a picture, without PowerPoint. **Look at the pictures:** text that runs over, overlaps, weak contrast, Thai marks cut off, broken lines. Fix, build again, look again.

Not rendered means not checked, and the report says so.

## Improving a deck that exists

Keep the original. Read all slides and notes first, then list what I would change: slides with two ideas, titles that are topics, walls of text, tables that should be charts. The message and the numbers stay. Show the list before rebuilding, and say afterwards what changed.

## Done when

- [ ] The outline works without the slides
- [ ] Slide count and notes match the plan
- [ ] Every slide was looked at as a picture
- [ ] Numbers and quotes trace to a source; brand checklist passed
- [ ] The report gives the path, what was checked and what was not
