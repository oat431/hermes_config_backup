---
name: career-coaching
description: Review resumes, LinkedIn profiles, and job applications.
tags: [career, resume, linkedin, interview, star, job-search]
---

# Career Coaching Workflow

Comprehensive workflow for job seekers: resume review → LinkedIn audit → master profile → STAR stories → tailored applications.

## When to Use

- User asks for resume/CV review or rewrite
- User asks for LinkedIn profile audit or optimization
- User wants to build a "master profile" for job applications
- User needs STAR stories extracted for behavioral interviews
- User is preparing cover letters or job applications

## The Master Profile Pattern

Build ONE master profile (Obsidian note) that serves as the single source of truth for all job artifacts. Structure:

### 8-Block Master Profile Framework

1. **Core Identity** — Name, contact, location, languages, LinkedIn URL
2. **Professional Narrative** — 50-word story: who you are, where you've been, where you're going
3. **Experience Database** — Each job with: company, dates, role, metrics, tech stack, achievements
4. **Education & Credentials** — Degree, GPA, honors, certifications, test scores, TA experience
5. **Skills Inventory** — Categorized by proficiency (Expert/Proficient/Familiar)
6. **Projects Portfolio** — Curated list with descriptions, tech, impact, links
7. **STAR Stories** — 8-12 reusable stories covering leadership, conflict, failure, ambiguity, influence, judgment
8. **Job Search Parameters** — Target roles, industries, salary range, location preferences, deal-breakers

### Artifact Generation Order

1. Master profile (source of truth)
2. Resume (ATS-optimized, quantified)
3. LinkedIn (keyword-rich, discoverable)
4. Cover letter template (tailored per application)
5. STAR story portfolio (extracted via `/grill-me`)

## Resume Review Checklist

See `references/resume-review-checklist.md` for the full scoring rubric.

**Critical checks:**
- ATS compatibility (single-column, standard headings, no tables/graphics in headers)
- Quantification (every bullet has metrics: %, time, users, revenue)
- Action verbs (Led, Built, Migrated, Reduced — not "Responsible for")
- Professional summary (50 words, keyword-rich, achievement-focused)
- Skills section (categorized, specific technologies, not vague categories)
- Contact info (includes LinkedIn URL, language proficiency for Thai market)

## LinkedIn Audit Checklist

See `references/linkedin-audit-checklist.md` for the full audit framework.

**Critical checks:**
- Headline (keyword-rich, 220 chars max, includes role + top 4 tech + architecture keywords)
- About section (first 3 lines are critical — show before "see more" click)
- Experience detail (same quantification as resume, but expanded)
- Language levels (Thai = Native/bilingual, English = Professional working for B2+)
- Open to Work (enabled — ASK the user which visibility they use: public green frame vs Recruiters-only. The headline must match: with a public frame, drop redundant "Open to New Opportunities" phrasing and spend those characters on keywords; with Recruiters-only, keep availability text in the headline but never the green frame)
- Projects (curate to 2-4 strong projects, remove trivial learning exercises)
- Certifications (relevant to target roles)

## STAR Story Extraction

Use `/grill-me` skill to extract stories. Run 3 sessions minimum:

**Session 1: Technical Leadership**
- Biggest technical project or migration
- Focus: problem-solving, technical judgment, impact

**Session 2: People/Influence**
- Mentoring, teaching, or leading without authority
- Focus: communication, influence, team dynamics

**Session 3: Initiative/Ownership**
- Stepping up in ambiguity, taking ownership
- Focus: decision-making, accountability, learning from failure

Each session produces one polished STAR story. Add to Block 7 of master profile.

## Round-Specific Interview Prep

A confirmed interview is a *round*, and the round type decides the artifact set. Classify it from the invitation before drafting anything:

| Round type | Artifact set | Reference |
|---|---|---|
| Panel / hiring manager / culture fit | 6-file prep vault (battle card, fit assessment, STAR, study plan) | `references/interview-prep-vault.md` |
| Live coding, pair programming, debug-and-extend, assignment defence | prep pack + a **run-and-verify rehearsal repo** | `references/live-coding-round-prep.md` |
| Take-home assignment | scope discipline, layering, externalised config, then the live-refactor review | `references/live-coding-round-prep.md` |

Always-on rules for any round:

