# SOUL.md edit impact — verified semantics

Ground truth lives in the installed source at `%LOCALAPPDATA%\hermes\hermes-agent`. The files that matter: `agent/prompt_refresh.py` (session prompt replay and refresh), `agent/prompt_builder.py`'s `load_soul_md()` (how and when the file is read), `agent/curator.py` (what the curator does and does not touch). Re-verify there when Hermes updates; the behaviors below are what the source implements, not what the docs promise.

## What happens to a running session

- A continuing session replays its stored system prompt verbatim so the provider prefix cache stays warm. `SOUL.md`, skills, and project-context edits do **not** reach it.
- Edits take effect at the next session build (`/new` or a new conversation), or on the next turn after `hermes sessions refresh-prompts`, which records a refresh epoch and rebuilds the prompt exactly once — one prefix-cache break, so marginally more tokens for that turn.
- Nothing watches files; nothing changes mid-turn.

## Scope of an edit

- `load_soul_md()` reads `<profile-home>/SOUL.md` at prompt-build time with the profile home pinned, so an edit affects only that profile's sessions and any subagents spawned with a profile route. Other profiles and the root `HERMES_HOME/SOUL.md` are untouched.
- Content passes an injection scan and truncation. A **user-authored** SOUL (no `distribution.yaml` manifest in the profile dir) loads even if a scan pattern flags it; a **distribution-owned** one is blocked on a scanner hit. A large SOUL can be truncated — keep it lean.

## Overwrite risk

- Hermes never overwrites an existing `SOUL.md` (it only seeds one when missing).
- The curator (`agent/curator.py`, `agent/curator_backup.py`) manages skills and memories and never touches `SOUL.md`.
- With no `distribution.yaml` manifest, `hermes profile install` / `profile update` machinery cannot clobber the file. If a manifest exists and lists `SOUL.md` under `distribution_owned`, treat it as third-party-owned and expect update flows to manage it.

## Practical consequence

Applying an approved diff during an active session is zero-risk to the running session: behavior changes land on the next session (or after `refresh-prompts`). So there is never a reason to postpone an approved edit for fear of disrupting live work.
