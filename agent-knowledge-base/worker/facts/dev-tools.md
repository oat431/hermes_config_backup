---
title: "Development Tools"
tags: [fact, tools, windows]
created: 2026-12-22
owner: worker
audience: [worker, auditor]
---

# Development tools

What is on Panomete's main computer (Windows, Git Bash). Seen on 2026-12-22; look again with `command -v <tool>` before relying on it.

| Tool | Version then | Note |
|---|---|---|
| Go | 1.25.3 | Some current releases ask for more: Fiber 3.8 needs 1.26, goose 3.27 needs 1.25.7 |
| Node | 24.15 | Enough for Vite 8, Vitest 5 and MSW 3 |
| npm, pnpm, Bun | 11.12, 11.1, 1.3 | The project's lockfile decides which one |
| Java | 25 | |
| Python, uv | 3.12, 0.12 | |
| Docker, `gh`, Git, GNU Make | 29.10, 2.102, 2.49, 3.82 | |
| `gopls`, `staticcheck`, `govulncheck`, `grpcurl` | | Go tools |
| `golangci-lint`, `goose`, `buf`, `protoc`, `sqlc`, `psql` | not installed | Installing needs a yes. `psql` runs inside the Postgres container |

## Windows traps

- **`/tmp` isn't the same place** for Git Bash and for Go, Node or Python. Use a folder in the project.
- **Python in Git Bash may fail on HTTPS** with a certificate error. `curl` works.
- **Line endings:** a formatter can mark every file as changed while `git diff` is empty. Compare before restoring, and commit real changes first.
- **`JAVA_HOME`** needs the form `C:/Program Files/…`.
- **An old Node may come first in the path** of an agent's shell. Check `node --version`.
