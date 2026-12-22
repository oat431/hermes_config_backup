---
name: hermes-setup-replication
description: "Use when Hermes has to be set up on a new or broken computer, handed to someone else, or when live skills and souls have to be saved to the repository."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [hermes, setup, backup, restore, windows]
    related_skills: [hermes-profile-setup, soul-creator, hermes-mcp-setup, skill-library-maintenance]
---

# Hermes: new computer and backup

The repository `hermes_config_backup` is the backup: souls, skills, slash commands and the setup guide. **The guide, `Hermes-Setup-Install.md`, holds every command.** This skill says how to go about it. When the two differ, the guide wins, and gets corrected.

## New computer

1. **Ask first:** whose computer, whose keys, only the main profile or the whole fleet, and is the home server reachable from there?
2. **Before leaving the old one:** is everything pushed? Run the backup part below. What isn't in the repository has to be carried separately: `.env` files, filled-in health and money books, private vaults.
3. **Follow the guide** step by step and check each one before the next.
4. **Someone else's computer:** their own keys. No private paths or addresses of Panomete, and no knowledge base with personal facts.
5. **Finish** with the checklist at the end of the guide. Correct the guide where reality was different.

## Save live changes to the repository

Hermes changes its own skills while it works, so the live copy can be ahead of the repository.

1. **List** the skills of the main home and of every profile. Take the profiles from the folder, not from memory.
2. **Which are ours?**

   | Evidence | Meaning |
   |---|---|
   | Listed in `skills/.hub/lock.json` | Installed from a registry. Not ours, can be installed again |
   | In `hermes-agent/skills/` or `hermes-agent/optional-skills/` | Ships with Hermes |
   | Neither | Probably ours. The author line helps, but isn't proof |

3. **Compare whole folders**, not only `SKILL.md`, and ignore line endings and `__pycache__`.

   | Difference | What to do |
   |---|---|
   | Live has newer text, all files there | Bring the change over, after reading it |
   | Live has fewer files | **Don't copy.** Hermes may have archived the rest in `skills/.archive/` |
   | Repository is newer | Install it live, after a yes |
   | Only live | New skill. Bring it into the right pack |

4. **Read what comes in** before it is saved. This repository is public: no keys, addresses, money, health, or names of other people.
5. Run both checkers. Update `skills/Overview.md` and the routing table.
6. Show `git status`. Commit and push only when asked.

A lesson that was written into a skill that ships with Hermes is lost at the next update. Move it into one of ours.

## A key got into a commit

1. Not pushed yet: take it out of the commit, not only out of the file.
2. Pushed, or blocked by GitHub while pushing: treat the key as known to others. Panomete replaces it at the provider. Removing it from the history comes second.
3. Never repeat the key in the chat, not even shortened.

`config.yaml` never goes into the repository. Its `mcp_servers` block holds live keys.

## Finished When

- [ ] New computer: every line of the guide's checklist is ticked, with the real result
- [ ] Backup: no skill of ours differs without a reason that is written down
- [ ] Both checkers report 0 errors
