---
title: "Hermes Fit"
tags: [hermes, soul, plan, v2, skills, curator, self-improvement]
created: 2026-12-12
status: draft
---

# 07 · Does v2 work on Hermes?

> **Index:** [[00_Soul-V2-Plan-Index]] · **Example:** [[06_Example-IT-Support]]
> Checked against the installed Hermes source (`%LOCALAPPDATA%\hermes\hermes-agent`, commit `750c82d`, 2026-12-10) and the live `config.yaml` skills blocks. File references below are in that source tree.

## Verdict

✅ **Yes, without changing Hermes.** Every v2 piece maps onto a native Hermes feature, and the self-evolving skill loop keeps working. Under v2 it gets *better*: one lesson can improve a shared pack for every profile. Three settings need care (hat drift, description length, where new skills land), and one repo-safety rule matters.

## v2 concept → Hermes mechanism

| v2 concept | Hermes mechanism | Evidence |
|---|---|---|
| Wide soul | Each profile's `SOUL.md` is identity slot #1, always in the system prompt. Truncated (head/tail) only if it exceeds `context_file_max_chars`; v2 souls (~90 lines) are far below that | `agent/prompt_builder.py` `load_soul_md`, `_truncate_content` |
| Hats and packs are skills | The system prompt carries an index (`<available_skills>`, name + description). The model loads full skills on demand with `skill_view`, and is told to load **every** relevant one ("err on the side of loading"). Several at once is the normal path | `prompt_builder.py` `build_skills_system_prompt`, `_render_skills_index` |
| "Load network first" by hand | `/network-ops` (or `/skill network-ops`) loads a skill into the turn | `agent/skill_commands.py` |
| Hat + packs in one command | **Skill bundles**: `<HERMES_HOME>/skill-bundles/*.yaml` with `skills: [...]`; `/<bundle>` loads them all in one message. Each profile has its own HERMES_HOME, so each has its own bundles | `agent/skill_bundles.py` |
| Packs shared across profiles | `skills.external_dirs`: extra read roots, lowest precedence (project > local > create_dir > external) | `agent/skill_utils.py` `get_skill_search_roots` |
| Graph node with pinned skills | `skills.auto_load`: skill names fully loaded in every new session (CLI, gateway, cron, API) | `hermes_cli/config_defaults.py` `skills.auto_load` |
| Graph edges between agents | Bot Mode `message_agent` (teammate-to-teammate delivery, fan-out); Kanban dispatcher spawns the assigned profile per task, and the review column spawns a profile with the bundled `sdlc-review` skill | `bots/__init__.py`, `kanban.*` in `config_defaults.py` |

## The self-evolving loop, and what v2 changes

### How it works today

1. Every `skills.creation_nudge_interval` turns (your config: **15**), Hermes forks the agent in the background to review the conversation (`agent/background_review.py`).
2. The fork only gets the skills tools, plus memory when a memory review fired, plus read-only `read_file`/`search_files`. **It cannot edit `SOUL.md`.**
3. Its preference order (`_SKILL_REVIEW_PROMPT`):
   1. patch a **skill loaded this session**
   2. patch an existing umbrella skill
   3. add a `references/`, `templates/` or `scripts/` file under an umbrella
   4. create a new **class-level** skill (never a one-session "fix-X-today" skill)
4. New skills go to the profile's own `skills/` folder, or to `skills.create_dir` if set.
5. Every write is ledgered (`skills/.curator_ledger.jsonl`) and reversible (`hermes curator ledger` / `rollback`).
6. The curator runs weekly when idle: agent-created skills unused for 14 days → stale, 30 days → archived (recoverable). Your `consolidate: false` keeps it prune-only.

### Why v2 fits it well

The split v2 wants (stable soul, evolving knowledge) is exactly Hermes' split: the soul is out of the fork's reach, and all learning flows into skills.

### Three things to set up

