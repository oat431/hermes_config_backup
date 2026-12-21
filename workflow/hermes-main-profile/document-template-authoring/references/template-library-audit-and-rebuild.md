# Auditing and rebuilding the template library

*Moved on 2026-12-21, word for word, from the v1 skill `po-requirements-elicitation`. Paths under `F:\projects\project_spec` are from before that folder was removed.*

## Auditing Essential-Document Catalogs

When auditing a document_template or Essential Documents library against multiple BOKs and a completed knowledge vault, treat the task as a **catalog-and-tailoring audit**, not as a hunt for more filenames.

1. **Inventory before judging.** Read every file in the target folder, count source rows/profile rows, inspect headings, and verify both internal wikilinks and literal source paths. Use the actual local vault path as the source of truth; do not trust stale paths written in old banners.
2. **Build a cross-source map.** Compare the catalog with the BOK overview/chapter outputs and the user's completed notes. Track each candidate as one of: artifact, plan, baseline, register/log, report, review/approval record, model/diagram, generated/tool output, technique, or organizational/regulatory evidence.
3. **Separate omission from classification.** For every apparent gap ask: Is this genuinely absent, represented under an alias, a section of another artifact, a generated output, or only conditionally applicable? Do not recommend adding every BOK output as a standalone file.
4. **Audit applicability semantics.** A priority flag is insufficient. Each row should distinguish universal minimum, conditional trigger, profile preset, evidence/record, technique/model, and optional enhancement. Organization-level artifacts such as ISMS, SoA, QMS, SIEM rules, enterprise data models, MBSE models, FCA/PCA, and safety cases must not silently become universal software-project requirements.
5. **Check the control loop, not only delivery artifacts.** Confirm explicit coverage for: vision/scope/success criteria; project tailoring/documentation strategy; lifecycle/process definition; requirements/design baselines and approvals; estimation basis; measurement/metrics; risk and performance control; verification/validation/acceptance; quality gates; operational readiness/post-deployment validation; maintenance; retirement/decommissioning.
6. **Normalize shared artifacts across BOKs.** RTM, risk register, change request/log, design/review record, data dictionary, release notes/VDD, SRS/SyRS, and lessons learned often appear in multiple disciplines. Define one canonical source of truth plus linked discipline views rather than duplicating independent documents.
7. **Recompute profile numbers.** Quick-start counts and priority checklists must be derived from the profile's actual rows. Also test the profile dimensions independently: team size, lifecycle, criticality, regulatory/contractual exposure, data sensitivity, operational exposure, distribution, and product maturity.
8. **Produce a read-only audit first.** Save a dated audit report with verdict, evidence, prioritized findings, recommended artifact families, reclassification guidance, rewrite order, and a future quality gate. Do not rewrite the template in the audit session unless explicitly requested.

The reusable audit method and evidence notes are in `references/essential-document-catalog-audit.md`.

### Executing a Template-Library Restructure (post-audit)

When the Founder approves the audit and asks to execute fixes, run it as a controlled rebuild, not ad-hoc edits:

