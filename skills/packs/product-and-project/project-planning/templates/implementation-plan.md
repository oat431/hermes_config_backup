# Implementation plan: phase [N], [Project]

> **Version:** [0.1] · **Status:** [Draft | Approved] · **Updated:** [YYYY-MM-DD]
> Who builds what, in which cycle. Status lives in the tracker: [URL]

## 1. Objective

[What this phase delivers.] **Success:** [measurable result, from `B1`]

## 2. Scope

Counted from the specs on [date].

| Feature | Stories | Points | Priority |
|---|---|---|---|
| F-01 [name] | US-01.1, US-01.2 | [n] | [must / should / could] |

**Not in this phase:** [items]

## 3. Cycles

### Cycle 1: [focus]

| # | Task | Owner | Story | Depends on | Estimate |
|---|---|---|---|---|---|
| 1.1 | [task] | [owner] | US-01.1 | none | [range] |
| 1.2 | [task] | [owner] | US-01.2 | 1.1 | [range] |

**At the end you can:** [something to see or use]

## 4. Repositories

Confirmed with Panomete on [date].

| Repository | Holds | Language | Port |
|---|---|---|---|
| [name] | [what] | [language] | [port] |

Branches, commits and pull requests: `CON-02-Git-Workflow`. [Exists / to be written by the tech lead before cycle 1]

## 5. Operations work

| # | Task | Cycle | Details |
|---|---|---|---|
| O-01 | [environment, database, pipeline, monitoring, backup] | 1 | [details] |

## 6. Dependencies

```mermaid
flowchart LR
    subgraph C1["Cycle 1"]
        T11["1.1"] --> T12["1.2"]
    end
    subgraph C2["Cycle 2"]
        T21["2.1"]
    end
    T12 --> T21
```

## 7. Risks

| ID | Because of … may happen … which would … | Probability | Impact | Response | Owner |
|---|---|---|---|---|---|
| R-01 | [risk] | [H/M/L] | [H/M/L] | [action] | [owner] |

## 8. Release gates

| Gate | Issue | Blocks production? |
|---|---|---|
| [provider check, privacy approval, test run] | [URL] | [yes / no] |

## 9. Definition of done

- [ ] [criterion]

## 10. Before phase [N+1]

1. [condition]

## 11. Actions

| ID | Action | Owner | Cycle | Status |
|---|---|---|---|---|
| PLAN-001 | [action] | [owner] | 1 | [open] |
