---
name: issue-to-pull-request
description: "Use when implementing a GitHub issue or feature: branch, vertical slice, tests, evidence, pull request."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [github, issue, pull-request, branch, workflow, vertical-slice, evidence]
    related_skills: [go-backend, react-vite-spa, spring-boot-service, requirements-to-backlog, pr-follow-up-review, construction-docs]
---

# From Issue to Pull Request

One issue, one branch, one pull request that somebody else can review.

## 1. Understand

Read the issue, the story it names, its acceptance criteria and the parts of the API and data spec it touches. Then say in two or three lines what will change and what will not.

- **"Create an issue" means create it.** Not build it.
- Something is missing or contradicts itself: ask, or hand it to the designer. The spec isn't changed in code.
- Something useful outside the issue: note it as a new issue, and leave it.
- **More than one pull request?** Show the plan first. Group by theme, one feature each:

| Pull request | Typical content |
|---|---|
| First polish | Validation, CORS, linter |
| Ready to run | Migrations, image, health check, logging |
| Tests | Handler and service tests, helpers |
| One for each feature | A thin slice through all layers |
| Later | Sign-in, limits, tracing |

About 400 changed lines is where a review starts to suffer. Split before that.

## 2. Branch

```bash
git status --short --branch
git fetch origin
git switch develop && git pull --ff-only      # or the project's main branch
git switch -c feat/<issue>-<short-name>
```

`CON-02-Git-Workflow` or `AGENTS.md` may name another pattern; follow it. Uncommitted work that isn't mine stays where it is: ask. One agent for each branch.

"Dubious ownership" on Windows: add **that one path** as a safe directory, never `*`.

## 3. Build it as a slice

Through every layer for one behaviour, then the next, instead of a whole layer at a time.

1. Write a test from an acceptance criterion and watch it fail.
2. Make it pass with the least code.
3. Clean up while it is green.

Then the cases around it: missing field, too long, not found, not allowed, the same request twice.

**For anything that stores data from outside:** normalise the key (trim, lower case, a leading `@`) in one place; store it with `INSERT … ON CONFLICT`, so a repeat is safe; decide which value wins, for example the earlier date with `LEAST(…)`; answer 201 for new and 200 for known, if the spec says so.

## 4. Verify

Everything the project has: format, lint, types, unit tests, build, integration tests against a **test** database, `git diff --check`. Then start it and call it: compare status **and** body, not only that it starts.

- Migrations run on the test database only.
- Look at a container's settings without showing them: `docker inspect … | sed 's/=.*/=<hidden>/'`.
- A password error from the host is no reason to weaken the database's sign-in. `go-backend`, `references/database-tests.md`, has a way around it.
- A test fails: show the output and stop. Panomete likes to look at it.

## 5. Read your own diff

Before anybody else does. Leftover debug lines, a secret, a file that doesn't belong, a comment that explains *what*. With code an agent wrote, look hard at the parts nobody asked for and at tests that can't fail.

## 6. Commit and open it

Commit when asked; push when asked. A Conventional Commit with the issue number. Then:

```bash
git push -u origin feat/<issue>-<short-name>
gh pr create --base develop --title "feat: …" --body-file pr.md
gh pr view --json url,baseRefName,headRefName,commits
gh pr checks
```

The text has: what changed and why, how it was checked **with real results**, what wasn't checked, and `Closes #<issue>`.

- `Closes` works by itself only when the pull request goes into the default branch. With `develop` in between, the issue stays open until a release, or is closed by hand.
- No checks configured? Write exactly that. Tests on this machine aren't CI.
- If the GitHub tools (MCP) are used instead of `gh`: they need owner and repository each time, and a branch they create exists only on GitHub until `git fetch`.

**Then stop.** Review is the auditor's, and merging is Panomete's word. Changes to sign-in, payments, migrations, personal data or infrastructure always need a person's review.

## 7. After the review

Check each finding against the code before changing something. Agree and fix it, or say why not. Reply with the commit that fixed it. The auditor closes its own findings.

## Writing an issue for later

```markdown
## Why
<one sentence>

## Done when
- [ ] <something that can be checked>

## Related
<spec section, or the pull request where it came up>
```
