---
name: full-stack-repository-bootstrap
description: "Use when starting a new repository or monorepo: scaffold, ports, Docker, lockfiles, main and develop. Setup only."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [bootstrap, scaffold, monorepo, repository, docker, git, setup]
    related_skills: [construction-docs, issue-to-pull-request, go-backend, react-vite-spa, spring-boot-service, spec-authoring]
---

# Repository Bootstrap

Make the empty house: it builds, tests, runs in a container, and has nothing of the product in it yet. Features come later, issue by issue.

**Allowed:** a health check, planned routes that answer `501 NOT_IMPLEMENTED`, the first migration if the plan has one, an honest "being set up" page. **Not allowed:** business rules, made-up answers, a client for an API that isn't there.

## 1. Read before creating

| Question | The answer is in |
|---|---|
| Ports | The port registry; ask the operator if it isn't clear. A port that looks standard may be taken |
| Where it will run | The operator's facts, not an old plan |
| Paths and payloads | The API spec |
| Tables, extensions | The data model |
| Framework, layers | The ADRs and `SDD-00` |
| Colours, components | The style guide |

Spec and reality disagree? Stop and name the conflict. It goes to the designer or the operator; a guess would become architecture.

## 2. Look at the folder

Is it empty, a scaffold, or real work? Is there a `.git` with commits, branches, a remote? Which lockfile? Which files did a person write?

**Never delete a generated app, remove `.git` or start over without looking first.** Adapt what is there. On Windows a search tool can return nothing for a folder that exists; check with `ls`. The filesystem MCP server can't create nested folders in one call; `mkdir -p` can.

## 3. One repository or several

| | One | Several |
|---|---|---|
| Good for | One product, one person or team | Different owners, release times or access |
| Rule | Each part stands alone: own README, dependencies, `.env.example` | Each has its own full set |

Layout and wiring of a Go and React monorepo: `references/monorepo-go-react.md`.

## 4. The smallest scaffold that proves itself

- **Go:** `go-backend`. **React:** `react-vite-spa`. **Java:** `spring-boot-service`. Follow their layout from the first file.
- **Next.js:** keep the generated App Router structure. Set the port in the scripts, `output: "standalone"`, metadata, the theme, and a type check script.
- Configuration comes from the environment, with harmless defaults for local work. Secrets have no default.
- A test for the configuration and one for the health route. They prove that the test setup works.
- `.gitignore`, `.gitattributes` with `* text=auto eol=lf`, `.env.example`, README, and `AGENTS.md` (`construction-docs`).
- A `Makefile` for Go; scripts in `package.json` elsewhere.

**Lockfile:** after changing dependencies, one normal install, commit the lockfile, then a frozen install has to pass. If the frozen one fails, the lockfile is out of date. For Go: `go mod tidy` after the imports exist.

## 5. Container

- `.dockerignore` **before** the first build. Without it `node_modules` and `.next` travel along; one build sent 451 MB, and under 1 KB afterwards.
- Two stages, a user that isn't root, a health check.
- For Next.js, copy `.next/standalone`, `.next/static` and `public`.
- An external network in the compose file belongs to the server. Check the file with `docker compose config`; that works without the network. Don't create it here.
- The browser can't use container names. Give it an address it can reach, or leave the API out for now.

## 6. Git

```bash
git init -b main
git status --short        # read the list: no .env, no build output
git add .
git commit -m "chore(setup): scaffold <repository>"
git branch develop
```

Both branches point at the same commit. If there is history already, only add commits, and never move an existing `develop` by force.

**No remote, no push, no repository on GitHub** until Panomete asks. Then it is a step of its own.

## 7. Prove it

Run it, for each part, and keep the output:

1. Format, lint, type check, tests, build.
2. `docker compose config`, then build the image.
3. Start it on a free port: health answers 200, a planned route answers 501 with the agreed body, a web page contains a text you know.
4. **Stop and remove** what was started for the test.
5. `git status --short --branch`, `git diff --check`, `git log --oneline --decorate -3`: clean, and both branches where they should be.

## 8. Hand over

Paths, what was made, the ports and where they come from, commands with their real results, branch and commit, whether a remote exists. Then the next step: the manager's `requirements-to-backlog` for the issues, and `issue-to-pull-request` for each.

Don't claim a push, a migration on a real database or a deployment that didn't happen.
