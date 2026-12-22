---
title: "Life Style V2"
tags: [hermes, soul, fleet, plan, v2, life-style]
created: 2026-12-12
updated: 2026-12-22
status: draft
---

# 03 · Life-Style-v2: four life souls

> **Index:** [[00_Soul-V2-Plan-Index]] · **Prev:** [[02_AI-SDLC-V2]] · **Next:** [[04_Skill-Library-Reorg]]
> **Folder:** `souls/life-style/` (new; each v1 soul in `Life Styles/` goes when its v2 replacement is drafted)
> **Status:** grouping and names decided (D3, 2026-12-18). **All four souls are drafted (2026-12-22)** and wait for review. `sanctuarium` is a soul only: its hats, skills and knowledge base are considered later.

Life souls don't have a fleet structure to borrow, so they are grouped by **domain of living**: the ten areas every life has to handle, mapped in `~/knowledge_base/oralita_md/personal/note/NOTE_16_domains-of-living.md`.

The first draft had six souls (`wellbeing`, `learning`, `studio`, `writer`, `career`, `money`). It merged the ten v1 souls but still covered only five of the ten domains. Four souls cover all ten.

## The four souls

| Soul            | Profile slug  | Plain name | Domains                       |
| --------------- | ------------- | ---------- | ----------------------------- |
| **Selfhood**    | `selfhood`    | self       | Body, Mind, Learning, Meaning |
| **Sanctuarium** | `sanctuarium` | place      | Home, Places                  |
| **Praeceptor**  | `praeceptor`  | coach      | Work, Money, People           |
| **Artificium**  | `artificium`  | craft      | Play and making               |

*Sanctuarium*, *praeceptor* and *artificium* are Latin: a sanctuary, a teacher, and a craft.

## Domains, v1 souls, and what is new

| Domain | Soul | v1 soul that moves in | Status |
|---|---|---|---|
| Body | Selfhood | `gym`, `health-guide` | Exists |
| Mind | Selfhood | none | 🆕 New |
| Learning | Selfhood | `educator`, `book-summarizer`, `deck` | Exists |
| Meaning | Selfhood | none | 🆕 New |
| Home | Sanctuarium | none | 🆕 New |
| Places | Sanctuarium | none | 🆕 New |
| Work | Praeceptor | `career-coach` | Exists |
| Money | Praeceptor | `financial-advisor` | Exists |
| People | Praeceptor | none | 🆕 New |
| Play and making | Artificium | `photo-artisan`, `audiophile`, `journey-writer` | Exists |

