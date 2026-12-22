# Souls (v2)

| Folder | Holds |
|---|---|
| `main/` | The main soul, OraMesLita: everyday helper, keeper of Hermes, maker of souls. Installed 2026-12-22 |
| `ai-sdlc/` | The five team souls: `operator`, `designer`, `manager`, `auditor` and `worker`. All are drafts |
| `life-style/` | `selfhood`, `artificium`, `praeceptor` and `sanctuarium`, all drafts. `sanctuarium` is new: it has no hats, skills or knowledge base yet |
| `_templates/` | `soul-template.md`, `routing-template.md` and `hat-template.md` |
| `scripts/` | `check_fleet.py` checks souls, routing tables, hats, skills and bundles. `install_soul.ps1` copies one soul with its skills into a fresh profile |

A soul holds no skill table. Which skill to load for what is in `agent-knowledge-base/<soul>/01_skill-routing.md`, because skills change more often than souls.

The v1 souls are gone from this folder tree; the last complete set is at commit `c840c86`. Who replaced whom: `operator` replaces `devops`, `designer` replaces `ui-ux`, `manager` (with the designer's analyst hat) replaces `product-owner`, `auditor` replaces `qa-engineer` and `security-engineer`, `worker` replaces `full-stack`, `data-engineer` and `llmops`, `selfhood` replaces `gym`, `health-guide`, `educator`, `book-summarizer` and `deck`, `artificium` replaces `photo-artisan`, `audiophile` and `journey-writer`, `praeceptor` replaces `career-coach` and `financial-advisor`, and `main` replaces the old main soul and its registry. `sanctuarium` is new.

**A file here changes nothing in Hermes.** It is a draft until Panomete approves it and it is copied to a profile as `SOUL.md`.

```bash
python souls/scripts/check_fleet.py
python agent-knowledge-base/scripts/check_kb.py
```
