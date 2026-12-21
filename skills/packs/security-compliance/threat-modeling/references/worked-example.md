# Worked example: a threat model from a spec

A small community service. Viewers register with a chat command, a payment service reports payments by webhook, and a public page shows a scoreboard. Nothing has been built yet; everything here comes from the design documents.

## Entrances

| Entrance | Reachable by | Said in |
|---|---|---|
| Webhook | Internet, through a tunnel | Port list, decision on the tunnel |
| Scoreboard page | Internet, through the same tunnel | Port list |
| Scoreboard API | Only through the page's server | API spec |
| Member and points API | Home network, no sign-in | API spec: "authentication: none in phase 1" |
| Database | Containers only | Architecture |

```mermaid
flowchart LR
  subgraph Internet
    V[Viewer]
    P[Payment service]
  end
  subgraph Home network
    C[Chat helper]
  end
  subgraph Containers
    W[Page server] --> A[API] --> D[(Database)]
  end
  V -->|HTTPS| W
  P -->|signed webhook| A
  C -->|no sign-in| A
```

**What this shows:** two entrances face the internet, so they get most of the attention. But the member API has no sign-in at all, and depends on everything at home being trustworthy.

## Threats that mattered

| # | Threat | L / I | Choice | Requirement |
|---|---|---|---|---|
| 1 | S: forged webhook adds points | M / H | Reduce | Wrong signature is refused, nothing changes. Compared in constant time |
| 2 | T: a real webhook is sent again | M / H | Reduce | Older than 5 minutes is refused; the same event ID counts once |
| 3 | I: the scoreboard shows who paid | H / M | Reduce | Only alias and points, only for people who chose to be shown |
| 4 | D: huge webhook body | L / M | Reduce | More than 64 KB gives 413 |
| 5 | E: any device at home can change points | L / M | Accept | Looked at again before anyone else gets access |
| 6 | Abuse: registering someone else's handle | M / M | Reduce | Claim is tied to the account ID, with a way to correct it |

## Findings about the spec

| Finding | Why |
|---|---|
| Rate limits are promised, with no criterion or test | Nobody will notice if they're missing |
| The signing key has no replacement procedure | A leak would mean improvising |
| CORS is mentioned but not specified | It'll end up as whatever works |
| No rule about what gets logged | Payment messages might land in the logs |

## Promised, not checked

"Queries use parameters" is in the coding rules. That's a promise. It becomes **checked** once the code exists and has been read. Dependencies can't be judged at all yet, so they're listed as "not possible yet", not as "OK".

## What came of it

Six requirements in the security document with a test case each, four questions for the requirement's owner, and three rules for the secure-coding page: constant-time comparison, parameters only, general error messages outside with details inside.
