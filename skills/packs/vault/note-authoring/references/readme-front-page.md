# The front page of a vault

One `README.md` for each vault, in English. The author's own words in the opening and any personal sign-off stay.

## Which kind

| Vault | Style |
|---|---|
| Technical (studies, templates) | map in groups, one diagram, a part for each folder, "start here if you want to …" |
| Personal | a few friendly lines for each folder. No diagram, no big tables |

## Steps

1. **Count and read.** Notes per folder, the README as it is, the entry note of every folder. Purpose and sources come from there, not from imagination.
2. **Write.** Map with counts, how the parts connect, ways in by goal, conventions, sources, license.
3. **Links.** In a public repository use full GitHub addresses: `blob/main/…` for files, `tree/main/…` for folders. Encode spaces and Thai letters. The visible text stays readable.
4. **Check.** Every address answers with 200, every path exists on disk, the counts match.

```bash
curl -s -o /dev/null -w '%{http_code} %{url}\n' -L "<address>"
```

5. **Show it** before it's saved to a public repository.

## Traps

- Empty folders and files that aren't committed don't exist on GitHub. Name them without a link.
- Counts go out of date. "About 800 notes" ages better than "813".
- Private folders: ask before naming them on a public page.
- Filling in addresses with placeholders: use marks that can't be part of each other (`@@name@@`), and check that none is left.
