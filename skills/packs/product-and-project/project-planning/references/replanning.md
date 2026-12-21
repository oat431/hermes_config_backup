# Plans from proposals, and plans that changed

## From an infrastructure proposal to a phase

`operator` hands over notes with initiatives and decisions needed.

1. Read everything: each initiative, its priority, what it depends on, the effort.
2. Compare the proposal with what the service's documents and the real system say. A proposal may assume automatic deployment while the service needs a manual approval. Every mismatch becomes an action item with an owner.
3. Settle the open decisions one at a time, each with choices and a recommendation:
   - **Scope:** what is in this phase, what is out?
   - **Order:** must, should, could. Is the suggested order right, and why?
   - **Tools and policy:** which notification channel, automatic or manual deployment, how long to keep data?
4. Write `templates/phase-plan.md`. Each decision keeps its ID, the choice and the reason.
5. Documents that no longer fit the decision: ask their owner to change them. Don't edit them yourself.

## After the scope changed

A requirement change that replaces a feature or changes how the product works. First get it approved (`change-and-closure`).

**Change the existing plan.** A new file is only for a phase that is really new. Two plans that both look current are worse than one that is out of date.

1. Read the current requirements, criteria, design, test plan, risks, plan and tracker before editing.
2. Count again from the source: stories, points, active criteria, priorities, test coverage. Don't carry over old totals.
3. Update every part together: scope, out of scope, decisions, dependencies, milestones, repositories, operations tasks, release gates, definition of done, next-phase criteria, links.
4. Mark what is finished with: *superseded on [date], because [reason]*. Old endpoints, tables, providers and methods must not read as if they were still to be built.
5. More than one plan file in the folder? Add a short index: which one is active, its totals, which assumptions are gone.
6. Link each release gate to its real issue, and say which ones block production. A finished specification does not mean the provider check, the privacy approval or the tests are done.
7. Read it again from the top and check: version and date, totals, names, dependencies, gates, definition of done.

Then update the issues with `requirements-to-backlog`.
