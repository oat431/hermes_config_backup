# Mermaid that doesn't render

GitHub shows "Unable to render rich display", Obsidian a parse error with a line number. It is almost always a label, not the logic.

| In a label without quotes | Read as |
|---|---|
| `{` `}` | A diamond |
| `->` | An arrow |
| `(` `)` `[` `]` | Another shape |
| `&`, `;`, `#` | Syntax, depending on the place |

## Fix

1. **Quote the label:** `A["Position index: pos{i}, 60 sets"]`.
2. Or leave the special character out, and keep the exact notation in the text.
3. A cylinder with quotes, `[("…")]`, isn't shown the same everywhere. For a label with special characters, use a rectangle.
4. `end` in lower case as a node name breaks a flowchart. Write `End`.

Fine as they are: `<br>` in a label, `subgraph Hot["Hot pool"]`, `A -->|"status: reserved"| B`, `E -.->|label| R`, and `style` lines at the end.

**Before committing:** look at every diagram rendered once, in the place where it will be read. A script that searches for `{` or `->` inside labels finds candidates, but only rendering proves it.
