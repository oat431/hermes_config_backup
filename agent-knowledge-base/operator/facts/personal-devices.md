---
title: "Personal Devices"
tags: [fact, pc, phone]
created: 2026-12-21
owner: operator
audience: [operator]
sources:
  - VAULTS_ROOT/oralita_md/home-lab/audit/personal-computer/personal-computer-audit-2026-09-03.md
  - VAULTS_ROOT/oralita_md/home-lab/audit/mobile/Mobile-Device-Checklist.md
source_checked: 2026-12-21
---

# Personal devices

Versions and readings are from September 2026. Check before relying on them.

## Laptop

| | |
|---|---|
| Model | Acer Nitro ANV15-41 |
| CPU, RAM, GPU | Ryzen 5 6600H, 32 GB DDR5, RTX 3050 6 GB plus Radeon 660M |
| Disks | 512 GB NVMe (C:), 1 TB NVMe (E: and F:) |
| OS | Windows 11 Home, **Insider Dev channel** |
| Encryption | On for all volumes (2026-09-03) |

**Known quirks**

- Insider builds are unstable by design. The Start menu crash loop of 2026-09-03 was a wedged app-package service, and a reboot fixed it.
- **Docker Desktop needs WSL2 here.** Panomete uses it regularly and doesn't want an Ubuntu distro. Removing WSL once took Docker's engine with it; the data survived.
- Git Bash may find MSYS2 Python first. `uv` and `pipx` need the python.org one.
- The fans are loud on this model. NitroSense *Auto* for daily use; *Performance* spins them up even for light work. About 69 °C on the system drive under load was judged normal.
- About a dozen Acer services run fan control and hotkeys. Leave them.
- Main editor is Zed, from its own installer, not the Store version.
- DNS: the notes disagree on whether this PC uses the homelab AdGuard or a public one. Read the live setting before changing anything.

## Phone

| | |
|---|---|
| Model | Xiaomi Redmi Note 14 Pro+ 5G, HyperOS |
| Control | ADB. The debugging switch is Panomete's to turn on and off |
| Boundaries | Banking, authenticator and password apps are never touched |

## Records

- PC: `VAULTS_ROOT/oralita_md/home-lab/audit/personal-computer/Personal-Computer-Checklist.md`
- Phone: `VAULTS_ROOT/oralita_md/home-lab/audit/mobile/Mobile-Device-Checklist.md`