| # | Risk under v2 | Why | Fix |
|---|---|---|---|
| 1 | **Hat drift.** Lessons get written into hat skills | The hat is loaded in every session, and the fork patches loaded skills first. Over time, procedures pile into `hat-*` and the hat turns back into a v1 soul | `hermes curator lock hat-<name>` for every hat skill. Locked skills stay loadable but `skill_manage`, `write_file`, `patch` and terminal writes refuse them, so the fork falls through to the packs. You still edit hats by hand |
| 2 | **Short index descriptions** | `skills.index_desc_limit` defaults to **60 chars**. The router only sees the first 60 characters of each description | Put the trigger words in the first 60 chars (the example skills are now written this way), or raise the limit to ~120 in v2 profiles (more tokens per session) |
| 3 | **Lessons stay trapped in one profile** | By default, new skills land in that profile's own folder. That's how v1 got Go skills under `product-owner` | Put packs in a shared `external_dirs` root, so a patch from any profile improves the shared pack. Point `create_dir` at a shared **inbox**, so new skills from all profiles land in one place and you sort them into packs weekly |

What the source says about shared roots (`tools/skill_manager_guards.py`): the review fork **can patch content** in `external_dirs` skills, but **deleting or archiving them is refused** ("externally owned and read-only to autonomous curation"). Learning reaches shared packs; cleanup stays with you. Verify this with one test session in Phase 0 before relying on it.

### ⚠️ Repo safety

Do **not** point `external_dirs` or `create_dir` at this repo's working tree. The repo is public, Obsidian Git auto-commits ("vault backup: …"), and agent-written lessons can contain IPs, hostnames or paths. Keep the live shared roots under `%LOCALAPPDATA%\hermes\`, and copy them into `workflow-v2/` with a reviewed diff, the same sync pattern `Hermes-Setup-Install.md` already uses.

## Profile settings for v2 (sketch)

Each v2 profile's `config.yaml`, `skills:` block only:

```yaml
skills:
  external_dirs:
    - ${LOCALAPPDATA}/hermes-v2/packs   # one shared packs root for all v2 profiles
  create_dir: ${LOCALAPPDATA}/hermes-v2/inbox   # new agent-created skills land here, sorted weekly
  index_desc_limit: 120            # trigger words survive the index
  creation_nudge_interval: 15      # unchanged from today
  disabled: []                     # list bundled skills this profile never needs (fewer false loads)
  write_approval: false            # true = stage every skill change for /skills approve
```

> Paths are placeholders. The source documents `~` and `${VAR}` expansion for `create_dir` (relative paths resolve against the profile's HERMES_HOME); confirm the same for `external_dirs`, or use absolute paths, in Phase 0.

Plus, once:

```text
hermes curator lock hat-site-reliability-engineer
hermes curator lock hat-devops-engineer
hermes curator lock hat-technical-writer
hermes curator lock hat-it-technician
```

And bundles per profile: see `examples/it-support/skill-bundles/`.

## Assistant build vs. node build on Hermes

| | Assistant profile | Node profile (graph / bot) |
|---|---|---|
| SOUL.md | Wide soul, all hats | Core principles + boundaries of one hat |
| Skill choice | Index + routing table + `/bundle` | `skills.auto_load: [hat-…, pack, pack]` |
| Triggered by | You in chat | `message_agent` from another bot, Kanban dispatch, cron |
| Evolution | On: fork patches packs | Usually off for nodes (`creation_nudge_interval` high) so a graph stays reproducible; learning happens in the assistant profiles that share the same packs |

The node build is just another profile config over the **same** shared packs. That's how "one library, two builds" from the graph discussion becomes concrete on Hermes.

## Today's state, for contrast

- `external_dirs: []` everywhere: no sharing; every profile keeps its own copies.
- The v1 `devops` profile indexes **108 skills**: 14 of yours, the rest bundled categories (apple, email, social-media, …). Every one is a chance to load the wrong thing.
- No `skill-bundles/` folder yet.

## Add to the rollout

Phase 0 in [[05_Rollout-and-Validation]] gains:

- [ ] Create the shared packs root and inbox outside the repo; set `external_dirs` / `create_dir` on the pilot profile only.
- [ ] Test: in the pilot, cause a lesson about a shared pack; confirm the fork patched the shared copy and `hermes curator ledger` shows it.
- [ ] Test: lock one hat; confirm the fork's next patch goes to a pack instead.
- [ ] Test: `/sre-move` bundle loads all four skills.
- [ ] Decide `index_desc_limit` (front-loaded 60 vs. 120).
