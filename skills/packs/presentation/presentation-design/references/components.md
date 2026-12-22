# Components and layout

Slide 13.333 × 7.5 inches. Inches are points divided by 72.

| Element | Left | Top | Width | Height |
|---|---|---|---|---|
| Safe area | 0.667 | 0.667 | 12.0 | 6.17 |
| Title | 0.667 | 0.5 | 12.0 | 0.95 |
| Content | 0.667 | 1.7 | 12.0 | 4.8 |
| Footer | 0.667 | 6.95 | 12.0 | 0.3 |

## Which component

| Content | Component | In the kit |
|---|---|---|
| Two to four things to compare | Columns with the same rows | `columns` |
| Three to six steps in order | Steps with numbers | `steps` |
| Exact values | Table, header in colour, up to about six rows | `table` |
| One number that matters | Big number, its meaning, its source | `big_number` |
| Code | Box, fixed-width font, at most 12 lines | `code` |
| Two to five separate points | Short list | `points` |
| The one thing to remember | Banner at the bottom | `banner` |
| A new part of the talk | Section slide | `section` |
| Relations | Diagram with nine nodes at most, as a picture | `picture` |

**Which chart:** bars compare, a line shows time, a table gives exact values, a pie only for two or three parts of a whole. Label the data directly, start bars at zero, name the source. Use a real PowerPoint chart when the numbers may change later.

One component per slide, two at most. Five things to compare are a table, not five columns.

## Series of decks

- One folder per project. `CH00_Overview.pptx`, `CH01_<Topic>.pptx`, matching the source chapters, each with its own build script.
- One shared file for palette, fonts and helpers. Colours may differ between topics only when no brand forbids it.
- Overview deck: title, who it is for, the parts, the learning path, the next step. Six or seven slides.
- Chapter deck: title, what is covered, content, common mistakes, a quick exercise, what comes next.

## Faults seen before

| Symptom | Cause |
|---|---|
| Shape invisible or gigantic | Points given as inches |
| Error about `.inches` | Two `Inches()` values multiplied |
| Empty first line in every text box | A new paragraph added while the first one was still empty |
| Title area overlaps a shape | A layout with placeholders. Use the blank layout |
| A reading tool shows no colours | Most text extractors skip backgrounds and shapes. Render instead |
| Thai in a different font than chosen | Only the Latin font was set |

## With PptxGenJS

For a project that uses JavaScript: install it in the project. Colours are six digits without `#`; transparency is a separate option. A shadow offset cannot be negative. Option objects are changed by the library, so build a new one per shape. Use its own bullet option, not a typed "•".
