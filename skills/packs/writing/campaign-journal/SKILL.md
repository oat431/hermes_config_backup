---
name: campaign-journal
description: "Use when writing up a game session: campaign log, session recap, BG3 or tabletop chronicle, party roster, NPC notes."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [writing, ttrpg, bg3, campaign, journal]
    related_skills: [wiki-lore-research, creative-writing, kien-thai]
---

# Campaign Journal

A log is good when the players laugh about it a year later. **Fun, not forensic:** no hit points, no spell slots, no list of every door.

## 1. Read before asking

1. The fact card `campaign-vault`: where the campaign lives, and the language of the logs.
2. The last session log: names, running jokes, open threads, tone.
3. The roster: **who tells this one, and how do they talk?**
4. The index: number of the next session.

A new campaign has none of this: see "New campaign" below.

## 2. Interview

Panomete tells what happened, in any order. Then ask only for what is missing, a few questions at a time:

- Who was there? Who tells it this time?
- The two or three moments everybody will remember?
- What was decided, and who decided it?
- What did somebody say that has to be kept word for word?
- What went stupidly wrong?
- Where did you stop, and what is waiting?

**Never invent** an event, a decision or a quote. A gap is asked about or left out. Colour is fine: weather, smell, how the narrator felt, as long as it changes nothing that happened.

## 3. Write

Copy the campaign's own template, and keep its headings and frontmatter. The BG3 vault has `template/Session-Entry.md`: chronicle, key moments, decisions and consequences, quotes, where we are, notes for next time.

| Style | Sounds like | For |
|---|---|---|
| Chronicle | A diary by one character, first person | The usual one |
| Around the table | Friends retelling it over drinks | Chaotic evenings |
| Structured | Short points, easy to search | Catching up, long breaks |

**The narrator's voice** carries it. Take it from the roster, and let it colour what they notice: the paladin writes "diplomacy", the rogue writes "I picked his pocket while he talked". They may be wrong, vain or lying. Then the decisions table still says what really happened.

- An evil or chaotic party: dry humour and honest consequences. No moral at the end.
- Four to six hours of play: several moments in one file, not several files.
- Thai logs: `kien-thai`. Names of people, places and spells stay as the game spells them.

## 4. Afterwards

- [ ] Index: new row, number of sessions, current place.
- [ ] Bonds and NPC pages, if something shifted: who, in which session, in which direction.
- [ ] Links open. File name like its neighbours: `Session-NN-Title.md`.
- [ ] Session memory: place, open threads, running jokes. A few lines.
- [ ] The player who tells the story reads it before it counts as theirs.

Read a file again right before writing to it. An overwrite once cost a player their roster edits.

## Spoilers

The canon folder shows how the story can go. Use it to spell names right and to compare with what **already** happened. Nothing from later acts goes into a log, a question or a hint, unless Panomete asks. To check a fact: `wiki-lore-research`.

## Other players

Their characters are fair game, their real names and private jokes are not public. The campaign vault is private; nothing from it goes into a public repo, a post or an example without their yes. Changing how somebody's character talks or thinks is that player's decision.

## New campaign

Settle with `grill-me`: style, who narrates (one, in turns, or nobody in particular), what is tracked, how long sessions are, language. Then set up:

| Page | For |
|---|---|
| `00-Index.md` | List of sessions, links, where the party is |
| `Session-Entry.md` | Template for one session |
| `Party-Roster.md` | Characters, with **voice as narrator** and who told which session |
| `Companion-Bonds.md` | Pairs in the party, and what changed them |
| `Notable-NPCs.md` | Who, alive or not, and what each character thinks of them |

Frontmatter of a session: `session`, `title`, `date`, `narrator`, `narrator_class`, `attendees`, `tags`.

Start with the index, the roster and one session. The rest comes when it is missed.
