# Souls (v2)

| Folder | Holds |
|---|---|
| `ai-sdlc/` | The five team souls: `operator`, `designer`, `manager`, `auditor` and `worker`. All are drafts |
| `life-style/` | `selfhood` and `artificium`, both drafts. `praeceptor` and `sanctuarium` come next |
| `_templates/` | `soul-template.md` and `hat-template.md` |
| `scripts/` | `check_fleet.py`, which checks souls, hats, skills and bundles |

v1 souls stay in `soul-collection/` until their v2 fleet is drafted. The eight engineering souls and eight life souls are gone from there: `operator` replaces `devops`, `designer` replaces `ui-ux`, `manager` (with the designer's analyst hat) replaces `product-owner`, `auditor` replaces `qa-engineer` and `security-engineer`, `worker` replaces `full-stack`, `data-engineer` and `llmops`, `selfhood` replaces `gym`, `health-guide`, `educator`, `book-summarizer` and `deck`, and `artificium` replaces `photo-artisan`, `audiophile` and `journey-writer`.

**A file here changes nothing in Hermes.** It is a draft until Panomete approves it and it is copied to a profile as `SOUL.md`.

```bash
python souls/scripts/check_fleet.py
python agent-knowledge-base/scripts/check_kb.py
```
