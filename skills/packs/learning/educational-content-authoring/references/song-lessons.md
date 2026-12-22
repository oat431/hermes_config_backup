# Songs and musicals as language lessons

## Rights first

Lyrics and published translations belong to somebody, and a vault may be public. A lesson quotes only the few lines it teaches from and links to the full text. A complete lyric or translation is never written into a public vault. If the user keeps a full copy for private study, it stays in a private place and I work from the lines they paste.

## Is the song useful?

| Look for | Good sign |
|---|---|
| Grammar | Several tenses, conditionals, modals |
| Words | Everyday or academic words, natural pairs |
| Images | Metaphors and idioms that can be explained |
| Voices | Characters who speak differently |
| Length | Enough to teach from, short enough to finish |

Show the judgement as a table before writing.

## The lesson

Template: `templates/song-lesson.md`.

- **Translation:** ask whether the learner wants one, or wants to try it alone first.
- A good human translation usually beats mine. Link to it, credit it, and explain the chosen lines in own words.
- When I translate: natural Thai in the right register, the meaning and not the words. Old settings and modern ones use different pronouns.
- Line by line only for the quoted lines: line, meaning, what it teaches.
- Grammar points link to the grammar notes. Another vault is linked by a web address or written as a path; wikilinks do not cross vaults.

Pairs of lines are checked with:

```bash
python scripts/check_line_pairs.py "<note.md>"
```

It compares the number of English and Thai lines in each pair and finds Chinese characters inside Thai text. A repeated line is fine when the original repeats it too.

## The overview of a musical

Template: `templates/musical-overview.md`, saved as `00_overview.md` in the show's folder.

- Story in two or three paragraphs of my own, with a Mermaid timeline.
- The complete list of songs comes from the published track list, not from memory. Titles are fine; lyrics are not needed.
- Songs with a lesson are marked, each with one sentence on where it falls in the story.
- Films and concept albums count when the songs carry the story. Say which it is.
