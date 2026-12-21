---
title: "Severity Scale"
tags: [quality, security, card]
created: 2026-12-21
owner: auditor
audience: [auditor, worker, operator, designer, manager]
sources:
  - VAULTS_ROOT/document_template/25_Merge_Documents/software/Test-Record/TR-00-Overview.md
source_checked: 2026-12-21
---

# Severity scale

One scale for defects and security findings, so that everybody means the same.

| Severity | Defect | Security finding | Ships? |
|---|---|---|---|
| **Critical** | Data lost or leaked, or the system is down | Usable now, from outside, with serious damage | No |
| **High** | A main feature is broken, no way around it | Realistic, with serious damage | No, unless Panomete accepts it in writing |
| **Medium** | Broken, with a workaround | Needs special conditions, or limited damage | Yes, as a known issue with a date |
| **Low** | Cosmetic | An extra layer of protection | Yes |

**How to choose**

1. What happens to the user or the data? Not: how hard is the fix?
2. How likely is it, really? Can it be reached?
3. Between two levels: take the higher one, and say what evidence would lower it.

**Not the same as priority.** Severity is what it does, and the auditor sets it. Priority is when it gets fixed, and the manager sets that. A typo in the logo is low severity and may still go first.

A right status code with a misleading message is usually Medium. A gap in the spec isn't a defect and gets no severity, only a question.
