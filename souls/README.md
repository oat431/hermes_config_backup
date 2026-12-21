# Souls (v2)

| Folder | Holds |
|---|---|
| `ai-sdlc/` | The five team souls: `operator` (draft), then `worker`, `auditor`, `designer`, `manager` |
| `life-style/` | Comes after the AI-SDLC fleet |
| `_templates/` | `soul-template.md` and `hat-template.md` |
| `scripts/` | `check_fleet.py`, which checks souls, hats, skills and bundles |

v1 souls stay in `soul-collection/` until their v2 fleet is drafted. The v1 `devops` soul is gone from there; `operator` replaces it.

**A file here changes nothing in Hermes.** It is a draft until Panomete approves it and it is copied to a profile as `SOUL.md`.

```bash
python souls/scripts/check_fleet.py
python agent-knowledge-base/scripts/check_kb.py
```
