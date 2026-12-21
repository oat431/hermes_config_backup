---
title: "AdGuard as LAN DNS"
tags: [decision, homelab]
created: 2026-12-21
owner: operator
audience: [operator]
sources:
  - VAULTS_ROOT/oralita_md/home-lab/essential_component/adguard.md
source_checked: 2026-12-21
---

# AdGuard as LAN DNS

**Decision:** AdGuard Home on the homelab server is the DNS for the whole house. The router hands out its address, with a public DNS as the spare.

**Why:** blocks ads and trackers on every device with nothing to install, and replaced a paid AdGuard DNS plan.

**Costs we accept**

- The server became something the house depends on. A DNS change can interrupt everyone.
- `systemd-resolved` has to be off, which leaves the resolver file to us: [[dns-ownership]].
- With a public spare, some queries can skip the filter. Availability was preferred.

**Revisit when:** outages bother the household. A second small resolver would remove the single point of failure.
