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

A title earns its own note only when it survives: an official code, or years of postings.

## Decode any title in five questions

1. **Tasks:** what does the person do on a Tuesday? Verbs, not nouns.
2. **Parent occupation:** which existing occupation already does most of those tasks? Give the O*NET / ISCO code.
3. **What is genuinely new:** a tool, a context, or a new combination of old tasks.
4. **Knowledge domains** it draws on.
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

## Where a job comes from

The vault `occupation-knowledge` tells it as a family tree of 13 old kinds of work. Read `00_OCCUPATION/00_lineage-of-work-overview.md` and `03_how-new-jobs-are-born.md`. Writing there: `occupation-vault-authoring`.
