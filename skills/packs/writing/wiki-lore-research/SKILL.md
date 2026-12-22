---
name: wiki-lore-research
description: "Use when checking game, film or book canon on a fan wiki, or writing spoiler-safe canon notes: what officially happens?"
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [lore, canon, wiki, bg3, research]
    related_skills: [campaign-journal, creative-writing, web-research]
---

# Wiki Lore Research

What officially happened, from the wiki's own text, with a date. Memory of a game is often a mix of versions, mods and videos.

## Spoilers first

Before searching: how far has the user played? Results stay behind that line. If the answer itself is a spoiler, say that first and ask.

## Which wiki

| For | Wiki | API address |
|---|---|---|
| Baldur's Gate 3 | bg3.wiki | `https://bg3.wiki/w/api.php` |
| Baldur's Gate 1 and 2 | baldursgate.fandom.com | `https://baldursgate.fandom.com/api.php` |
| Forgotten Realms | forgottenrealms.fandom.com | `https://forgottenrealms.fandom.com/api.php` |
| Something else | A community wiki first, Fandom second | Try `/w/api.php`, then `/api.php` |

Fandom has merged its BG3 wiki into the old saga, so BG3 is thin there. Test a new wiki with a character that is surely in the game.

## How

The web pages of Fandom block programs; the API does not. If a `mediawiki` tool is available, use it. Otherwise:

1. **Find the exact title:** quest pages have surprising names.
   `<api>?action=query&format=json&list=search&srlimit=5&srsearch=<words>`
2. **Read the page,** one title at a time:
   - bg3.wiki: `<api>?action=query&format=json&prop=extracts&explaintext=1&redirects=1&titles=<title>`
   - Fandom: `<api>?action=query&format=json&prop=revisions&rvprop=content&rvslots=main&titles=<title>`
3. Send a neutral program name as User-Agent, such as `lore-notes/1.0`. **No name, no e-mail address.**

Both checked on 2026-12-22. Details and error messages: `references/mediawiki-api-quirks.md`.

## Judging what it says

- Quest journal text and dialogue are the strongest evidence. "It is believed" is the wiki's guess: say so.
- Branching quest: a table of choice and result, not one story.
- Patches change things. Note the version if the page names it.
- Two pages disagree? Say so; don't choose the nicer one.
- **Not found is an answer.** Never fill canon from memory without marking it.

## Canon notes

One topic per file, from `templates/Canon-Story-Note.md`, in the folder the vault already uses. Each has:

- the source addresses and the date of the check,
- a spoiler warning at the top,
- the official story in own words, not copied; short quotes only, with source,
- what matters later,
- **our run against canon**, with links to the session logs,
- a line in the canon index.

Wiki text is under its own licence (usually CC BY-SA). Longer passages need the name of the wiki and the licence.

## Done when

The question has an answer with page and date, spoilers are where they belong, and guesses are marked.
