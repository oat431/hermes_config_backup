---
name: requirements-to-backlog
description: "Use when creating or updating GitHub issues, labels and milestones from user stories, or cleaning up a backlog."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [backlog, github, issues, milestones, user-stories]
    related_skills: [requirements-elicitation, spec-authoring, project-planning, change-and-closure]
---


# Requirements to Backlog

Turn approved stories into GitHub issues that someone can build from, with no duplicates and no out-of-date promises. The spec stays the source; an issue is a working copy that links back to it.

## When to use

- Stories are approved and work should start
- A requirement changed and the issues must follow
- The backlog is messy: duplicates, dead stories, missing criteria

**Not for:** writing the stories (`requirements-elicitation`, `spec-authoring`) or choosing the order (`product-prioritization`). A story that isn't approved doesn't become an issue.

**Ask before writing to GitHub.** Show first: how many issues will be created, changed and closed, in which repositories. One yes covers that list, nothing more.

## Workflow

1. **Read** the current specs, the plan, the design and each repository's README. In the kit: `SRS-NN`, `B2`, `SDD-NN`.
2. **Look at GitHub.** Existing issues (open **and** closed), labels, milestones, default branch, folder layout. Don't assume a repository is empty.
3. **Give each story one owning repository.** API, database, jobs and integrations go to the backend; pages and components to the frontend.
4. **Match by story ID.** New, changed, unchanged or superseded.
5. **Show the list and get a yes.**
6. **Milestones** only where a repository has work in that cycle. **Labels:** add what's missing, keep GitHub's own.
7. **Create the provider's issue first,** then the consumer's, with the real URL of the first one in it.
8. **Write each body to a file** and use `--body-file`. Inline text breaks on backticks, tables, emoji and Thai.
9. **Small batches.** Check every exit code. A batch can half succeed.
10. **Read everything back** from GitHub and compare. Then report numbers and links: created, changed, closed, failed.

Commands, labels and the issue body: `references/requirements-to-github-backlog.md`.

## Never twice

- The story ID is in the title: `US-03.2: Show the paginated list`. Look through open and closed issues for it before creating. Check existing labels and milestones by name in the same way.
- Still active? Edit the issue. A new version of the spec isn't a reason for a new issue.
- Superseded? Write what replaced it and why, then close as *not planned*. Don't delete.
- Run it twice and the second run should change nothing.

## Beyond stories

| Need | Do |
|---|---|
| A provider's payload, sign-in or retry behaviour isn't proven | Its own issue, as a gate that blocks the story |
| People must correct data by hand | Its own issue for the procedure |
| Pipeline, environment, key rotation | A separate operations issue or the plan. Not hidden in a story |
| A bug | Label `bug` and its severity, not a story |
| A change request | Label `change-request`; decided in `change-and-closure` first |

## What never goes into an issue

Keys, tokens, webhook secrets, connection strings, full provider payloads, names of real people. Name the variable, not the value. Public repositories are read by strangers, and editing an issue keeps its history.

## Checks

- [ ] Number of active stories equals the spec's
- [ ] Each active story has exactly one issue, in one repository
- [ ] Every active criterion is a checkbox, worded as in the spec
- [ ] Superseded stories aren't open
- [ ] Labels and milestones match the plan
- [ ] Consumer issues link to the provider's real URL
- [ ] Everything was read back after writing

## Pitfalls

- **Saying "done" when one of twenty failed.** Report each result.
- **Old closed issues with old rules,** read by a developer as current. Put the superseded note at the top.
- **The frontend issue before its API exists.** It gets built against a guess.
- **An issue as proof.** It says work is planned, not built or tested.
- **Two sources of truth.** If the criteria change, change the spec first, then the issue.
