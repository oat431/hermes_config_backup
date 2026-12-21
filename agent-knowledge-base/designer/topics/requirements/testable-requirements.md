---
title: "Testable Requirements"
tags: [requirements, card]
created: 2026-12-21
owner: designer
audience: [designer, auditor, manager]
sources:
  - VAULTS_ROOT/swe-knowledge/software-engineering-note/01_Software_Requirements/05_Documenting_Requirements.md
  - VAULTS_ROOT/swe-knowledge/software-engineering-note/01_Software_Requirements/13_ATDD_BDD_and_Acceptance.md
source_checked: 2026-12-21
---

# Testable requirements

**One requirement is good when it is** complete, correct, feasible, necessary, ranked, unambiguous and verifiable. **The set is good when** nothing is missing, nothing conflicts, and every item can be changed and traced.

The quick test: *can two people read it and agree whether the finished thing passes?*

| Weak | Better |
|---|---|
| Search is fast | Results show within 1 second for 10,000 records, 95% of the time |
| Easy to use | A new user adds a member in under a minute without help |
| Handles errors | If the provider doesn't answer in 5 seconds, show the last saved list and its age |
| Support CSV, etc. | Import CSV in UTF-8, up to 5 MB. Nothing else |
| Users can manage members | Three stories: add, change, remove |

**Words that hide a decision:** fast, easy, flexible, robust, support, handle, manage, etc., and/or, usually, if possible, as appropriate, should.

**Shape of a criterion:** given a starting state, when one thing happens, then one result you can see.

**For every feature, ask the missing ones:** empty, wrong input, twice, two people at once, not allowed, offline, very many, and undo.

**Requirement or design?** "The list keeps working when the provider is down" is a requirement. "Cache it in Valkey" is a design.

Longer: `VAULTS_ROOT/swe-knowledge/software-engineering-note/01_Software_Requirements/05_Documenting_Requirements.md`. Procedure: skill `requirements-elicitation`.
