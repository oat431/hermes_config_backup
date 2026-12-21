# Challenge defence: handoff note and dry-run

*Moved on 2026-12-21, word for word, from the v1 skill `project-spec-authoring`.*

## 3. Cross-profile handoff note (to another Hermes persona profile)

When handing work to a DIFFERENT profile (e.g. a coach-career profile created for interview prep, in a separate vault like `~/knowledge_base/interview-preparation/7_solution`):

- **Self-contained, like a cron prompt** — the receiving profile has zero conversation context. No "as we discussed".
- **Absolute paths everywhere** (repo, spec packages, prep vault).
- Proven anatomy:
  1. Situation (interview flow, submission status)
  2. Deliverables map (path table)
  3. Cheat sheets — facts the candidate must know cold (stack, architecture, key decisions, headline design, quotable numbers)
  4. Attack surface — the drill questions with expected defense angle per criterion
  5. Disclosure framing — the exact sentence to rehearse
  6. Current state (e.g. "dry-run Round 1 posed, answers pending") — so the coach resumes instead of restarting
  7. Open threads checklist
- State the recipient's style directive ("candidate wants grill-me Socratic pressure, not lectures").
- Same-project persona handoffs stay as meeting minutes (07_pm/072_MM convention, MTG/DEC/ACT ids); cross-profile notes carry the trail as prose + links instead of ids the other profile can't resolve.

## 4. Dry-run interview structure (PO plays interviewer)

- Rounds escalate by evaluation criterion: (1) opening walkthrough, (2) correctness under concurrency, (3) performance numbers, (4) trade-off pressure ("why pay the Redis tax?"), (5) edge cases.
- Score against the challenge's stated criteria (feasibility/performance/correctness/practicality/creativity).
- Ask 2–3 questions per round, answer-in-your-own-words rule, then critique with the follow-up a real interviewer would use.
- Push hardest on the *weakest* defense — for this challenge: "why two databases?", "prove no duplicates", "what if the reaper dies".
