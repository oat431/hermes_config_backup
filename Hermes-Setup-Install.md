---
title: "Hermes Setup Install"
tags: [hermes, setup, guide, xiaomi, mimo, searxng, windows]
---

# Hermes Setup Install — Step-by-Step

> **Purpose:** Replicate Panomete's Hermes setup on any Windows computer — a new machine (old one broke) or a friend's machine.
> **Target spec:** Hermes desktop app + **Xiaomi MiMo** as the single provider for the main agent and all 9 specialist profiles + searxng (homelab via Tailscale, or local Docker) + skills, souls and knowledge base from this repo.
> **Handoff source:** GitHub repo `github.com/oat431/hermes_config_backup` (public: souls in `souls/`, skills in `skills/`, facts and routing tables in `agent-knowledge-base/`). USB copy is the offline fallback.
> **Target paths:** `%LOCALAPPDATA%\hermes` (HERMES_HOME on Windows). `~/.hermes` does **not** exist on Windows — always resolve via `$env:LOCALAPPDATA\hermes`.

```mermaid
flowchart LR
    A[Step 0: Push backup repo<br/>on your machine] --> B[Step 1: Install Hermes<br/>PowerShell one-liner]
    B --> C[Step 2: Model provider<br/>Xiaomi MiMo]
    C --> D[Step 3: searxng<br/>Tailscale or local Docker]
    D --> E[Step 4: Wire searxng into Hermes]
    E --> F[Step 5: User skills<br/>from skills/]
    F --> G[Step 6: Main soul]
    G --> H[Step 7: Profiles<br/>from souls/]
    H --> I[Step 8: MCP servers]
    I --> J[Step 9: Desktop + verify]
```

---

## Current setup at a glance (what you're replicating)

