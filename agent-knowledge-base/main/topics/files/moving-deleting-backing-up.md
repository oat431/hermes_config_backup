---
title: "Moving, Deleting, Backing Up"
tags: [card, files, backup]
created: 2026-12-22
owner: main
audience: [main]
---

# Moving, deleting, backing up

For Panomete's own files on this computer. Servers, databases and scheduled backups belong to `operator`.

## Look first

| Question | Command (Git Bash) |
|---|---|
| How much is it? | `find "$SRC" -type f \| wc -l; du -sh "$SRC"` |
| Is it in a Git repo, with unsaved work? | `git -C "$SRC" status --short` |
| Who mentions it? | search the vaults for the file name, and for `[[Note-Name]]` |

Stop and ask when: it is a whole vault, a `.git` or Hermes folder, a synced folder, or something changed in the last day.

## Move or rename

- In a Git repo: `git mv`. For notes: change the wikilinks in the same step.
- Elsewhere: `mv -n`. It never overwrites, but **it also says nothing when it skips**, so count afterwards.

## Delete

`rm` in Git Bash skips the recycle bin. This doesn't, and it works for one file; for a folder use `DeleteDirectory`:

```bash
P="$(cygpath -aw "$FILE")" powershell -NoProfile -Command 'Add-Type -AssemblyName Microsoft.VisualBasic; [Microsoft.VisualBasic.FileIO.FileSystem]::DeleteFile($env:P, "OnlyErrorDialogs", "SendToRecycleBin")'
```

Deleted from a public repo is not gone: Git history keeps it.

## Back up

1. Where to? Another disk or another machine. The same disk only protects against a wrong click.
2. `cp -rn "$SRC/." "$DST/"` into a new folder with the date in its name.
3. **Compare:** `diff -rq "$SRC" "$DST"`. No output means equal. Only now is it a backup.
4. Say where it is, from when, and what isn't in it. No keys, `.env` or private papers into Git or a cloud folder.
