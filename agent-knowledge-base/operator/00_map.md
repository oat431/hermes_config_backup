---
title: "Operator Map"
tags: [operator, map]
created: 2026-12-21
owner: operator
audience: [operator]
---

# Operator: knowledge map

Read what the task needs, not everything. House rules come first and are in [[safety-rules]] and [[working-rules]].

## Every homelab session

1. [[homelab]]: what the server is, and where the live registry and audits are
2. The newest audit it points to. That is the current state; this folder is not

## Hat: site-reliability-engineer

| Read | When |
|---|---|
| [[dns-ownership]] | Any DNS problem, or a change to DNS, Tailscale or containers |
| [[backups]] | Anything about backup, restore or data loss |
| [[adguard-as-lan-dns]], [[tailscale-for-private-access]] | Before changing how the network is built |
| [[note-formats]] | Writing the audit or the fix note |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/07_SRE_and_Platform_Engineer/03_Incident_Response/` | Incident process, postmortems |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/07_SRE_and_Platform_Engineer/02_Observability/` | Dashboards, alerts |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/07_SRE_and_Platform_Engineer/01_Service_Objectives/` | SLIs, SLOs, error budgets (team systems) |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/07_SRE_and_Platform_Engineer/05_Capacity_and_Resilience/` | Capacity, disaster recovery |
| `VAULTS_ROOT/oralita_md/home-lab/audit/server/` | Past incidents and audits |

## Hat: devops-engineer

| Read | When |
|---|---|
| [[container-lifecycle]] | Updating, restarting or recreating anything in Docker |
| [[shared-database-network]] | An app needs a database |
| [[compose-not-kubernetes]] | Someone suggests an orchestrator |
| `VAULTS_ROOT/oralita_md/home-lab/home-lab-apps.md` | **Service and port registry.** Before adding a service |
| `VAULTS_ROOT/oralita_md/home-lab/essential_component/port-convention.md` | Choosing a port |
| `VAULTS_ROOT/oralita_md/home-lab/essential_component/public-vs-private.md` | Deciding exposure |
| `VAULTS_ROOT/oralita_md/home-lab/deployment/` | How earlier deploys and updates went |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/07_SRE_and_Platform_Engineer/04_Delivery_Automation/` | Pipelines, rollout strategies, rollback |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/07_SRE_and_Platform_Engineer/06_Developer_Platform/` | Golden paths, service catalogue (team systems) |
| `VAULTS_ROOT/swe-knowledge/checklist/release-checklist/` | The release checklist to judge against |

## Hat: technical-writer

| Read | When |
|---|---|
| [[note-formats]] | Before any homelab or PC note |
| [[writing-style]], [[vault-conventions]] | Always |
| `VAULTS_ROOT/document_template/16_Deployment_and_Operations/` | Runbook, deployment plan, DR plan, SLO, release notes templates |
| `VAULTS_ROOT/document_template/25_Merge_Documents/roles/5-Operator-Fleet/` | Kit work: what each position owns |

## A team's system, any hat

Only when the work is for a team, not the homelab.

| Read | When |
|---|---|
| `VAULTS_ROOT/swe-knowledge/body-of-knowledge/SWEBOK/06_Software_Engineering_Operations.md` | The formal basis for operations work |
| `VAULTS_ROOT/swe-knowledge/software-engineering-note/06_Software_Engineering_Operations/` | CI/CD, flow, service operations, capacity |
| `VAULTS_ROOT/document_template/19_Configuration_Management/` | Configuration plan, baselines, version description |
| `VAULTS_ROOT/document_template/14_Security/` | The pipeline gates to implement. `auditor` decides which gates and thresholds |

## Hat: it-technician

| Read | When |
|---|---|
| [[personal-devices]] | Always |
| `VAULTS_ROOT/oralita_md/home-lab/audit/personal-computer/` | PC audits and past fixes |
| `VAULTS_ROOT/oralita_md/home-lab/audit/mobile/` | Phone audits and the ADB manual |
