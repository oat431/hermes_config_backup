# Hybrid data collection

Use when a feature must catch events from a source that isn't always running: a desktop app, a browser extension, a mobile app, anything the user starts by hand.

```mermaid
flowchart LR
    P["Always-on source: polling or webhook"] -->|every N minutes| D[("One table, upsert by unique key")]
    S["Live source: app or plugin"] -->|when running| D
```

The always-on source gives coverage. The live one gives speed. Both write to the same table, and the unique key removes duplicates.

## Decide and write down

| Topic | Question | Example |
|---|---|---|
| Primary | What is always on? | Provider API, polled |
| Secondary | What is instant? | The streaming app's event |
| Interval | How often to poll? | 15 minutes |
| Freshness | Longest wait before data shows? | 15 minutes by polling, 5 seconds live |
| Quota | Does polling fit the limit? | 96 calls a day against 10,000 units |
| Unique key | What makes two records the same? | Provider user ID |
| Conflict | Which value wins? | Keep the earliest timestamp |
| Origin | Which source caught it? | `source` column |
| Failure | Primary down? | Log, try next cycle, alert after N |

Leaving any of these unsaid is the usual mistake: the trade-off exists either way.

## Acceptance criteria to adapt

| Scenario | Given | When | Then | Priority |
|---|---|---|---|---|
| Live capture | live source running | event fires | record saved with its source, within X s | must |
| Offline capture | live source off | poll runs | record created or updated from the primary | must |
| No duplicate | record exists from one source | the other reports the same event | one record, earliest timestamp kept | must |
| Primary fails | API returns 401, 403 or times out | poll runs | logged without secrets, next cycle still runs, alert after N | must |
| Schedule | interval has passed | — | a new poll starts by itself | must |
| Nothing new | API returns nothing | poll runs | ends cleanly, no records | should |

## Always-on sources

| Source | Freshness | Cost |
|---|---|---|
| API polling | The interval | Quota per call |
| Webhook, WebSub | Near real time | None, but needs a public address and proof of sender |
| Database replication, log tailing | Near real time | Needs access to the source |

Live sources: desktop app callback, browser extension, mobile push, WebSocket, host-app plugin.

"Best available, around the clock" is honest. "100% captured" isn't, when the provider hides or limits results.
