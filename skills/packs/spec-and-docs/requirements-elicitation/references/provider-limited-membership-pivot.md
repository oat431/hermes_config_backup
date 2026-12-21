# When a provider's list is incomplete

Use when a product needs reliable people, points or history, but the provider's API gives a partial, capped or privacy-filtered list. The example is a live-streaming loyalty bot; the pattern fits any audience, follower or customer feed.

## Signs

- The provider's own count is larger than what the API returns. In the bot project the API returned about one in eight.
- Only recent, current or visible users come back; old ones can't be fetched.
- Display names may be real people's names.
- The product needs people to *take part*, not only to be observed.

## 1. Gather evidence first

| Question | Evidence | What it decides |
|---|---|---|
| How much does the API return? | A real authorized call, compared with the public count | Drop words like "all" and "every" |
| Is it history or only recent? | Dates, paging, caps | Whether a backfill is possible |
| Are private users hidden? | Documentation and a test | Treat the list as incomplete |
| Is the identity stable? | ID versus handle | What to use as the key |
| Do we need display data? | Fields offered, real need | Store and show less |

Test against the real account, not only mocks. Keep a cleaned sample; never tokens or private payloads. Then rewrite the criteria to what the provider can really promise: "subscribers the provider returns", not "all subscribers".

## 2. Separate four ideas

```text
observations  = what the provider shows; incomplete, controlled by them
members       = people who chose to join
transactions  = payments or events
benefits      = calculated only for eligible members
```

An observation never creates a member, gives points, or appears in public.

## 3. Interview order

One decision at a time; each depends on the one before.

1. **Trusted identity:** the platform's own user ID from the event, or something typed? Typed handles let people claim someone else.
2. **Offline:** what happens to registrations while the event source isn't running?
3. **Cutover:** starting balance, and which timestamp counts?
4. **Matching:** exact after clean-up, a manual map, or fuzzy? Points need exact.
5. **Changed handle:** link old and new, or start again?
6. **Public identity:** handle, nickname, or nothing?
7. **Visibility:** opt in, public with notice, and how to hide or leave?
8. **Retention:** how long do old observations and payments stay?
9. **Provider contract:** exact payload, repeat-safe key, signature, retries, limits?

## 4. Safe defaults for a first version

- Take identity from the trusted event; ignore typed names.
- New members start at zero; only transactions at or after `registered_at` count.
- Clean both sides the same way: trim, drop one leading `@`, lower-case. Then exact match.
- Registering twice changes nothing.
- A changed handle makes the old member inactive and starts a new one at zero. Points move only by hand, in a transaction, with a backup and a note.
- No automatic credit for old transactions without an approved backfill.
- Unmatched transactions stay private and expire.
- Public pages show an allow-list of fields, never raw donor or display names.

## 5. Privacy (Thai PDPA)

Handles, display names, channel IDs, donor names and points can all identify someone; cleaning up a handle doesn't make it anonymous. Write down before showing anything: purpose and legal basis, what is collected and from where, whether joining and being shown are separate choices, what is public, how long it is kept, how to correct, hide or leave, who is the controller and who only processes, and which clouds hold it.

Safest: public display is its own opt-in. A bot's public reply is public too. This is design guidance, not legal advice: `auditor` reviews it, and the account owner checks with a professional.

## 6. Then update everything together

Goals and measures → stories and criteria → API, data model → tests → security and risk → overview, screens → issues and milestones. Mark old text `active`, `historical`, `superseded` or `stale`; don't delete evidence. Don't start a second spec because a meeting raised a change. How to check: `spec-authoring`, reference `references/spec-change-control.md`.
