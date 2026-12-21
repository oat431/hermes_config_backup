---
title: "Tailscale for private access"
tags: [decision, homelab]
created: 2026-12-21
owner: operator
audience: [operator]
sources:
  - VAULTS_ROOT/oralita_md/home-lab/essential_component/06-Tailscale.md
  - VAULTS_ROOT/oralita_md/home-lab/essential_component/public-vs-private.md
source_checked: 2026-12-21
---

# Tailscale for private access

**Decision:** no open ports to the internet. Public websites go through Cloudflare Tunnel; everything private goes over Tailscale. GitHub Actions joins the same network for the length of a deploy.

**Why:** works behind any ISP or router without port forwarding, the address survives a move, and the tunnel carries only web traffic, so SSH and other protocols need another way in.

**The rule that follows:** a service with its own login may be public. A service without one stays on Tailscale. Databases are reached through an SSH tunnel.

**Costs we accept:** two outside companies sit in the path, and `accept-dns` must stay off on the server ([[dns-ownership]]).

**Revisit when:** either service changes its free plan, or someone outside the household needs access.
