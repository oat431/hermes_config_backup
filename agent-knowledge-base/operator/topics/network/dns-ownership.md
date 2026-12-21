---
title: "DNS Ownership"
tags: [network, dns, card]
created: 2026-12-21
owner: operator
audience: [operator]
sources:
  - VAULTS_ROOT/oralita_md/home-lab/essential_component/adguard.md
  - VAULTS_ROOT/oralita_md/home-lab/audit/server/2026-08-24-searxng-dns-outage-fix.md
  - VAULTS_ROOT/oralita_md/home-lab/deployment/2026-12-10-move-back-setup.md
source_checked: 2026-12-21
---

# DNS ownership

DNS is what breaks most often on this server, because four things each believe they own the resolver.

| Who | Owns | Breaks when |
|---|---|---|
| AdGuard container | Port 53 on the host | The stack was taken down, or its only upstream fails |
| Static `/etc/resolv.conf` | Where the host sends its queries | Tailscale's `accept-dns` rewrites it at boot |
| Docker | Each container's resolver, copied from the host **at creation** | The host file changed later. A restart doesn't refresh it |
| The router | What LAN devices are told to use | A router reset, or IPv6 DNS that still points at the ISP |

**Three rules**

1. `systemd-resolved` stays off, `accept-dns` stays false, `/etc/resolv.conf` stays static with a public fallback.
2. After changing the host resolver, recreate (`up -d --force-recreate`) every container that calls the outside.
3. AdGuard keeps two upstreams.

**It has happened:** August 2026, search returned nothing: the host file was a dangling link *and* the only upstream was failing. December 2026, after the move back: Tailscale had taken over the file, and containers had copied its address.

**Test with** `example.com` (works) and `doubleclick.net` (blocked). `google.com` is blocked on purpose.

Procedure: skill `network-ops`.
