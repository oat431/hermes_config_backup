# Which mark replaces a long dash

Read the whole sentence with the new mark in place.

| The dash … | Token | Example |
|---|---|---|
| gives the explanation, a list or a label | `:` | `One rule: test first` |
| adds an aside | `,` | `It works, mostly` |
| opens and closes an aside | `,` `,` or `(` `)` | `the build (all of it) passed` |
| joins two full sentences | `;` or `P` | `It failed; nobody noticed` |
| follows `?` `!` or `...` | `SP` | `Ready? Then go` |
| follows a bold label | `BOLD` | `**Label:** text` |
| follows a number in a heading | `MID` | `# 01 · Title` |
| fills an empty table cell | `N/A` | |
| is a broken-off thought | `...` | `wait... I mean` |
| is the thing being explained | `KEEP` | |

## Tests

- **`;` or `P`:** could each half stand alone? If the left one starts with where, when, although, because or while, take `,`.
- **Two colons:** count in the whole line, not only near the dash. Would the line end up with two, take `,`.
- **`BOLD`** only when the bold text is a label at the start of the line, a bullet or a cell. Bold in the middle of a sentence is emphasis.
- **Inside a quote** the sentence goes on: a comma, or a colon before a list. Never end a quoted question with a full stop.
- **Two dashes around an aside** belong together. Give both the same kind of mark.
- One token for each dash. Never the same token for a whole line.

## Quotes with a name

`> *"text"* — Name` becomes `> *"text"* (Name, year)`. Do these by hand or with one careful pattern before making the plan, and make the plan afterwards.

If the closing `*` comes after the name, move it: `> *"text"*: Name`.

## Many of one kind

If all dashes are in headings of the same form, one pattern for all of them is safer than a plan. Look at ten results first. In a pattern use `[ \t]*` near the line end, not `\s*`: it swallows the line break and joins two paragraphs.

## The header

The tool leaves frontmatter alone. By hand: inside quotes a colon is fine, without quotes it breaks the header.
