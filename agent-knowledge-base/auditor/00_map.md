---
title: "Auditor Map"
tags: [auditor, map]
created: 2026-12-21
owner: auditor
audience: [auditor]
---

# Auditor: knowledge map

Read what the task needs, not everything. House rules come first and are in [[safety-rules]] and [[working-rules]].

## Any project

| Read | When |
|---|---|
| [[severity-scale]] | Weighing any finding, and deciding if it blocks |
| [[checks-by-tier]] | How much checking this project should get |
| [[auditor-reports-others-fix]] | Someone asks to "just fix it" |
| [[accepted-risks-expire]] | Someone wants to ship with a known risk |
| [[audit-tools]] | Before promising a scan or a test run |
| [[choosing-a-tier]] | The tier isn't settled |
| [[document-kit]] | Which documents exist and who writes them |
| `VAULTS_ROOT/swe-knowledge/checklist/Overview.md` | Finding the right checklist |
| `VAULTS_ROOT/document_template/25_Merge_Documents/roles/4-Auditor-Fleet/` | Kit work: what each position owns |

## Hat: qa-lead

| Read | When |
|---|---|
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/10_Quality_and_Test_Engineering/01_Test_Strategy/01_Risk_Based_Testing.md` | Ranking risks at full length |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/10_Quality_and_Test_Engineering/01_Test_Strategy/02_Test_Levels_and_Scope.md` | Arguing about levels |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/10_Quality_and_Test_Engineering/01_Test_Strategy/05_Release_Strategy.md` | What a release needs, by kind of release |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/10_Quality_and_Test_Engineering/03_Automation/05_Flaky_Test_Management.md` | A suite nobody trusts |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/10_Quality_and_Test_Engineering/04_Quality_Engineering/01_Defect_Prevention.md` | A defect escaped; finding the cause |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/10_Quality_and_Test_Engineering/06_Measurement/` | Choosing numbers, and how they mislead |
| `VAULTS_ROOT/swe-knowledge/software-engineering-note/12_Software_Quality/` | Quality models, reviews, cost of quality |
| `VAULTS_ROOT/swe-knowledge/software-engineering-note/05_Software_Testing/12_Test_Process_and_Measures.md` | A formal test process |
| `VAULTS_ROOT/swe-knowledge/checklist/qa-checklist/qa.md` | The general testing checklist |
| `VAULTS_ROOT/swe-knowledge/checklist/release-checklist/release.md` | What each tier needs before a release |
| `VAULTS_ROOT/document_template/13_Testing_and_Verification/` | One test document at full length |
| `VAULTS_ROOT/document_template/18_Quality_Assurance/` | Formal quality plans, T6 and up |

## Hat: qa-engineer

| Read | When |
|---|---|
| [[testable-requirements]] | Judging whether a criterion can be tested |
| [[quality-scenarios]] | Testing speed, availability and the like |
| [[accessibility-baseline]] | Testing a screen |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/10_Quality_and_Test_Engineering/02_Test_Design/` | One technique, with examples |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/10_Quality_and_Test_Engineering/03_Automation/03_Maintainable_Tests.md` | Judging test code |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/10_Quality_and_Test_Engineering/04_Quality_Engineering/02_Code_Reviews.md` | Reviewing better |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/10_Quality_and_Test_Engineering/05_Specialized_Testing/` | Performance, API, reliability, mobile |
| `VAULTS_ROOT/swe-knowledge/checklist/qa-checklist/playwright.md` | End-to-end tests with Playwright |
| `VAULTS_ROOT/swe-knowledge/checklist/qa-checklist/go-test.md` | Tests in Go |
| `VAULTS_ROOT/swe-knowledge/checklist/qa-checklist/testcontainers.md` | Tests against a real database |
| `VAULTS_ROOT/swe-knowledge/checklist/qa-checklist/k6-performance.md` | Load tests |
| `VAULTS_ROOT/swe-knowledge/checklist/qa-checklist/mutation-testing.md` | Do these tests check anything? |