1. **Write a dated restructure plan doc** in the library root: verified current-state inventory (machine-counted), defect records with IDs (RC-XX), a Decisions table (D1 purge/rebuild scope, D2 categorization model, D3 example policy, D4 overlap resolution) with PO recommendation per row and an empty **Final** column for the Founder, execution phases with a Mermaid dependency flow, DoD, and risks.
2. **When decisions come back, verify them against their cited sources before recording.** A decision may misstate its own detail (e.g., "5 levels" that lists 7 tiers) — read the referenced checklist/note, record the verified version, and note the discrepancy in the plan.
3. **Record a PO review subsection** (§ decisions): each D → accepted + downstream consequences (e.g., purge-and-rebuild merges the strip and schema phases).
4. **Execute sweeps as scripts with machine re-verification.** Every bulk fix (citation normalization, stale-path replacement, diagram conversion, date placeholder-ization) ends with a re-scan proving 0 remaining hits. Exclude historical audit/review docs from all sweeps — they are evidence records and must keep original text; the restructure plan doc itself must also be excluded from contamination worklists because it quotes the defects it tracks.
5. **Fan out per-file editing to parallel subagents by category batches** (worklist JSON in scratch dir), then re-scan independently in the parent. Subagent self-reports miss residuals; the parent's scan is the acceptance gate.
6. **After each phase, patch the plan doc in place**: flip RC statuses to ✅ with verification evidence, mark the phase complete, bump version + revision history. The plan is the living contract across sessions.
7. **Close with a scripted quality gate + two-sided walkthrough.** Gate battery (all machine-checked): citation editions pinned, Mermaid hygiene (0 mindmaps, 0 hardcoded-era dates, balanced fences), strict-YAML schema conformance 100%, index totals == disk file count, contamination re-scan, vault-wide wikilink resolution (0 broken), tier-checklist row counts == frontmatter-derived expectations. Then walk BOTH ends of the tailoring system: the minimal path end-to-end (a POC should need only a handful of purpose-fit artifacts) and the maximal path through the full chain (needs → requirements → design → V&V → release → operation → retirement) — proving the tiers neither over-demand nor drop traceability. Write a dated gate report into the library and flip the plan's DoD checkboxes only from gate evidence.

See `references/essential-document-catalog-audit.md` for the contamination-scan scoring method, the strip-vs-keep (method vs data) rules, and the standing rebuild decisions (D1–D4, 7-tier maturity model).

## Template Library Conventions (swe-knowledge/document_template, schema v2)

The vault template library at `~/knowledge_base/document_template/` uses frontmatter `schema_version: 2` on all 363 templates: `canonical_name`, `doc_form` (heavy/light/record), `applicability` (universal/conditional/evidence/technique), `min_project_tier` (1-7), `tier_trigger`, `minimum_form`, plus overlap fields (`overlap_group`/`source_of_truth`/`overlap_note`).

