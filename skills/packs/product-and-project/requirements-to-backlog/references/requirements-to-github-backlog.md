# From stories to issues: details

## Before you start

- [ ] Story IDs, points, priority and goal, from the spec
- [ ] Criteria in their current wording, including later decisions
- [ ] The plan: cycles, dependencies, work that isn't a story
- [ ] README and folder layout of every repository
- [ ] Existing issues, labels, milestones, default branch
- [ ] Repository names confirmed with Panomete

## Who owns what

| Work | Repository |
|---|---|
| API, database, migrations, jobs | Backend |
| Integration with an outside tool | Backend, or its own repository |
| Public API used by the interface | Backend |
| Pages, components, loading, empty and error states | Frontend |
| Pipeline, tunnel, keys | Operations issue or the plan |

A milestone exists only where there is work for it. The backend may have cycles 1 to 3 while the frontend has only cycle 3.

## Labels

| Group | Names |
|---|---|
| Kind | `user-story`, `bug`, `change-request`, `integration` |
| Priority | `priority:must`, `priority:should`, `priority:could` |
| Feature | `feature:F-03` |
| Repository area, if shared | `repo:backend`, `repo:frontend` |

A cycle is a milestone, so it needs no label. Reuse a repository's own names if it has them.

## Issue body

```markdown
## Story

As a [role], I want [capability], so that [benefit].

| | |
|---|---|
| Story | US-03.2 |
| Feature | F-03 [name] |
| Goal | [from the brief] |
| Priority | [must / should / could] |
| Points | [n] |
| Repository | [owner/name] |

## Acceptance criteria

- [ ] **AC-03.2.1** [wording from the spec]
- [ ] **AC-03.2.2** [wording from the spec]

## Notes for building

- [constraints, links to the design]

## Depends on

- [URL of the provider's issue, or "nothing"]

## Source

- `docs/software/SRS/SRS-03-[Name].md`, version [x.y]
```

Older projects use `US-031` and `AC-031a`. Keep the project's own style; never renumber a live backlog.

## Commands

Reading changes nothing:

```bash
gh issue list --repo OWNER/REPO --state all --limit 500 --json number,title,state,labels,milestone,url
gh label list --repo OWNER/REPO --limit 200
gh api "repos/OWNER/REPO/milestones?state=all&per_page=100"
```

`--limit` matters: the default is 30, and a duplicate check on 30 of 80 issues finds nothing wrong. Search in GitHub can lag a few minutes behind, so compare against the full list instead.

Writing, after the yes:

```bash
gh label create "priority:must" --repo OWNER/REPO --color B60205 --description "Release is pointless without it"
gh api repos/OWNER/REPO/milestones -f title="Cycle 1: sign-in" -f due_on="2027-01-31T00:00:00Z"
gh issue create --repo OWNER/REPO --title "US-03.2: Show the paginated list" --body-file body-US-03.2.md --label user-story --label "priority:must" --milestone "Cycle 1: sign-in"
gh issue edit 41 --repo OWNER/REPO --body-file body-US-03.2.md
gh issue close 17 --repo OWNER/REPO --reason "not planned" --comment "Superseded by US-05.1: [reason]"
```

`gh` has no `milestone` command; use `gh api` as shown. Labels and the milestone must exist before the issue that uses them.

## Reading back

For every issue written: title, state, labels, milestone, body and URL. Then across repositories: each story ID exactly once, milestone counts as planned, dependency links open. Fix what failed before reporting. Check each repository on its own; one may have succeeded while the other did not.
