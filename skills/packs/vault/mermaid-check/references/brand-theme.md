# Brand colours in diagrams

**The source is the brand folder, not this page:** `VAULTS_ROOT/oralita_md/personal/brand/05_data-viz.md`, part 6. Copy the init line and the `hero` class from there each time. Read `00_README.md` first: it says which version counts. Another project has its own source: a tokens file, a style guide, or an existing diagram. Never invent colours.

## The rules that matter most

- Boxes neutral, borders and arrows gray. **Green once,** on the one box or path the section is about.
- State colours (blue, yellow, red) are never a box colour.
- No shadows, no gradients, no emoji as icons.
- Sarabun for labels: the code font has no Thai letters.

## Putting it in

1. The init is **one line** and the first line of the diagram. A diagram that starts with its own `---` header (`gitGraph`) gets it after the closing `---`.
2. Replace an old init, don't add a second one.
3. Put `"look":"classic"` after `"theme":"base"`. Newer versions of mermaid otherwise add a shadow to every box.
4. Take out old `style` lines, then give one box the `hero` class. Usually the one that was already highlighted. Tell the user which one you chose.
5. Show **one** note before and after. The rest follows after the yes.

`theme: base` is needed; the other themes change colours in ways you can't control.

## What the theme can't do

| Type | What happens |
|---|---|
| `mindmap` | Branches keep mermaid's own colours. Offer a `flowchart LR` instead |
| `gantt` | Bars follow, the bands behind stay pale |
| `timeline` | Text follows `primaryTextColor`; other text settings do nothing. Dark band with black text can't be read |
| Groups | The border may come out lighter than set |

Judge the picture, not the code. If the font in a rendered picture is wrong but right in Obsidian, that's the renderer.

## Many diagrams

Render all once before. Do it as its own pass, with no other changes to the notes. Doing it twice must change nothing. Render all again and compare the lists of failures.
