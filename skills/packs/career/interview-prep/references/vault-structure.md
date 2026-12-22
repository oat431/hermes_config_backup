# Structure for several companies

> Still true at the next company? Then it belongs in `career/`. Does it mention their advert, people or date? Then it belongs in their folder.

```text
career/                 about the user
  master profile, stories, scripts for awkward questions,
  positioning, who did what, why I'm leaving (raw, private)
  study/                topics worth knowing anywhere
    note/               answer cards
<company>/              about them
  00_Recruiting_Email.md
  00_index.md
  01_Battle_Card.md
  02_Fit.md             advert line by line against evidence
  03_Drill_Questions.md
  04_Plan_and_Day.md
  05_Retro.md           after the interview
```

The company folder links to `career/` and doesn't copy from it. What is learned while preparing goes back into the master profile, or the next preparation finds it out again the hard way.

## Moving notes

1. `git mv`. Obsidian finds notes by name, so a move breaks nothing and a **rename** does.
2. After a rename, search the whole vault: `grep -rn --include='*.md' -E '\[\[(Old_Name)' .`
3. Search for old paths as well.
4. A link without a target: look for the note elsewhere before calling it lost.