| Layer | What | Where it lives |
|---|---|---|
| Main model | `mimo-v2.6-pro` via **xiaomi** | main `config.yaml` + `XIAOMI_API_KEY` in `.env` |
| Profile models | `mimo-v2.6-pro` via **xiaomi** — same model + provider for all profiles | each profile's `config.yaml` + `XIAOMI_API_KEY` in `.env` |
| Search | searxng backend, homelab instance `http://100.73.143.25:7004` (Tailscale) or local Docker | `SEARXNG_URL` in `.env` |
| MCP | github, postgres, drawio, filesystem, searxng | `mcp_servers` in main + every profile `config.yaml` |
| Skills | our own library | `skills/` in this repo → `skills\` of each profile |
| Knowledge base | facts, rules, routing tables | `agent-knowledge-base/` in this repo, read in place under `~/knowledge_base` |
| Souls | main soul + 9 profile souls | `souls/` in this repo |
| Memory | limits 4000 (memory) / 2500 (user profile) chars | main `config.yaml` |

**Model assignment:** every profile + the main agent run `mimo-v2.6-pro` via `xiaomi` (single uniform default). Xiaomi MiMo v2.6 models:

| Model | Good for |
|---|---|
| `mimo-v2.6-pro` | **default** — capable all-rounder |
| `mimo-v2.6-flash` | fast, lightweight tasks |
| `mimo-v2.6-pro-ultraspeed` | ultra-low latency |
| `mimo-v2.5-pro` | previous-gen pro |

---

## Step 0 — Push the backup repo (on YOUR machine, before going)

The whole handoff is the GitHub repo. Make sure it's current:

```bash
cd "$HOME/knowledge_base/hermes_config_backup"
git add -A
git commit -m "chore: sync souls/skills/guide"
git push
```

- What lives where: `souls/`, `skills/`, `agent-knowledge-base/`, and `Hermes-Setup-Install.md` (this guide).
- ⚠️ Repo is **public** — anything pushed is world-readable. Money and health figures are never in here: the repo has blank templates only. The filled-in money book and health book, and the private document vault, exist on one computer. Carry them over on an encrypted drive.
- **Offline fallback (USB):** zip the repo: steps 5–7 then read from USB instead of the internet.

---

## Step 1 — Install Hermes (on the target)

Open **PowerShell** (Win+X → Terminal) and run:

```powershell
iex (irm https://hermes-agent.nousresearch.com/install.ps1)
```

What the installer does (no admin needed):
- Installs uv, Python 3.11, Node.js, ripgrep, ffmpeg, and a **portable Git Bash** (MinGit unpacked to `%LOCALAPPDATA%\hermes\git` — isolated from any system Git)
- Everything lands in `%LOCALAPPDATA%\hermes`

Verify:

```powershell
hermes --version
```

> ⚠️ **Windows Defender / antivirus flags `uv.exe`?** False positive on Astral's uv (unsigned Rust binary). Whitelist the folder, not the hash: PowerShell as Admin → `Add-MpPreference -ExclusionPath "$env:LOCALAPPDATA\hermes\bin"`.

---

## Step 2 — Model provider (Xiaomi MiMo v2.6, single provider)

Everything — the main agent and all 9 profiles — runs on **Xiaomi MiMo v2.6**, `provider: xiaomi`. One key covers every agent.

```bash
hermes config set model.provider xiaomi
hermes config set model.default mimo-v2.6-pro
```

Key goes into `%LOCALAPPDATA%\hermes\.env` as:

```ini
XIAOMI_API_KEY=<your-xiaomi-api-key>
```

> ⚠️ **Xiaomi API key** is stored in `auth.json` (credential_pool) or `.env` as `XIAOMI_API_KEY`. The provider resolves its own base_url (`https://api.xiaomimimo.com/v1`) — no per-profile `.env` needed for xiaomi.

Per-profile config block (identical for all 9):

```yaml
model:
  default: mimo-v2.6-pro
  provider: xiaomi
```

> ⚠️ **Protocol rule:** `provider` decides which API protocol Hermes speaks; `base_url` decides where requests go. Don't leave a stale `base_url` pointing at z.ai / DeepSeek / OpenRouter / alibaba in a profile that now uses `xiaomi` — you'll get protocol errors. If `base_url` is unset in `config.yaml`, the provider resolves its own default endpoint (recommended — don't set `base_url` per-profile).

**Model quick-picks (Xiaomi MiMo v2.6):**

| Model | Good for |
|---|---|
| `mimo-v2.6-pro` | **default** — capable all-rounder |
| `mimo-v2.6-flash` | fast, lightweight tasks |
| `mimo-v2.6-pro-ultraspeed` | ultra-low latency |
| `mimo-v2.5-pro` | previous-gen pro |

Switch anytime: `hermes -m <model>` per session, or `hermes config set model.default <model>` + `/reset` globally.

---

## Step 3 — searxng (two options)

### Option A — Homelab instance via Tailscale (zero install)

If the new machine joins your Tailnet (IP `100.73.143.25`, port `7004`): **no Docker needed**. The instance is already running. Skip to Step 4 and use:

```ini
SEARXNG_URL=http://100.73.143.25:7004
```

### Option B — Local Docker (works offline from the homelab)

**3.1 Install Docker Desktop** (free, WSL2 backend):

```powershell
winget install --id Docker.DockerDesktop
```

- Reboot if asked; start Docker Desktop and wait for the whale icon to go steady.
- No WSL2 yet? Docker Desktop offers to install it during first run.

**3.2 Create the searxng folder** (`C:\searxng` — or anywhere):

```powershell
mkdir C:\searxng\core-config
```

**3.3 `C:\searxng\docker-compose.yml`** (official template, `:Z` mount flag removed — SELinux-only, breaks on Windows):

```yaml
name: searxng

services:
  core:
    container_name: searxng-core
    image: docker.io/searxng/searxng:${SEARXNG_VERSION:-latest}
    restart: always
    ports:
      - ${SEARXNG_HOST:+${SEARXNG_HOST}:}${SEARXNG_PORT:-7004}:${SEARXNG_PORT:-7004}
    env_file: ./.env
    volumes:
      - ./core-config/:/etc/searxng/
      - core-data:/var/cache/searxng/

  valkey:
    container_name: searxng-valkey
    image: docker.io/valkey/valkey:9-alpine
    command: valkey-server --save 30 1 --loglevel warning
    restart: always
    volumes:
      - valkey-data:/data/

volumes:
  core-data:
  valkey-data:
```

**3.4 `C:\searxng\.env`**:

```ini
SEARXNG_PORT=7004
```

**3.5 `C:\searxng\core-config\settings.yml`** — the **JSON format is required by Hermes**. Minimal override (searxng deep-merges it over defaults):

```yaml
server:
  secret_key: "paste-any-long-random-string-here"

search:
  formats:
    - html
    - json
```

**3.6 Start it:**

```powershell
cd C:\searxng
docker compose up -d
```

**3.7 Verify the JSON API works:**

```powershell
curl "http://127.0.0.1:7004/search?q=test&format=json"
```

Expect a JSON response with `results`. (A 400 `invalid format` = settings.yml not picked up — `docker compose restart`.)

---

## Step 4 — Wire searxng into Hermes

```powershell
hermes config set web.backend searxng
```

Then add to `%LOCALAPPDATA%\hermes\.env` (homelab IP if on Tailscale, `127.0.0.1` if local Docker):

```ini
SEARXNG_URL=http://100.73.143.25:7004
```

Verify — ask Hermes: *"search the web for 'what is hermes agent'"* — it should return live results. (No key needed: searxng is the keyless search backend. It only searches. For reading a page, `web_extract` needs its own provider in `web.extract_backend`: see the skill `hermes-web-backends`.)

---

## Step 5 — Install the skills (from `skills/`)

**Clone into `knowledge_base`.** The souls read `agent-knowledge-base/` from there, and the notes link to each other with that path:

```powershell
New-Item -ItemType Directory -Force $HOME\knowledge_base
```

```powershell
git clone https://github.com/oat431/hermes_config_backup.git $HOME\knowledge_base\hermes_config_backup
```

**Copying a folder is the install.** Hermes finds every `SKILL.md` below `skills\`; the folders in between are only for people. Each profile gets `skills/shared/`, its hats, the packs its routing table names, and its slash commands from `skills/bundles/<soul>/`. For the main profile:

```powershell
$R = "$HOME\knowledge_base\hermes_config_backup\skills"; $T = "$env:LOCALAPPDATA\hermes"
foreach ($p in "shared", "packs\hermes-admin", "packs\vault") { Copy-Item -Recurse "$R\$p" "$T\skills\" }
Copy-Item -Recurse "$R\packs\writing\pdf-authoring", "$R\packs\spec-and-docs\document-templates" "$T\skills\"
New-Item -ItemType Directory -Force "$T\skill-bundles" | Out-Null
Copy-Item "$R\bundles\main\*.yaml" "$T\skill-bundles\"
```

⚠️ This is for a **fresh** install. Where Hermes already has skills, compare first: it improves its own copies while working. How: skill `hermes-setup-replication`.

Which packs belong to which soul: `skills/Overview.md`. Skills of others (productivity, creative, github, …) are not in this repo. They can be installed again from the registry.

Verify:

```powershell
hermes skills list
```

---

## Step 6 — Install the main soul (from repo)

```powershell
# back up the fresh default first
Copy-Item $env:LOCALAPPDATA\hermes\SOUL.md $env:LOCALAPPDATA\hermes\SOUL.md.default
Invoke-WebRequest "https://raw.githubusercontent.com/oat431/hermes_config_backup/main/souls/main/main-soul.md" -OutFile $env:LOCALAPPDATA\hermes\SOUL.md
```

This replaces the default persona with OraMesLita (everyday helper, keeper of Hermes, and the one who knows the other nine souls). Start a **new chat** to load it.

> It needs the skills from Step 5 and the folder `agent-knowledge-base/`. Without them it looks installed but has nothing to work with.

---

## Step 7 — Install the 9 profiles (from `souls/`)

For each soul: create the profile, then let the script copy its soul, skills and slash commands. Example `manager`:

```powershell
hermes profile create manager --no-skills
```

```powershell
powershell -ExecutionPolicy Bypass -File $HOME\knowledge_base\hermes_config_backup\souls\scripts\install_soul.ps1 manager -Apply
```

- Without `-Apply` the script only shows what it would copy. It reads the routing table of the soul, never overwrites a skill, and keeps the profile's first `SOUL.md` as `SOUL.md.before-v2`.
- **Don't use `--clone`.** It copies the skills of the main profile as well.
- A new profile takes over model and keys from the main one, unless you say `--no-credentials`. Check it: `hermes -p manager config check`.

If the model is missing, this is the block for the profile's `config.yaml`:

```yaml
model:
  default: mimo-v2.6-pro
  provider: xiaomi
```

> MCP servers are **per-profile config**, not inherited from the main config. Give each profile only what it needs: copy that part of the `mcp_servers` block from Step 8.

The nine:

| Profile           | Soul file                                  |
| ----------------- | ------------------------------------------ |
| manager (v2)†     | `souls/ai-sdlc/manager-soul.md`            |
| worker (v2)†      | `souls/ai-sdlc/worker-soul.md`             |
| operator (v2)†    | `souls/ai-sdlc/operator-soul.md`           |
| auditor (v2)†     | `souls/ai-sdlc/auditor-soul.md`            |
| designer (v2)†    | `souls/ai-sdlc/designer-soul.md`           |
| selfhood (v2)†    | `souls/life-style/selfhood-soul.md`        |
| artificium (v2)†  | `souls/life-style/artificium-soul.md`      |
| praeceptor (v2)†  | `souls/life-style/praeceptor-soul.md`      |
| sanctuarium (v2)† | `souls/life-style/sanctuarium-soul.md`     |

† = v2: `operator` replaces `devops`, `designer` replaces `ui-ux`, `manager` replaces `product-owner`, `auditor` replaces `qa` and `security-engineer`, `worker` replaces `full-stack`, `data-engineer` and `llmops`, `selfhood` replaces `gym`, `health-guide`, `educator`, `book-summarizer` and `deck`, `artificium` replaces `photo-artisan`, `audiophile` and `journey-writer`, `praeceptor` replaces `career-coach` and `financial-advisor`. `sanctuarium` is new and replaces nothing. Paths start at the repo root. Each soul reads the folder `agent-knowledge-base/` in place.

Check: `hermes profile list`. Full-fidelity alternative: `hermes profile import <profile.tar.gz>`.

---

## Step 8 — MCP servers

Add to main `config.yaml` **and** each profile `config.yaml` that needs them (sanitized template — fill your own values):

```yaml
mcp_servers:
  github:
    command: "npx"
    args: ["-y", "@modelcontextprotocol/server-github"]
    env:
      GITHUB_PERSONAL_ACCESS_TOKEN: "<your-github-pat>"
    timeout: 60

  postgres:
    command: "npx"
    args: ["-y", "@modelcontextprotocol/server-postgres", "postgresql://user:pass@host:5432/dbname"]

  drawio:
    command: "npx"
    args: ["-y", "@drawio/mcp"]

  filesystem:
    command: "npx"
    args: ["-y", "@modelcontextprotocol/server-filesystem",
           "F:\\projects", "~/knowledge_base", "C:\\Users\\Admin\\.openclaw\\workspace"]

  searxng:
    command: "npx"
    args: ["-y", "mcp-searxng"]
    env:
      SEARXNG_URL: "http://100.73.143.25:7004"
    timeout: 30
```

> ⚠️ **Never commit live tokens.** The repo copy of any `config.yaml` must stay sanitized (model block only). MCP env lives in the machine-local file.
> The `designer` profile also needs the FigCraft MCP server, and `artificium` needs LightCraft and PhotoCraft: see the skill `artcraft-mcp-wiring`.

> Adding one, saving memory with `lazy`, and search in local files with Everything: skill `hermes-mcp-setup`.

> Requires Node.js/npx (installed by Hermes in Step 1). Changes need an agent restart — no hot-reload.

---

## Step 9 — Desktop app + final verification

```powershell
hermes desktop
```

Checklist (in order):

- [ ] `hermes --version` works
- [ ] `hermes doctor` — no red flags
- [ ] Chat test: *"hello"* — responds via mimo-v2.6-pro
- [ ] Profile test: switch to `praeceptor`, ask *"what model are you"* — mimo-v2.6-pro via xiaomi
- [ ] Search test: *"search the web for X"* — searxng returns live results
- [ ] MCP test: ask any profile to *"list github repos"* — github MCP responds
- [ ] `hermes skills list` — the skills from Step 5 are there
- [ ] `hermes profile list` — all created profiles present
- [ ] Docker (Option B only): `docker ps` shows `searxng-core` + `searxng-valkey` running

---

## Troubleshooting

| Symptom | Fix |
|---|---|
| Antivirus flags `uv.exe` | False positive — whitelist `%LOCALAPPDATA%\hermes\bin` folder (see Step 1) |
| `cat ~/.hermes/...` fails | Windows: HERMES_HOME is `%LOCALAPPDATA%\hermes`, not `~/.hermes` |
| Profile uses wrong model / provider errors | Check the profile's own `config.yaml` — profiles don't inherit the main model block. `provider` and `base_url` must agree; unset `base_url` to let the provider resolve it |
| Profile can't see MCP servers | `mcp_servers` block missing from that profile's `config.yaml` — copy from Step 8, then restart |
| searxng returns `invalid format` | `settings.yml` missing `formats: [html, json]` or not mounted → `docker compose restart` |
| Homelab searxng unreachable | Not on Tailscale (or homelab down) — join the Tailnet or fall back to local Docker (Option B) |
| Port 7004 already in use | Change `SEARXNG_PORT` in `.env` **and** `SEARXNG_URL` in Hermes `.env` |
| `hermes skills install` fails | Check branch is `main` in the URL; check network; retry — or folder-copy from the clone |
| Push blocked: "Push cannot contain secrets" | A `config.yaml` in the push has live MCP credentials. Sanitize — keep the model block, strip `mcp_servers` env values |
| Search works but web page fetch fails | Searxng only searches. Set `web.extract_backend`: skill `hermes-web-backends` |
| Memory at capacity warnings | `hermes config set memory.memory_char_limit 4000` + `hermes config set memory.user_char_limit 2500`, then `/reset` |
| Model responds slow | Switch tier: `hermes -m mimo-v2.6-flash` (fast) or back via `hermes model` |

## Maintenance & backup notes

- **The repo IS the backup.** `git push` after any soul/skill/guide change = offsite backup. Habit: `git add -A && git commit && git push` after sessions that changed skills/souls.
- **Bring live changes back (live → repo):** Hermes improves its own skills. Compare each live skill with the one in `skills/`, read the difference, then copy it over. Steps and traps: skill `hermes-setup-replication`.
- **Skills of others are not backed up.** They can be installed again. Only `skills/` is yours.
- **Keys are the owner's responsibility.** `XIAOMI_API_KEY`, `GITHUB_TOKEN`… live only in `%LOCALAPPDATA%\hermes\.env` (and each profile's `.env`). Never in chats, logs, or the repo.
- **Profiles aren't repo-backed beyond souls** (decision 2026-08-22): draft in chat, create on Hermes desktop. Souls + this guide are the restore path.
- Update Hermes: `hermes update`. Health check: `hermes doctor`. Computer-use issues: `hermes computer-use doctor`.
- Older versions: `oat431/oralita_md` was the first handoff repo, its copies are stale. The setup with 18 profiles is in this repo at commit `c840c86`.
