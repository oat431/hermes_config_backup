# Agent knowledge base

What Hermes agents read before they work: which notes matter for a task, which rules always hold, and facts that exist nowhere else. Short on purpose. The full teaching material stays in the learning vaults, and notes here point to it.

- **Start at** [00_index](00_index.md). Terms: [01_glossary](01_glossary.md).
- **Agents read this folder and never write to it on their own.** They propose; Panomete decides what goes in and where.
- **Public repo.** No passwords, keys or tokens, and nothing about other people.

## Using it on another machine

1. Clone this repo next to the other vaults, so they share one parent folder. That folder is `VAULTS_ROOT`, and nothing else needs setting. If they can't share one, set the override in `_common/facts/paths.md`.
2. Not Panomete? Delete every file in the `facts/` folders except `paths.md` and the `_template-*` files, then copy each template and fill it in.
3. Check it:

   ```bash
   python agent-knowledge-base/scripts/check_kb.py
   ```

The design and the reasons behind it: `Soul-V2-Plan/08_Agent-Knowledge-Base.md`.
