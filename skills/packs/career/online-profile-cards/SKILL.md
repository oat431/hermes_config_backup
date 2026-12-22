---
name: online-profile-cards
description: "Use when writing or redesigning a GitHub profile README, a personal website bio or an online card, also as a D&D character sheet, or when stats cards or badges on a profile are broken."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [github, profile, readme, bio, dnd, badges]
    related_skills: [career-artifact-prep, creative-writing]
---

# Online Profile Cards

A public page with character. The facts come from the master profile; the form may play.

**Elsewhere:** LinkedIn and resume → `career-artifact-prep`. Real game sessions → `campaign-journal` (artificium).

## 1. Ask

1. Who should stop here: recruiters, other developers, friends?
2. Which mood: character sheet, plain, something else? Don't assume the character sheet.
3. New, or a repair?
4. What stays out? Employer projects, home town, age, email are decisions, because the page is public.
5. A template for friends as well?

## 2. The character sheet

Start from `templates/dnd-character-sheet-github-readme.md`.

| Part | Holds |
|---|---|
| Head | Name, class (role), level (years) |
| Sheet | Job, education, languages, alignment, home base ("Terra, Siam") |
| Ability scores | Six skills, 10 to 18 |
| Equipment | Tools as items with one line of flavour |
| Quest log | Projects by rarity, optional |
| Current quest | What happens now |

**Scores:** 10 is average, 18 is legendary. One or two high ones and an honest low one are funnier than six times 17. STR building, DEX delivery and automation, CON testing and reliability, INT design, WIS reviewing and teaching, CHA explaining.

**Quests:** legendary is a large system over years, epic a new platform in use, rare a measurable improvement, uncommon a team project, side quests one line each. Real numbers only, nothing confidential.

"Race" is a game word; keep it obviously a joke.

## 3. Stats cards and badges

`references/github-stats-cards.md`. Open every image address before publishing, in light and in dark mode. A dead card looks worse than none. Visitor counters send visitors to a third party; optional.

## 4. Before publishing

- [ ] Same role, dates and level as LinkedIn
- [ ] Links and images load, spelling checked aloud
- [ ] Reads well on a phone, and without the pictures
- [ ] Nothing from section 1.4

The user publishes, or says yes to the push.

**For friends:** replace every personal value with `{{placeholder}}`, one comment each on how to choose it, no real name left as an example.
