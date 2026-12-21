# Homelab service note: template

One note per deployed service, self-contained: someone should be able to run the service from that file alone. Ask Panomete where it goes before creating it; existing ones are in `VAULTS_ROOT/oralita_md/home-lab/microservice_component/`.

```
# <Service Name>
> <One-line description>
> Last updated: YYYY-MM-DD

## Deployment Status     add after the first verified deploy: date, container state, endpoints with pass/fail
## What & Why            its role, and who depends on it
## Setup                 table: image, container, port, network, domain, database, mode
## Prerequisites         checklist: Docker, db-network, Nginx, free ports, running dependencies
## Deploy                clone, Nginx block, compose, build, verify
## Access                table: every URL (dashboard, health, API, admin)
## Common Commands       health, logs, restart
## Configuration         key settings, each with its reason
## Troubleshooting       numbered: symptom, cause, verify, fix
## Project Structure     annotated file tree
## Related               links to other notes and specs
```

Specs, code and config files stay out of each other's folders: a realm JSON or compose fragment belongs in the service's project directory, not in a spec folder.
