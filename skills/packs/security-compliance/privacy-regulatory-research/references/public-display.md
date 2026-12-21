# Showing people in public: scoreboards, rankings, profiles

For a small product that collects usernames, ties points or payments to them, and shows the result to everyone.

## What makes this different

Publishing is passing data on, to everybody, including search engines. A rank can show that someone paid, how loyal they are, or when they were there, even without an amount.

## Must

1. **Separate choice** to be shown, off by default. Taking part also works without it. The text says what appears, where, that it's voluntary, and how to stop.
2. **An alias the person picks,** or else the shortest public name.
3. **Only fields from a fixed list** in the public answer. Test the answer itself, not only the page.
4. **Hide and remove**, also reachable from outside the platform. It works on the page, the cache, the export and the backup.
5. **A period** for raw names and messages (short), unmatched entries (shorter), members who stopped coming, logs.
6. **The owner decides** purpose and periods, and signs off before it goes public.
7. **A changed score leaves a trace:** who, when, why, before and after.

## Must not

- Show payment names, messages, exact amounts or internal IDs
- Collect names the product doesn't need, such as people who only watched
- Match on names that look alike. Even an exact match can be someone else using that name
- Treat the sign-up command as permission for everything
- Keep raw payment data "just in case"
- Put real names in fixtures, issues or screenshots

## Matching payments to members

1. Match on the platform's stable ID where it exists. It stays internal.
2. Only a name: exact, after normalising. More than one candidate, or a recent name change: a person decides.
3. Not matched by the end of the period: delete the name.
4. Offer a way to say "that's not me" or "that was me".

## Whose job?

The owner of the channel or community usually decides why and how, so they're the controller. The developer who hosts it is the processor, as long as they do nothing else with the data. If Panomete builds it for someone: written instructions, and reporting an incident straight away instead of waiting for a deadline.

## Where it lands in the kit

| File | What |
|---|---|
| `B4` | Data, purposes, basis, periods |
| `SRS-NN` | The choice, hiding, removal, as criteria |
| `DATA-00`, `API-NN` | The list of public fields |
| `SEC-NN` | Abuse: borrowed names, forged events |
| `TP-NN` | Tests on the public answer and on removal |
| `O2` | The breach procedure |
