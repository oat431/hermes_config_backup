# The checklist library

All of it is in `VAULTS_ROOT/swe-knowledge/checklist/`, with `Overview.md` as the index. Look there before writing something new. Read a recent neighbour first and follow its style: the newest file in the folder is a better guide than this page.

## How it is built

| Kind | Answers | Example |
|---|---|---|
| **Launch list**, short | Is this one ready? | `API Launch`, `Frontend Launch`, about 40 items, no explanations |
| **General list** for a domain | What does good look like here? | `api.md`, `web.md`, `database.md` |
| **Variant** for a framework or engine | What's special about this one? | `fastapi.md`, `postgresql.md` |
| **Cross-cutting list** | Is the whole system safe, tested, private? | `security.md`, `qa.md`, `privacy.md`, `ai.md`, `ops.md` |
| **Process list** | How do we ship? | `release.md` |

Reading order for a project: general, then its variant, then the cross-cutting ones its tier asks for, then the launch list.

## One owner per item

Where two lists overlap, the full item lives in one of them. The other has one line with a link. So `release.md` says "scans are green" and `security.md` says which scans and why. Both catching it is intended; both explaining it isn't.

## Family rules

- A change to the general list may concern every variant. Go through them one by one: adapt, or note why not. Don't force an item into a file that has no section for it.
- A framework split in layers (React and Next.js) never repeats: the upper file links to the lower.
- The part about building **with** AI agents (`claude-driven`, `general-agents-driven`) is separate from building an AI **product** (`ai`).
- Two files on the same subject: merge what's unique into the better one, ask before deleting the other, then repair the links.

## Writing a new one

1. Is a checklist the right thing? For a topic that is still settling, yes. A repository only makes sense once there is something to run.
2. Agree on the outline first, and on the versions you'll name. Look those up; don't recall them.
3. Shape:
   - `# <Name> Checklist`, then a quote block: what it's for, its neighbours, `Last updated: YYYY-MM-DD`
   - Numbered sections. Each item: `- [ ] **Short lead:** one sentence.` with a link for more
   - `## Quick Sanity Check Before Launch`: about ten, each checkable in minutes
   - `## Project Tier Scoping Matrix`: seven tiers, the "Which tier am I?" flowchart, one table row per section
   - `## Sources`
4. A **launch list** has its own shape: 6 to 8 sections, 5 to 7 items each, one line per item with a link, no code and no explanations. The header says what comes first ("Assumes [[API Launch]] is done"). A long list becomes a launch list by moving the explanations out, not by throwing them away.
5. "Which one am I?" is a Mermaid flowchart, not a table. That's how Panomete reads decisions.
6. Be honest about fit: "SQLite: think about moving at tier 5" helps more than a complete list.
7. Unsettled words get named as such, with more than one source.
8. New file: lowercase with hyphens, and a row in both tables of `Overview.md`. Check that the name is unique in the vault, because links go by name.

## After a change

- Section numbers run without gaps, and references like "§7" still point to the right place.
- Sections and tier rows are equal in number, with the same names.
- Links by name survive a move, but not a rename. Paths like `../api.md` survive neither.
- The date is updated.

The seven tiers are Panomete's own scale, not an official one. Standards such as DO-178C, IEC 61508 and ISO 26262 grade by how bad a failure would be; the tiers add users, money and team size.
