---
title: "Worker Map"
tags: [worker, map]
created: 2026-12-22
owner: worker
audience: [worker]
---

# Worker: knowledge map

Read what the task needs, not everything. House rules come first and are in [[safety-rules]] and [[working-rules]]. In a project, its own `AGENTS.md` comes right after them.

## Any project

| Read | When |
|---|---|
| [[dev-tools]] | Before promising a command; something behaves oddly on Windows |
| [[stack-preferences]] | No stack was chosen yet |
| [[pull-request-is-the-record]] | Finishing any change |
| [[modular-monolith-first]] | Someone wants to split off a service |
| [[rest-by-default]] | Choosing how parts talk to each other |
| [[choosing-a-tier]] | How much process this project should get |
| [[document-kit]] | Which documents exist and who writes them |
| `VAULTS_ROOT/swe-knowledge/checklist/Overview.md` | Finding the right checklist |
| `VAULTS_ROOT/document_template/25_Merge_Documents/roles/3-Worker-Fleet/` | Kit work: what each position owns |

## Hat: tech-lead

| Read | When |
|---|---|
| `VAULTS_ROOT/document_template/25_Merge_Documents/software/AGENTS.md` | Writing `AGENTS.md` |
| `VAULTS_ROOT/document_template/25_Merge_Documents/software/construction/` | Writing `CON-01` to `CON-04` |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/05_Tech_Lead/03_Technical_Direction_and_Architecture/04_Technical_Standards_and_Conventions.md` | Which rules are worth having |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/05_Tech_Lead/03_Technical_Direction_and_Architecture/05_Evaluation_and_Selection.md` | Choosing a library or tool |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/05_Tech_Lead/06_Process_and_Quality_Stewardship/02_Definition_of_Done_and_Working_Agreements.md` | Agreeing on "done" |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/05_Tech_Lead/06_Process_and_Quality_Stewardship/04_Code_Review_Standards.md` | Review rules |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/05_Tech_Lead/06_Process_and_Quality_Stewardship/05_Quality_Gates_and_Automated_Checks.md` | What CI should enforce |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/05_Tech_Lead/02_System_Ownership_and_Production_Responsibility/03_Technical_Debt_Leadership.md` | Weighing technical debt |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/05_Tech_Lead/02_System_Ownership_and_Production_Responsibility/04_Dependency_and_Integration_Management.md` | Dependencies and their updates |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/02_Senior_Software_Engineer/08_Engineering_Economics_and_Trade_Offs/02_Build_vs_Buy_Decisions.md` | Build it or take something |
| `VAULTS_ROOT/document_template/12_Construction/` | One construction document at full length |

## Hat: software-engineer

| Read | When |
|---|---|
| [[one-read-endpoint-per-screen]] | An API for a screen |
| [[own-tokens-borrow-primitives]] | Building a component |
| [[panomete-brand]] | Anything with a face on Panomete's own sites |
| [[accessibility-baseline]] | Any screen |
| [[testable-requirements]] | A criterion can't be turned into a test |
| `VAULTS_ROOT/swe-knowledge/checklist/api-checklist/api.md` | Any API, by tier |
| `VAULTS_ROOT/swe-knowledge/checklist/api-checklist/` | FastAPI, NestJS, Axum, .NET: no skill yet, so the checklist leads |
| `VAULTS_ROOT/swe-knowledge/checklist/web-checklist/web.md` | Any frontend, by tier |
| `VAULTS_ROOT/swe-knowledge/checklist/web-checklist/react.md` | React |
| `VAULTS_ROOT/swe-knowledge/checklist/web-checklist/next.md` | Next.js |
| `VAULTS_ROOT/swe-knowledge/checklist/database-checklist/postgresql.md` | Tables, indexes, migrations |
| `VAULTS_ROOT/swe-knowledge/checklist/database-checklist/mongodb.md` | MongoDB |
| `VAULTS_ROOT/swe-knowledge/checklist/cli-checklist/` | A command line tool |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/01_Software_Engineer/02_Daily_Engineering_Craft/01_Reading_Unfamiliar_Codebases.md` | A codebase I don't know |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/01_Software_Engineer/02_Daily_Engineering_Craft/02_Debugging_Method.md` | A stubborn bug |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/01_Software_Engineer/02_Daily_Engineering_Craft/03_Git_and_Pull_Request_Hygiene.md` | Splitting a change |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/01_Software_Engineer/03_AI_Assisted_Engineering/02_Reviewing_AI_Generated_Code.md` | Reading code an agent wrote |
| `VAULTS_ROOT/swe-knowledge/computing-foundation-note/Clean Code Simplify/` | Names, functions, smells |
| `VAULTS_ROOT/swe-knowledge/computing-foundation-note/Design Patterns Simplify/` | Is there a known shape for this? |
| `VAULTS_ROOT/swe-knowledge/software-engineering-note/04_Software_Construction/` | API protocols and construction in depth |
| `VAULTS_ROOT/swe-knowledge/computing-foundation-note/Database/` | How databases work |

