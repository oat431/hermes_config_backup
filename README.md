# hermes_config_backup

The safety net for my AI workstation. Hermes runs on this Windows box across 18 profiles, and the machine has already died on me once. This repo is how I rebuild the whole thing from scratch: the souls, the skills, and a step-by-step runbook.

## Pre-flight: set up `~/knowledge_base`

This repo is part of a series that lives side by side in one folder, `knowledge_base` in your home folder. Notes and agent skills point at each other with paths like `~/knowledge_base/swe-knowledge/…`, so the folder name and the repo names matter.

1. **Create the folder** if you don't have it yet (once per machine):

   ```powershell
   New-Item -ItemType Directory -Force ~\knowledge_base
   ```

   On Linux or macOS: `mkdir -p ~/knowledge_base`
2. **Clone into it.** Keep the default folder names. Clone this repo, plus any others from the series you want:

   ```bash
   cd ~/knowledge_base
   git clone https://github.com/oat431/hermes_config_backup.git
   ```

3. **Open it in Obsidian** as a vault from `~/knowledge_base/hermes_config_backup`.

| Repo | What it holds |
|---|---|
| [swe-knowledge](https://github.com/oat431/swe-knowledge) | Software engineering: SWEBOK v4, six Bodies of Knowledge, ship-day checklists |
| [cs-knowledge](https://github.com/oat431/cs-knowledge) | Computer science body of knowledge |
| [ai-knowledge](https://github.com/oat431/ai-knowledge) | AI engineering |
| [general-knowledge](https://github.com/oat431/general-knowledge) | Thai curriculum ป.1–ม.6, humanities, book notes |
| [occupation-knowledge](https://github.com/oat431/occupation-knowledge) | Occupations by lineage of work, including the software engineer career paths |
| [document_template](https://github.com/oat431/document_template) | Document templates for spec-driven development |
| [hermes_config_backup](https://github.com/oat431/hermes_config_backup) ← this repo | Hermes agent souls, skills and the setup runbook |
| [oralita_md](https://github.com/oat431/oralita_md) | Personal notebook: fitness, home lab, papers, musicals |

`~` is your home folder: `C:\Users\<you>` on Windows, `/home/<you>` on Linux, `/Users/<you>` on macOS. Don't rename the cloned folders: links between repos rely on the names.

## What's in here

- **[soul-collection/](https://github.com/oat431/hermes_config_backup/tree/main/soul-collection)**: the personalities. The main soul (plus old v1) and 10 **Life Styles** profile souls (journey-writer, book-summarizer, educator, career-coach, financial-advisor, gym, health-guide, audiophile, deck, photo-artisan). The engineering crew became the v2 souls `operator`, `designer`, `manager`, `auditor` and `worker` in [souls/](https://github.com/oat431/hermes_config_backup/tree/main/souls). The index is [profile-registry.md](https://github.com/oat431/hermes_config_backup/blob/main/soul-collection/profile-registry.md).
- **[workflow/](https://github.com/oat431/hermes_config_backup/tree/main/workflow)**: the skills. Every profile's skill library (500+ notes) and shared skills that have not moved to v2 yet.
- **souls/, skills/, agent-knowledge-base/**: version 2, in progress. Skills move here from `workflow/` one fleet at a time. The plan is in `Soul-V2-Plan/`.
- **[Hermes-Setup-Install.md](https://github.com/oat431/hermes_config_backup/blob/main/Hermes-Setup-Install.md)**: the runbook. Steps 0 to 9 to replicate this setup on any Windows machine: install Hermes, wire up the model provider, searxng search (homelab via Tailscale or local Docker), drop in skills and souls, hook up MCP servers, verify.
- **Hermes-Config-Review-2026-10-23.md**: the latest full audit of the live config. Gateway migration story and the decisions still sitting on my desk.

## What's not in here

No `config.yaml`, no `.env`, no live keys. Those get typed by hand on the new machine, and the runbook says exactly where each one goes. This repo is markdown only (plus a little Python hiding in the skills).

## How to use it

Clone it into `~/knowledge_base` on a fresh machine (see Pre-flight above), open [Hermes-Setup-Install.md](https://github.com/oat431/hermes_config_backup/blob/main/Hermes-Setup-Install.md), follow the steps. Everything else is reference material for the runbook.

## License

Public domain under [The Unlicense](https://github.com/oat431/hermes_config_backup/blob/main/LICENSE). Take what's useful.
