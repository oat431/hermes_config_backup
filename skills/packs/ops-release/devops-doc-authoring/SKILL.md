---
name: devops-doc-authoring
description: "Use when writing a runbook, deployment plan or CI/CD doc, release notes, or a service note for the homelab."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [runbook, deployment-plan, cicd, documentation]
    related_skills: [release-readiness-audit, homelab-microservice-deployment]
---

# DevOps Document Authoring

Produce a complete `05_devops/` document suite by reading upstream project specs
and tailoring standard templates to the project's actual architecture.

## When to Use

- User has a project with existing spec docs (01_requirement, 02_design, 03_construction, 04_testing)
- User wants the DevOps phase documents created
- User asks to audit, assess, or improve an existing release/deployment checklist or DevOps document
- User asks whether a release checklist is ready for production, enterprise, or full-scale use
- Templates exist at a known template path

## Prerequisites

Before writing any document, read ALL of these upstream sources:

| Source Folder | Key Files to Read | What to Extract |
|--------------|-------------------|-----------------|
| `01_requirement/` | `011_business_objective.md` | Project name, ID, tech stack, stakeholders, KPIs |
| `02_design/` | `025_software_architecture_document.md` | Architecture style, deployment topology, ports, network, security model |
| `02_design/` | `029_architecture_overview.md` | Component map, port map, tech stack summary |
| `02_design/` | `022_API_specification.md` | Endpoints, rate limits, auth, CORS |
| `02_design/` | `023_database_schema_DDL.md` | Tables, extensions, triggers, migrations |
| `03_construction/` | `031_BE_README.md` + `031_FE_README.md` | Build commands, Docker setup, project structure |
| `03_construction/` | `032_BE_build_scripts.md` + `032_FE_build_scripts.md` | Makefile targets, Dockerfile stages, npm scripts |
| `03_construction/` | `033_BE_dependency_manifest.md` + `033_FE_dependency_manifest.md` | Key dependencies, versions, licenses |
| `03_construction/` | `034_SHARED_commit_messages_changelog.md` | Commit convention, scopes, changelog format |
| `04_testing/` | `041_test_plan.md` | Test levels, tools, environments, entry/exit criteria |

## Workflow

### Step 1: Context Gathering (Read-Heavy)

Read ALL upstream documents listed above. Do NOT write any DevOps doc until you've
read the full project context. This is the most important step — skipping it
produces generic, templated docs instead of tailored ones.

### Step 2: Extract Deployment-Relevant Facts

From the upstream docs, build a mental model of:

- **Components** — what runs where (containers, ports, networks)
- **Build toolchain** — Go/Node/etc., Makefile/npm, Dockerfile stages
- **Infrastructure** — Docker/K8s/serverless, managed services, shared networks
- **External integrations** — APIs, webhooks, OAuth tokens, third-party services
- **Security model** — auth mechanisms, secrets management, TLS
- **Database** — version, extensions, migration tool, backup strategy
- **Public access** — tunnels, load balancers, CDN, DNS

### Step 3: Read Templates

Read all template files from the template directory (e.g., `template/05_devops/`).
Understand the template structure, section order, and placeholder format.

### Step 4: Author Each Document

Produce all 4 DevOps documents, tailoring every section to the project's reality:

| # | Document | Template | Key Tailoring Points |
|---|----------|----------|---------------------|
| 051 | CI/CD Pipeline Configuration | `051_CICD_pipeline_configuration.md` | Workflow YAML matching actual build toolchain, correct service containers for tests, proper image registry, deploy steps matching actual infrastructure |
| 052 | Deployment Plan | `052_deployment_plan.md` | Actual deploy commands for the target infra, first-time bootstrap guide, rollback procedure using image tags, database migration strategy |
| 053 | Release Notes | `053_release_notes.md` | Planned features from user stories, conventional commit → section mapping matching the project's commit convention, release history table |
| 054 | Operations Manual / Runbook | `054_operations_manual_runbook.md` | Actual container names, ports, log commands, troubleshooting tables for the project's specific failure modes, database queries, quick reference card |

### Step 5: Verify

After writing, verify the folder structure:
```
05_devops/
├── 051_CICD_pipeline_configuration.md
├── 052_deployment_plan.md
├── 053_release_notes.md
└── 054_operations_manual_runbook.md
```

## Critical Rules

1. **Never generic.** Every command, port, container name, and URL must match the
   project's actual architecture. If the project uses Docker Compose on a homelab,
   don't write Kubernetes commands.

2. **Read before write.** The upstream docs (01–04) are the source of truth. If a
   detail isn't in the upstream docs, note it as TBD — don't invent it.

3. **Frontmatter must match convention.** Use the same YAML frontmatter structure
   as all other project docs (document_type, version, status, author, created,
   last_updated, project_name, project_id, classification, tags, standard_ref,
   parent_project).

4. **Cross-reference.** Every DevOps doc should link to relevant upstream docs
   and to sibling DevOps docs via `[[document_name]]` syntax.

5. **Pragmatic over aspirational.** For small projects (1 dev, homelab), don't
   write Kubernetes manifests or multi-environment promotion pipelines. Match
   the scale.

6. **Infrastructure = code.** Include actual Docker Compose, Nginx config,
   GitHub Actions YAML — not pseudocode or placeholders.

7. **Rollback always.** Every deployment doc must include a rollback procedure.
   Every CI/CD doc must preserve previous image tags.

## Pitfalls

| Pitfall | Why It Happens | Prevention |
|---------|---------------|------------|
| Generic CI/CD YAML that doesn't match build toolchain | Didn't read `032_build_scripts.md` | Always read build scripts first |
| Wrong ports or container names | Assumed defaults instead of reading architecture doc | Extract from `029_architecture_overview.md` port map |
| Missing `db-network` or shared infrastructure | Didn't check existing homelab setup | Read architecture deployment section carefully |
| Kubernetes commands for Docker Compose project | Template assumed K8s | Read architecture, then tailor — never blindly copy template |
| Secrets in committed YAML | Copied from template without redacting | Use `${{ secrets.* }}` in CI, `${VAR}` in Compose |
| No healthcheck in Docker Compose | Omitted for brevity | Always include healthcheck — it gates deploy verification |
| Runbook troubleshooting too generic | Didn't think about project-specific failure modes | Read API spec + architecture to identify actual failure scenarios |

## Output Convention

All documents go in `05_devops/` folder at the same level as the project's
other spec folders (01_requirement, 02_design, etc.). File naming follows
the `05N_document_name.md` pattern from the template directory.

## Support Files

- `references/homelab-ghcr-cicd-pattern.md` — Reusable CI/CD YAML patterns for
  homelab + GHCR + Docker Compose deployments (GitHub Actions workflow, Compose
  production file, Nginx proxy, rollback commands)
- `references/devops-doc-suite-structure.md` — What each of the 4 DevOps documents
  must include, who reads it, and how they cross-reference each other
- `references/service-note-template.md`: the shape of a homelab service note

Auditing an existing checklist instead of writing a document? Use `release-readiness-audit`.
