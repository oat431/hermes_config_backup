# Question bank

What each part of the kit's requirement documents needs, and the question that gets it. Turn each into three or four choices that fit the project.

## `B1-Product-Brief` (owner: `manager`)

| Section | Ask |
|---|---|
| Problem | "What is the single biggest problem this solves? What do you do today instead?" |
| Users | "Who uses it: only you, friends, a client, the public, or is it a portfolio piece?" |
| Goals and measures | "It's three months later and it worked. What is different, and how would we see it?" |
| Scope | "What's the smallest version worth using?" (bare minimum, moderate, everything) |
| Constraints | "Deadline or hobby pace? Budget? Must it run on something you already have?" |
| Risks | "What is most likely to stop this: time, a skill to learn, someone else's API?" |

## `SRS-00-Overview`

| Section | Ask |
|---|---|
| Feature index | "Walk me through a normal day with it. What do you do first?" Each verb is a candidate feature |
| Glossary | "You said 'member' and 'subscriber'. Same thing?" |
| Non-functional baseline | "How slow is too slow? Can it be down overnight? Who must never see this data?" |
| Definition of done | "What has to be true before you'd call any story finished?" |

## `SRS-NN` (one feature)

| Section | Ask |
|---|---|
| Needs | "What are you trying to get done when you reach for this?" |
| Stories | "What exactly should it do? Take me through it step by step." |
| Acceptance criteria | "What does right look like? What if it's empty? What if it fails halfway? Done twice?" |
| Business rules | "Who is allowed to? Is there a limit? Which rule wins when two apply?" |
| Non-functional | "Does this one need to be faster, safer or more private than the rest?" |
| Assumptions | "What are we taking for granted here? What if that's wrong?" |

## Data model, in user words

Bring this to the architect as input, not as a schema.

- "Can this be worked out from something else we keep?" If so, it isn't a separate field.
- "Is it one of a fixed list, or free text? Will the list grow?"
- "Do we need its history, or only the current value?"

## Question shapes that work

- **Choice:** "For [part], do you have a preference, or should I recommend from your constraints?"
- **Scope:** "Minimum set for the first release: [bare] · [moderate] · [everything]?"
- **Behaviour:** "When [event], what should happen: [A] · [B] · [ask the user]?"

## Stakeholders (T4 and up, or a client project)

List people **and** AI agents that read or build from the documents. For each: what they want, what worries them, what makes them say yes. Then: "Where do two of them want opposite things?" That conflict is a decision to make now.
