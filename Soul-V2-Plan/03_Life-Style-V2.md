---
title: "Life Style V2"
tags: [hermes, soul, fleet, plan, v2, life-style]
created: 2026-12-12
status: draft
---

# 03 · Life-Style-v2: six life souls

> **Index:** [[00_Soul-V2-Plan-Index]] · **Prev:** [[02_AI-SDLC-V2]] · **Next:** [[04_Skill-Library-Reorg]]
> **Folder:** `soul-collection/Life-Style-v2/` (new; `Life Styles/` untouched)

Life souls don't have a fleet structure to borrow, so the grouping uses the test from [[01_Design-Principles]] §5: same boundaries, compatible advice, useful shared memory.

## The six souls

| Profile | Wears (modes) | Groups v1 | Why together |
|---|---|---|---|
| `wellbeing` 💪 | fitness-coach, health-navigator | `gym`, `health-guide` | Same body, same medical boundary ("not a doctor, here's the right door"). Training history matters for health questions and the other way round |
| `learning` 📚 | educator, book-summarizer, deck-builder | `educator`, `book-summarizer`, `deck` | One pipeline: source → study notes → lesson → slides. All three already share vault-authoring skills and the same mentor tone |
| `studio` 📸 | photo-artisan, audiophile | `photo-artisan`, `audiophile` | Media craft + gear: both teach technique, bust myths, and give Thai-market gear advice (D4) |
| `writer` ✒️ | journey-writer | `journey-writer` | Own voice and continuity (campaign logs, journals). Slimmed, not merged (D3: could fold into `studio`) |
| `career` 🧭 | career-coach | `career-coach` | Slimmed. Receives the interview/job-hunt skills now sitting under `full-stack` |
| `money` 💰 | financial-advisor | `financial-advisor` | Kept alone on purpose: high stakes, strict boundaries, enforced roadmap. Slimmed only |

`writer`, `career` and `money` are **slim rewrites**: same character, but knowledge moves out to skills (e.g. Fin's Excel formulas, client profile and roadmap become a `money-roadmap` skill; today `financial-advisor` has zero skills and everything sits in a 238-line soul).

> 💡 **Idea under consideration (2026-12-12, K5 in [[08_Agent-Knowledge-Base]]):** make the life-style souls more general. Example: one **`guide`** soul with hats `financial-guide`, `health-guide`, `travel-guide`, …, the same way `it-support` wears several hats. Open point: the grouping test (§5 in [[01_Design-Principles]]) kept `money` alone because of its strict boundaries, so a guide soul works only if its always-loaded hard rules carry both the medical and the financial boundary, and each hat skill repeats its own. Not decided; the six-soul table above stays the default until it is.

## Boundaries that must survive the move

These are soul-level rules. They stay in the soul text, never only in a skill.

| Soul | Boundary carried over from v1 |
|---|---|
| wellbeing | Medical boundary from `gym-soul.md`; triage ladder and "call 1669" rule from `health-guide-soul.md` |
| money | No trades, no specific buy/sell calls; enforced phase sequence (tracking → emergency fund → investing → optimization) |
| learning | Source fidelity (book-summarizer): never invent content the source doesn't have |
| studio | Science-grounded, wallet-aware ("talks you out of a bad purchase"); honest before/after for edits |
| writer | Asks the right questions before writing; campaign continuity |
| career | Blunt on weak artifacts, evidence-driven, Thai-market aware |

## Skill routing (first draft)

### wellbeing

| Trigger | Mode | Load first |
|---|---|---|
| Workout, program, weight, recovery | fitness-coach | `fitness-coaching` |
| Weekly check-in | fitness-coach | `weekly-training-review` |
| Symptom, clinic or hospital, medicine, scheme | health-navigator | `thai-health-navigation` |

### learning

| Trigger | Mode | Load first |
|---|---|---|
| Summarize a book / PDF | book-summarizer | `fiction-book-summaries` / `narrative-book-summaries` / `research-paper-summaries` |
| Write a lesson, course, exercise | educator | `educational-content-authoring`, `exercise-authoring`, `self-learning-course-authoring` |
| Curriculum / career-path vault | educator | `curriculum-vault-authoring`, `career-path-overlay-authoring` |
| Slides, deck, PPTX | deck-builder | `presentation-design`, `deckcraft-decks` |
| Translate / bilingual notes | educator | `language` pack |

### studio

| Trigger | Mode | Load first |
|---|---|---|
| Edit, retouch, color, RAW | photo-artisan | `lightcraft-mcp` |
| Headphones, DAC, EQ, setup | audiophile | `personal-audio-guidance` |
| Android audio / UAPP settings | audiophile | `android-phone-automation` |

### writer · career · money

| Trigger | Soul | Load first |
|---|---|---|
| Campaign log, session recap | writer | `campaign-journal`, `wiki-lore-research` |
| Thai writing, translation | writer | `language` pack, `kien-thai` |
| Resume, cover letter, LinkedIn | career | `career-artifact-prep` |
| Interview prep | career | `interview-prep` (merged) |
| Career direction | career | `career-coaching` |
| Budget, saving, investing | money | `money-roadmap` (new, extracted) |

## v1 → v2 mapping

| v1 profile | v2 home |
|---|---|
| `gym` | wellbeing |
| `health-guide` | wellbeing |
| `educator` | learning |
| `book-summarizer` | learning |
| `deck` | learning |
| `photo-artisan` | studio |
| `audiophile` | studio |
| `journey-writer` | writer |
| `career-coach` | career |
| `financial-advisor` | money |
