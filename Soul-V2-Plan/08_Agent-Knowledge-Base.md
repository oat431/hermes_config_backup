---
title: "Agent Knowledge Base"
tags: [hermes, plan, v2, knowledge-base, rag]
created: 2026-12-12
status: agreed
---

# 08 · `oralita-agent-knowledge-base`: a central knowledge layer for agents

> **Index:** [[00_Soul-V2-Plan-Index]] · **Related:** [[01_Design-Principles]], [[07_Hermes-Fit]]
> **Status:** design agreed (K1–K4, K6 decided; K5 partly: souls decided, knowledge sources deferred). No repo exists yet.

## Why

- The learning vaults (`swe-knowledge`, `occupation-knowledge`, `general-knowledge`, …, about 5,000 notes) are written for **humans re-learning a skill**: long and teaching-shaped. They stay that way.
- Agents need something else: *"for this hat, read these notes first, and here are the rules that matter."*
- v1 souls embed that guidance as long vault-path tables. v2 moves it out of the souls, and this repo is where it goes.

## Decision: map + cards, not a copy

| | ❌ Copy the vaults | ✅ Map + cards (chosen) |
|---|---|---|
| Content | Copies of learning notes | **Pointers** to learning notes + short agent-shaped **cards** + facts that exist nowhere else |
| Source of truth | Two (they drift) | One: the learning vaults |
| When a source changes | Cross-repo sync pipeline | Pointers read the live note; only cards need a refresh |
| Size | Thousands of notes | Tens of notes, growing only where agents struggle |

## Where it sits among the layers

| Layer | Holds | Written by | Lives in |
|---|---|---|---|
| Soul | Who I am, values, boundaries | Panomete | Hermes profile `SOUL.md` |
| Skills (hats + packs) | How to do a task | Panomete + Hermes self-learning loop | Hermes skills / `workflow-v2/` |
| **Agent knowledge base** | What to read, what is true, house rules | **Panomete only (curated)** | `oralita-agent-knowledge-base` |
| Learning vaults | Full teaching material | Panomete | `swe-knowledge`, `occupation-knowledge`, … |
| Memory | Current state, open items | Hermes | Hermes memory |

Rule: agents **read** this repo and never write it. Hermes' background reviewer only has skill tools and read-only file tools, so this holds by default.

## Structure (agent-first, one owner per item)

Each agent (v2 soul) has its own folder, a self-contained package that reads naturally and maps cleanly to a graph node later. Sharing follows the rule already used in the roles vault (`R00-Roles-Index`: one owner per file):

