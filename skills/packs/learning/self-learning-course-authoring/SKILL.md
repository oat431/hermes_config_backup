---
name: self-learning-course-authoring
description: "Use when one person wants a course or study plan for a topic, or reports a finished lesson. Interview first, full syllabus next, then one tested lesson at a time as the learner gets there."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [course, self-learning, study-plan, project-based]
    related_skills: [grill-me, educational-content-authoring, exercise-authoring, curriculum-vault-authoring]
---

# Self-Learning Course Authoring

A project-based course for one learner: a map, a syllabus with every lesson, checked resources, and lessons written when the learner reaches them. School curricula belong to `curriculum-vault-authoring`.

## Where and what

Default place: `VAULTS_ROOT/interview-preparation/self-learning/<topic>/`. Confirm it.

| File | Holds |
|---|---|
| `00_Course_Map.md` | Goal, rules, phases and progress, the final project, open questions |
| `01_Syllabus.md` | All lessons: number, focus, resources, time, checkbox. Practice list and checkpoints |
| `02_Resources.md` | Checked links: the main source, optional ones, orientation maps |
| `phase-N-<name>/NN_Title.md` | Lessons, numbered through all phases. Template: `templates/lesson.md` |

## 1. Facts, then questions

Look first: the target folder, notes on the topic in all vaults, and what is installed. A checklist that already exists often shows the real goal.

Then interview with `grill-me`, recommendation first:

- **Round 1:** goal, hours per week, main source, all lessons now or one at a time (default), where to practise.
- **Round 2:** a taste of the result early, interview questions yes or no, the final project, what is out of scope.

Show the decisions, the phases, the folder tree and what is left out. **Write files only after a yes.**

## 2. Design that worked

- **Order:** foundations take about half, then intermediate, then the real stack, then polish.
- **A taste early:** right after setup the learner runs something like the final result. Understanding comes later.
- **One final project,** from nothing to serious, introduced after the foundations.
- **Practice:** one or two platform problems a week on the current topic. Check that the platform supports the language.
- **Depth after the practical part.** Then one interview question, answered aloud in a minute. For a hobby course: something to show others instead.
- **Honest time:** hours of content are not hours per week times weeks. Give the total, the likely drift, and re-estimate at each checkpoint.

## 3. Write today's part

The three root files and the setup lesson, so the learner can start the same day. The setup lesson names the usual traps: a new terminal after installing, big downloads, editor prompts. Its "Done When" checks a result, not just a version number: a tool can be installed and still not be initialised.

## 4. One lesson at a time

1. The learner reports: done, output, what was hard.
2. **Check the real thing.** Run their code, call their service. Not my own lesson file.
3. Write the next lesson, shaped by what was hard.
4. Tick the syllabus and turn its line into a link.

At the end of a phase: repeat what was shaky, collect the interview answers, re-estimate.

## Before anything is published

- **Every link was opened.** Pages about courses and challenges disappear often.
- **Setup steps come from the current official page,** never from memory. On Windows, `winget search <name>` gives the exact package id.
- **Code was built and run here,** and the lesson shows that output with its date. Versions are the ones the package manager chose.
- **Resources are alive:** last change, not archived.
- A book or official course can be the main source. A roadmap site is a map, not a course.

## Mistakes seen before

- Links to lessons that do not exist yet. Until release, the line is plain text.
- All lessons written on day one, and wrong by week three.
- A project path guessed and written into five files. Wait for the learner's choice.
- "The user said it works" taken as a check.
