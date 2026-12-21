# Success measures

Decide first **what you'd do differently** depending on the number. If the answer is "nothing", don't measure it.

## Four roles

| Role | Answers | Example for a link shortener |
|---|---|---|
| Outcome (one) | Did it change what we wanted? | Links made per active week |
| Leading | Is it heading there? Visible early | New user makes a link on day one |
| Diagnostic | Why did it move? | Where people leave the form |
| Guardrail | What must not get worse? | Redirect time, error rate |

Write each as: **measure, value today, target, by when, where the number comes from.** No value today? Measuring it is the first task.

**Where do people get stuck?** Follow the steps in order and count who drops out at each one (a funnel). **Does it last?** Compare groups by the week they started (cohorts), not everyone at once.

**Can the number be trusted?** One definition, written down. Check that every event is recorded once, and that test accounts and bots are out.

## For a hobby or homelab project

Real, small numbers beat borrowed ones:

- I used it myself in four of the last six weeks.
- It replaced the spreadsheet completely.
- I can explain and rebuild the sign-in part without notes.

## Traps

| Trap | Looks like | Do instead |
|---|---|---|
| Vanity | Total sign-ups, page views, stars | People who came back and did the main thing |
| Survivors only | Asking current users why they like it | Ask those who left |
| Mixed groups (Simpson's paradox) | Better overall, worse in every group | Look at each group before the total |
| Cherry-picking | "Up 40% since Tuesday" | Fix the period before looking |
| Looking until it's significant | Checking an experiment daily, stopping when it wins | Fix size and end date first |
| Correlation as cause | Users of X stay longer, so push X | Treat it as a question; test it |
| Target becomes the goal | Tickets closed faster, problems unsolved | Pair it with a guardrail |

## Experiments

Only with enough users to tell a result from chance. Below a few hundred per group, five conversations teach more.

State it in one line before starting: *we believe [change] for [group] will move [measure] from [a] to [b] by [date]; we stop early if [guardrail] passes [limit].* Afterwards act on it, including when it lost.

## Privacy

Count events, not people, when that answers the question. Anything that can identify someone goes past `auditor` first.
