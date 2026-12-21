# Prioritization methods

## Value against effort

| | Low effort | High effort |
|---|---|---|
| **High value** | Do first | Plan it, or find the small version |
| **Low value** | Fill a gap, or skip | Say no |

Good for one person and a short list. Weakness: "value" hides who gets it. Write that down.

## MoSCoW

For one release with a fixed end.

| Group | Test |
|---|---|
| Must | Without it the release is pointless, illegal or unsafe |
| Should | Painful to miss, but there is a way around |
| Could | Nice, first to be dropped |
| Won't, this time | Agreed and written down |

Keep the musts to about 60% of the available time. The rest is what absorbs surprises. If everything is a must, the release date is a guess.

## RICE

`score = reach × impact × confidence ÷ effort`

| Input | Scale |
|---|---|
| Reach | People per period, the same period for all items |
| Impact | 3 massive, 2 high, 1 medium, 0.5 low, 0.25 minimal |
| Confidence | 100% measured, 80% some evidence, 50% mostly a guess |
| Effort | Person-weeks or person-months, from the builder |

Example: 400 people a month × 2 × 80% ÷ 4 weeks = 160. Against 1,000 × 0.5 × 50% ÷ 2 = 125. The second reaches more people and still loses, because it matters less and we know less.

Below 50% confidence, don't score. Go and find out.

## Cost of delay

What does each week of waiting cost, in money, users or risk? Divide by how long the work takes, and do the highest first. This is the idea behind WSJF. It suits work with a real clock: a season, a contract, a certificate that expires.

## Kano

| Kind | If present | If missing |
|---|---|---|
| Basic | Nobody notices | Angry |
| Performance | More is better | Less is worse |
| Delighter | Pleased | Nobody minds |

Basics first, always. Ask each user two questions: how would you feel if it had this, and how if it didn't? Delighters turn into basics with time.

## Which one lies in which way

| Method | Typical abuse |
|---|---|
| Value and effort | Everything lands in "high value" |
| MoSCoW | 90% musts |
| RICE | Reach copied from the whole market |
| Cost of delay | Invented money |
| Kano | Polling fans only |
