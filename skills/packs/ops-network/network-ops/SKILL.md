---
name: network-ops
description: "Use when DNS, AdGuard, Tailscale, tunnel, Nginx or UFW fails, or something on the homelab can't be reached."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [network, dns, adguard, tailscale, cloudflare, nginx, ufw]
    related_skills: [homelab-server-recovery, nginx-streaming-proxy, hardware-ops, homelab-microservice-deployment]
---

# Network Ops

How the homelab network fits together and how to debug it one layer at a time. `homelab-server-recovery` is the ordered procedure after a move or a reboot; this skill is the network knowledge behind it.

Addresses, prefixes and MACs are in `AGENT_KB_ROOT/operator/facts/homelab.md`. Substitute them for the `<placeholders>`.

## The paths in

```text
LAN device ──DHCP DNS──► AdGuard (:53 on the server) ──DoH──► two public upstreams
Internet   ──► Cloudflare Tunnel ──► Nginx on the host ──► container on 127.0.0.1
Laptop/CI  ──► Tailscale (survives LAN changes) ──► SSH and private services
Container  ──► its own /etc/resolv.conf (written at CREATION) ──► host resolver ──► AdGuard
```

## Who owns the resolver (the recurring failure)

| Layer | Must be | What breaks it |
|---|---|---|
| Host `/etc/resolv.conf` | Static file: `127.0.0.1` (AdGuard), then one public fallback | Tailscale with `accept-dns=true` rewrites it at boot, because `systemd-resolved` is disabled |
| Container resolver | Copied from the host **when the container is created** | `docker compose restart` keeps the stale copy; only `up -d --force-recreate` refreshes it |
| LAN clients | Router DHCP hands out AdGuard plus a fallback | A router reset clears the DHCP DNS and the reservation |
| IPv6 clients | AdGuard's v6 address, handed out by the router | The router advertises the ISP's v6 DNS, and clients prefer it |

## Debug ladder

Start at rung 1 and stop at the first one that fails. That rung is the problem; the ones after it are symptoms.

| # | Rung | Check | Healthy |
|---|---|---|---|
| 1 | Link | `ip -br addr` | Interface `UP` with a LAN address |
| 2 | Gateway | `ping -c 2 <gateway>` (Windows: `-n 2`) | Replies |
| 3 | Out-of-band | `tailscale status` | Server listed, `direct` preferred |
| 4 | Host DNS | `cat /etc/resolv.conf`; `dig @127.0.0.1 example.com` | Static file; an answer |
| 5 | Filtering | `dig +short @127.0.0.1 doubleclick.net` | `0.0.0.0` |
| 6 | Container DNS | `docker exec <c> cat /etc/resolv.conf` | `ExtServers: [host(127.0.0.1) ...]`, not `100.100.100.100` and not `NO EXTERNAL NAMESERVERS` |
| 7 | LAN path | From the PC: `nslookup example.com <server-lan-ip>`, then `<server-ipv6>` | Both answer. Only v6 timing out means a missing UFW v6 rule |
| 8 | App | On the server: `curl -sI http://127.0.0.1:<port>` | The app answers |
| 9 | Proxy | `sudo nginx -t`; `curl -sI http://127.0.0.1 -H 'Host: <svc>.<domain>'` | Config OK; expected status |
| 10 | Tunnel | `systemctl is-active cloudflared`; `curl -s -o /dev/null -w '%{http_code}' https://<svc>.<domain>` | `active`; 200, 302 or 401 as expected for that service |

A container error saying `getaddrinfo ENOTFOUND` or `SERVFAIL` goes straight to rung 6.

## Changing something

1. Back up the file with a dated suffix: `sudo cp f f.bak-$(date +%F)`.
2. Write the rollback command **before** the change. DNS, Tailscale, firewall and Nginx changes can cut off the SSH session making them.
3. Keep a second way in: LAN SSH while changing Tailscale, Tailscale SSH while changing LAN settings.
4. Nginx: `sudo nginx -t` must pass before `sudo systemctl reload nginx`. Use `restart` only when a group membership changed.
5. Re-run the ladder from the rung you touched.

**UFW and the router are Panomete's to change.** Hand over exact commands and field values in this order: UFW `:53` rules (v4 and v6), router DHCP DNS, router IPv6 DNS, DHCP reservation.

## New subdomain

The tunnel and DNS already carry `*.<domain>`, so a new subdomain needs only an Nginx site. Two rules decide most failures:

- `proxy_pass` targets `127.0.0.1:<port>`. Nginx runs on the host and can't resolve container names.
- `X-Forwarded-Proto` is hardcoded to `https`. Cloudflare ends TLS, so `$scheme` is `http` and apps that check it reject the request.

Full configs, including HTTPS backends and static files: `references/nginx-proxy-patterns.md`.

## Pitfalls

- **Test filtering with `doubleclick.net` and resolution with `example.com`.** `google.com` is blocked on purpose by the "No Google" list, so it proves nothing.
- **AdGuard cold start:** the first forwarded query can time out while the filter lists load. Retry before blaming the upstreams.
- **Keep two DoH upstreams.** A single one took down DNS for the whole LAN in August 2026.
- **Docker publishes IPv4 around UFW; IPv6 goes through `docker-proxy` and is filtered.** So v4 DNS works with no rule at all, while v6 needs one for the current `/64`.
- **`ufw status` prints `53/udp`, never `:53`.** Use `sudo ufw status numbered | grep '53/'`.
- **`querylog.json` is written in batches of about 1000 entries.** An old file time doesn't mean there's no traffic; check the UI.
- **Cloudflared `EOF` for unknown hostnames** is the Nginx catch-all returning 444, not an outage.
- **Cloudflare Tunnel carries HTTP and HTTPS only.** Game servers and other TCP/UDP go over Tailscale, with a DNS-only (grey cloud) record.
- **The AdGuard UI listens on `127.0.0.1` only.** Reach it through the public hostname or an SSH tunnel, not the Tailscale address.

## References

| File | Open it when |
|---|---|
| `references/dns-resolver-chain.md` | Any DNS failure: the whole chain and a symptom table |
| `references/docker-dns-loopback-trap.md` | Containers can't resolve public names |
| `references/adguard-dns-filtering.md` | "AdGuard isn't blocking", IPv6 bypass, router-side v6 DNS |
| `references/nginx-proxy-patterns.md` | Adding or fixing a site |
| `references/tailscale-setup.md`, `references/cloudflare-tunnel-setup.md` | Installing either one, or adding a device |
| `scripts/adguard-qlog-stats.py` | Which devices really use AdGuard |
| `scripts/verify-router-dns.sh` | Proving what DNS the router hands out over IPv6 |

Streams that stall behind Nginx: `nginx-streaming-proxy`.
