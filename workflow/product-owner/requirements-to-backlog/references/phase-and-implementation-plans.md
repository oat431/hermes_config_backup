# Phase and implementation plans

*Moved on 2026-12-21, word for word, from the v1 skill `po-requirements-elicitation`. Paths under `F:\projects\project_spec` are from before that folder was removed.*

### Phase 3: Phase Planning (from DevOps/Infra Proposals)

When the user hands you a DevOps/infra proposal (e.g., "Phase 2 planning" meeting minutes with initiatives and decision IDs):

1. **Read the proposal meeting minutes.** Understand every initiative, its priority, dependencies, and effort estimate. Note all "Decisions Needed from PO" items (usually tagged DEC-XXX).
2. **Review existing service docs.** Read the `05_devops/` and `03_construction/` folders of affected services to understand current state. Check for inconsistencies between what the proposal assumes and what the docs say (e.g., proposal assumes auto-deploy but docs show manual approval needed).
3. **Grill on decisions.** Use `clarify()` to resolve each DEC-XXX. Unlike requirements elicitation (which asks "what are we building?"), phase planning grilling asks:
   - **Scope** — which initiatives are in/out of this phase?
   - **Priority** — what order? What's must-have vs nice-to-have?
   - **Tooling choices** — notification channel? Deploy trigger (auto vs manual)? Retention policy?
   - **Sequencing rationale** — does the user agree with the proposed dependency order?
4. **Write the phase plan.** Produce a plan document in `plan/phaseN-<name>.md`. Include:
   - Phase objective (1-2 sentences)
   - Scope table (initiative, name, priority, depends on)
   - PO decisions table (DEC-XXX → choice → rationale)
   - Execution order with Mermaid flowchart dependency diagram
   - Sprint allocation (which initiatives in which sprint)
   - Initiative details (deliverables, ports/domains, configs)
   - Action items table (ID, action, owner, priority, depends on)
   - Definition of Done checklist
   - Transition criteria to next phase
5. **Flag doc inconsistencies.** If existing service docs contradict the approved decisions (e.g., CI/CD docs show auto-deploy but PO chose manual), create action items for the relevant persona to update them.
6. **Write construction overview if needed.** If the platform doesn't yet have a platform-level `03_construction/031_README_developer_guide.md`, create one. It should tie together per-service construction docs with: monorepo structure, dev workflow, build profiles, tech stack summary, shared resources, and coding standards. Use `treeView-beta` Mermaid for service inventories.

### Phase 5: Implementation Plan Creation

When requirements, design, and QA are complete and the user asks for an implementation plan:

1. **Read all spec documents.** Understand the full scope: user stories, ACs, API spec, DB schema, architecture decisions.
2. **Ask about repos.** Use `clarify()` to confirm: How many repos? What goes in each? What are the names?
3. **Define branch strategy.** Propose a Gitflow-style approach:
   - `main` — production-ready
   - `develop` — integration branch
   - `feat/sprint-{N}-{description}` — feature branches per sprint
4. **Break down sprints into tasks.** Each user story → concrete implementation tasks with estimates, owner, and dependencies.
5. **Include DevOps tasks.** Docker Compose, tunnel config, database setup, monitoring.
6. **Write the plan.** Produce in `external_plan/` (external projects) or `plan/` (platform projects). Include:
   - Phase objective
   - Scope table (epics, stories, points, priority)
   - Sprint breakdown (tasks, owners, estimates, dependencies)
   - Repository & branch strategy (repos, branch naming, PR workflow, commit convention)
   - DevOps tasks
   - Dependency diagram (Mermaid flowchart)
   - Risk register
   - Definition of Done checklist
   - Transition criteria to next phase
7. **Offer GitHub issues/milestones.** When repos are ready, offer to create:
   - Milestones (one per sprint)
   - Issues (one per user story, with labels, story points, ACs in body)
   - Labels (epic, priority 🔴🟡🟢, sprint)

### Plan Revision After a Scope Pivot

When an approved requirements change replaces a feature or changes the product model, revise the existing phase plan in place unless the work is genuinely a new phase. Do not leave the old plan as the apparent source of truth and do not create a duplicate plan merely because the scope changed.

1. Read the current requirements, acceptance criteria, API/DDL/architecture contracts, QA baseline, risk register, existing phase plan, and current GitHub backlog before editing.
2. Recompute story count, story points, active AC count, priority split, and test-case coverage from the source documents; do not hand-copy stale totals.
3. Update the plan's scope table, out-of-scope list, decision table, dependency flow, sprint tasks, repositories, branch strategy, DevOps tasks, release gates, Definition of Done, transition criteria, and document references together.
4. Label historical work explicitly as superseded/retained for evidence. Do not leave old endpoints, tables, providers, schedulers, or matching algorithms described as active implementation requirements.
5. Add a plan index/README when the external plan directory lacks one. The index should identify the active plan, baseline totals, and superseded planning assumptions.
6. Link release gates to actual issue URLs and identify which gates block production. A specification can be complete while implementation, provider verification, privacy approval, and real test execution remain pending.
7. Re-read the rewritten plan and run a scripted consistency check before reporting completion: version/date, active totals, endpoint names, current dependencies, release gates, DoD, and Phase 2 transition criteria.