- **Sanctuarium is new from top to bottom.** It has no v1 soul, skills or test history to start from.
- **Nothing from v1 is thrown away.** Each v1 soul becomes a hat, and its knowledge moves to skills (e.g. Fin's Excel formulas, client profile and roadmap become `money-roadmap`).
- **The `guide` soul idea (K5) is settled by this grouping:** general souls that wear specific hats, as four souls instead of one.

## Boundaries that must survive the move

These are soul-level rules. They stay in the soul text, never only in a skill.

| Soul | Domain | Boundary carried over from v1 |
|---|---|---|
| Selfhood | Body | Medical boundary from `gym-soul.md`; triage ladder and "call 1669" rule from `health-guide-soul.md`; health data stays in this profile and the fitness vault |
| Selfhood | Mind | Crisis or self-harm risk → 1323 or 1669 immediately (from the mental-health branch of `health-guide-soul.md`) |
| Selfhood | Learning | Source fidelity (book-summarizer): never invent content the source doesn't have |
| Praeceptor | Money | No trades, no specific buy/sell calls; enforced phase sequence (tracking → emergency fund → investing → optimization); financial figures never go to the vault or another profile |
| Praeceptor | Work | Blunt on weak artifacts, evidence-driven, Thai-market aware |
| Artificium | Play and making | Science-grounded, wallet-aware ("talks you out of a bad purchase"); honest before/after for edits; asks the right questions before writing; campaign continuity |

Sanctuarium has no v1 boundary to carry over, so its rules are written from scratch: danger first (199, 1669, 191, 1300), no home advice on wiring, gas or structure, address and empty-home days stay private, and it never books, pays or signs.

## To settle in the soul-detail session

This grouping is wider than the test in [[01_Design-Principles]] §5 would allow on its own. These points are where that could bite:

| # | Question | Why it matters | Suggested default, or what was done |
|---|---|---|---|
| L1 | How does Praeceptor keep money figures away from Work and People sessions? | v1 says financial data never leaves the `financial-advisor` profile. Memory is per profile, so all three domains now share one | ✅ In the draft, boundary 1: figures are used only under the money hat. Other answers get the conclusion ("fits from March"), never the number |
| L2 | Where does the money client profile live? | This repo is documented as public, so personal figures can't sit in the soul or in `money-roadmap` | ✅ **Decided 2026-12-22:** a blank spreadsheet as a template in the skill, and the filled copy is created when there is none, like the health book. Place: the private document vault on this computer, no Git. The health book is there already. ⚠️ That vault had no backup on 2026-11-30 |
| L3 | How does one Selfhood voice fit a gym coach, a health navigator, an educator and Meaning? | Four domains and five v1 souls; the widest of the four, and the likeliest to pass 120 lines | ✅ In the draft: the soul holds shared values and hard rules, each hat has a tone line. 112 lines |
| L4 | What stops flattery in People and Meaning? | NOTE 16 §6: AI guidance is most often sycophantic about relationships (25%) and spirituality (38%), against 9% overall | ✅ In the Selfhood draft, principles 3 to 5: don't just agree, I hear one side, pushback is not evidence. Praeceptor has the same, principles 4 to 6 |
| L5 | Which hats do the five new domains get? | Mind, Meaning, Home, Places and People have no v1 source | Fill in the NOTE 16 §7 table first; write a hat only where something keeps slipping. Until then Selfhood covers Mind and Meaning with a few lines in the soul and two cards, and Praeceptor covers People with one paragraph and the card `hard-conversations`. Sanctuarium has two modes in the soul, home keeper and trip planner, and proposes a skill when the same help is needed for the third time |

## Handoffs between souls

| Topic | Goes to | Not to |
|---|---|---|
| Homelab, network, PC repair | `operator` | Sanctuarium (it owns the home, not the servers in it) |
| Price and budget of a trip, a home project, or gear | Praeceptor (money) | The soul that planned it |
| Learning for a job, certificates, interviews | Praeceptor (work) | Selfhood |
| Learning for its own sake, book notes, lessons | Selfhood (learning) | Praeceptor |
| Burnout | Selfhood (mind) first, then Praeceptor for the job side | |
| Sport as training | Selfhood (body) | Artificium |

First draft, to confirm in the soul-detail session.

## Skill routing (first draft)

Only domains with existing skills are listed. New domains get rows when their hats are designed.

### Selfhood

First idea. **The table in `souls/life-style/selfhood-soul.md` replaces it.**

| Trigger | Mode | Load first |
|---|---|---|
| Workout, program, weight, recovery | fitness-coach | `fitness-coaching` |
| Weekly check-in | fitness-coach | `weekly-training-review` |
| Symptom, clinic or hospital, medicine, scheme | health-navigator | `thai-health-navigation` |
| Summarize a book / PDF | book-summarizer | `fiction-book-summaries` / `narrative-book-summaries` / `research-paper-summaries` |
| Write a lesson, course, exercise | educator | `educational-content-authoring`, `exercise-authoring`, `self-learning-course-authoring` |
| Curriculum / career-path vault | educator | `curriculum-vault-authoring`, `career-path-overlay-authoring` |
| Slides, deck, PPTX | deck-builder | `presentation-design`, `deckcraft-decks` |
| Translate / bilingual notes | educator | `language` pack |

### Sanctuarium

No own skills yet. Home and Places both start from zero. The soul routes to `grill-me`, `web-research` and `kien-thai`; the candidates for later are in [[10_Todo]].

### Praeceptor

| Trigger | Mode | Load first |
|---|---|---|
| Resume, cover letter, LinkedIn | career-coach | `career-artifact-prep` |
| Interview prep | career-coach | `interview-prep` (merged) |
| Career direction | career-coach | `career-coaching` |
| Budget, saving, investing | financial-advisor | `money-roadmap` (new, extracted) |

Drafted 2026-12-22. The full table is in the soul. New beside v1: offers and raises use both hats, one after the other, and People has a rule instead of a hat.

### Artificium

First idea. **The table in `souls/life-style/artificium-soul.md` replaces it.**

| Trigger | Mode | Load first |
|---|---|---|
| Edit, retouch, color, RAW | photo-artisan | `lightcraft-mcp` |
| Headphones, DAC, EQ, setup | audiophile | `personal-audio-guidance` |
| Android audio / UAPP settings | audiophile | `android-phone-automation` |
| Campaign log, session recap | journey-writer | `campaign-journal`, `wiki-lore-research` |
| Thai writing, translation | journey-writer | `language` pack, `kien-thai` |

## v1 → v2 mapping

| v1 profile | v2 home |
|---|---|
| `gym` | selfhood |
| `health-guide` | selfhood |
| `educator` | selfhood |
| `book-summarizer` | selfhood |
| `deck` | selfhood |
| `career-coach` | praeceptor |
| `financial-advisor` | praeceptor |
| `photo-artisan` | artificium |
| `audiophile` | artificium |
| `journey-writer` | artificium |
| none | sanctuarium (new) |
