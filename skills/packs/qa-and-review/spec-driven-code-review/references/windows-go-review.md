# Reviewing Go on Windows

Git for Windows can change line endings on checkout (`core.autocrlf=true`). The files in the folder then differ from the committed ones, and some checks report that instead of a real problem.

## Is it real?

`go mod tidy -diff` shows changes in `go.sum` or `go.mod`:

- **The same lines, removed and added again:** line endings. Not a finding.
- **A version changed, or `// indirect` disappeared:** real.

To be certain, check the exact committed bytes in a folder outside the repository:

```bash
tmp=$(mktemp -d)
git -c core.autocrlf=false worktree add --detach "$tmp/check" <head>
(cd "$tmp/check" && go mod tidy -diff)
git worktree remove "$tmp/check"
```

A worktree is a second folder on the same repository; removing it leaves yours alone. It does add an entry in `.git` for as long as it exists, so remove it afterwards.

## Keep the review folder clean

- Don't unpack archives into it. `tar` in Git Bash can rewrite line endings, and then every file looks changed.
- Put scratch files and probes elsewhere.
- `git status --short` before and after. If a check dirtied the folder, say so, and undo only what the check did.

## Database tests that empty tables

Run the project's own command first, one package at a time. Then try them in parallel (`-p=2 -count=20`) on a disposable database. If only the parallel run fails, that's a weakness in the tests, not a defect in the product. Report both results.
