# Look before designing

Read-only checks that take a minute. For Panomete's homelab, read the registry and the newest audit first; run these only for what they don't answer. `<server>` is the SSH name. Changing anything is `operator`'s job.

```bash
# What runs, on which ports, how healthy
ssh <server> "docker ps --format 'table {{.Names}}\t{{.Image}}\t{{.Ports}}\t{{.Status}}'"

# Which networks, and who is on the shared one
ssh <server> "docker network ls --format 'table {{.Name}}\t{{.Driver}}'"
ssh <server> "docker network inspect <network> --format '{{range .Containers}}{{.Name}}{{println}}{{end}}'"

# Which databases exist already
ssh <server> "docker exec <postgres-container> psql -U postgres -l"

# How traffic gets in: a service, a container, or by hand?
ssh <server> "systemctl is-active cloudflared nginx; docker ps | grep -iE 'nginx|traefik|cloudflared'"
```

## What each answer changes

| Fact | Why it matters |
|---|---|
| Which machine runs which part | The deployment view, base addresses, every arrow in the diagram |
| Shared network name | How containers reach the database |
| Database already there | Create it, or join it |
| Tunnel as a system service or a container | Where a new public name is added |
| Ports in use, and the convention | The next free port in the right range |
| Versions | Whether a feature you planned exists |

Pay most attention to the first row. It is wrong most often and costs the most.

Copy names and roles into the design, not addresses: addresses belong in the registry.
