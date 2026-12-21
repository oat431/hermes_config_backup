---
name: homelab-server-setup
description: "Use when building a homelab server from bare metal: SSH keys, hardening, Docker, databases, offsite storage."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [homelab, ubuntu, ssh, hardening, docker, databases]
    related_skills: [network-ops, homelab-microservice-deployment, homelab-infra-audit]
---

# Homelab Server Setup

From a fresh Ubuntu Server LTS to a hardened Docker host with no open ports to the internet. For a server that already runs, use `homelab-server-recovery` or `homelab-infra-audit`.

```text
Public  → Cloudflare Tunnel → Nginx (:80, HTTP) → service on 127.0.0.1
Private → Tailscale → SSH, admin UIs without a login, anything not HTTP
```

## Order

Each step depends on the one before. Steps 1 to 3 are the ones that lock people out: **keep the current session open, and test a second login before closing it.**

| # | Step | Done when |
|---|---|---|
| 1 | One SSH key per device, public half on the server | `ssh -o BatchMode=yes user@host true` works |
| 2 | SSH hardening | Password login is refused |
| 3 | UFW: deny incoming, allow SSH | `sudo ufw status` shows active |
| 4 | Fail2ban | Service active |
| 5 | Docker Engine and Compose from Docker's own repo | `docker run --rm hello-world` |
| 6 | Tailscale on the server and every client | `tailscale status` lists them |
| 7 | Cloudflare Tunnel with a wildcard hostname | A test host reaches Nginx |
| 8 | Nginx with a catch-all | Unknown hosts get 444 |
| 9 | AdGuard as DNS, static `/etc/resolv.conf` | `dig @127.0.0.1` answers, also after a reboot |
| 10 | Shared database network, then databases | Containers resolve each other by name |
| 11 | rclone, backup jobs, **one restore test** | The restore worked |
| 12 | Monitoring | A deliberate outage raises an alert |

Steps 6 to 9 are covered in `network-ops`.

### Steps 1 to 4: access

```bash
ssh-keygen -t ed25519 -f ~/.ssh/id_homelab -C "device@server"
ssh-copy-id -i ~/.ssh/id_homelab.pub user@host
```

Then on the server:

```bash
sudo tee /etc/ssh/sshd_config.d/hardened.conf >/dev/null <<'CONF'
PasswordAuthentication no
PermitRootLogin no
AllowUsers <user>
CONF
sudo sshd -t && sudo systemctl restart ssh
sudo apt install -y ufw fail2ban
sudo ufw default deny incoming && sudo ufw default allow outgoing
sudo ufw allow ssh && sudo ufw enable
sudo systemctl enable --now fail2ban
```

From Git Bash, an ed25519 key can fail with "we did not send a packet" against a newer server. Use an RSA 4096 key for automation: `references/ssh-automation-windows.md`.

Passwordless `sudo` makes automation easier, and makes that SSH key equal to root. If Panomete chooses it, put it in `/etc/sudoers.d/`, record it, and remove it when the setup is finished.

### Step 5: Docker

Follow Docker's current install page for Ubuntu. Two traps:

- The repo line needs this release's codename. Work it out **on the server**; variables sent through SSH can be expanded on the wrong side.
- Joining the `docker` group takes effect at the next login. Membership is equal to root.

### Step 9: DNS on a host that runs AdGuard

`systemd-resolved` holds port 53 and must be disabled. After that nothing manages `/etc/resolv.conf`, so write it as a static file **in the same step**, and run `sudo tailscale set --accept-dns=false`. Skipping either part has broken container DNS here before. Why: `network-ops`, `references/dns-resolver-chain.md`.

### Step 10: databases

```bash
docker network create db-network
```

| Need | Use | Note |
|---|---|---|
| Relational | PostgreSQL | `jsonb` covers most document needs |
| Cache, sessions | Valkey | Open-source Redis fork |
| Object storage | SeaweedFS | S3-compatible, Apache 2.0 |
| Documents | MongoDB | Only when an app requires it |

Compose files: `references/database-compose-templates.md`. Bind every database to `127.0.0.1`, and give each one its own strong password.

Two SeaweedFS notes: the S3 gateway takes `-filer=filer:8888`, not `-master`; and a `security.toml` with a JWT key makes the Filer UI answer "wrong jwt", so leave it out.

### Step 11: offsite backup

rclone signs in on a machine with a browser, and Panomete pastes the token into the server's config. Version 1.74+ also needs `drive_id`: `references/rclone-onedrive-headless.md`. Backup scripts: `homelab-microservice-deployment`, `references/backup-automation.md`.

## What goes public

| The service | Reach it through |
|---|---|
| Has its own login | Cloudflare Tunnel |
| Has no login (SeaweedFS Filer and Master, Prometheus) | Tailscale only |
| Is a database | SSH tunnel |
| Isn't HTTP | Tailscale, with a DNS-only record |

## Pitfalls

- **Old host key after a reinstall:** `ssh-keygen -R <host>`.
- **Nginx can't read files under `/home`:** add `www-data` to the user's group, `chmod -R g+rX` the folder, then **restart** Nginx. A reload keeps the old groups.
- **`cloudflared service install` reads `/etc/cloudflared/`,** not `~/.cloudflared/`.
- **Vendor repos lag behind a new Ubuntu release:** `references/ubuntu-2604-compat.md`.
- **`cloudflared tunnel route dns` fails on an existing record.** Delete the old A or CNAME for that name first. Coming from a public IP, clear old A, MX, SPF and DMARC records that no longer apply.
- **Hiding the Nginx version:** Ubuntu 26.04 ships `server_tokens build;`, so a search for `off` or a commented line finds nothing. Change that line to `server_tokens off;`.
- **Opening a port for Tailscale only:** `sudo ufw allow in on tailscale0 to any port <port> proto tcp`. Firewall rules are Panomete's to run.
- **SeaweedFS logs "no signing key found for STS service":** define the identities in a plain `s3.json`. Adding a `security.toml` is what breaks the Filer UI.
- **AWS CLI against SeaweedFS** failed with `expected string or bytes-like object, got 'NoneType'` (CLI 2.36, Python 3.14). Use rclone or `mc`.
- **rclone says "Failed to start auth webserver":** an earlier `rclone authorize` still holds the port. Close that one.
