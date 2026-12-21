# Souls (v2)

| Folder | Holds |
|---|---|
| `ai-sdlc/` | The five team souls: `operator` and `designer` (drafts), then `worker`, `auditor`, `manager` |
| `life-style/` | Comes after the AI-SDLC fleet |
| `_templates/` | `soul-template.md` and `hat-template.md` |
| `scripts/` | `check_fleet.py`, which checks souls, hats, skills and bundles |

v1 souls stay in `soul-collection/` until their v2 fleet is drafted. Two are gone from there: `operator` replaces `devops`, and `designer` replaces `ui-ux`.

**A file here changes nothing in Hermes.** It is a draft until Panomete approves it and it is copied to a profile as `SOUL.md`.

```bash
python souls/scripts/check_fleet.py
python agent-knowledge-base/scripts/check_kb.py
```
