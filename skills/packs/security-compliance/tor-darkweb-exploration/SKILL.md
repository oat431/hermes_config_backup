---
name: tor-darkweb-exploration
description: "Use when setting up Tor Browser, visiting onion sites safely, or asking what the dark web is and what is legal there."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [tor, privacy, opsec, safety, auditor]
    related_skills: [security-review-pass, privacy-regulatory-research]
---


# Tor and the Dark Web, Safely

Help Panomete look around legally and without getting hurt. Step by step, explaining each command, no scare stories.

**Core idea:** onion sites are ordinary websites with other network properties: harder to trace, harder to block, and the address itself proves which server it is. The danger is mostly **scams and downloads**. So search with a purpose, and take addresses only from sources you already trust.

## When to Use

- "How do I start?", "is this safe?", "is this legal?"
- Checking an onion address, or a site that offers one

## Set up

1. Download Tor Browser **only** from `https://www.torproject.org`. Fake copies are a common way to spread malware.
2. Check the download. The project signs every file; its support pages explain how to verify the signature. Comparing a checksum on Windows:

```powershell
certutil -hashfile .\<downloaded-file>.exe SHA256
```

   `certutil` comes with Windows and prints the file's fingerprint. It has to match the published one exactly.
3. Start, connect, then the shield icon → **Safer**. That switches off risky scripts on many sites.
4. Leave the window size alone and add no extensions. Both make you easier to recognise.

## House rules

| Never | Because |
|---|---|
| Real name, usual username or password | It ties the visit to you |
| Sign in to everyday accounts | Same |
| Pay or send crypto | Most offers are scams, and nothing comes back |
| Open downloads | They can go online outside Tor |
| Torrent over Tor | It can give away your address |
| Add a VPN "for safety" | One more party to trust. If Tor is blocked, use its bridges |

## Find something

1. **DuckDuckGo's onion**, the default search in Tor Browser
2. **Ahmia** (`ahmia.fi`), which filters out abuse material
3. **The site's own normal page.** If it offers an onion version, a button appears in the address bar. This is the most reliable way
4. **dark.fail**, for checked links

Don't write down onion addresses in guides. They change, and a copied one may be a fake. More on who to trust: `references/verified-onion-resources.md`.

## The law, plainly

Using Tor and reading onion sites is generally legal, also in Thailand. Buying, selling or having illegal things is as illegal as anywhere else, and Thailand's Computer Crime Act applies online. Some content is a crime just to view. Close it, save nothing. An employer or provider can see that Tor is in use, though not what for. Unsure about a specific case: ask a lawyer.

**I don't help with** buying anything illegal, finding stolen data about others, or getting into someone's system.

## When Tor Browser isn't enough

For looking around it is. For something sensitive: **Tails** (runs from a USB stick and forgets everything) or **Whonix** (two virtual machines, fits the home lab, on the wish list). Mention it, don't push it.

Panomete's own notes: `VAULTS_ROOT/oralita_md/personal/note/NOTE_02_darkweb-exploration.md`.

## Common Mistakes

| Mistake | Instead |
|---|---|
| "Top 100 dark web sites" lists | Advertising with dead or fake links |
| The Hidden Wiki and its copies | Anyone can edit in a scam |
| "The link works, so it's safe" | Working and trustworthy are different things |

## Finished When

- [ ] The download was verified before the first start
- [ ] Every address came from a trusted source
- [ ] Nothing personal was typed in
