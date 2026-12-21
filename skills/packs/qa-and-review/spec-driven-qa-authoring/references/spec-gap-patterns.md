# Spec gap patterns

Contradictions that show up again and again when documents are written at different times. The examples come from a small service that receives events, matches payments and shows a public scoreboard.

## 1. Fallback against required

- Criterion: "If the display name is missing, use the handle."
- API spec: "`display_name`: required, 1 to 255 characters", so a missing one returns a validation error.

Both can't be true. **Options:** make the field optional and build the fallback, or keep it required and rewrite the criterion.

The most common gap of all: one writer thinks of the user, the other of the data.

## 2. Counting twice

- Schema: a trigger adds the amount to the total when the status changes to `matched`.
- Life: a payment goes matched → manual review → matched. The amount is added twice.

Checking "the status changed" isn't enough, because it did change. **Options:** record that the amount was counted, or calculate the total from the rows instead of adding it up.

Ask of anything that adds up: **can this happen more than once?**

## 3. Promised, never tested

- API spec: "100 requests a minute per address."
- Criteria: nothing.

Then nobody tests it, and nobody notices when it breaks. The same happens with paging limits, CORS, body size and error formats. **Options:** add a criterion and a case, or write down that it comes in a later phase.

## 4. A lock without a way to change it

- Decision: "Webhooks are signed with a shared secret."
- Missing: how the secret is first exchanged, how it is replaced after a leak, and whether two may be valid during the change.

**Ask for:** a rotation procedure, before go-live. `operator` writes the runbook.

## 5. The other side retries

- API spec: "Invalid signature returns 401."
- Unknown: whether the sender tries again after a 401.

If it does, one bad message comes back for hours. **Find out** from the sender's documentation. The answer decides between a refusal and "received, ignored".

## Where the gaps hide

| Pair | Typical find |
|---|---|
| Criteria and API | Fallback against required |
| API and schema | Counting twice, a limit with no constraint |
| API and criteria | Behaviour without a test |
| Security and operations | No procedure |
| Error codes and the outside world | Retry storms |