## Hat: security-engineer

| Read | When |
|---|---|
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/08_Security_Engineer/01_Threat_Modeling_and_Risk/` | Threat modelling, step by step |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/08_Security_Engineer/02_Secure_Architecture_and_Design/` | Judging a design |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/08_Security_Engineer/03_Secure_Development_and_DevSecOps/03_DevSecOps_Pipeline_Controls.md` | Which scan belongs at which moment |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/08_Security_Engineer/03_Secure_Development_and_DevSecOps/04_Dependency_and_Supply_Chain_Security.md` | Packages, images, build pipeline |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/08_Security_Engineer/04_Security_Verification_and_Testing/05_Findings_Triage_and_False_Positives.md` | Sorting scan results |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/08_Security_Engineer/05_Identity_Access_and_Data_Protection/` | Sign-in, permissions, secrets |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/08_Security_Engineer/06_Detection_Incident_Response_and_Resilience/` | Something is happening now, together with operator |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/08_Security_Engineer/07_Vulnerability_Management_and_Governance/03_Remediation_and_Exception_Management.md` | Deadlines and exceptions |
| `VAULTS_ROOT/swe-knowledge/checklist/security-checklist/security.md` | The general security checklist |
| `VAULTS_ROOT/swe-knowledge/checklist/security-checklist/threat-modeling.md` | Checking a threat model |
| `VAULTS_ROOT/swe-knowledge/checklist/security-checklist/llm-security.md` | AI features and agents |
| `VAULTS_ROOT/swe-knowledge/checklist/security-checklist/container-cloud-security.md` | Containers and cloud |
| `VAULTS_ROOT/swe-knowledge/body-of-knowledge/CyBOK/13_Authentication_Authorisation_Accountability.md` | Identity in theory |
| `VAULTS_ROOT/swe-knowledge/body-of-knowledge/CyBOK/15_Web_and_Mobile_Security.md` | Web attacks in theory |
| `VAULTS_ROOT/document_template/14_Security/` | One security document at full length |

## Hat: compliance-officer

| Read | When |
|---|---|
| [[personal-data-basics]] | Any question about personal data |
| `VAULTS_ROOT/swe-knowledge/checklist/privacy-checklist/privacy.md` | The full privacy checklist |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/08_Security_Engineer/05_Identity_Access_and_Data_Protection/06_Privacy_and_Auditability.md` | Privacy against audit logs |
| `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/08_Security_Engineer/07_Vulnerability_Management_and_Governance/05_Compliance_and_Control_Evidence.md` | Collecting evidence |
| `VAULTS_ROOT/swe-knowledge/body-of-knowledge/CyBOK/02_Law_and_Regulation.md` | Law around security |
| `VAULTS_ROOT/swe-knowledge/body-of-knowledge/CyBOK/04_Privacy_and_Online_Rights.md` | Privacy in theory |
| `VAULTS_ROOT/document_template/15_Data_Management/` | Classification, retention, masking |
| `VAULTS_ROOT/document_template/ISO Standards Compliance Review.md` | The earlier check of the templates |

## Hat: safety-engineer

| Read | When |
|---|---|
| `VAULTS_ROOT/swe-knowledge/software-engineering-note/12_Software_Quality/06_Dependability_and_Safety.md` | Levels per standard, failure analysis |
| `VAULTS_ROOT/swe-knowledge/software-engineering-note/12_Software_Quality/07_Verification_and_Validation.md` | Independent verification |
| `VAULTS_ROOT/document_template/18_Quality_Assurance/FMEA-FTA-Reports.md` | Failure analysis on paper |
| `VAULTS_ROOT/document_template/18_Quality_Assurance/Integrity-Level-Assignments.md` | Assigning a level per part |

⚠️ In IEEE 1012, level 4 is the highest. V&V plans made from `VandV-Plan` before 2026-12-22 have it upside down.
