# Souls (v2)

| Folder | Holds |
|---|---|
| `ai-sdlc/` | The five team souls: `operator`, `designer` and `manager` (drafts), then `worker` and `auditor` |
| `life-style/` | Comes after the AI-SDLC fleet |
| `_templates/` | `soul-template.md` and `hat-template.md` |
| `scripts/` | `check_fleet.py`, which checks souls, hats, skills and bundles |

v1 souls stay in `soul-collection/` until their v2 fleet is drafted. Three are gone from there: `operator` replaces `devops`, `designer` replaces `ui-ux`, and `manager` (with the designer's analyst hat) replaces `product-owner`.

**A file here changes nothing in Hermes.** It is a draft until Panomete approves it and it is copied to a profile as `SOUL.md`.

```bash
python souls/scripts/check_fleet.py
python agent-knowledge-base/scripts/check_kb.py
```
