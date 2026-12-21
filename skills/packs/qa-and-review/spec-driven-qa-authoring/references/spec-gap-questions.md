# Asking for a decision on a spec gap

One page or one issue per batch of gaps, sent to whoever owns the requirement. For Panomete's projects that's an issue in the tracker with the label `question`; only write a separate document if the project keeps meeting notes.

## Shape

```markdown
## Spec questions: <feature>, <date>

Found while writing the test cases. <n> criteria covered, <n> cases written, <n> waiting on the answers below.

### GAP-01: <the contradiction in one line>
- **A says:** "<quote>" (<document, section>)
- **B says:** "<quote>" (<document, section>)
- **If we don't decide:** <what breaks, or which reading gets built by accident>
- **Options:** 1) <change A, cost>  2) <change B, cost>
- **I'd choose:** <one, with the reason>
- **Waiting on this:** TC-02.4, TC-02.5

### For the developer (nothing to decide)
- <implementation risk worth knowing>

| Gap | Decision | By | Date |
|---|---|---|---|
| GAP-01 | | | |
```

## Rules

1. Options, not just the problem. Two or three, with what each costs.
2. Say which cases are waiting. That shows what the delay costs.
3. Keep **what** (the requirement's owner decides) apart from **how** (the developer decides).
4. Write the answers in the same place. That table is the record.
5. Then update the criteria first (their owner does that), the cases next, and close the gap.