- **7-tier project maturity model** (Founder's categorization, source: `checklist/release-checklist/release.md` §Project Tier Scoping Matrix): 🧪 POC → 🔧 Prototype → 🏠 Internal → 🟢 Small-Prod → 🔵 Medium-Prod → 🟣 Prod-Grade → 🔴 Mission-Critical/Regulated. When tailoring docs for a project, first determine its tier, then take templates with `min_project_tier <= tier` whose trigger applies.
- `00_Essential Document/7-Tier Applicability Matrix.md` is a GENERATED view over frontmatter — regenerate via script after any frontmatter change; never hand-edit.
- House example policy (Founder decision D3): templates ship **placeholders only** — no worked fictional examples (concrete IDs, money, dates, named products). Examples are generated on demand. When instantiating a template for a real project, fill real data; never leave example-style fake data that AI personas could inherit.
- Overlap resolution is alias-first (D4): RTM, risk, change-control, schedule, incident, requirements-spec groups have a declared `source_of_truth`; update the canonical file, treat others as views.
- Master index is `TEMPLATE-INDEX.md` (library root), generated from disk; `23_Project_Size/` holds one generated checklist per tier (Tier-1…Tier-7, cumulative 1/6/21/228/321/342/360 artifacts); old TEMPLATE-CHECKLIST.md and Profile-Small/Medium/Large checklists live in `99_Archive/` — never cite their totals. After any frontmatter tier change or new template, regenerate TEMPLATE-INDEX, the 7-Tier Matrix, and the tier checklists together.
- Tailoring a project's doc set: determine its tier via `release.md` §"Which Tier Am I?", take the matching tier checklist, skip rows whose trigger doesn't apply, and record omissions in the project's Tailoring-Justification.
- Harvested from the Founder's senior project (Transmatter, `_governance/Transmatter Retrospective - 2026-09-25.md`): every template carries `standards_profile: "[ISO/IEC 29110 VSE | ISO/IEC/IEEE 12207 | none]"` (T1–T4 default 29110 VSE, T5+ consider 12207, T7 adds domain regs), and all heavy templates include a **Document History & Access** matrix (Status draft/review/release + Viewable/Editable/Responsible per revision) after their Revision History table.

### Harvesting Improvements from a Real Project Document Set

When the Founder supplies a real lifecycle document set (e.g., a senior-project PDF) to compare against the library:

1. **Extract the text.** If `read_file` reports NeedsOcrError on a PDF, try `pdftotext file.pdf out.txt` (git-bash) first — the text layer often exists even when read_file's extractor gives up; reserve OCR for genuinely scanned pages.
2. **Build a chapter→template comparison table.** Map every chapter/section of the real doc set to library templates with a coverage verdict. The usual finding: the library is a superset — say so plainly; do not invent gaps.
3. **Harvest only patterns the library genuinely lacks** (e.g., per-revision access/approval matrices, project-level process-standard selectors). Confirm each harvest with `clarify()` before applying.
4. **Record deliberate non-adoptions with reasons** — monolithic format, duplicated boilerplate, hand-maintained counts, draft-standard citations (WCAG 3.0 was never finalized; cite 2.2). The retrospective note is the provenance record; save it to `_governance/`.
5. **Apply idempotently, then regenerate + verify.** Script the frontmatter/section injection (skip-if-present), re-read a sample to confirm placement, regenerate TEMPLATE-INDEX, and re-run the wikilink/fence/schema gates.

## Pitfalls

- **Trusting subagent completion reports on file edits.** Always re-run the acceptance scan in the parent after fan-out batches finish — children miss residuals (e.g., named-example markers left inside placeholders) and their regex claims are self-graded. The parent's independent re-scan is the only gate.
- **Letting a subagent over-engineer before writing.** When a child's transcript shows repeated script-refinement iterations with zero target files modified on disk (check with git status / find -newermt, and tail the live transcript), steer it with an explicit directive and time budget: apply now, fix residuals with targeted patches afterward. Diagnose from transcript + disk state together — transcript activity alone doesn't prove progress.
- **Stripping method content as contamination.** When placeholder-izing templates, keep scoring weights, scale/threshold definitions, formulas, ID-format specifications, and `[e.g., ...]` guidance — only filled example data rows are contamination. Also quote Mermaid node labels that contain brackets (`["FR-[XXX]"]`) — unquoted brackets break the Mermaid parser.
- **Patching a superseded index/checklist.** When the master index contradicts itself (multiple totals) and a new categorization model is decided, do not patch it — mark it superseded and regenerate from disk in the rebuild phase. Hand-maintained totals are the root defect.
- **Nested-bracket placeholders create false wikilinks.** When stripping example data to placeholders, never leave nested brackets (`[[X]% faster]` parses as a broken `[[X]]` link in Obsidian) — flatten to one bracket pair (`[X% faster]`). After any bulk strip, run a vault-wide wikilink scan as an acceptance gate; fix hits by flattening, retargeting to the existing canonical doc, or de-linking ID placeholders (`[[MR-XXX]]` → plain `MR-[XXX]`).
- **Strip code fences before scanning wikilinks.** Bash `[[ ... ]]` test operators inside code blocks parse as broken links — remove fenced blocks from the text before link resolution or the gate drowns in false positives.
- **Verify insertion position after scripted block injection.** Regex-inserted sections can land between a heading and its table, silently mangling dozens of files — after any bulk inject, re-read representative samples and check block ordering, not just presence counts.
- **Exclude generated views from library-wide frontmatter sweeps.** Tier checklists and the index are regenerated from templates; an injected frontmatter key pollutes them and vanishes on the next regeneration. Filter `23_Project_Size/`, `_governance/`, and archive dirs out of every sweep by default.
