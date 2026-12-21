---
name: iso-standards-compliance-review
description: "Use when checking documents or templates against the ISO, IEC or IEEE standard they claim to follow, or when citing a standard."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [iso, ieee, standards, compliance, templates, auditor]
    related_skills: [document-audit, checklist-audit, privacy-regulatory-research]
---


# ISO Standards Compliance Review

Check whether a document has what its standard asks for, and whether the standard is cited correctly.

**Core idea:** first find out what kind of standard it is. Most don't prescribe a document at all, and then "missing section" is not a finding.

## Limits

- The standards themselves cost money. Without the text in hand, this is a check **against a summary**. Write that in the report, and never quote a clause from memory.
- The result is "covers the points of …". Only an accredited body certifies.
- Editions change. Look up the current one at iso.org or standards.ieee.org **before** naming it, and add the year.

## When to Use

- "Do our templates follow the standard?", "which edition is this?"
- `G3-Compliance-Package`, or a formal plan (T6 and up)
- A client asks for a certain standard

A whole folder, regardless of standards: `document-audit`. A small project asking about ISO usually needs its tier's documents instead. Say so.

## 1. What is claimed

Collect every standard named, with its edition:

```bash
grep -rhoE "(ISO|IEEE|IEC)[/A-Z ]* [0-9]{3,5}(-[0-9]+)*(:[0-9]{4})?" <folder> --include=*.md | sort | uniq -c
```

Compare with `references/common-compliance-gaps.md`: wrong name, old edition, wrong subject.

## 2. What kind of standard

| Kind | Examples | How to check |
|---|---|---|
| Describes documents | 29148 (requirements), 29119-3 (testing), 828 (configuration), 1012 (V&V) | Point by point against its outline |
| Processes | 12207, 15288, 14764, 730 | Does the activity happen, and does it leave a trace? |
| Concepts | 42010 (architecture), 25010 (quality) | Are the ideas there, under whatever name? |
| Requirements, can be certified | 27001, 20000-1, 22301, 9001 | Every clause, with evidence. A template alone proves nothing |
| Guidance | 31000, 21502 | Useful advice. "Compliant with" is the wrong claim |

What each one expects: `references/iso-ieee-required-sections.md`.

Most time goes to the first kind. A meeting-notes template that cites a body of knowledge needs a glance.

## 3. Compare

| Expected | Found | Verdict | Where |
|---|---|---|---|
| Criteria for stopping and resuming tests | §6 | ✅ | Test-Plan:122 |
| Independence of V&V | One sentence | 🟡 No reporting line | VandV-Plan:61 |

Read the whole document first; the content may sit under another heading. Outlines in an annex are advice. A deviation with a reason is fine, one without is a finding.

Practical and compliant are two verdicts. A template can be good to work with and still miss a point of the standard. Give both.

## 4. Report

1. Scope, editions, and what it was measured against (the text, or a summary)
2. Verdict per standard
3. Gaps, the important ones first
4. Citation mistakes
5. What to fix, and what to leave alone on purpose

Goes into `G3` for a kit project. For the vault's templates there's an earlier report to extend: `VAULTS_ROOT/document_template/ISO Standards Compliance Review.md`.

## 5. Fixing, after a yes

- The vault's templates already have most of the standard blocks. The gaps file says where. Reuse those.
- After inserting a section, renumber everything behind it and check: `grep -n "^## " <file>`.
- Change a name or edition everywhere in one go, and look at each hit first: a history table may be right to name the old one.
- Update the frontmatter and the footer too.

## Common Mistakes

| Mistake | Instead |
|---|---|
| Demanding a fixed outline from 12207 or 42010 | Check processes and concepts |
| "ISO compliant" after adding headings | Headings aren't evidence |
| Trusting the edition in this skill | It was right in December 2026. Check |
| All templates with the same depth | The kind of standard decides |

## Finished When

- [ ] Every edition was looked up, with the date
- [ ] Each gap names the document, the place and what the standard expects
- [ ] The report says whether the standard's text was available
