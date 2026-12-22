# Souls (v2)

| Folder | Holds |
|---|---|
| `main/` | The main soul, OraMesLita: everyday helper, keeper of Hermes, maker of souls. Draft |
| `ai-sdlc/` | The five team souls: `operator`, `designer`, `manager`, `auditor` and `worker`. All are drafts |
| `life-style/` | `selfhood`, `artificium`, `praeceptor` and `sanctuarium`, all drafts. `sanctuarium` is new: it has no hats, skills or knowledge base yet |
| `_templates/` | `soul-template.md`, `routing-template.md` and `hat-template.md` |
| `scripts/` | `check_fleet.py`, which checks souls, routing tables, hats, skills and bundles |

A soul holds no skill table. Which skill to load for what is in `agent-knowledge-base/<soul>/01_skill-routing.md`, because skills change more often than souls.

v1 souls stay in `soul-collection/` until their v2 fleet is drafted. The eight engineering souls and all ten life souls are gone from there; the main soul and the registry are left until the new ones are installed, because the live Hermes still reads them. `main/main-soul.md` and `agent-knowledge-base/main/facts/fleet-registry.md` replace them: `operator` replaces `devops`, `designer` replaces `ui-ux`, `manager` (with the designer's analyst hat) replaces `product-owner`, `auditor` replaces `qa-engineer` and `security-engineer`, `worker` replaces `full-stack`, `data-engineer` and `llmops`, `selfhood` replaces `gym`, `health-guide`, `educator`, `book-summarizer` and `deck`, `artificium` replaces `photo-artisan`, `audiophile` and `journey-writer`, and `praeceptor` replaces `career-coach` and `financial-advisor`.

**A file here changes nothing in Hermes.** It is a draft until Panomete approves it and it is copied to a profile as `SOUL.md`.

```bash
python souls/scripts/check_fleet.py
python agent-knowledge-base/scripts/check_kb.py
```
