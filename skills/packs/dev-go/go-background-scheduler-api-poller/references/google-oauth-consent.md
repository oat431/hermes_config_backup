# Google OAuth: getting a refresh token once

Checked against Google's documentation on 2026-12-22.

## Set up

- Client type **Desktop app**. It may redirect to the loopback address on any port, and no redirect address has to be registered. A web client must register each one.
- Ask for the smallest scope, read-only where it exists.
- The consent URL has `access_type=offline` and `prompt=consent`, or Google may not return a refresh token.
- Use a random `state` and PKCE, and check `state` when the answer comes back.
- `redirect_uri` is exactly the same in the consent URL and in the token request.

## ⚠️ "Testing" means seven days

With an external app in publishing status "Testing", refresh tokens expire after 7 days, unless only basic profile scopes are asked for. The poller then dies every week. Move the app to "In production" **before** the consent. Google may require verification for sensitive scopes; look up the current rule for the scope in use.

## The command, `cmd/oauth-init`

**The account owner sits at this computer:** listen on `127.0.0.1:<port>`, print the URL, receive the code, exchange it, store the refresh token.

**The owner is somebody else, elsewhere:** no server listens on their machine, so the last page fails to load. That is expected.

1. Send them the consent URL and say that the last page will not open.
2. They sign in and agree, then send back the full address from the address bar.
3. The command takes `code` out of it and exchanges it. Codes live only a few minutes and work once.

The code is a secret until it is used: a private channel, not a group chat. Panomete sends the message.

## When it goes wrong

| Sign | Cause |
|---|---|
| No `refresh_token` in the answer | Agreed before without `prompt=consent`. The owner removes the app at `myaccount.google.com/permissions` and does it again |
| `invalid_grant` after a week | The app is in "Testing" |
| `invalid_grant` at another time | Access withdrawn, password changed, or the token unused for months. Run the command again |
| `redirect_uri_mismatch` | Web client instead of desktop, or the two addresses differ |

Store one row for each provider and account, with an upsert. It gives full access to that scope, so treat the column like a password: not in logs, not in a copy of the database for testing.
