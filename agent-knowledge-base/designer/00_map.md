---
title: "Designer Map"
tags: [designer, map]
created: 2026-12-21
owner: designer
audience: [designer]
---

# Designer: knowledge map

Read what the task needs, not everything. House rules come first and are in [[safety-rules]] and [[working-rules]].

## Any project

| Read | When |
|---|---|
| [[document-kit]] | Before writing or reading a spec: which layout, which tier |
| `VAULTS_ROOT/document_template/25_Merge_Documents/roles/2-Designer-Fleet/` | Kit work: what each position owns |
| [[homelab]] | The product will run on Panomete's server |

## Hat: business-analyst

| Read | When |
|---|---|
| [[testable-requirements]] | Before writing or reviewing any requirement |
| `VAULTS_ROOT/swe-knowledge/software-engineering-note/01_Software_Requirements/03_Requirements_Elicitation.md` | Choosing how to find out: interview, workshop, watching, documents |
| `VAULTS_ROOT/swe-knowledge/software-engineering-note/01_Software_Requirements/08_Prioritization_Validation_and_Reuse.md` | Ranking, checking with the people who asked |
| `VAULTS_ROOT/swe-knowledge/software-engineering-note/01_Software_Requirements/13_ATDD_BDD_and_Acceptance.md` | Turning criteria into examples |
| `VAULTS_ROOT/swe-knowledge/software-engineering-note/01_Software_Requirements/04_Use_Cases_and_Business_Rules.md` | Rules that hold across features |
| `VAULTS_ROOT/document_template/04_Requirements_Engineering/` | One document type at full length |
| `VAULTS_ROOT/swe-knowledge/body-of-knowledge/BABOK/08_Techniques_Catalog.md` | The formal name for a technique |

## Hat: software-architect

| Read | When |
|---|---|
| [[quality-scenarios]] | Turning "fast" and "reliable" into something to design for |
| [[stack-preferences]] | Asked "which framework?" with nothing chosen yet |
| [[modular-monolith-first]], [[rest-by-default]], [[one-read-endpoint-per-screen]] | Before proposing services, GraphQL, or a combined endpoint |
| `VAULTS_ROOT/oralita_md/home-lab/home-lab-apps.md` | **Service and port registry.** What already runs |
| `VAULTS_ROOT/oralita_md/home-lab/essential_component/port-convention.md` | Reserving a port |
| `VAULTS_ROOT/swe-knowledge/checklist/api-checklist/api.md` | Checking an API contract |
| `VAULTS_ROOT/swe-knowledge/checklist/database-checklist/` | Checking a data model for one database |
| `VAULTS_ROOT/swe-knowledge/checklist/microservice-checklist/` | What services really cost |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/06_Software_Architect/03_Architecture_Description_and_Views/` | Which view to draw, how to write an ADR |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/06_Software_Architect/04_Architecture_Evaluation_and_Trade_Offs/` | Evaluating a design, comparing options |
| `VAULTS_ROOT/swe-knowledge/software-engineering-note/02_Software_Architecture/06_Tactics_and_Patterns.md` | Picking a tactic for a quality target |

## Hat: ux-designer

| Read | When |
|---|---|
| [[ux-laws]] | Drawing or judging a screen |
| [[accessibility-baseline]] | Every screen, from the first wireframe |
| [[own-tokens-borrow-primitives]] | Choosing a component library |
| [[design-tools]] | Opening the design file or the component library |
| [[panomete-brand]] | Anything published under Panomete's name |
| `VAULTS_ROOT/swe-knowledge/software-engineering-note/03_Software_Design/Human Computer Interaction/30 User Research Methods.md` | Planning interviews or observation |
| `VAULTS_ROOT/swe-knowledge/software-engineering-note/03_Software_Design/Human Computer Interaction/33 Usability Testing and AB Testing.md` | Planning a test |
| `VAULTS_ROOT/swe-knowledge/checklist/web-checklist/web.md` | Comparing a built page with the design |
| `VAULTS_ROOT/document_template/11_UX_UI_Design/` | One document type at full length |