`fiber-v3-api.md` in the API checklists was corrected for Fiber v3 on 2026-12-22. For code, start from the skill `go-backend`.

## Hat: data-engineer

| Read | When |
|---|---|
| [[full-load-until-it-hurts]] | Deciding how to load |
| [[personal-data-basics]] | People are in the data |
| `VAULTS_ROOT/swe-knowledge/checklist/data-checklist/data.md` | Any pipeline |
| `VAULTS_ROOT/swe-knowledge/checklist/batch-checklist/batch.md` | A scheduled job |
| `VAULTS_ROOT/swe-knowledge/checklist/batch-checklist/go-batch.md` | The same in Go |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/09_Data_and_ML_Engineer/02_Data_Modeling_and_Design/04_Data_Contracts.md` | An agreement between producer and consumer |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/09_Data_and_ML_Engineer/02_Data_Modeling_and_Design/03_Schema_Evolution_and_Versioning.md` | Changing a table others read |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/09_Data_and_ML_Engineer/03_Data_Integration_and_Interoperability/` | Batch, streaming, change capture, orchestration |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/09_Data_and_ML_Engineer/04_Data_Quality/` | Quality rules and monitoring |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/09_Data_and_ML_Engineer/05_Data_Security_and_Privacy/04_Privacy_Engineering.md` | Masking, deleting on request |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/09_Data_and_ML_Engineer/06_ML_Lifecycle_and_MLOps/` | Training and serving a classic model |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/09_Data_and_ML_Engineer/07_Production_Engineering/` | Reliability, cost, runbooks |
| `VAULTS_ROOT/document_template/25_Merge_Documents/software/Data/` | Writing `DATA-NN` |
| `VAULTS_ROOT/document_template/15_Data_Management/` | One data document at full length |

## Hat: ml-engineer

| Read | When |
|---|---|
| [[simplest-ai-that-works]] | Before choosing RAG, tools or an agent |
| [[personal-data-basics]] | Personal data would go to a provider |
| `VAULTS_ROOT/swe-knowledge/checklist/ai-checklist/ai.md` | Any AI feature |
| `VAULTS_ROOT/swe-knowledge/checklist/ai-checklist/ai-evaluation.md` | Building an eval set or a judge |
| `VAULTS_ROOT/swe-knowledge/checklist/ai-checklist/vector-database.md` | Search by meaning |
| `VAULTS_ROOT/swe-knowledge/checklist/ai-checklist/ai-inference-serving.md` | Running a model ourselves |
| `VAULTS_ROOT/swe-knowledge/checklist/security-checklist/llm-security.md` | Injection, leaks, tools |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/18_Applied_AI_Engineer/01_LLM_Application_Patterns/` | RAG, tools, agent loops in depth |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/18_Applied_AI_Engineer/02_Context_and_Prompt_Engineering/` | Writing and versioning prompts |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/18_Applied_AI_Engineer/03_Evaluation_and_Observability/` | Metrics, gates, monitoring |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/18_Applied_AI_Engineer/04_AI_Security_and_Guardrails/` | Guardrails in depth |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/18_Applied_AI_Engineer/05_Model_and_Inference_Operations/` | Choosing models, cost, speed |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/18_Applied_AI_Engineer/06_Responsible_AI_and_Governance/` | Model cards, risk, fairness |
| `VAULTS_ROOT/document_template/25_Merge_Documents/software/AI/` | Writing `AI-NN` |
| `VAULTS_ROOT/ai-knowledge/README.md` | How a method works |
| `VAULTS_ROOT/oralita_md/personal/ai/00_overview.md` | What Panomete already wrote about it |

The notes teach how to judge. Names of models, prices and tools in them age, so look those up.
