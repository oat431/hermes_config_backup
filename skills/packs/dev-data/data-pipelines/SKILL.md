---
name: data-pipelines
description: "Use when moving or cleaning data: ETL, ELT, sync, CDC, backfill, data quality rules, contracts, lineage."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [data, pipeline, etl, elt, cdc, data-quality, data-contract, backfill, lineage]
    related_skills: [go-background-scheduler-api-poller, go-backend, ai-feature-evals, privacy-regulatory-research]
---

# Data Pipelines

Move data so that it can be trusted, repeated and repaired. A pipeline has users like any product: whoever reads the table at the end.

Full checklist: `VAULTS_ROOT/swe-knowledge/checklist/data-checklist/data.md`; for jobs, `batch-checklist/batch.md` next to it. The kit's document is `DATA-NN`.

## 1. Ask before building

- **Who uses it, for which decision?** That sets how fresh and how correct it must be. Good enough for the purpose, not perfect.
- **How fresh?** Daily or hourly means batch. Streaming only if somebody really acts within seconds.
- **Is it needed at all?** One small database and one report may only need a view or a nightly query.
- **Personal data?** Classify it now. `B4` decides whether it may move. The best protection is not to copy it.
- **How much, and what does it cost** to run each month?

A plain application keeps its model in `SDD-00`. The data folder of the kit starts when data itself is the product.

| | Choose |
|---|---|
| Transform after loading (ELT) | A warehouse that can do the work; raw data stays and can be used again. The default there |
| Transform before loading (ETL) | A weak target, or data that may not arrive raw, such as personal data |
| Load everything each time | Up to about a million rows. Simple, and it can't miss a deletion |
| Only what changed | When a full load costs too much |

## 2. The agreement

Between the side that delivers and the side that reads, for each dataset: columns and types, what empty means, units and currency, time zone, the key, how fresh, the owner, and how a change is announced.

**Changing it:** adding an optional field is safe. Renaming, removing, or giving a field a new meaning breaks somebody. Do it in steps: add the new one, fill both, move the readers, then remove the old one. The check runs in CI, not in production.

## 3. Runs again without harm

Everything is run twice some day. The second time must change nothing.

Tested with SQLite. Postgres knows the same syntax, but try it there too:

```sql
INSERT INTO orders (order_id, customer_id, amount_satang, updated_at)
SELECT order_id, customer_id, amount_satang, updated_at
FROM (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY updated_at DESC) AS newest
    FROM stg_orders
    WHERE order_id IS NOT NULL AND customer_id IS NOT NULL AND amount_satang >= 0
) AS clean
WHERE newest = 1
ON CONFLICT (order_id) DO UPDATE
SET customer_id = excluded.customer_id, amount_satang = excluded.amount_satang, updated_at = excluded.updated_at
WHERE excluded.updated_at > orders.updated_at;
```

- Loading into a separate table first, then moving over in one transaction. Readers never see half a load.
- The key comes from the source, or from a hash of its natural key. Never a row number, never a decimal number.
- Duplicates in the delivery are settled, and older data doesn't replace newer.
- **What the `WHERE` leaves out goes to a quarantine table with its reason.** Never a silent drop.
- Other ways: replace a whole day or partition; for files, remember which were processed.

**Only what changed:** remember the highest `updated_at` that was loaded **successfully**, and next time start a little earlier, because some rows arrive late. This never sees deletions. Compare the keys regularly, or read the database's change log (CDC).

**Time:** store UTC. Keep "when it happened" and "when we got it" apart. A day in Bangkok isn't a day in UTC, so say which one the report means.

## 4. When it fails

| Failure | Do |
|---|---|
| Network, a busy source | Retry with growing pauses, a few times |
| Single bad rows | Quarantine, go on, count them |
| Many bad rows, or new columns | **Stop.** Yesterday's right numbers are better than today's wrong ones |
| Target is down | Keep the delivery, load it later |
| A step before it failed | Don't start |

Alert when it fails, **and when it didn't run at all.** Silence is the failure nobody notices. Each alert says what to do; the steps are written so that they work at three in the morning.

**Filling in the past** is planned: in pieces by date, slowly, able to continue after a stop, compared before and after, with the cost known first.

## 5. Quality

Rules in `DATA-NN`, each with a limit and what happens: **block**, **warn** or **quarantine**.

| Look at | Example |
|---|---|
| Complete | Required fields filled, all branches delivered |
| Unique | One row for each key |
| Valid | Amount not negative, status from the list |
| Consistent | Every order has a customer; the sum equals the source's |
| Fresh | Not older than agreed |
| Volume | Within the usual range for this weekday. "More than 0" proves nothing |

Fix errors where they arise. A correction in the middle of the pipeline has to be made again forever.

## 6. Structure

Three layers: **raw** as delivered, **cleaned and joined**, **ready to use**. Readers get only the last one. A figure such as "revenue" is defined once, in the code, not in each chart.

- SQL is in Git and reviewed like other code.
- Written down for each table: where it comes from, step by step, and who owns it.
- Each run records start, end, rows in, out and quarantined, and the new mark.
- Personal data is masked before the wide tables, and a request to delete reaches the copies too.
- History is needed? Keep a row for each version with valid-from and valid-to.

A scheduler with dependencies and retries pays off from several connected jobs. For one job, a timer in the service is enough (`go-background-scheduler-api-poller`).

## 7. Streaming, if it is really needed

Messages come at least once, so processing must survive repeats. Confirm **after** processing. Messages that keep failing go aside, with a way to play them again. Watch the delay, and alert before the retention time runs out: after that the data is gone.

## 8. Classic machine learning

The pipeline that feeds a model is this skill; the feature around a language model is `ai-feature-evals`.

- Say which result matters to the business, and the simple method to beat, before training.
- **Split by time** when the future is predicted. Nothing from the test set, or from after the event, gets into training.
- Every model can be trained again: data version, code, settings, seed.
- Features are calculated the same way in training and in use.
- Watch the inputs, the predictions, and the truth when it arrives later. Decide beforehand when to train again.
- A model card: purpose, data, results for each group, limits.

## Done when

- Two runs in a row give the same result, and the output of both was compared.
- A bad row, a missing delivery and a stop in the middle were each tried.
- Counts and sums match the source.
- `DATA-NN` has the agreement, rules, schedule and owner, and `DATA-00` lists it.
- The operator has what is needed to run it: schedule, alerts, steps, backup.
