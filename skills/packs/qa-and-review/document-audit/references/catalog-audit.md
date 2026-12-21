# Auditing a catalogue of documents

## One subject, several names

Check these groups for a missing or a double entry. The question on the right settles most of them.

| Subject | Goes by | Ask |
|---|---|---|
| Purpose and scope | Business case, BRD, vision, product brief | Which one says why, and where it stops? |
| Requirements | SRS, stories, criteria, baseline, trace matrix, change log | Prioritised, agreed, changed and traced, even if it's a backlog? |
| Architecture | SAD, views, ADR, design rationale, HLD | One history of decisions, or two that compete? |
| Risk and security | Risk register, threat model, treatment plan | Are project, product and security risks kept apart on purpose? |
| Quality | Test plan, V&V plan, reviews, reports | Is there proof of each, not just a plan? |
| Release | CM plan, baselines, release notes, version description, SBOM | Could you rebuild that release? |
| Operations | Runbook, SLA/SLO, incident, postmortem | Does it cover recovery, upkeep and switching off? |
| Data | Dictionary, model, lineage, quality rules, retention | Only as far as the system really holds data |

## Often left out

Feasibility and "should we do it at all" · how estimates were made · decisions and open questions · review records · user, install and support documents · test environment, incident log and completion summary · recovery rehearsal · known errors · handover, data migration and shutdown · lessons learned

## Often marked "must have" too early

Formal architecture views, SBOM, signed acceptance, SLA, disaster recovery plan, configuration audits, quality management system, formal V&V, safety case. Each is essential **somewhere**. Write down where.

The opposite also happens: a settled baseline for the requirements, and proof that a restore works, often sit under "optional" for a live service.

## Standards that get cited for the wrong thing

| Cited | For | It actually covers |
|---|---|---|
| ISO/IEC/IEEE 12207, 15288 | A specific document | Life cycle processes |
| ISO/IEC/IEEE 42010 | The ADR format | Architecture descriptions |
| ISO/IEC 25010 | A report format | A quality model |
| ISO/IEC 27001 | A scan or penetration report | Managing information security |
| ISO/IEC 5230 | SBOM format | Open source licence compliance |
| ISO/IEC 40500 | "WCAG", without a version | The 2012 edition is WCAG 2.0, the 2025 edition is WCAG 2.2. Name the WCAG version |

Keep these apart: international standard, IEEE standard, law (PDPA, GDPR), framework (NIST), community list (OWASP), specification (OpenAPI, SPDX), and scoring systems (CVE, CWE, CVSS). A column called "ISO reference" with GDPR in it is a finding.

Always give the edition. Look up whether it's current; don't recall it. Known changes: `iso-standards-compliance-review` → `common-compliance-gaps`.

## Where to look in the vault

`VAULTS_ROOT/swe-knowledge/software-engineering-note/`, by subject:

| Subject | Note |
|---|---|
| Requirements and their upkeep | `01_Software_Requirements/05_…`, `06_…`, `10_…` |
| Scope, estimates, buying, quality planning | `09_Software_Engineering_Management/06_…`, `07_…`, `09_…`, `10_…` |
| Support, capacity, recovery | `06_Software_Engineering_Operations/07_…`, `08_…` |
| Test process and measures | `05_Software_Testing/12_…` |
| Status accounting and audits | `08_Software_Configuration_Management/07_…`, `08_…` |

For systems beyond software (concept, safety, disposal), use the System Engineer BOK in `body-of-knowledge/`.
