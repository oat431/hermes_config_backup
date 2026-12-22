---
name: exercise-authoring
description: "Use when existing notes need practice: guided exercises with test cases, or a graded list of coding problems. Works from what each note teaches and never gives the solution away."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [education, exercises, algorithms, practice]
    related_skills: [educational-content-authoring, self-learning-course-authoring]
---

# Exercise Authoring

Add practice to notes that exist. The learner builds the thing the note explains. The examples are for algorithms and data structures; the method fits any technical topic.

## 1. Read the notes

List the files, leave out overviews, and read each note you will extend: what it teaches, its code, its language. Exercises use the same programming language and naming. Agree which notes, and whether the exercises go into the note or into a separate file.

## 2. Three or four exercises per note

````markdown
### Exercise N: <pattern>, <task>

<What to build, in one or two sentences.>

```java
public int firstBadVersion(int n) {
    // TODO: which half can be thrown away, and why?
}
```

**Check:** input X gives Y; the empty case gives Z.
**Hint:** <a direction, not the answer>
````

- Each one practises something from **this** note. Not a copy of the note's own code.
- From the simplest use to a mix of two ideas.
- Comments guide the thinking; they do not contain the solution.
- **Solve every exercise myself first and run it.** The expected values come from that run. The solution stays out of the note; offer it when asked.

**Theory-heavy notes** mix three kinds: build it, trace it by hand with a table to fill in, and prove or explain it. Patterns: `references/theory-exercises.md`.

## 3. Six to ten problems to solve

| # | Problem | Difficulty | What it practises |
|---|---|:-:|---|

- Two to four easy, three to five medium, at most two hard.
- Each maps to a technique in the note. A problem that fits several notes goes to the best one.
- Two or three lines on the order, and a rough time per level.
- Starting list by topic: `references/leetcode-by-topic.md`. **Link by the problem's address, and open it.** Problems move and some need a paid account.
- Link to the problem. Do not copy its text.

## 4. Add and check

Append after the last section, one note first as a sample, then the rest. In a note that covers several chapters, say which chapter each exercise belongs to.

- [ ] Only the planned notes changed, and nothing above the new sections
- [ ] Every expected value came from a run
- [ ] Links open; numbers and names match
- [ ] No hint or comment gives the answer
