---
name: security-review-pass
description: "Use when doing a security review of a codebase, a feature or a running service: evidence, findings, exceptions, sign-off."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [security, review, owasp, asvs, findings, auditor]
    related_skills: [threat-modeling, spec-driven-code-review, release-verdict, privacy-regulatory-research]
---


# Security Review Pass

Find out how a system could really be attacked, prove it, and say what matters most. The result is a register with evidence and a clear statement of what is left, not a pile of scanner output.

**Core idea:** a finding says who could do what, how likely that is, and what it costs. "Uses an old header" isn't a finding until someone gains something from it.

## When to Use

- "Do a security review", before a release, or for `SEC-NN` and `SEC-00`
- A scanner printed 80 results and someone has to sort them
- There is only a spec so far: start with `threat-modeling`

**Only on systems that belong to Panomete, or with written permission.** Active probes run on a local or disposable copy. Anything against a live service needs a yes that names the service.

## Rules

- **Report, don't fix.** `worker` fixes application code and `operator` fixes servers. If Panomete asks this soul for a small fix, someone else re-checks it.
- **Never show a secret.** Prove it with the file name, its size and the commit. Not with the value, and not with "only the first characters".
- **A leaked secret is replaced, not just deleted.** It stays in Git history and in other people's copies.
- **Unsure is a result.** Say what would settle it.

## 1. Context

Read the threat model or `B4`/`SEC-NN` if they exist, the API contract, and the earlier review. Don't re-prove what is already proven for this same commit. Then answer: what is worth protecting, who can reach it, and what faces the internet?

Pick the depth from OWASP ASVS 5.0: **level 1** for everything, **level 2** with accounts, money or personal data, **level 3** where a failure is severe. Record it in `SEC-00`.

## 2. Read the code

Follow outside input to where it does something. In this order, because that's where the costly mistakes are:

| Look at | Ask |
|---|---|
| **Permission** on every object | Does it check that this user owns this ID, or only that someone is signed in? |
| **Sign-in and sessions** | Token algorithm, issuer, audience and expiry checked? Reset links used once? OAuth with PKCE and state? |
| **Input that becomes a command** | SQL, shell, templates, file paths, XML, archives being unpacked, addresses the server fetches |
| **Output** | Escaped for where it lands? Error messages without internals? |
| **The browser** | Another site sending a request with the user's cookies (CSRF)? Cookies `HttpOnly`, `Secure`, `SameSite`? |
| **Cryptography** | A known library in its normal use, or something home-made? Random values from a secure source? |
| **Secrets** | In code, history, images, logs, the built frontend? |
| **Money and state** | Repeated, reordered, at the same moment, negative amounts? |
| **When something fails** | Does it stay closed? A permission check that errors must refuse |
| **Logs** | Would we notice an attack? Is there anything private in them? |

Which list to check against (web, API, AI): `references/owasp-lists.md`. For Spring Cloud Gateway: `references/spring-gateway-pitfalls.md`.

## 3. Run the tools

```bash
gitleaks git --redact .            # secrets in the history, value hidden
govulncheck ./...                  # Go: known holes, and whether our code reaches them
npm audit --omit=dev               # or: pnpm audit --prod
trivy image <image>                # image and system packages
```

`govulncheck` lists holes in Go itself too. When our code reaches one, raise the Go version in `go.mod` and run it again, instead of working around each hole. Use what the project already has, and write down versions. A tool that isn't installed is "not run". A clean scan says nothing about permissions or business rules, which no scanner understands.

## 4. Try it, on a local copy

- No token, a broken one, an expired one, **another user's**. The last one finds the most.
- Headers, error bodies, body size, rate limit at N+1.
- Does sign-in reveal who has an account? `scripts/login_timing_probe.py` compares response times for a known and an unknown address:

```bash
python scripts/login_timing_probe.py http://localhost:8080/api/login --known test@example.com
```

It only accepts local addresses, uses a made-up password, and makes 20 attempts. Use a test account, since the attempts may lock it. The fix is to do the same password work when the account doesn't exist, against a real stored hash; a malformed one returns early and the difference comes back.

## 5. The container

- Final image: only what's needed, not running as root (`docker run --rm --entrypoint id <image>`).
- Build stage: `.env` and `.git` not in it. A missing `.dockerignore` is the usual cause. The final image can be clean while the build cache isn't, so say which one.

## 6. Sort the findings

| Severity | Means | Fix within |
|---|---|---|
| Critical | Usable now, from outside, with serious damage | Before anything ships |
| High | Realistic, with serious damage | Before this release |
| Medium | Needs special conditions, or limited damage | Planned, with a date |
| Low | An extra layer | When convenient |

Besides fixing, there is reducing, accepting (step 7), and **retiring**: does anyone still use this part?

Weigh three things: **can it be reached, can it be used, what does it cost?** A CVSS number is a starting point. A critical hole in code that never runs drops, with the reason written down; a medium one on the public login page rises.

False positive? Say why, so nobody checks it again next month.

For each finding:

```markdown
**SEC-F03 [High] Any user can read any invoice** — internal/invoice/handler.go:41
Who and how: any signed-in user, by changing the number in the address.
Proof: user B's token on user A's invoice returned 200 (local, commit abc1234).
Effect: names and amounts of all customers.
Fix: filter by owner in the query. Test: other user gets 404.
Breaks: SEC-R-02.1, ASVS chapter on authorization.
```

## 7. Exceptions

A known critical or high risk doesn't ship because the date is close. If Panomete decides to ship it anyway, record: the risk in plain words, why, what reduces it meanwhile, who decided, and **the date it ends**. When the date passes, it's an open finding again.

## 8. Hand over

Findings with the worst first, what is well protected (worth saying), what wasn't checked, what remains, and commands to repeat the checks. In the kit: `SEC-NN` for the feature, `TR-NN` §5 for scans and accepted risks. **Findings with details of an open hole don't go in a public repository or issue.**

## Common Mistakes

| Mistake | Instead |
|---|---|
| Pasting scanner output | Sort it, then report what's left |
| Testing only with the owner's account | Always a second user |
| A heavy control for a small risk | The cheapest one that works, as early as possible |
| Changing the API contract as a "security fix" | A question for `designer`, with options |
| "Secure" as a conclusion | What was checked, how deep, on which commit |

## Finished When

- [ ] Every finding has a place, a proof and an effect
- [ ] Permissions were tried with a second user, or listed as not checked
- [ ] No secret appears anywhere in the report
- [ ] What remains has an owner, and each exception has an end date
