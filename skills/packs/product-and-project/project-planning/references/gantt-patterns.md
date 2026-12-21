# Gantt charts in Mermaid

Use one when dates and overlaps matter to somebody. For order alone, a list or a flowchart is easier to read. The blank document is `Gantt-Chart-Schedule.md` in the document library, folder `06_Project_Management_Executing_and_MC`.

## Syntax

| Write | Meaning |
|---|---|
| `Name :a1, 2027-01-04, 10d` | Task with an ID, a start and a length |
| `Name :a2, after a1, 5d` | Starts when `a1` ends |
| `Name :crit, a3, after a2, 3d` | On the critical path |
| `Name :milestone, m1, after a3, 0d` | A point in time |
| `Name :milestone, crit, m2, after a3, 0d` | A decision point that everything waits for |
| `Name :done, …` and `Name :active, …` | Progress |
| `axisFormat %d %b %Y`, `tickInterval 1week` | Date labels and grid |
| `excludes weekends` | Lengths count working days only |

Give every task an ID, or nothing can follow it. Don't put a colon or a `#` in a task name.

```mermaid
gantt
    title Release 1
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    tickInterval 1week

    section Foundation
    Sign-in                :crit, a1, 2027-01-04, 10d
    Empty list visible     :milestone, m1, after a1, 0d

    section Core
    Add and edit           :crit, b1, after a1, 10d
    Import                 :b2, after a1, 6d

    section Release
    Test and fix           :crit, c1, after b1, 5d
    Go live                :milestone, crit, m2, after c1, 0d
```

## Seven views

One or two are normally enough. Pick by reader.

| View | For | Shape |
|---|---|---|
| Full project | Whoever runs it | All tasks, dependencies, milestones, critical path |
| Phases | Sponsor, client | One bar per phase, nothing else |
| Cycle | The team | Plan 1 day, build 8, review 1 |
| People | Spotting overload | One section per role, share of time in the name, such as `Lead 50pct` |
| Milestones | Decision makers | Only milestones, `crit` on the real decisions |
| Critical path | "What must not slip?" | `crit` tasks, with the rest in its own section |
| Readiness | Rollout to people | Sections for people, process and technology: training, documents, dry runs |

## Exporting

GitHub, GitLab and Obsidian draw Mermaid themselves; VS Code and Confluence need an extension. For a file, with the Mermaid CLI installed (`@mermaid-js/mermaid-cli`, ask before installing):

```bash
mmdc -i schedule.mmd -o schedule.png
```

The ending decides the format: `.png`, `.svg` or `.pdf`.

## Pitfalls

- Twenty bars nobody can read. Split by phase.
- Real-looking dates in a template. Mermaid needs dates to draw, so label them as examples.
- A chart and a table with different dates. Pick one as the source and say so.
