---
name: construction-docs
description: "Use when writing AGENTS.md, a README, coding conventions, Git workflow, dependency or review rules for a project."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [agents-md, readme, conventions, git-workflow, dependencies, code-review, documentation, kit]
    related_skills: [spec-authoring, full-stack-repository-bootstrap, issue-to-pull-request, document-audit]
---

# Construction Documents

How this project is built, written from what is really there. Two situations:

| | Source |
|---|---|
| New project | The ADRs and `SDD-00`; rules agreed before the first feature |
| Existing code, documents missing or old | **The code.** If a document says 8999 and the code says 8080, the code wins, and the difference is reported |

**"Update the construction template"** can mean the general template or this project's document. If a project was named, it is almost always the project's. The templates are in `VAULTS_ROOT/document_template/25_Merge_Documents/software/`; ask before changing one.

## Which documents

| Document | From tier | Answers |
|---|---|---|
| `AGENTS.md` in the root | T1 | What is this, how do I run, test and change it |
| README | T1 | The same for people, shorter |
| `CON-01-Conventions` | T2 | Rules a linter **can't** enforce |
| `CON-02-Git-Workflow` | T2 | Branches, commits, merging |
| `CON-03-Build-and-Dependencies` | T2 | What may be added, how it is updated |
| `CON-04-Code-Review` | T4 | Who reviews what, and how |

`CON-05-Secure-Coding` is the auditor's, `CON-06-Environments-and-Config` the operator's. Below the tier, a line in `AGENTS.md` is enough. Something bought or self-hosted, such as Keycloak, needs a README and its settings, not coding rules.

Old projects with the folder `03_construction` (`031` to `036`) keep their layout. The table of old and new names is in `spec-authoring`, `references/old-spec-layout.md`.

## 1. Collect facts first

Run the build and the tests, and keep the output. Then read the manifest and lockfile, configuration, Dockerfile, CI file, the entry point, the tests, and `git log --oneline`.

Note for each: exact versions, ports, commands, number of tests, base images. **A command goes into a document only after it ran.** What wasn't run is marked so.

## 2. `AGENTS.md`

The first file every agent reads, so **under about 150 lines.** Details go to `docs/` with a link. In this order:

1. **Project:** one line, tier, where the documents start.
2. **Stack:** technology and version.
3. **Commands:** install, run, test, lint, build. Exact.
4. **Environment:** the names of the variables. Never a value.
5. **Rules for agents:** one owner for each file, follow `CON-01` and `CON-02`, decisions become ADRs, what must never be touched.
6. **Where things are.**
7. **Findings:** only for a small experiment.

Leave out what an agent sees by itself: a list of all files, how the language works, general advice. Each line should prevent a real mistake.

**Test:** somebody with only this file can start, test and change the project.

If another tool wants its own file, such as `CLAUDE.md`, let it point here. Two copies drift apart.

## 3. README

For a person who just arrived, running within five minutes: what it is and for whom, requirements, numbered steps with one command block each, settings with their reason, how to test, where the rest is. Links instead of copies for API and decisions.

## 4. The rules

- **CON-01:** what the linter can do belongs in the linter's config. Here: layers and who may call whom, naming of domain terms, error handling, what a test must look like. Good and bad examples from **this** code.
- **CON-02:** branch pattern, for example `feat/42-short-name`; Conventional Commits; how to merge; one agent for each branch; no force-push on shared branches.
- **CON-03:** when a new dependency is allowed (maintained, licence fits, not a few lines we could write), who agrees, how updates happen, what is deliberately **not** used and why. Versions are in the lockfile, not here.
- **CON-04:** the pull request is the record. The author never reviews their own. A person always reviews sign-in, payments, migrations, personal data and infrastructure. How severe a finding is, and which ones block.

**Every rule has a check:** a linter, a CI step or a question in the review. A rule nobody checks is a wish; remove it or build the check.

## 5. Several repositories

Each repository has its own set, so that it stands alone. Shared rules live in one place, and the others link to it. If they must be copied, say in the file which one is the original.

## 6. Before handing over

- No template text left: `[…]`, `TBD` without a name, invented dates.
- Every command ran, every link opens, versions match the lockfile.
- What the documents say is what CI enforces.
- Diagrams render: `references/mermaid-pitfalls.md`.
- No secret, no internal address in a public repository.
- The auditor reviews. I don't approve my own documents.
