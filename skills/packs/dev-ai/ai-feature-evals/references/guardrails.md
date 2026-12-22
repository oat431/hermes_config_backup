# Guardrails for AI features

The list to think through is the OWASP Top 10 for LLM applications; look up the current edition. The auditor's `threat-modeling` covers the whole system. This is what the builder puts in.

## Before the model

| Check | When it triggers |
|---|---|
| Length and number of requests | 413 or 429, before any cost |
| In scope at all? | Polite answer, no model call |
| Personal data that isn't needed | Masked before it leaves our system |
| Typical attempts to change the rules | Logged, stricter path. Easy to get around, so never the only protection |

## After the model

| Check | When it triggers |
|---|---|
| Structure and types | One retry with the error, then the fallback |
| Numbers, prices, dates exist in the given facts | Don't send it |
| Secrets, internal text, other people's data | Block, alert |
| Links and addresses only from an allowed list | Remove |
| Topics we don't advise on: medical, legal, money | Standard text |

Model output is input from a stranger: escape it in HTML, never put it into SQL, a shell or `eval`.

## Rules

1. **All calls go through one module.** If one endpoint calls the model directly, the checks are optional.
2. **Cheap before expensive:** length, structure, lists, then a classifier, then a model.
3. **Decide what happens when the check itself fails.** Closed for personal data and actions. Open only where nothing bad can follow, and written down.
4. Every check counts its hits and has cases in the eval set, also harmless ones it must **not** stop.

## Injection isn't solved

Assume hostile text reaches the model: from the user, but also from a web page, a document, an email or a search result. So limit what it can cause:

- Instructions and data are kept apart, and the data is marked as data.
- **The model gets only the rights of the person asking.** The code checks access, not the prompt.
- Tools come from a short list with checked arguments.
- **A person confirms** whatever can't be undone: send, pay, delete, publish.
- No secrets in the prompt. Treat the system prompt as public.
- Watch the dangerous mix: private data, text from outside, and a way to send something out. Take one of the three away.

## Agents

A limit on steps, time and money, and a stop that works. Log every tool call with its arguments. Judge the path as well as the result: a right answer after a forbidden step is a failure.

## What is written down

What goes to the provider, whether it trains on it, where it is processed, how long it is kept. The compliance hat and `B4` decide what is allowed.
