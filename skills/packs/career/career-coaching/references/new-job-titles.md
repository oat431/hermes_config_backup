# New Job Titles & Work-Domain Questions

Use when the user asks what a buzzword role is (FDE, vibe coder, prompt engineer, AI engineer), whether to chase one, or how "domains of work" can be mapped when titles churn.

## Pace layers: decide the layer before answering

After Stewart Brand's pace layering (*The Clock of the Long Now*, 1999): fast layers innovate, slow layers stabilize.

| Layer | Changes every | Keeper of the map |
|---|---|---|
| Human needs | millennia | psychology (Jahoda's latent functions) |
| Work domains | decades | SOC 2018's 23 major groups, ISCO-08's 43 sub-major groups, Advance CTE Career Clusters (14, modernized 2024) |
| Occupations | ~10-year revisions | SOC 2018 -> 2028 revision; ISCO-08 -> ISCO-28 (target: 22nd ICLS, 2028); O*NET 1,016 titles (923 data-level); ESCO v1.2: 3,039 occupations |
| Tasks & skills | years | O*NET work activities; ESCO v1.2: 13,939 skills |
| Job titles | months | job boards, LinkedIn Jobs on the Rise (each January); nobody official |

Vault rule: notes for slow layers, register rows for fast layers. A title earns its own note only when it survives (an official code, or years of sustained postings).

## Decode any title in five questions

1. **Tasks:** what does the person do on a Tuesday? Verbs, not nouns.
2. **Parent occupation:** which existing occupation already does most of those tasks? Give the O*NET / ISCO code.
3. **What is genuinely new:** a tool, a context, or a new combination of old tasks.
4. **Knowledge domains** it draws on (bridge to `meta-learning/domain-of-knowledge/` in oralita_md).
5. **Lifecycle stage:** coin -> hype -> graduate (own code) / absorb (folded into a parent occupation) / die.

Then classify the kind: new occupation (rare), specialization, practice, or rename. Vibe coding is a practice, not a job; FDE is a software-developer specialization carrying sales-engineering and integration tasks.

## Evidence (verified 2026-12-01)

- Autor, Chin, Salomons & Seegmiller, "New Frontiers: The Origins and Content of New Work, 1940-2018", *QJE* 139(3), 2024: roughly 60% of 2018 US employment was in job titles that did not exist in 1940.
- Data scientist: coined ~2008 (Patil & Hammerbacher, per HBR 2012); own code SOC 15-2051 from SOC 2018. The graduated case.
- Prompt engineer: "The hottest AI job of 2023 is already obsolete" (WSJ, 2025-04-25). Absorbed as a skill, dead as a title.
- Vibe coding: Karpathy on X, 2025-02-02; Collins Word of the Year 2025.
- FDE: Palantir origin; monthly listings up more than 800% Jan-Sep 2025 (Indeed data, via FT, 2025-11).
- LinkedIn Jobs on the Rise 2026 (US): AI engineer ranked #1.

## Live check: O*NET title lookup

`curl -s -L -A "Mozilla/5.0" "https://www.onetonline.org/find/quick?s=<title+words>"`, then grep `summary/NN-NNNN.NN">Title` links in display order (dedupe repeats). The search matches keywords literally, so a title the map has not absorbed returns nonsense, and that miss is the evidence. Results from 2026-12-01:

| Title | O*NET top hits | Status |
|---|---|---|
| data scientist | #1 Data Scientists 15-2051 | graduated |
| DevOps engineer | #1 Nuclear Engineers, #2 Software Developers 15-1252 | absorbed |
| AI engineer | #1 Computer and Information Research Scientists 15-1221 | absorbed |
| vibe coder | #1 Medical Records Specialists, #2 Computer Programmers 15-1251 | not parsed |
| prompt engineer | Entertainers and Performers, Gambling supervisors; first IT occupation at #46 | not parsed |
| forward deployed engineer | Command and Control Center Officers, Infantry, Freight Forwarders; first IT hit #8 Web Administrators | not parsed (read as military) |

## Lineage questions ("job X comes from job Y")

User preference (2026-12-01): the general-work series in oralita_md should read as a family tree of jobs, framed by ISIC Rev.4; O*NET is too granular to be a backbone (keep it, at most, as a leaf-level lookup).

- **Separate degree lineage from job lineage.** "SE <- CPE <- EE" is the Thai faculty (degree) line. The job also descends from scribe -> clerk -> human "computer" -> programmer (ENIAC's first programmers were picked from human computers), and the theory from mathematics -> computer science (Purdue split CS out of its Division of Mathematical Sciences, Oct 1962). The three lines meet at "software engineering", the deliberately provocative title of the NATO 1968 Garmisch conference.
- **Draw networks, not trees.** Label every edge: split (specialization), merge, new tool, status climb (barber-surgeons' company 1540 -> surgeons left 1745 -> Royal College of Surgeons), or death/absorption. Theory: Abbott, *The System of Professions* (1988): occupations compete for jurisdiction over tasks.
- **ISIC is habitat, not ancestry.** It classifies the employer's activity and holds no occupations, so it cannot carry "X comes from Y"; use it as a column. Its revision history is a fossil record: Rev.4 (2008; 21 sections, 88 divisions, 238 groups, 419 classes) assembled a new section J from publishing (ex-manufacturing), telecom (ex-transport), and computer services (ex-business services); Rev.5 (endorsed March 2023) split J in two. Thailand's TSIC 2009 is built on ISIC Rev.4.
- **Roots are a mapping decision:** propose about a dozen ancestral occupations (grower, hunter/fisher, maker, builder, warrior, healer, priest/scholar, scribe, ruler/steward, merchant, carrier, performer, carer). Oldest job list: the Sumerian Standard Professions List (Uruk IV, c. 3200 BCE), a hierarchical inventory of officials and occupations.
- **Official classifications keep lineage only in their correspondence tables** (old code -> new code between versions); mine those for modern split/merge edges.

## Where the series lives, and how to extend it

- `~/knowledge_base/occupation-knowledge/` (PUBLIC, repo `oat431/occupation-knowledge`): `00_OCCUPATION/` holds the work series (00 overview … 12 job hunting). The 13 ancestors (things -> people -> data: 01 grower, 02 hunter/fisher/gatherer, 03 maker, 04 builder, 05 carrier, 06 warrior, 07 healer, 08 carer, 09 performer, 10 merchant, 11 ruler, 12 priest/scholar, 13 scribe) are tree notes at `NN_<LINEAGE>/NN_<name>.md`, and each lineage folder also holds its occupations (`<occupation>/00_overview.md`, `00_guide.md`, `00_path.md`, study notes). Migrated 2026-12-03 from `oralita_md/personal/work/`; that folder is removed in Phase 3.
- Extend a tree by the five rules in `00_OCCUPATION/00_lineage-of-work-overview.md`, with the same section shape as `07_HEALER/07_healer.md`. Draw the tree as two `flowchart LR` parts with short edge labels (move plus date). If a forest-table row is still "planned", flip it to a link and add the tree to `00_OCCUPATION/00_work-overview.md`.
- **Research fallbacks:** the built-in `web_search` goes empty after a burst of about 40 queries, because its SearXNG engines get throttled (DuckDuckGo CAPTCHA, Google CSE rate limit). Switch to the Wikipedia API (`action=query&prop=extracts&explaintext=1`, at least 4 s between calls, back off on 429) plus the searxng MCP, and grep the extracts for the dates.

## Vault lesson

If a work-domain folder is built beside `domain-of-knowledge/` in oralita_md, suffix its notes with `-work`: knowledge-domain basenames (e.g. `09_computing-and-ict`) already exist in the same vault, and wikilinks resolve by basename. Keep work-domain lists occupation-based (what you do); industry (ISIC) and employment form (platform, unpaid, informal) are crosswalk columns, not domains.
