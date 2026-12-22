# YouTube: who subscribed?

Tried on the real Data API v3 in August 2026, and compared with the documentation on 2026-12-22.

## The call

```text
GET https://www.googleapis.com/youtube/v3/subscriptions
    ?part=snippet&mySubscribers=true&maxResults=50&pageToken=…
Authorization: Bearer <access token of the channel owner>
```

| Parameter | Result |
|---|---|
| `mySubscribers=true` | The channel's subscribers, newest first |
| `channelId=X` | Channels that X **follows**. The wrong direction, and it looks plausible |
| `order=date` | 400. Allowed are `alphabetical`, `relevance`, `unread` |

## The answer

- `snippet.channelId` is the subscriber, `snippet.publishedAt` the time. `snippet.resourceId.channelId` is the owner.
- No name or handle; `subscriberSnippet` was empty. Fetch them in groups of 50:
  `GET /channels?part=snippet&id=UC1,UC2,…` gives `title` and `customUrl`, the handle with an `@`. Some channels have no handle: fall back to the id.

## It is never the full list

Only subscribers who made their subscriptions **public** are returned, at most 1,000. Compare for the channel in question:

```text
GET /channels?part=statistics&id=<channel>                               statistics.subscriberCount
GET /subscriptions?part=snippet&mySubscribers=true&maxResults=1          pageInfo.totalResults
```

The second can be a small part of the first. So "store every subscriber" can't be promised, and old ones can't be filled in later. Tell `manager` and `designer` before building.

## Quota

One unit for each list call; 10,000 units a day by default, reset at midnight Pacific time. Example: 4 pages and 4 detail calls every 15 minutes is 8 × 96 = 768 units.

These are real people. Store what the feature needs, and ask the auditor's compliance hat before showing names in public.