- **Check the candidate's local toolchain before writing a word of prep.** A live round is lost before the first sentence if the language/runtime/build tool the exercise needs is not installed. One `java -version; mvn -v; node -v` costs ten seconds and is usually the highest-severity finding available on day one — report it above any content advice.
- **Recon by exercise text, not company name.** Quote a distinctive phrase from the invitation into search ("small banking application", "debug existing functionality"); published candidate reports reproduce the wording and hand you the round structure, the rubric, and what comes next. Company-name searches return salary threads instead.
- **Ask for three things before finalising a drill plan**: the interview **date** (plans are written T-3/T-2/T-1 and are useless unanchored), the **format** (shared browser IDE / Codespace / own machine — this decides the toolchain risk), and **current employment state** (if the candidate is inside a probation period, a "why are you leaving a job you just started" answer must exist).
- **Answer "should I be worried?" with a ranked concern register**, never a flat list: severity × fixability, each item carrying the evidence, the fix, and the hours it costs. Close with a verdict table splitting genuinely-strong / drill-needed / broken-today. No reassurance, no doom.
- **Every practice artifact must be executed before delivery.** A kata that does not run, or that cannot be solved, is worse than no kata — solvability is proven by applying the fixes to a throwaway copy and re-running (recipe in the reference).

## Personality & Values Assessment Coaching

When the user takes, brings, or asks about personality/values tests — their own or employer-mandated:

- **Recommendation tier list:** IPIP Big Five (OCEAN) = the only tier worth trusting for self-insight; Moral Foundations = values layer, recommend as the follow-up after OCEAN; MBTI / DISC / political-compass family = entertainment tier — vocabulary, never verdicts.
- **Hard privacy rule:** assessment results never enter resume, LinkedIn, cover letters, or interview answers. Values data stays private entirely (Thai market conservatism makes signaling costly).
- **Interpret from behavioral evidence, not percentiles:** cross-check each trait against the master profile; when behavior contradicts a score, state which reading to trust and why. Full protocol + vault layout: `references/assessment-interpretation.md`.
- **High-stability narrators need injected stakes:** very high emotional stability produces failure/pressure STAR stories with zero emotional texture, which interviewers read as evasive; coach one honest stakes sentence (what was at risk, what was felt) before the Action section.
- **Every spike trait gets a shadow row:** shadow + countermeasure in the analysis AND in the improvement tracker (e.g., stability spike → silent overload → weekly external load gauge).
- **Verify test-site URLs live before recommending** (`curl -s -o /dev/null -w "%{http_code}" <url>`): assessment hosts and mirror paths rot without notice; never hand the user an unverified link.
- **Company-mandated tests:** coach answer-honestly-but-consistently (these instruments carry lie scales; faking badly scores worse than ordinary), treat the hiring *process* as the culture signal rather than the test result, and give the flip question to ask in interviews: "how does the team actually use these results?"

## Meaning / Ikigai Exploration ("I like X as a hobby, not as a job")

When the user questions the work itself rather than a specific application, run a grill and build an exploration folder. Depth (layout, question-bank skeleton, scorecard, verified citations, Thai market signals): `references/ikigai-exploration.md`.

- **Split the two questions:** life ikigai (small, plural, relational; needs no pay) vs work fit (the four-circle diagram as a checklist only — it is a Western remix, not the Japanese concept). Merging them early turns the next love into the next resented job.
- **Diagnose the drain before naming a profession:** separate the work content from conditions (control, pace, commute, money-centric culture) and from life-change confounds (new city, probation). Users blame "the work" for a commute; check the private leaving-reasons note against the current job before believing either.
- **Expect the pick-list to be rejected:** an "Other" answer that ignores every offered option means the frame was wrong — that is the finding. Log it verbatim and re-rank the hypotheses.
- **Ask the sharing form, don't assume it:** 1:1 mentoring, peer debate, writing/structuring, and presenting are different jobs; a strong STAR story (e.g. mentoring) can be competence, not energy.
- **Overjustification check before monetizing a hobby:** test whether it survives a syllabus, a schedule, scores, an unchosen audience, and repetition.
- **Cheapest experiments first, inside the current job:** grep the JD for training/enablement/governance items — job crafting beats job hopping during probation. Score every experiment on the /30 card (commit ≥24) and write the decision rules before the data.
- **Feelings questions in `clarify`:** the first choice is auto-tagged "(Recommended)"; tell the user to ignore it on non-factual questions.
- **An untracked prep folder is not intent:** it can be a workflow test (real case: a CODA prep pack was a loop-engineering workshop, not a job search). Ask before treating it as an active application.

## New Job Titles & Work Domains

