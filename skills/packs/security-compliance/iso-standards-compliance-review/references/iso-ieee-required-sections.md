# What each standard expects

Summaries for orientation, not the text of the standards. Good for finding likely gaps, not for claiming compliance. Editions: `common-compliance-gaps.md`.

## Standards that describe documents

### 29148: requirements
An SRS usually has: **introduction** (purpose, scope, terms, references) · **the product** (surroundings, functions, users, limits, assumptions) · **requirements** (functions, interfaces, performance, data, design limits, quality) · **verification** · appendices.

Each requirement: an ID, a reason, a source, a priority, and a way to check it. Good ones are necessary, clear, complete, feasible, verifiable, and traceable.

### 828: configuration management
Who decides, and five activities: **identify** (items, naming, baselines) · **control** (change requests, CCB) · **record status** · **audit** · **release and deliver**. Plus schedule, tools and upkeep of the plan.

### 29119-3: test documents
Test plan: what is tested and what isn't, with reasons · risks · approach and levels · entry and exit · **when to stop and resume** · deliverables · environment and data · people and training · schedule · approval.
Around it: test cases and procedures, log, incident reports, completion report.

### 1012: verification and validation
**Integrity level** per part (4 highest, 1 lowest), which decides the tasks · organisation and **independence** (technical, managerial, financial; expected in full at level 4) · tasks per phase, from concept to retirement · how deviations are handled · reports. The four-level scheme is an example, and another can be mapped onto it.

### 730: quality assurance
No fixed outline since 2014. Look for: independence from development · checks on the **process** and on the **product** · deviations and who they go to · standards and measures · suppliers · records · training.

## Processes

| Standard | Look for |
|---|---|
| **12207** software, **15288** systems | Agreement, organisation, technical management and technical processes. Map activities to processes; don't ask for sections |
| **14764** maintenance | Preparing, analysing problems, changing, accepting, migrating, retiring. Correcting, adapting, improving, preventing |

## Concepts

**42010 architecture.** Stakeholders and concerns → viewpoints → views and models, plus how the views fit together, and the reasons for decisions. The 4+1 model isn't required.

**25010 quality, 2023.** Nine characteristics: functional suitability, performance efficiency, compatibility, interaction capability (was usability), reliability, security, maintainability, flexibility (was portability), **safety** (new). Quality in use moved to ISO/IEC 25019.

## Requirements that can be certified

| Standard | Look for |
|---|---|
| **27001** information security | Clauses 4 to 10: context, leadership, planning, support, operation, evaluation, improvement. Annex A 2022: organisational 37, people 8, physical 14, technological 34. A statement of which apply, and why |
| **20000-1** services | Service levels, incidents, problems, changes, releases, configuration, continuity, capacity |
| **22301** continuity | Impact analysis, strategy, plans, exercises. A recovery plan is only one part |

## Guidance

**31000 risk.** Communicate · set scope and criteria · identify, analyse, evaluate · treat · monitor · record. A risk register covers the middle.

**21502 projects.** Practices for steering and managing projects. It isn't built on five process groups; that's PMBOK's older model.

## Safety, for T7

IEC 61508 (SIL 1 to 4), ISO 26262 (ASIL A to D), DO-178C (levels E to A). They grade by how bad a failure would be. The comparison is in `VAULTS_ROOT/swe-knowledge/software-engineering-note/12_Software_Quality/06_Dependability_and_Safety.md`.
