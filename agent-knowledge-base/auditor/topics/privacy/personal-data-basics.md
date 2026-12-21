---
title: "Personal Data Basics"
tags: [privacy, pdpa, card]
created: 2026-12-21
owner: auditor
audience: [auditor, worker, operator, designer, manager]
sources:
  - https://www.pdpc.or.th/en/22864/
  - https://www.pdpc.or.th/en/22783/
  - VAULTS_ROOT/swe-knowledge/checklist/privacy-checklist/privacy.md
source_checked: 2026-12-21
---

# Personal data basics

For everyone who designs, builds or runs something with people in it. Law: Thailand's PDPA. Guidance, not legal advice.

**It's personal if it leads to a person,** alone or combined: name, username, email, phone, address, IP address, customer number, photo, and any score or payment tied to one of them. Public or hashed doesn't change that.

**Sensitive** (health, religion, politics, sexuality, biometrics, criminal record): stop, and ask the auditor first.

| When | Remember |
|---|---|
| Designing | Every field needs a purpose. No purpose, no field |
| | Showing someone in public is their own choice, off by default |
| Building | No personal data in logs, addresses (URLs), issues, screenshots or test data |
| | Deleting reaches copies, caches, exports and backups |
| Running | Know how long each thing is kept, and that it really disappears |
| | Hosting outside Thailand has its own rules |

**Deadlines**

| What | Limit |
|---|---|
| Someone asks for deletion | Promptly, 90 days at the most |
| A leak, loss or change of data | To the regulator (PDPC) within 72 hours of knowing, where possible, unless there's no risk to people |
| High risk for people | Tell them too, without delay |
| We only process for someone else | Tell them straight away, 72 hours at the most |

**Think data has leaked?** Write down the time, stop it, keep the evidence, tell Panomete. Then `auditor` with skill `privacy-regulatory-research`. Don't decide alone that it's harmless.