When the user asks what a buzzword role is (FDE, vibe coder, prompt engineer) or how work can be mapped while titles churn, load `references/new-job-titles.md`:

- **Name the layer first:** needs (millennia) -> work domains (decades) -> occupations (~10-year revisions) -> tasks (years) -> titles (months). Most "new jobs" are new titles over old tasks.
- **Decode, don't define:** tasks -> parent occupation code -> what is genuinely new -> knowledge domains -> lifecycle stage; then classify it as occupation, specialization, practice, or rename.
- **Prove it live:** an O*NET keyword search on the title shows whether the official map has absorbed it yet.

## Improvement TODO Tracker

Maintain one living tracker at the career-folder root (`00-Improvement-TODO.md`) — career-level facts about the user, per the vault rule in `career-artifact-prep`:

- Horizon bands: 🔴 Now (dated window) / 🟡 current-role window (probation, first months) / 🟢 long-horizon / ✅ Done.
- **Done = artifact or evidence link, never intention.** Every open item wikilinks to the real vault artifact it will modify (STAR file, study base, relocation plan, assessment summary); no dangling TODOs.
- Standing **hygiene item**: diff the master profile against reality each review (story counts, stale "to be developed" markers, last-updated dates) — the profile drifts after every prep session.
- Cadence: weekly review (doubles as the load gauge) + monthly deep review; scheduled retests go in 🟢 with a target month.

## Vault Phase Folding — when a phase of the user's life ends

The interview-prep vault is career HQ, not just interview prep: it grows phase folders as life moves (job hunt → moved in → probation → next chapter). When a phase ends, fold it — don't scatter updates:

- **Close the phase in place.** Write a final outcome note in the phase folder: what happened, exact numbers/terms, the honest trade-off, what remains (no marketingspeak). Flip the phase index frontmatter to `status: complete` and put a `🏁 RESOLVED <what>` block at the top of the index. Dated checklists get a one-line resolved banner under the header — never rewritten; they are the archive.
- **Open the next phase as its own folder** with a numbered `00-Index` hub (e.g. `life-in-bangkok/` after a relocation — housing, budget, settling checklist). The active folder owns living facts; closed folders link forward instead of duplicating them.
- **Move the tracker item**: flip the finished item into ✅ Done with its artifact link, and add the new phase's open item with a link to its checklist — the tracker is the cross-phase map.

## Cross-Vault Moves (career HQ ↔ other vaults)

Before recommending a move out of the interview-prep vault, run these checks and decide by the note's *job*, not its topic:

