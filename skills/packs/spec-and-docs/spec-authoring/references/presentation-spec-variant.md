# Presentation spec: the code is done, the talk is next

A development spec answers "what are we going to build". Here it is built. Forcing it into the kit makes hundreds of lines nobody needs. Say so, propose this set, and get a yes first. The slides themselves belong to `selfhood`.

## Four files, one flat folder

| File | Holds | Slides |
|---|---|---|
| `000_presentation_outline.md` | The master script: about 10 slides, 12 minutes. Per slide: talking points (spoken), evidence (on screen), visual, timing | All |
| `001_architecture_deep_dive.md` | One diagram, then component by component with code and test references | The big diagram |
| `002_key_decisions_and_evidence.md` | The three decisions that matter, each as a 90 to 120 second answer with proof | The core argument |
| `003_risks_and_next_steps.md` | Risks, hardening, "with another week", and the link to their product | Honesty and ambition |

## Steps

1. Inventory: source, tests, decision log, notes about the company.
2. Say how well the templates fit, honestly. Borrow the useful pieces: a diagram, a decision table, risk wording.
3. Arc: problem → approach → architecture → decisions → demo → risks → why this matters to *them*.
4. Every claim points at code or a test result.

## Don't

- Skip the slide that connects the work to the audience's product.
- Write stories, schemas or API specs for finished code.
- Oversell a proof of concept, read the decision log aloud, or get defensive about what was left out.
