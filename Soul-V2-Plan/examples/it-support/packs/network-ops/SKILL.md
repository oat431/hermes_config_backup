---
name: network-ops
description: "DNS, AdGuard, Tailscale, tunnel, Nginx, UFW, router: debug ladder for 'can't reach X' on the homelab."
version: 2.0.0-example
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [network, dns, adguard, tailscale, cloudflare, nginx, ufw]
    related_skills: [homelab-server-recovery, hardware-ops, homelab-microservice-deployment]
---

# Network Ops

How the homelab network fits together and how to debug it layer by layer. `homelab-server-recovery` is the ordered procedure after a move; this skill is the network knowledge it (and every other session) leans on.

> Addresses, prefixes and MACs live in the private vault, not here. Read them from `essential_component\adguard.md`, `router-dns-setup.md` and the latest audit.

## The paths in

```text
LAN device ──DHCP DNS──► AdGuard (:53 on the server) ──DoH──► Quad9 / Cloudflare
Internet   ──► Cloudflare Tunnel ──► Nginx (reverse proxy) ──► container
Laptop/CI  ──► Tailscale (out-of-band, survives LAN changes) ──► SSH / services
Container  ──► its own /etc/resolv.conf (written at CREATION) ──► host resolver ──► AdGuard
```

## Who owns the resolver (the recurring failure)

| Layer | Must be | What breaks it |
|---|---|---|
| Host `/etc/resolv.conf` | Static file: `127.0.0.1` (AdGuard) + one public fallback | Tailscale with `accept-dns=true` rewrites it on boot because `systemd-resolved` is disabled |
| Container resolver | Copied from the host **when the container is created** | `docker compose restart` keeps the stale copy; only `up -d --force-recreate` refreshes it |
| LAN clients | Router DHCP hands out AdGuard + a fallback | Router reset clears DHCP DNS and the reservation |
| Windows IPv6 | AdGuard's v6 address first | Windows keeps the router's `fe80::1` first until `ipconfig /release6` + `/renew6` |

## Debug ladder (stop at the first failing rung)

| # | Rung | Check | Healthy |
|---|---|---|---|
| 1 | Link | `ip -br addr` | Interface `UP` with a LAN address |
| 2 | Gateway | `ping -c 2 <gateway>` | Replies |
| 3 | Out-of-band | `tailscale status` | Server listed, `direct` preferred |
| 4 | Host DNS | `head /etc/resolv.conf`; `dig @127.0.0.1 example.com` | Static file; answer returned |
| 5 | Filtering | `dig @127.0.0.1 doubleclick.net` | `0.0.0.0` |
| 6 | Container DNS | `docker exec <c> cat /etc/resolv.conf` | Points at host resolver, not `100.100.100.100` |
| 7 | LAN path | From the PC: `nslookup example.com <server-LAN-IP>` (v4) and the v6 address | Both answer; v6 timing out = missing UFW v6 rule |
| 8 | Proxy | `sudo nginx -t`; `curl -sI http://127.0.0.1 -H 'Host: <svc>.<domain>'` | Config OK; expected status |
| 9 | Tunnel | `systemctl is-active cloudflared`; `curl -s -o /dev/null -w '%{http_code}' https://<svc>.<domain>` | `active`; 200 / 302 |

## Pitfalls

- **Never test filtering with `google.com`.** AdGuard intentionally answers it differently. Use `example.com` for "works" and `doubleclick.net` for "blocked".
- **AdGuard cold start:** the first forwarded query can time out while ~200k filter rules load. Retry before blaming upstreams.
- **Docker publishes IPv4 around UFW; IPv6 goes through docker-proxy and is filtered.** v4 DNS works while v6 times out → add `:53` rules for both the LAN v4 range and the current v6 `/64`.
- **`ufw status` prints `53/udp`, never `:53`.** `grep ':53'` lies. Use `ufw status numbered | grep '53/'` or the nftables counters.
- **`querylog.json` flushes in ~1000-entry batches.** A stale file time is not "no traffic"; check the live UI.
- **`EOF` in cloudflared logs for unknown hostnames** is the catch-all 444, not an outage.

## Boundaries

- Write the rollback **before** any DNS, Tailscale, firewall or Nginx change (back up the file with a dated suffix).
- **UFW and router admin are Panomete's hands:** give exact commands and values, in order (UFW rules first, then router DHCP DNS, then IPv6 DNS, then the DHCP reservation).
- Reload Nginx only after `nginx -t` passes.

## Leave a trail

Any change here → fix note in `audit\server\` (symptom → root cause → fix → prevention), and correct `essential_component\adguard.md` / `router-dns-setup.md` in place if they proved wrong.

## References

- (v1, commit `c840c86`) `workflow/devops/homelab-server-recovery/references/dns-resolver-chain.md`
- `workflow/devops/homelab-microservice-deployment/references/adguard-dns-filtering.md`, `tailscale-cicd-bridge.md`
- `workflow/archived/homelab-server-setup/references/tailscale-setup.md`, `cloudflare-tunnel-setup.md`, `nginx-proxy-patterns.md`