- **Destination scope:** read the target vault's README first. `Sahachan_Document` (local-only) became the user's **life vault** on 2026-11-30 by his decision: records first, working notes in their own numbered folders (`09_Job/` = employment history + career-notes hub, `10_Education/` = credentials). He prefers new numbered domain folders over mixing working notes into record folders.
- **Gate working-notes migrations on a verified backup** of the destination. The career vault moves into `09_Job/` in one pass only after the life vault's encrypted backup exists (Phase 2 plan in `09_Job/00_Job-Index.md`).
- **Split mixed notes:** move the record half into the records vault and keep the living half under the same filename, so every inbound link survives (real case: `01-Housing` → lease record `08_Accounts-Contracts/01-Lease-Family-Park.md`; the commute stayed).
- **Migrate whole trees, not slices:** wikilinks inside one vault resolve by name, so a one-pass whole-vault move keeps every internal link; partial moves across vaults break them.
- **Never draft personal notes in `oralita_md`: it is a PUBLIC repo** with Obsidian Git "vault backup" commits. A personal draft gets published on the next backup, and moving it out afterwards leaves it in history (this happened to the document register, commit `f8d0785`). Check any git-backed vault first: `curl -s -o /dev/null -w '%{http_code}' https://api.github.com/repos/<owner>/<repo>` returns 200 for public and 404 for private or missing.
- **Public code names (user's decision, 2026-11-30):** in `oralita_md` and any other public writing, Sahachan → Panomete (keep the capitals: `SAHACHAN-LAPTOP` → `PANOMETE-LAPTOP`); omit the surname; home condo and soi → "Oralita Sleep Place"; income and age → `XX,XXX` THB and `XX`. Employers and the university stay real (already public), as do the handles `oat431`, `flowero` and `Oralita`. The canonical table is in `Sahachan_Document/README.md`. He chose not to rewrite history, so the old commits stay readable; don't re-propose a force-push unless he raises it.
- **When code-naming:** search case-insensitively, replace with capitals preserved, change bytes only (no line-ending churn), and check the word-level diff before committing. Keep the real name out of the commit message. Verify on GitHub by fetching the files with commit-pinned `raw.githubusercontent.com` URLs, which bypass the CDN cache.
- **Audit leaks with counts, not content:** use `git grep -liE` and `git log -S` and print only filenames and match counts, so the audit doesn't copy personal data into the transcript.
- **Open a cross-referenced note before trusting its description.** The register described `oralita_md/wishes/` as living-will preferences; it is a collection of blessing snippets.
- **Life-document gap checks:** `Sahachan_Document/00_Document-Catalog.md` is the menu (19 life domains, status marks ✅ 🆕 ❓ ⏳ 🔍 —); the register holds only documents that exist now (41 rows; keep it under 60). Grep the vault per domain before recommending anything, and add register rows only for documents the user holds.
- **Backup and versioning:** career HQ is git-backed (private GitHub). A local-only vault with no recorded encrypted backup is a downgrade for notes edited weekly.
- **Who points at it:** grep every profile's `memories/` and `SOUL.md` (read-only) for the folder path. Moving a folder another profile remembers orphans that profile, and you may not edit its memory.
- **Links and PII spread:** count inbound `[[links]]` (they die across vaults) and grep the PII (address, unit) across all files. Moving one note rarely removes PII from the repo, and git history keeps it anyway; say so plainly.
- **Then:** recommend, get explicit approval per move (a timed-out form = no approval; log the open decisions in the tracker), copy → verify → delete, repoint links to plain paths, leave pointers both ways.
- **Career events create documents** (contracts, 50 ทวิ, work certificates, education certificates, probation letters): register them in the records vault even when every career note stays put. Two employers in one tax year = two 50 ทวิ for the return.

## Thai Market Specifics

See `references/thai-market.md` for salary ranges, job platforms, and conventions.

**Quick reference:**
- Mid-level SWE Bangkok: 40,000–70,000 THB/month
- Remote/international: 60,000–100,000+ THB/month
- Key platforms: JobsDB Thailand, LinkedIn, Blognone
- Always include language proficiency (Thai + English)
- Indicate relocation willingness if applying to Bangkok from provinces

## Fact Verification Pass (mandatory on EVERY review)

Agent drafts accumulate fabrication over time — details carried from earlier drafts, wrong guesses, and plausible-sounding specifics survive rewrites. Run this pass before approving any artifact:

1. **Primary-source check** — re-read the user's own resume PDF / official documents; never trust details carried from earlier drafts. (Real cases that had to be removed: an NSTDA job entry, a KMUTNB degree/award for a CMU graduate, a Node upgrade attributed to an intern instead of the user.)
2. **Official-name check** — web-search official names of tests, certifications, institutions before writing them. (Real case: CMU's English exit test is officially **CMU-eGrad** per reg.cmu.ac.th — guessed acronyms like "CMU TEP/TEGS" were wrong twice in a row.)
3. **URL check** — HTTP-check every GitHub/portfolio URL in the artifact (`curl -s -o /dev/null -w "%{http_code}" <url>`); 404 = remove the link or mark "none yet". A 404 under a personal account does NOT prove the repo doesn't exist — university/team projects often live under a GitHub **organization** account. Before deleting a link, probe `https://api.github.com/orgs/<Org>/repos` or ask the user where the repo lives. (Real case: Transmatter lived under github.com/Transmatter org; it was nearly cut because probes only hit personal accounts.)
4. **Cross-file contradiction scan** — after ANY fact correction, grep ALL artifact files (resume, LinkedIn, master profile, STAR stories) for the old value and fix every occurrence, including memory. Verify clean with a final grep.
5. **Same-file consistency scan** — look for numeric contradictions within one file (e.g., "50-person team" in About vs "20+ developers" in Experience).
6. **Attribution check** — for every achievement claim, confirm who actually did the work (user vs intern vs team). Misattributed work collapses under interview probing. When two claims LOOK contradictory (e.g., "user upgraded Node 12→24" AND "intern upgraded Node 12→24"), do NOT assume one is wrong and flip the attribution — ask about project structure first. Real case: one legacy project had 4 modules (3 API + 1 web); user did the 3 API modules (0→90%+ tests), the intern independently did the web module (Babel→Vite, 100%). Both claims were true and both belong on the resume — module-level ownership questions resolve these. Split-ownership stories are STRONGER: one bullet shows technical execution, the parallel intern result shows mentoring.
7. **Planned-but-never-used tech** — users often list tech they plan to learn. Confirm "did you use this in production?" — learning plans never go on resume/LinkedIn.
8. **Log corrections** — append a numbered "Review Notes (date)" section to the vault note documenting every correction and why, so future sessions don't reintroduce errors. Save durable corrections to memory too.

When unsure about a fact, ask the user in ONE batched question (2–4 items) before rewriting — don't guess. Extends to vault/life facts (addresses, contract terms, dates, figures): research first, then batch-confirm; anything still unknown is written as a flagged TODO, never as a silent gap.

### English Certification → Fluency Level (honest mapping)

| Certification | LinkedIn/resume fluency |
|---|---|
| TOEIC < 600 / A2–B1 | Limited Working Proficiency |
| TOEIC 600–780 / B2 (e.g., CMU-eGrad B2) | Professional Working Proficiency |
| TOEIC 785–900 / C1 | Full Professional Proficiency |
| TOEIC 900+ / C2 | Native or Bilingual Proficiency |

Never claim "Full Professional" on a B2 cert — interviewers probe English live and the mismatch reads as dishonesty. Keep resume and LinkedIn fluency identical.

## Pitfalls

- **Never invent metrics** — estimate and mark `[CONFIRM]`, let user verify
- **Company names must be consistent across artifacts** — use full legal names everywhere (e.g., "Agoda Services Co., Ltd.", not "Agoda" in one artifact and the full name in another). Ask the user for the registered name if unknown.
- **Headline vs discretion conflict** — "Open to New Opportunities" in a public headline contradicts a Recruiters-only Open to Work strategy (which hides the search from the current employer). Flag it; let the user choose.
- **Every skills keyword must be evidenced** — only list skills backed by an experience bullet or project; cut the rest (they invite interview questions the user can't answer).
- **Always show before/after rewrites** — suggestions alone are not actionable
- **Test ATS compatibility by extracting PDF** — if text is jumbled, ATS will reject it
- **LinkedIn language levels are often wrong** — native speakers underrate themselves
- **Curate LinkedIn projects** — 10 projects dilutes the strong ones; keep 2-4
- **Don't skip market research** — Thai conventions differ from US/EU conventions
- **Quote `;`-separated classpaths on Windows bash** — `java -cp out/main;out/test` ends the command at the semicolon and prints a `Usage: java` dump; write `java -cp "out/main;out/test"`. A usage dump in the output means the command was split, not that the build failed.
- **Anchor patches to the signature, not the body** — overloaded factories share identical bodies (`of(String)` / `of(double)` both containing `new BigDecimal(value)`); a body-level replace silently breaks the overload that was already correct. Put the signature line in the old_string and replace once.
- **Never state an exact count for a non-deterministic check** — a concurrency probe reports 8 failures on one run and 9 on the next. Write "expect 8, sometimes 9" or the user concludes the artifact is broken and reports it as your bug.
- **Cross-vault wikilinks die silently** — each top-level folder under `~/knowledge_base/` is its own Obsidian vault, so a `[[note]]` from the interview-prep vault to swe-knowledge resolves to nothing. Link cross-vault with a plain code path (`career-path/01_.../02_Debugging_Method.md`), wikilinks only inside the same vault.
- **JobsDB blocks automated reads** — HTTP 403 for URL fetchers, and a Cloudflare "Just a moment…" page that never clears in the automation browser. One diagnostic attempt, then stop: use search-engine snippets (LinkedIn, Monster, Indeed, JobTopGun listings) as market *signals*, and state in the artifact that listing counts were not collected.
- **Run a wikilink resolver after every vault write** — parse every `[[...]]` in touched files and require exactly one basename (or path-suffix) match. It catches links that died when folders moved (real case: OCEAN notes moved into `summary/OCEAN/` and three tracker links silently broke).
- **Fetch page content with the searxng MCP's `web_url_read`** (via tool_search → tool_call; HTML→markdown and PDF text extraction both work) or `curl -s -L -A "Mozilla/5.0" <url>` and grep what you need; `web_extract` is bound to the search-only SearXNG backend, so switch after one failure rather than retrying. Pages over ~5 MB are rejected (find a mirror or a summary page); very large results — Wikipedia articles especially — spill to a cache file that `read_file`/`execute_code` can page through instead of re-fetching.

## Related Skills

- `grill-me` — Use for STAR story extraction sessions
- `grill-with-docs` — Use when grilling also needs domain modeling
