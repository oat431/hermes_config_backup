---
title: "Audit Tools"
tags: [fact, tools, security, testing]
created: 2026-12-21
owner: auditor
audience: [auditor, operator]
---

# Audit tools

What is on Panomete's main computer. A tool that isn't there means "not run" in a report, never "clean".

| Tool | For | State on 2026-12-21 |
|---|---|---|
| Go, `go vet`, race detector | Go tests | Installed |
| `govulncheck` | Known holes in Go code | Installed |
| `staticcheck` | Suspicious Go code | Installed |
| `npm audit`, `pnpm audit` | Known holes in packages | Installed |
| Docker | Throwaway databases, local copies | Installed |
| `gh` | Pull requests, checks | Installed |
| Playwright | End-to-end tests | Per project, not global |
| `gitleaks` | Secrets in Git history | Not installed |
| `trivy` | Holes in images | Not installed |
| `semgrep`, `k6`, ZAP | Code scan, load test, web scan | Not installed |

- Not installed doesn't mean not possible: most of these also run as a container. Installing needs a yes.
- Look again before relying on this list: `command -v <tool>`.
- Without `gitleaks`, a search through the history is a weak substitute. Say so in the report.
