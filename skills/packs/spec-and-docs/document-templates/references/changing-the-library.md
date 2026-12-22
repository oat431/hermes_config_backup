# Changing many templates at once

The library was rebuilt in September 2026. Its rules are in the `README.md` of the library, the reasons in `_governance/Template Restructure Plan - 2026-09-23.md`.

## What must stay true

- The header of each template is the source. The index, the matrix and the lists in `23_Project_Size` are **generated** from it. Never edit those, and leave them out of every bulk change.
- `99_Archive` and dated reports in `_governance` are evidence. They keep their text, mistakes included.
- When several templates cover one idea, the leading one is changed, the others follow.

## Procedure

1. **Plan first,** as a note: what is wrong (counted by a script), which decisions Panomete has to make, a recommendation for each. Then stop.
2. **Check decisions against the facts** before writing them down. "Five levels" may turn out to be seven.
3. **A clean start:** `git status` in the library. Changes that are already there belong to someone else's work.
4. **By script, dry run first.** Look at five results by eye, also where the new text landed: an inserted section can end up between a heading and its table.
5. **Count again** afterwards with a separate search. Expected: 0 left. Work done by helper agents is counted by you, not by them.
6. **Regenerate** index, matrix and tier lists.
7. **Final checks:** headers can be read, all have the same fields, links resolve, diagrams parse, no example data left. Remove code blocks before looking for links: `[[ -f x ]]` in a shell script isn't one.

## Learning from a real project

When a finished set of documents is compared with the library:

1. Table: each chapter there, the template here, covered or not. Usually the library already has it. Say so.
2. Take over only patterns that are really missing, each after a yes.
3. Write down what was deliberately not taken over, and why.