## GitHub Issues & Milestones (PO Backlog Management)

When the user has a GitHub repo ready and wants to create issues:

1. **Confirm repo URL.** Ask for `owner/repo` or full URL.
2. **Create milestones first.** One per sprint: "Sprint 1 — Foundation + Subscribers", "Sprint 2 — Points Engine", "Sprint 3 — Scoreboard".
3. **Create labels.** Epic labels (e-01-register, e-02-bot, etc.), priority labels (🔴 must-have, 🟡 should-have, 🟢 could-have), sprint labels (sprint-1, sprint-2, sprint-3).
4. **Create issues.** One per user story. Each issue body includes:
   - Story format: "As a…I want…so that…"
   - Acceptance criteria (from 013)
   - Story points
   - Link to business objective
   - Sprint assignment
5. **Use `gh` CLI.** `gh issue create`, `gh label create`, `gh milestone create`.

## Multi-Repository Backlog Creation

When approved user stories are ready to be created as GitHub issues across multiple repositories, use an explicit ownership map before touching GitHub:

### Rich Markdown and Partial-Batch Safety

For issue bodies containing multiline Markdown, emoji, backticks, Unicode, tables, or shell-sensitive characters, write the body to a temporary file and use `gh issue edit/create --body-file`; do not rely on inline `--body` quoting. Execute metadata updates in small batches, inspect exit codes individually, and re-read every affected issue afterward because a batch can partially succeed. Correct failed issues before reporting completion. Preserve stable story IDs and verify title, body, labels, milestone, state, and cross-repository dependency URLs remotely.

1. **Inspect first.** Read the requirements, acceptance criteria, phase plan, and each repository README. Query each repo's existing issues, labels, milestones, default branch, and root layout. Do not assume the repositories are empty or that the local plan still matches the scaffold.
2. **Map stories to repositories.** Put backend/API/database/scheduler/streamer.bot integration stories in the backend repo; put public UI/page stories in the frontend repo. A story belongs in one repo only. For cross-repo work, create the provider/API issue first and add its actual URL to the consumer issue.
3. **Scope milestones to ownership.** Create sprint milestones only in repositories that contain work for that sprint. It is valid for the frontend repo to have only Sprint 3 while the backend repo has Sprints 1–3.
4. **Create metadata idempotently.** Preserve GitHub's default labels. Create only missing custom labels for story type, epic, priority, sprint, repository area, and integrations. On rerun, detect existing milestones/issues by exact stable story ID in the title instead of creating duplicates.
5. **Make issue bodies implementation-ready.** Each story issue includes the `As a / I want / So that` statement, story ID, objective, epic, priority, points, sprint, every AC as a checkbox, implementation notes, source-document paths, and cross-repo dependency links where applicable. Keep DevOps/security tasks separate unless they are explicitly approved as user stories.
6. **Verify remote side effects.** Read GitHub back after creation and verify issue count, story-ID mapping, labels, milestone assignment, cross-repository URLs, and duplicate absence. Report issue URLs/numbers and milestone totals, not only a success claim.

The reusable checklist and Deerngo repo-split example are in `references/requirements-to-github-backlog.md`.

## Pitfalls

- **Blindly trusting proposal docs.** When processing a DevOps/infra proposal, cross-check the proposed approach against existing service docs (especially `05_devops/051_CICD_pipeline_configuration.md`). The proposal may assume auto-deploy while existing docs show a different model. Flag inconsistencies as action items.
- **Forgetting the plan/ directory.** Phase plans go in `F:\projects\project_spec\plan\`, NOT in `spec/`. The `plan/` directory is for milestone/phase-level planning documents that span multiple services.
- **Phase plan without Definition of Done.** Every phase plan MUST have a checklist-based DoD and transition criteria to the next phase. Without these, "done" is ambiguous.
- **Implementation plans without repo/branch strategy.** When creating an implementation plan for Dev, ALWAYS include: (1) repository names and what goes in each, (2) branch strategy (main/develop/feature branches), (3) branch naming convention, (4) PR workflow (squash merge to develop), (5) commit message convention. Devs need this before they start — asking later wastes a sprint.
- **Assuming repo count.** When the user mentions repos, ALWAYS use `clarify()` to confirm the exact count and names before writing the implementation plan. Users may say "3 repos" then correct to "2 repos" — writing first wastes effort.
