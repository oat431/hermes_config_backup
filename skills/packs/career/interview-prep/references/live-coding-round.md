# Live coding, pairing, "debug and extend"

The result is a small pack **and a repository to practise on**.

## 1. Read the invitation as a specification

| They write | It means |
|---|---|
| "work with code in a small application" | Unknown code, to be understood in ten minutes |
| "minimal dependencies" | No framework. Plain language and its standard library |
| "debug existing functionality" | A planted mistake: rounding, concurrency, a broken contract |
| "implement a new feature" | They watch tests and edge cases |
| "extend existing code" | A weak design is planted. Extend it in its own style, don't rewrite it |
| "discuss trade-offs" | Design is judged while coding |
| "ask questions, think aloud" | That is how points are given |

Search for a distinctive sentence of the invitation and for reports of other candidates: order of rounds, kind of mistake. Mark it as a guess, and say which preparation still helps if it is wrong. If they asked to keep the task secret, respect that.

## 2. The domain's test question

Every field has one or two signs of experience. Say them before being asked, with their cost.

| Field | Sign |
|---|---|
| Money | Decimal type with fixed scale and rounding, never floating point. Then: repeated requests, double entry, append-only history |
| Stock and orders | Two buyers at once, creating an order twice |
| Login | Lifetime and withdrawal of tokens, no secrets in logs |
| Data pipelines | Running again safely, late data |
| Health | Personal data at rest and in logs, who looked at what |

Form: the obvious choice, why it fails, the right one, **what it costs**.

## 3. The pack

1. Index with a card: moment, and the exact sentence for it
2. The invitation decoded, and what comes after this round
3. Worries, ranked by damage per hour of preparation. A missing compiler ranks first
4. Language refresher: only what the round needs, **every snippet run before it is written down**
5. Pairing sentences, see 5
6. Plan for the days that are left, as minutes

## 4. The practice repository

- No dependencies, one build and one test command.
- **Two suites:** a base that is green and stays green, and probes that fail, one per planted mistake.
- Mistakes of the kind one meets: imprecise number type, comparing identity instead of value, missing check for zero or for oneself, lost update.
- The message shows the raw value: `stored 0.30000000000000004`.
- Three stages: repair, extend, tidy up under test.
- `SOLUTIONS.md` holds the change and the sentence to say with it.

**Prove that it can be solved:** copy it to a temporary folder, apply every solution, run the tests, all green. Write the real numbers into the README. A race fails differently each time; say so there.

## 5. Pairing sentences

- **Start:** repeat the task and when it is done, run the tests, say the plan, ask whether it fits. Only then type.
- **Debugging aloud:** reproduce, read the whole message, one guess that can be killed, cheapest test, cause in one sentence, a test for it. Silence longer than 20 seconds looks like being lost.
- **Help:** "I've narrowed it to these two files. A hint which one?"
- **Disagreeing:** "I see why. It costs us … Which matters more here?"
- **Weak design found:** "Fix it now, or keep this change small and note it?"
- **Not knowing:** "I know the idea, not the exact call"; "I haven't worked with that, I'd start by …". Bluffing is the only mistake that can't be repaired.

## 6. Rehearse

Record one run aloud, listen to it, count the silences. Then again.