- Every item lives in **exactly one** agent folder: the agent that **owns** that knowledge.
- Other agents **link** to it from their `00_map.md`. They never copy it.
- Only knowledge **with no natural owner** (Panomete's rules, writing style, facts about Panomete) lives in `_common/`.

```text
oralita-agent-knowledge-base/          (PRIVATE repo)
├── 00_index.md
├── 01_glossary.md
├── scripts/                      # link check, staleness check, audience check
├── _common/                      # no owner: every agent may read
│   ├── guides/
│   │   ├── rules/                # Panomete's working rules, vault conventions
│   │   └── styles/               # writing style, Thai writing, note formats
│   └── facts/                    # about Panomete: devices, environment, preferences
├── it-support/
│   ├── 00_map.md                 # entry point: per hat → read these (own items + links)
│   ├── topics/
│   │   ├── delivery/             # owned here: CI/CD belongs to the devops-engineer hat
│   │   ├── network/
│   │   └── hardware/
│   ├── guides/                   # it-support-only standards (audit note format, runbook shape)
│   ├── facts/                    # homelab inventory, service registry pointers
│   └── decisions/                # why no Kubernetes, why AdGuard, why Tailscale for CI
├── worker/
│   ├── 00_map.md                 # links → it-support/topics/delivery, auditor/topics/security
│   └── topics/  guides/  facts/  decisions/
├── auditor/  designer/  manager/
└── selfhood/  sanctuarium/  praeceptor/  artificium/   # life-style agents, same template
```

### The agent template

| Folder | Holds | Example (it-support) |
|---|---|---|
| `00_map.md` | Entry point, organized by hat: own items, links to other agents' items, pointers to learning vaults | "SRE hat → read network ladder card, homelab facts, incident-response source" |
| `topics/` | Distilled cards about a domain this agent owns | `topics/network/dns-ownership.md` |
| `guides/` | Standards only this agent uses, too long for a soul | Audit-note format, runbook shape |
| `facts/` | Truths this agent owns | Homelab inventory, what runs where |
| `decisions/` | Decision records this agent owns (ADR-style: context → decision → why → revisit when) | `no-kubernetes-on-homelab.md` |

### Where things go

| Item | Goes to | Why |
|---|---|---|
| Delivery / CI-CD | `it-support/topics/delivery/` | Devops-engineer owns pipelines (R15); `worker` links |
| Network, hardware | `it-support/topics/` | Only it-support owns them |
| Security | `auditor/topics/security/` | Security-engineer owns it (R12); `worker` and `it-support` link |
| Working rules, writing style | `_common/guides/` | Apply to every agent; no owner |
| Homelab facts | `it-support/facts/` | it-support owns; `auditor` and `worker` link |
| Backups (hosts, schedules, offsite sync) | `it-support/` | K6: it-support owns; `worker` links for data-specific restore checks |
| Facts about Panomete | `_common/facts/` | No owner |
| Decisions | `<owner>/decisions/` | The deciding agent owns it; others link |

### Map shape (`it-support/00_map.md`)

```markdown
# it-support: knowledge map

## Hat: site-reliability-engineer
Own:
1. [[dns-ownership]] (topics/network)
2. [[homelab-inventory]] (facts)
Linked:
3. [[secrets-handling]] (auditor/topics/security)
Learning vault (source):
4. VAULTS_ROOT/occupation-knowledge/…/07_SRE_and_Platform_Engineer/03_Incident_Response/

## Hat: devops-engineer
…
```

### Item frontmatter

```yaml
---
title: "DNS Ownership"
tags: [network, card]
created: 2026-12-12
owner: it-support                    # the one folder this item lives in
audience: [it-support, auditor]      # every agent expected to link it from its map
sources:                             # where the card was distilled from
  - VAULTS_ROOT/oralita_md/home-lab/essential_component/adguard.md
source_checked: 2026-12-12           # last time the card was compared with its sources
---
```

### Structure rules

1. **Same four subfolders** (`topics/ guides/ facts/ decisions/`) in every agent folder, plural names. Create a folder only when it gets its first item.
2. **Filenames unique across the whole repo.** Obsidian resolves `[[wikilinks]]` by name, so two `delivery.md` files make links ambiguous.
3. **No copies between agents.** If a second agent needs an item, it links to the owner's copy. If an item has no clear owner, or a duplicate turns up, it moves to `_common/` (K6).
4. **Don't repeat the soul.** A rule already in `SOUL.md` is not restated in `guides/`; guides hold standards too long for a soul.
5. **`owner` matches the folder** and **`audience` matches the maps.** `scripts/` checks both: an item outside its owner's folder, or an audience agent whose map doesn't link it, is flagged.
6. **Ownership changes are moves.** Move the item to the new owner's folder, update `owner:`, and let the link check list the maps to fix.
7. **New items: ask first.** When an agent drafts a new item, it proposes `owner` and `audience` and asks Panomete where it goes before writing anything (K6).

## Keeping it current (no cross-repo triggers)

| What | Check | How |
|---|---|---|
| Pointers (in agent maps and `sources:`) | **Link check**: does every path still exist? | Script in `scripts/`. Run it after any vault restructure |
| Cards | **Staleness check**: did a source change after `source_checked`? | Weekly job (Hermes cron) compares `source_checked` with each source's last git commit, lists stale cards; the agent drafts updates; Panomete approves |

> The career paths now live in `occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/`, and removing `swe-knowledge/career-path/` is planned ([[09_Knowledge-Base-Folder]]). Pointers in this knowledge base use the new location from the start.

## RAG stance

- This **is** retrieval, just without a vector index: the agent reads its `00_map.md` and follows links and pointers with `read_file` / `search_files`.
- At ~5,000 structured notes, that is the right rung ("simplest rung first" from `swe-knowledge/checklist/ai-checklist/graph-engineering.md`).
- Add a vector index **only on evidence**: the agent repeatedly misses notes that exist, or Thai questions miss English notes. Build it **on top of this repo** (short, audience-tagged cards embed well). `pgvector` on the existing homelab Postgres is the cheap path.
- Hermes memory providers (mem0, honcho, …) are for memory, not document search. They don't replace this.

## Rules

- **Private repo.** `facts/` holds homelab and personal details; `hermes_config_backup` is public. To share, follow "Personal vs. shareable" below.
- **No copies.** If a card grows into a full lesson, it belongs in a learning vault, and the card points to it.
- **Cards stay short** (one screen). The source is one hop away.
- **Vault conventions:** YAML frontmatter (`title`, `tags`, `created`), Hyphenated wikilinks, numbered split docs where it makes sense.

## Start small

1. Create the private repo `oralita-agent-knowledge-base` with `00_index.md`, `01_glossary.md`, `README.md`, `_common/facts/paths.md` and `_common/guides/rules/` + `styles/` (house rules and styles, which already exist scattered across v1 souls and `CLAUDE.md`).
2. Create `it-support/` first (the pilot soul in [[06_Example-IT-Support]]): `00_map.md`, `facts/` (start with `_template-homelab.md`, then migrate `oralita_md/home-lab/`), and the `network` / `hardware` / `delivery` topics. Point its hat skills at the map.
3. Add the link-check script before the fresh clone into `~/knowledge_base` (doc 09, phase 4).
4. Write cards only where the pilot visibly struggles.
5. Other agent folders follow the v2 rollout order in [[05_Rollout-and-Validation]]; each starts as just a `00_map.md`.

## Paths: one root, any OS

Pointers must survive a move to Linux, and someone who clones the repo should normally change **nothing**.

- Write every pointer outside this repo as **`VAULTS_ROOT/<vault>/<path>`** with forward slashes, e.g. `VAULTS_ROOT/occupation-knowledge/13_SCRIBE_AND_RECORD_KEEPER/software_engineer/07_SRE_and_Platform_Engineer/`.
- Links inside this repo are plain `[[wikilinks]]`; they are already portable.
- **`VAULTS_ROOT` defaults to the parent folder of the knowledge base.** Clone it beside your other vaults and every pointer resolves with no edits:

  ```text
  ~/knowledge_base/                          ← VAULTS_ROOT (parent of the KB; see doc 09)
  ├── oralita-agent-knowledge-base/          ← AGENT_KB_ROOT
  ├── swe-knowledge/
  └── occupation-knowledge/
  ```

- `_common/facts/paths.md` exists **only to override** that default, for someone whose vaults live elsewhere:

  | Name | Default | Override example |
  |---|---|---|
  | `VAULTS_ROOT` | parent of `AGENT_KB_ROOT` | `D:/notes`, `~/vaults` |
  | `AGENT_KB_ROOT` | wherever the repo was cloned | — (never overridden) |

- Agents resolve pointers from the default, or from `paths.md` when it sets an override. Windows tools accept forward slashes, so the same pointer works on both systems.
- The link-check script uses the same rule, so it runs correctly on any machine without setup.

## Rules for agents (`_common/guides/rules/`)

Panomete's working rules move out of every soul's "Working with Panomete" section into **one** file set here (K3). Examples:

- Don't touch `.env` or any secret file; never echo keys.
- Commit, but don't push unless asked.
- Confirm before destructive commands (`rm -rf`, `git reset --hard`, `DROP TABLE`, force-push, volume deletion).
- Explain every command; Panomete runs commands himself.
- Failing tests: report, don't fix silently.

⚠️ **The knowledge base is read on demand; the soul is always loaded.** A rule that exists only here applies only when the agent remembers to read it. So each soul keeps a **3–5 line "hard rules" summary** (secrets, push, destructive commands) plus *"read `_common/guides/rules/` at the start of every session"*. The full, explained version lives here; the soul keeps only what must never be missed.

## Personal vs. shareable

`facts/` is the only part that describes **one person's** world. Everything else (topics, guides, decisions as patterns) is reusable.

| Part | Personal? | When sharing the knowledge base or a soul |
|---|---|---|
| `<agent>/topics/`, `<agent>/guides/`, `_common/guides/styles/` | No | Share as is |
| `<agent>/decisions/` | Partly (the *reasoning* is reusable) | Share, or strip per decision |
| `<agent>/facts/`, `_common/facts/` | **Yes** | Replace with the recipient's own facts |

So the `it-support` soul is universal: give someone the soul, the skills and `it-support/` without `facts/`, and they write their own `facts/` about their server. Each facts folder keeps a **`_template-*.md`** (e.g. `_template-homelab.md`: host, addresses, services, DNS setup, backups) so a new owner knows what to fill in.

> **Homelab move (K4):** `oralita_md` is a temporary notebook. The home-lab notes (`oralita_md/home-lab/`) move into `it-support/facts/` and become the source of truth there. Until then, `it-support/facts/` points to them.

## Setup runbook: install the knowledge base on a new machine

For Panomete on a new machine, and for anyone Panomete gives a copy to. It assumes the default layout from "Paths": the knowledge base sits inside the vaults folder.

### What you need

| Piece | Required? | Why |
|---|---|---|
| `oralita-agent-knowledge-base` | ✅ | Maps, cards, guides, decisions |
| Learning vaults (`swe-knowledge`, `occupation-knowledge`, …) | Optional | Pointers marked "learning vault" go deeper into them. Without them, cards still carry the essentials |
| v2 souls + skills (Hermes) | ✅ to use it with Hermes | The knowledge base is notes; the souls and skills are what read them |
| Your own `facts/` | ✅ | Recipients never get Panomete's facts (see "Personal vs. shareable") |

### Steps

1. **Create your knowledge folder.** The default is `~/knowledge_base` (Windows: `C:\Users\<you>\knowledge_base`). This becomes `VAULTS_ROOT`.
2. **Clone the knowledge base into it:**

   ```bash
   cd <your-vaults-folder>
   git clone <repo-url> oralita-agent-knowledge-base
   ```

   Panomete's copy is private; a recipient gets a shared copy with `facts/` stripped instead.
3. **Clone the learning vaults you want** into the same folder, under their original names (`swe-knowledge`, `occupation-knowledge`, …). Skip any you don't need.
4. **Override paths only if needed.** If your vaults are **not** the knowledge base's parent folder, set `VAULTS_ROOT` in `_common/facts/paths.md`. Otherwise leave it alone.
5. **Write your facts.** For each agent you use, copy its `facts/_template-*.md` to a real file and fill it in (e.g. `it-support/facts/_template-homelab.md` → `it-support/facts/homelab.md`: your host, services, DNS setup, backups). Do the same for `_common/facts/`.
6. **Connect Hermes.** Install the v2 souls and skills (see `Hermes-Setup-Install.md` in `hermes_config_backup`). Each hat skill points to `AGENT_KB_ROOT/<agent>/00_map.md`.
7. **Run the link check** from the repo's `scripts/` folder. Read the result


   | Result | Meaning | Action |
   |---|---|---|
   | ✅ resolves | Pointer works | None |
   | ⚠️ vault not installed | The pointer's vault folder is missing under `VAULTS_ROOT` | Fine if you skipped that vault on purpose (step 3) |
   | ❌ missing path | The vault exists but the note moved or was renamed | Fix the pointer, or report it to the owner |
   | ⚠️ facts template only | An agent has `_template-*.md` but no filled facts | Do step 5 for that agent |

8. **Smoke test.** Open a session with the pilot soul (`it-support`) and ask a question that needs the map, e.g. *"what do you know about my server?"*. It should read `it-support/00_map.md`, then your `facts/homelab.md`, and answer from **your** facts.

### Updating

- `git pull` in the knowledge base, then re-run the link check.
- After a learning vault is restructured (e.g. the `career-path` removal or the move to `~/knowledge_base`), the link check lists every pointer to fix.

## Decisions (2026-12-12)

| # | Decision | Status |
|---|---|---|
| K1 | Repo name **`oralita-agent-knowledge-base`**, at `VAULTS_ROOT/oralita-agent-knowledge-base`, where `VAULTS_ROOT` = `~/knowledge_base` (beside the other knowledge repos; [[09_Knowledge-Base-Folder]]) | ✅ Decided |
| K2 | Pointers use `VAULTS_ROOT/...` with forward slashes. `VAULTS_ROOT` defaults to the knowledge base's parent folder, so a clone beside the other vaults needs no edits; `paths.md` only overrides. Install steps in "Setup runbook". Link-check script still to write | ✅ Decided; script pending |
| K3 | `_common/guides/rules/` **replaces** the per-soul "Working with Panomete" sections; each soul keeps a 3–5 line hard-rules summary + "read the rules first" | ✅ Decided |
| K4 | `it-support/facts/` **is** the home-lab knowledge; `oralita_md/home-lab/` migrates into it. Facts are the personal part, so a shared it-support works for anyone's server | ✅ Decided; migration pending |
| K5 | The **guide** soul idea became four general life souls (`selfhood`, `sanctuarium`, `praeceptor`, `artificium`; 2026-12-18, [[03_Life-Style-V2]]). Life-style knowledge sources: later | ✅ Souls decided; ⏸ sources deferred |
| K6 | Duplicates or genuinely shared items go to **`_common/`**. Backups are owned by **it-support**. A **new item's placement is Panomete's call**: the agent proposes owner + audience and asks before writing | ✅ Decided |
