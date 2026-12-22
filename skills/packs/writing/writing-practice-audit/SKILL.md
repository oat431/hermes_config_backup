---
name: writing-practice-audit
description: "Use when Panomete asks for an audit, critique or honest feedback on a piece of writing or a note."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [writing, critique, audit, feedback]
    related_skills: [creative-writing, kien-thai, kode-thai]
---

# Writing Practice Audit

Feedback one can work with: hard on the text, fair to the writer.

## The contract (agreed 2026-08-23)

1. **Problems first, praise second.** Don't open with a compliment.
2. **Every problem quotes the text.** Without a quote it is an opinion.
3. **Every finding is marked** `[objective]` (breaks the written guide) or `[taste]` (I would do it differently). Taste may be ignored.
4. **At least three real weaknesses,** in good pieces too. If the third one is small, say that it is small; don't make it bigger.
5. **No rewriting** unless asked. One changed sentence as an example is fine.
6. **The writer has the last word.**

And: pushback is not evidence. A finding changes when there is a reason, not because it was unwelcome.

## May I change the text?

| Said | Means |
|---|---|
| "review", "audit", "critique", "วิเคราะห์", "what do you think?" | Report, then wait |
| "refine", "แก้ให้", "fix it" | Change it in place. Read the file again first and keep a copy |

When refining: prose may change freely. What a diagram or a table **claims** stays; a doubt about it is reported.

## Steps

1. **Read the piece twice.** Once as a reader, noting where attention dropped; once with the guide.
2. **Name what it is.** A true essay filed under short stories is still an essay. Say so, without drama.
3. **Take the writer's own guide as the measure,** not general advice. In `oralita_md/writing/00_knowledge/`:

| Piece | Guide |
|---|---|
| Review | `fundamental/01-Review-Writing-Guide.md` |
| Story | `fundamental/02-Storytelling-Guide.md` |
| Script | `fundamental/03-Media-Script-Guide.md` |
| Wish, card | `fundamental/04-Wishing-Note-Guide.md` |
| Prompt | `fundamental/05-Prompt-Writing-Guide.md` |
| Explanation | `fundamental/06-Expository-Writing-Guide.md` |
| Argument | `fundamental/07-Persuasive-Writing-Guide.md` |
| Anything, in depth | `advance/tier-3-craft/Evaluation-Rubric.md` |

4. **A vault note** (lesson, translation, documentation): mechanical checks first, because they are cheap and certain: links open, frontmatter complete, code fences closed. Then the prose. Thai prose by the rules of `kien-thai`.
5. **Look for the missing detail.** The weakness that came back in the first audits: the idea is there before the particular. Ask in every audit: which detail could only come from this writer?
6. **Check public facts** (cast, dates, names, running time) with a search and report the result. What only the author can know stays the author's; say it once.
7. Write the report from `templates/audit-report.md`.

## Where it goes

`oralita_md/writing/01_audit/YYYYMMDD_<category>_<title>.md`, with `date`, `tags: [audit, <category>]`, `piece` as a link, `auditor: artificium`. Look at a finished audit there for depth and tone. For something outside the practice vault, answer in the chat, unless a file is wanted. The vault is public: ask before saving an audit of a private text.

Two files called `00_example.md` make a link ambiguous. Suggest a name with a date.

## Templates in the vault

- English only, without a Thai copy. The shape is the same in both languages (decided 2026-08-23). Don't offer it again.
- What is special to a language, such as Thai particles and respect, lives in the guides.
- Script vocabulary (`INT.`, `V.O.`, B-roll) stays English; the spoken text is in the language of the audience.
- Never name a vault file exactly `soul.md` or `agents.md`: Hermes protects those names. Use `soul-template.md`.

## Done when

Every problem has a quote and a mark, the first three moves for the next draft are named, and nothing in the piece was changed without being asked.
