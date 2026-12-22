---
name: publish-personal-project
description: "Use when making a private project public on GitHub: remove personal data, example persona, README, licence, last check."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [github, open-source, template, privacy, readme, publishing]
    related_skills: [issue-to-pull-request, construction-docs, security-review-pass]
---

# Publish a Personal Project

Take something built from own notes, an own profile and own keys, and turn it into a repository a stranger can clone.

**I prepare and check. Panomete creates the repository and pushes.** Publishing can't be taken back: copies and caches stay.

## 1. The proposal comes first

Projects like this start with a design note in `VAULTS_ROOT/oralita_md/personal/ai/`: the idea, decisions, architecture and roadmap. The README links to it and doesn't repeat it. Check that the note is public before linking.

## 2. Separate personal from shared

| | In the repository |
|---|---|
| Real profile, CV, `.env`, state, output | Never. In `.gitignore` from the first day |
| `profile/_template/` | Empty, with a comment at each field |
| `profile/_example/` | An **invented** person, filled in as fully as a real user should |
| `.env.example` | Every variable, with the provider options that work |

**`.gitignore` doesn't help for a file Git already knows.** Take it out with `git rm --cached <file>`.

**And history keeps everything.** If a private file was ever committed, removing it now isn't enough. The simple way is a new repository with a fresh first commit. A key that was committed is changed at its source, whatever else happens.

## 3. README

1. **What it is and for whom,** in two sentences.
2. **How it works:** a Mermaid flowchart, not ASCII art, with the error and skip paths too. Quote labels that hold special characters.
3. **Quick start:** numbered steps `### 1. …`, one command block each, so the reader runs one, checks it and goes on. Not one big block.
4. **Design:** a link to the proposal, with one line on what is in it. The roadmap stays there.
5. **Licence:** `[MIT](LICENSE) © <year> <name>`, and a line that the example data is invented.

Every link answers 200:

```bash
curl -s -o /dev/null -w '%{http_code}\n' <url>
```

## 4. Prove that it works for a stranger

- Clone it into an empty folder and follow the README word by word.
- A full run makes the promised result.
- A second run finds nothing new to do, if it is a loop or a sync.
- Built-in guards stop bad input: give them some.
- The type check and the tests pass.

## 5. Last look before the commit

```bash
git add -A
git status --short
git diff --cached --name-only | grep -iE '\.env$|state/|output/|\.(pem|key)$'
git diff --cached | grep -iE '<own names>|<user name>|<company>|api[_-]?key|secret|token|password'
git log --oneline | head
```

Read the list, don't only search it. Pictures and PDFs carry names too, and so do file metadata. `gitleaks` over the whole history is better than `grep`, if it is installed.

If something was committed on the GitHub page meanwhile, such as a licence file, pull it first so the history stays in one line.

Then show the list of files and stop. **The yes and the push are Panomete's.**

## Traps on Windows

- **Hermes hides things that look like keys, also inside files it writes.** A script that contains such a pattern is silently changed and breaks. Put the variable's name together from pieces, and check the file afterwards.
- Long commands with nested quotes fail in Git Bash. Write a small script file and run that.
- Bun: `Bun.spawn` with `shell: true` doesn't pass the type check. Use `` $`…`.cwd(dir).quiet().nothrow() ``.
- `bun run` prints an error when the script ends with a code other than 0. For a check that is meant to fail, that is normal.
- Try a key with a tiny request before wiring it in. The same key can work on one of a provider's addresses and give 401 on another.
