---
name: ux-feature-design
description: "Use when designing or reviewing how a feature is used: journey, flow, wireframe, screens, states, usability."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [ux, wireframe, user-flow, states, accessibility, usability, heuristics]
    related_skills: [figcraft-design-system, branding-ci, requirements-elicitation]
---

# UX Feature Design

From a feature's requirements to screens `worker` can build without asking. The document is `UX-NN` (same number as its SRS); the pictures are frames in the design file. Drawing them is `figcraft-design-system`.

## 1. Start from the stories

Read `SRS-NN` and `B1`, then `UX-00` if it exists. **Every screen traces to a story.** A screen without one is either an invented requirement or a missing story: ask the business-analyst hat. A feature without stories isn't ready for screens.

## 2. Flow before screens

1. **Journey:** the stages, what the person does, where it hurts, what the design does about it.
2. **Flow:** a Mermaid `flowchart` from entry to done, with the error and cancel paths.
3. **Agree on the flow first.** Changing an arrow is free. Changing eight screens isn't.

Ask at each step: what does the user want here, how do they know what to do, and how do they know it worked?

## 3. Wireframes

Rough, fast, in greyscale: structure and order, no decoration. Two different ideas beat one polished one. In a design file, or as a layout table with notes; no ASCII boxes.

Never skip this step because the project is small. It is what stops a developer from inventing the interface.

## 4. Screens and every state

| State | Must say |
|---|---|
| Loading | Something is happening; keep the layout still (skeleton over spinner past 400 ms) |
| Empty | Why it is empty, and the one action that fills it |
| Error | What happened, in plain words, and how to recover. Keep what was typed |
| Default, success | The normal view, and proof that the action worked |
| No permission | What is missing and who can give it |

Also check: one item, a thousand items, very long Thai and English text, a slow connection, being offline.

For each screen write: data shown and where it comes from, actions and results, validation with the exact message. Design for the smallest screen first.

## 5. Check it myself

**Usability** (Nielsen's ten). Go through them one at a time, and note a finding or "fine":

1. The system shows its status
2. It speaks the user's language
3. Undo, cancel and back exist
4. Same thing, same look, same word
5. Mistakes are prevented, not only reported
6. Recognize, don't remember
7. Shortcuts for frequent users
8. Nothing on the screen without a job
9. Errors help people recover
10. Help is there when it is needed

**Accessibility:** WCAG 2.2 AA, from the first wireframe. The short list is in the card `accessibility-baseline`.

**Perception and effort:** main actions big and close, dangerous ones apart, few choices at once, related things together. Card: `ux-laws`.

## 6. Test with a person

A prototype of the main path and three to five people find most of the big problems. Give a task ("add a member"), not instructions. Watch, don't help. Record who, what they tried, and what you changed.

Nobody available? Say so in `UX-NN` §5: "not tested with users". My own check doesn't count as a test.

## 7. Hand over

Ready for build means the frame **and** its row in `UX-NN` §3 both say `ready`. `worker` gets: flow, screens with every state, tokens and component names, sizes and spacing, behaviour at each width, messages word for word, assets with their paths, and what is still open.

## 8. After it is built

Compare the real thing with the frames, state by state. Report each difference with its effect on the user: "the error disappears before it can be read", not "wrong". Sometimes the build is better; then update the design.

## Pitfalls

- Pretty screens for the happy path only. Empty and error are where users get lost.
- Placeholder text as the only label. It vanishes when typing starts.
- Meaning carried by colour alone.
- A new button style for one screen.
- Copying a big product's pattern without its reason or its scale.
- Pictures pasted into the UX document. They go stale; link to frames.
