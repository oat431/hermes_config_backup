# OWASP lists to check against

Risk lists for finding things, not proof of being secure. For requirements with a test, use ASVS. Editions as of December 2026; look for a newer one before citing.

## Web: Top 10, 2025

| # | Risk | First thing to try |
|---|---|---|
| A01 | Broken access control (now includes SSRF) | Another user's ID; an address inside the network as input |
| A02 | Security misconfiguration | Default accounts, open admin pages, debug mode, CORS `*` |
| A03 | Software supply chain failures | Lock file, pinned actions and images, a package name that could be taken over |
| A04 | Cryptographic failures | Plain HTTP, weak password hashing, keys in code |
| A05 | Injection | String-built SQL, shell commands, unescaped output |
| A06 | Insecure design | A flow that can be abused while working as designed |
| A07 | Authentication failures | No limit on attempts, reset links that work twice |
| A08 | Software or data integrity failures | Unsigned updates, unchecked webhooks, unsafe deserialisation |
| A09 | Security logging and alerting failures | Would anybody be told? |
| A10 | Mishandling of exceptional conditions | Make the permission service fail: does it let people in? |

Reviews written against the 2021 list use other numbers (A03 was Injection, A10 was SSRF). Always write the year.

Source: https://owasp.org/Top10/2025/

## APIs: Top 10, 2023

Object-level permission · authentication · permission on single fields · unlimited resource use · permission on functions (user calls an admin route) · unprotected business flows (bulk buying) · SSRF · misconfiguration · forgotten old versions · blind trust in other APIs.

Source: https://owasp.org/API-Security/editions/2023/en/0x11-t10/

## AI features: LLM Top 10, 2025

Prompt injection · sensitive information disclosure · supply chain · data and model poisoning · improper output handling · excessive agency · system prompt leakage · vector and embedding weaknesses · misinformation · unbounded consumption.

The two to start with: text from outside is **data, never an instruction**, and the model gets only the tools and rights the task needs. Model output is untrusted input for the next step. Work with `designer` (AI features) and look at `AI-NN`.

Source: https://genai.owasp.org/llm-top-10/

## Requirements: ASVS 5.0

Released in 2025, with three levels. Chapters and numbers changed from version 4, so an old reference like "V4.1" may point somewhere else. Cite the version with the number.

Source: https://asvs.dev

## Often missed by all of them

XML with external entities · archives that unpack outside their folder · redirects to any address · private package names that exist publicly · backups that the same account can delete · logs that an attacker can rewrite · the second request arriving at the same moment.
