---
name: hermes-profile-setup
description: "Use when a Hermes profile has to be created, repaired, moved to another model or provider, tidied (memory), or retired."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [hermes, profile, provider, model, memory, configuration]
    related_skills: [soul-creator, hermes-mcp-setup, hermes-setup-replication]
---

# Hermes Profile Setup

A profile is a separate Hermes home: own config, keys, soul, skills, memory and chats. This skill is about the plumbing. What the soul says → `soul-creator`.

**Rules**

- Show every change to a config, a key file or memory first, and wait for a yes. For several profiles: one list, one yes.
- Change settings with `hermes config set`, not by editing the file. A wrong indent breaks the running gateway.
- Never print a value from `.env`, `auth.json` or an `env:` block. Names only.

`<name>` is the profile. `hermes -p <name> …` works for every command. Without `-p` it means the active profile.

## Create

A profile is worth it when work needs its own voice, tools or memory. For a new topic inside an existing one, add a skill.

1. Create it:

   ```bash
   hermes profile create <name> --clone --description "<one line: what it is for>"
   ```

   `--clone` copies config, keys, soul and **all** skills of the active profile. `--no-skills` instead starts without the bundled ones. See `hermes profile create --help` for how logins are shared.
2. Remove what doesn't fit the job. A fitness profile needs no database server. Each tool and skill costs attention in every chat.
3. Install the skills from the soul's routing table and its slash commands.
4. Install the soul (`soul-creator`, mode 4).
5. Test it (below).

## Test

```bash
hermes -p <name> config check
hermes -p <name> chat -q "Which model are you, and what is your role?"
hermes -p <name> mcp list
```

Then one real request in the app, in a new chat. All of it has to work: a profile that answers can still be without its tools.

## Repair

Look first: `hermes -p <name> config check`, then the last lines of `logs/`.

| What you see | Likely cause | Repair |
|---|---|---|
| "Gateway needs setup" when it opens | `_config_version` is missing, or there is an empty `gateway: {}` | Take the version number from the main config; remove the empty block |
| No model, or protocol errors | `base_url` belongs to an earlier provider | `hermes -p <name> config unset model.base_url` |
| "Access denied" for a model | The plan doesn't include it, although the list shows it | Test the model with one question before you switch to it |
| Key not found | The profile has its own `.env` and `auth.json` | Add the key there, or sign in for that profile |
| No tool servers | `mcp_servers` isn't inherited from main | Add the block to that profile → `hermes-mcp-setup` |
| Its own model missing in the model picker | Old list in the cache | `references/provider-models.md` |
| It behaves like before the change | The chat is older than the change | New chat |

## Change model or provider everywhere

1. **Take stock:** provider, model and `base_url` of every profile in one table. List the profiles from the folder, not from memory.
2. **Try the new model** in one throwaway chat with the real key.
3. Show the table old → new. Wait for a yes.
4. Per profile: set `model.provider` and `model.default`, unset an old `model.base_url`, make sure the key is available there. Leave `base_url` lines under `fallback_providers:` alone.
5. Read every value back and compare it with the table. Then one test question per profile.
6. Update `Hermes-Setup-Install.md` in the repository. It is the only place that names the current model.

## Memory

Full, or full of old things: `references/memory-cleanup.md`.

## Retire

Export, check the export, delete, in that order: `scripts/retire_profiles.sh`.

- **Deleting needs its own yes**, with the names of the profiles. They are gone afterwards, chats included.
- The export leaves keys out on purpose. The script copies each `.env` separately into `profile-exports/_env/`. That folder never goes into a repository.
- Name them: `bash scripts/retire_profiles.sh <name> <name>`. `--all` takes every profile except main.
- It can run again after an interruption and skips what is done. On Windows a delete may fail because a file is in use; run the same command again.
- Way back: `hermes profile import <archive>`, then put the `.env` in place.

## Finished When

- [ ] The three test commands work, in every profile that was touched
- [ ] No key was shown in the chat
- [ ] The setup guide and the fleet registry still describe what exists
