# Code-block marks out of step

One missing closing line makes the next opening line look like the end. From there everything is swapped: text sits inside code and diagrams disappear. The number of marks can still be even, so **counting proves nothing**.

## Find it

Go through the note line by line, never with a pattern over the whole text. `mermaid_check.py` does that and reports:

- a block that never closes
- a heading or another block inside a diagram

A mark with a language where a plain closing line is expected means: the fault is **above** it.

A block of four marks around blocks of three is correct, for example in a note about README files.

## Repair

1. Start at the first fault in the note. The later ones often go away with it.
2. **Missing end:** put one plain mark right after the last real line of the diagram. Mind `end`, which belongs to a group and to the diagram.
3. **One too many,** splitting a block in two: take that one out. Don't balance it with another.
4. An example that contains code blocks: give the outer pair four marks.
5. Look at the line after your new mark. Is there already one?

**Never take out an opening mark because the content looks like text.** Comments in shell code start with `#` too. That mistake damaged eight notes once.

## Prove it

- `git diff -U0` shows only the marks you meant. One added and one removed can still be a mark that moved past a line of text
- `mermaid_check.py` is quiet, and the number of diagrams is right
- Everything renders

If it got worse: restore that one note (`git restore -- "<note>"`, after checking that it holds no other unsaved work) and begin again.
