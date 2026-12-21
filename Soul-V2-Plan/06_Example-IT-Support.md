---
title: "Example IT Support"
tags: [hermes, soul, plan, v2, example, it-support, operator-fleet]
created: 2026-12-12
status: draft
---

# 06 · Example: `it-support` (Operator Fleet)

> ⚠️ **Example only.** It shows how the parts fit together. The real soul is `operator`: `souls/ai-sdlc/operator-soul.md`, with its skills in `skills/` and its knowledge base in `agent-knowledge-base/operator/`. IT support is one of its hats.

> **Index:** [[00_Soul-V2-Plan-Index]] · **Design:** [[01_Design-Principles]] · **Fleet:** [[02_AI-SDLC-V2]]
> A worked v2 example built from the v1 `devops` soul and the 2026-12-10 move-back session. Nothing here is installed; it's a draft to read and react to.

## What's in the example

```text
examples/it-support/
├── SOUL.md                                   # the wide soul (91 lines vs 326 in v1 devops)
├── hats/
│   ├── hat-site-reliability-engineer/SKILL.md   # R16: down, moved, audits, backups
│   ├── hat-devops-engineer/SKILL.md             # R15: deploy, update, release
│   ├── hat-technical-writer/SKILL.md            # R17: the write-up
│   └── hat-it-technician/SKILL.md               # assistant-only: PC, phone, buying gear
├── packs/
│   ├── network-ops/SKILL.md                     # NEW: DNS / Tailscale / tunnel / Nginx / UFW
│   └── hardware-ops/SKILL.md                    # NEW: server move, SMART, thermals, UPS, PC
└── skill-bundles/                               # Hermes bundles: one slash command = hat + packs
    ├── sre-move.yaml                            # /sre-move
    ├── deploy.yaml                              # /deploy
    ├── pc-help.yaml                             # /pc-help
    └── write-up.yaml                            # /write-up
```

How these run on Hermes (bundles, shared packs, locked hats, the self-evolving loop): [[07_Hermes-Fit]].

Existing packs the soul routes to without changes: `homelab-server-recovery`, `homelab-infra-audit`, `homelab-microservice-deployment`, `docker-service-updates`, `keycloak-deployment`, `release-readiness-audit`, `devops-doc-authoring`, `windows-pc-ops`, `android-phone-automation`.

## Where v1's 326 lines went

| v1 `devops-engineer-soul.md` section | v2 home |
|---|---|
| Core Principles (9) | 6 principles in `SOUL.md`; delivery ones in `hat-devops-engineer` |
| Identity | `SOUL.md`, widened to hardware and PC |
| Homelab Mode: vault table + rules | Split: `hat-site-reliability-engineer` (reads first), `hat-devops-engineer` (registry, exposure, secrets) |
| Knowledge Base (career path, BOKs, domain notes) | "Knowledge anchors" in each hat: pointers only, read on demand |
| Core Techniques | SRE table in `hat-site-reliability-engineer`; delivery principles in `hat-devops-engineer` |
| Owned Documents / Handoff Protocol | "Owns" in each hat; "Handoffs" in `SOUL.md` |
| Working with Panomete | "Boundaries" in `SOUL.md` |
| Quality Gates | "Done when" / "Must not" in each hat |
| Team Mode | Kept as the "Team / kit" row of each hat's Owns table |

## Session A: "I moved the server back to my hometown"

This is the session you actually had. One hat, **four skills at once**:

```text
You:  I moved flowero back home and reset the router. Can you check everything?

Ops:  🎩 Hat: site-reliability-engineer
      Skills: hardware-ops, network-ops, homelab-server-recovery
      Reading: latest audit + deployment\adguard-move-cleanup.md
```

| Skill | What it brings to this session |
|---|---|
| `hat-site-reliability-engineer` | The role: read-first table, "fix in dependency order", "backup isn't good until restored", done-when |
| `hardware-ops` | Link light, clean-boot checks, NVMe SMART, temperatures, the pending kernel, "no UPS" open item |
| `network-ops` | Why AdGuard looks "missing" (intentional `compose down`), Tailscale reclaiming `resolv.conf`, containers needing `--force-recreate`, the UFW v6 `:53` trap |
| `homelab-server-recovery` | The ordered procedure: reachability → read-only sweep → DNS → resolvers → healthchecks → reboot → hand router/UFW work to you |

At the end, the hat changes out loud:

```text
Ops:  🎩 Switching to technical-writer to log this.
      Skills: hat-technical-writer, devops-doc-authoring
      → deployment\2026-12-10-move-back-setup.md
      → audit\server\homelab-infra-audit-2026-12-10.md
```

Those are the two notes that came out of the real session that day. v2 doesn't change the work; it makes the hats and skills explicit.

## Session B: "Remove Penpot and update the rest"

```text
Ops:  🎩 Hat: devops-engineer
      Skills: docker-service-updates
      ⚠️ Removing a stack: I'll list volumes first and ask before anything with -v.
```

Then a hat switch to technical-writer for `deployment\2026-12-10-penpot-removal-and-updates.md`.

## Session C: "My laptop gets hot and slow when I code"

```text
Ops:  🎩 Hat: it-technician
      Skills: hardware-ops, windows-pc-ops
```

`hardware-ops` brings the Windows disk, battery and heat checks; `windows-pc-ops` brings the PC history and repair ladder. Same soul, same safety rules, different hat. A dedicated "PC soul" isn't needed.

## Session D: "Is my Keycloak setup secure?"

```text
Ops:  That's a security review, and I deployed Keycloak, so I shouldn't grade it.
      → Take this to `auditor` (security-engineer hat). Bring: keycloak compose,
        realm JSON (secrets stripped), Nginx site config.
      I can fix whatever it finds afterwards under the devops-engineer hat.
```

The handoff comes from the soul, not a skill. Independence is part of who `it-support` is.

## The same parts as a graph node

The same files build a **pinned node card** for a graph ("homelab incident" flow). No runtime hat choice; skills are preloaded; output is a contract.

```yaml
node: sre-recovery
type: agent
soul_core: examples/it-support/SOUL.md#core-principles   # principles + boundaries only
hat: hat-site-reliability-engineer                       # pinned
skills: [hardware-ops, network-ops, homelab-server-recovery]  # pinned, always loaded
input:  { alert: uptime-kuma-event, last_audit: path }
output: { findings: list, proposed_changes: list, rollback_steps: list }
next:
  proposed_changes non-empty: human-gate      # Panomete approves before any change
  else: technical-writer-node
```

`hat-it-technician` never appears in a node card: it's assistant-only.

## What to judge in this example

- Does `SOUL.md` sound like the Ops you know, with less text?
- Is the routing table right for how you actually ask?
- Is `it-technician` worth a hat, or should PC work stay in `windows-pc-ops` under the SRE hat?
- Anything from the v1 soul you'd miss?
