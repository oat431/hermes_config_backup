# Third-party integrations

Provider rules change. **Read the current official page before giving steps or writing a contract.** The provider notes below are from 2026-08.

## Verify in this order

1. Read the provider's documentation, and look at its dashboard.
2. Confirm: auth header, scope names, endpoint, field names, signature scheme, retries, rate limit.
3. Anything assumed is an open question in the spec, not a requirement.
4. If the research changes the contract, update the API spec, criteria, security notes, issues and the client's setup note **before** anyone builds.

## OAuth

- The address the owner opens must carry the registered redirect address, the scope, a random `state`, `access_type=offline`, and `prompt=consent` when a new refresh token is needed. Sending someone a client ID does nothing.
- **`localhost` means the computer where the link is opened.** If the helper runs on the developer's machine and the owner clicks on their own, the callback fails, often as a 404. Use a helper on the same machine, a shared session, or a reachable HTTPS callback.
- The owner of the account and the developer are different people. The owner consents; the backend uses the result only for what was agreed.
- An app left in "Testing" may issue refresh tokens that die after days. An always-on service must review publishing status before going live.

**Error during consent?** Before the consent screen: check the full address, client ID and project. After it: check the redirect address. Then: is this account a test user, and is the API enabled in the same project?

### Setup, with a client

1. Developer creates the OAuth client and prepares the authorization link.
2. Owner signs in with the account that owns the resource and approves exactly that scope.
3. Developer exchanges the code and puts the refresh token in the secret store.
4. Owner sends the public ID (channel, page) through the usual channel.
5. Developer proves token refresh and the right account before building anything on it.

**Never ask anyone to send a secret, refresh token, authorization code or API key** by chat, issue, email or screenshot. Channel and page IDs are normally not secret.

### The build must

Refresh tokens while running, alert on `401` without logging the token, not hammer on `403 quotaExceeded`, keep the interval configurable, list variable names (not values) in `.env.example`, and test success, empty, `401` and quota cases.

## Webhooks

- Provider documents a signature: verify it, and plan key rotation.
- Provider has none: long random path, strict payload checks, repeat-safe on the provider's reference number, size and rate limits, and a polling job that reconciles. Record the weaker proof as a security risk.

## Provider notes (check again)

| Provider | Learned |
|---|---|
| YouTube Data API | Reading a channel's subscribers needs the channel owner's OAuth; an API key or service account won't do. Read-only scope: `youtube.readonly`. The recent-subscribers list is limited and hides private ones. A channel ID starts with `UC` |
| EasyDonate | A personal API key (sent as a Bearer token, needs the donation-read scope) is separate from the webhook address. Webhook fields seen: `referenceNo`, `channelName`, `donatorName`, `donateMessage`, `amount`, `time`. No signature was confirmed: don't invent one |

Official pages:

- `developers.google.com/youtube/v3/docs/subscriptions/list`
- `developers.google.com/youtube/v3/guides/authentication`
- `developers.google.com/youtube/v3/guides/auth/server-side-web-apps`
- `support.google.com/cloud/answer/6158849` (OAuth clients), `support.google.com/cloud/answer/10311615` (consent screen)
- `docs.easydonate.app/developer`
