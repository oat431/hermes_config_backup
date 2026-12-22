# Tidying a profile's memory

Two stores with a size limit: memory (what the agent noted) and user profile (who Panomete is). Both are read in every chat, so old entries cost something each time. The limits here are 4,000 and 2,500 characters.

## Sort every entry

| Kind | Where it goes |
|---|---|
| Identity, preferences, tone, durable limits | Stays |
| Where something is (a vault, a repository) | Stays, as one line. In the main profile, `agent-knowledge-base/` already knows most of it |
| "Always do X", "never do Y" | A skill, or the house rules |
| How something works, a list of facts | Knowledge base |
| Progress, counts, "phase 3 done", merged pull requests | Goes. Old chats can be searched |
| "Tool X failed on Tuesday" | Goes. Repair the cause |
| The same thing in both stores | Once, in the better place |

The test: will this still be true in three months, and would a reply be worse without it?

## Do it

1. Copy `memories/` of that profile to a dated folder.
2. Show a table: entry (shortened), stays, moves or goes, and why. Wait for a yes.
3. Change everything in one batch with the memory tool.
4. Read the stores again and compare the sizes. Under 60% is comfortable.

Example: "Obsidian vault at <path>, numbered folders, maths 12 files, English 27 files" becomes "Obsidian vault at <path>, numbered folders". The counts were wrong a week later.
