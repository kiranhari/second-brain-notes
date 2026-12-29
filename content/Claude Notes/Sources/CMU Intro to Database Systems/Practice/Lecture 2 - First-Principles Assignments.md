---
title: "Lecture 2 - First-Principles Assignments"
tags: [first-principles, cmu-db, lecture2]
---

# Lecture 2 — First-Principles Assignments

Companion to the [[Lecture 2 - Modern SQL#First-principles breakdown|First-principles breakdown]] section of the lecture note. Answers: [[Lecture 2 - First-Principles Assignments - Answers]].

1. **Decompose the claim**: "GROUP BY and PARTITION BY (window functions) do fundamentally the same thing." Break this claim down to its ground truths about row collapsing vs. row preservation, and state precisely where the claim is true and where it breaks.

2. **Trace a failure to its root cause**: the lecture shows MySQL's naive date subtraction returning 726 instead of 238. Without looking back at the lecture note, reconstruct *why* this specific wrong number appears, starting only from the ground truth that MySQL cast each date into an integer by digit concatenation.

3. **Boundary conditions**: Pavlo claims "the SQL standard will say one thing, but nobody's actually going to implement it exactly." Identify the narrowest, most defensible version of this claim (what *does* reliably port across vendors?) and the broadest, most dangerous overgeneralization of it (what should you never assume ports?).

4. **Rebuild from ground truth**: starting only from the fact that SQL's relational model is declarative (you specify *what*, not *how*), derive why `LATERAL` joins are a genuine exception to that declarative ideal, rather than just "another join type."

5. **Empirical vs. narrative**: Drew Banin frames dbt as solving a "giant mess" of five named failure modes. For each of the five (no lineage, no documentation, no deployment process, no QA, duplicated business logic), identify whether the lecture gives you direct empirical evidence (a concrete example) or just an assertion you're asked to take on faith.

## Practice
- Exercises: [[Lecture 2 - Exercises]]
- Quiz: [[Lecture 2 - Quiz]]
- Back to lecture note: [[Lecture 2 - Modern SQL]]
