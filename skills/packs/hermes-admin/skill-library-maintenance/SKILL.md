---
name: skill-library-maintenance
description: "Use when looking for a skill, writing or improving one, or when skills overlap, are outdated, too long or too many."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [skills, skill-library, find-skills, curation, maintenance]
    related_skills: [soul-creator, hermes-setup-replication]
---

# Skill Library Maintenance

A skill describes how a **kind of work** is done. It is not a diary of one evening. Good ones are found at the right moment, short enough to be read, and true.

**Rule:** the library in the repository `hermes_config_backup/skills/` is the master. Change it there, show the change, then install it. Hermes also changes its live copies by itself; how to bring those back is in `hermes-setup-replication`.

## "Is there a skill for …?"

1. **Our own:** `skills/Overview.md`, and the skill list Hermes shows.
2. **The registries:** `hermes skills search <words>`, then `hermes skills inspect <name>`.
3. **Judge before recommending:** who made it, how many use it, when was it last changed, and what does it really do? Read the whole `SKILL.md` and every script. A skill is instructions that an agent will follow with your rights.
4. Recommend one or two with a reason, or say that none is good. Install only after a yes.

Nothing fits, and the work will come back? Write one.

## Where does a lesson go?

Stop at the first line that fits.

1. It is a fact, an address or a decision → knowledge base
2. A skill we have covers this kind of work → change that one
3. It needs a lot of detail that is rarely used → a file in that skill's `references/`, named in its `SKILL.md`
4. No skill covers it, and it will come back → a new skill
5. It happened once → nowhere

Worth keeping: a correction by Panomete, a step that was missing, a check that found something, a trap that will still be there next month. Not worth keeping: "tool X was down", today's paths, general advice such as "be careful".

## Which skills may be changed?

| Skill | May it be changed? |
|---|---|
| Ours, in the repository | Yes |
| Ships with Hermes, or installed from a registry | No, an update overwrites it. Write our own, or report the fault |
| Outside project with only our header (`kien-thai`, `slidev`) | Text stays as its authors wrote it |

## Writing one

```yaml
---
name: kebab-case-name          # same as the folder
description: "Use when <situation, in words Panomete would use>."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [...]
    related_skills: [...]      # only skills that exist
---
```

- **The description decides whether it is ever used.** The list shows about the first 60 characters. It says *when*, not *how*: an agent that reads the method there doesn't open the skill.
- **Up to 200 lines.** Long tables, examples and special cases go to `references/`. Repeated steps with one right result go to `scripts/`. Name every such file in `SKILL.md`, with when to read it.
- **Each rule can be checked.** Not "be thorough" but "every link opens".
- **Say what to do**, and what to do when it fails. A wall of "never" gets argued with.
- **No private things:** this repository is public. Placeholders for addresses, no names of other people.
- Plain, short sentences.

## Improving one

Signs that it is due: two rules contradict each other, "proven on 12 March" stories in the text, paths that no longer exist, commands that a program no longer has, the same warning three times, one skill for three different jobs.

1. Read all of it, scripts included.
2. **Test the claims** against today's program: `--help`, the version, a real run. Old notes about tools are wrong more often than you think.
3. Replace, don't stack. A new rule removes the old one.
4. Keep knowledge that is still true. Move it, and say where.

## Merging

1. Compare the triggers. Two skills that would answer the same sentence should be one.
2. Take the better one as the base. Go through the other section by section: already there, better there, missing, outdated.
3. Move the name as well: routing table, slash commands, `related_skills`, `Overview.md`.
4. Remove the old one only when every section has an answer.

## Check

```bash
python souls/scripts/check_fleet.py
```

- [ ] 0 errors. The skill is named by a routing table, or it will never be used
- [ ] Every script was run once with a good and once with a bad input
- [ ] In a new chat, a normal sentence of Panomete's leads to the skill
- [ ] `skills/Overview.md` has its row

Say which of these you did. "Checked" without that means nothing.
