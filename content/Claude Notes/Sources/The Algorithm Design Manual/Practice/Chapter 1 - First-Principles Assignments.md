---
title: "Chapter 1 — First-Principles Assignments"
tags: [book-notes, algorithm-design-manual, first-principles]
---

# Chapter 1 — First-Principles Assignments
Unit note: [[Chapter 1 - Introduction to Algorithm Design]] · Answers: [[Chapter 1 - First-Principles Assignments - Answers]]

These assignments ask you to derive and defend the chapter's core claims yourself, the same way the note's "First-principles breakdown" section did — not just restate what the book says.

**1. "Obviously sensible" greedy rules can be unconditionally wrong.**
Restate in one jargon-free sentence why a rule that always makes the locally best-looking choice can still fail to produce the best overall answer. Then name one assumption this failure mode depends on (something that has to be true about the problem structure for a bad local choice to be able to "lock in" a worse global outcome). Argue concretely what would have to be different about a problem for *every* greedy rule to actually work regardless of order. Identify the ground truth (a basic structural fact about how choices interact) that the whole argument ultimately rests on. Finally, find one realistic situation (outside algorithms) where "always take the best option available right now" demonstrably backfires for the same underlying reason.

**2. Recursion is mathematical induction.**
Restate, without using the word "recursion" or "induction," what it actually means for a big problem to be "the same shape" as a smaller version of itself. Name one assumption a programmer might wrongly make when trying to prove a recursive function correct (hint: think about what size case the recursive call actually lands on). Identify the ground truth about how the `Increment` function's recursive call behaves that makes the naive hypothesis fail. Rebuild, in your own words, why strengthening the hypothesis to "true for all y ≤ n-1" fixes the proof without weakening anything. Find a boundary case (a different recursive function) where even the strengthened "for all smaller cases" hypothesis would still need extra care to use correctly.

**3. Counter-examples, not confidence, establish incorrectness.**
Restate the book's claim that "no rational person will ever leap to the defense of an algorithm after a counter-example has been identified." Name one assumption this claim depends on for it to be actually persuasive (hint: think about what properties the counter-example itself needs to have). Identify the ground truth about mathematical/logical argument (not specific to algorithms) that makes a single verified counter-example sufficient to disprove a universal claim, no matter how many cases the claim got right before. Rebuild why "it worked on my test case" is categorically weaker evidence than "I searched for a counter-example and couldn't find one." Find a realistic boundary case where even a failed, thorough counter-example search still wouldn't amount to a proof of correctness.

**4. Modeling trades specificity for reusable leverage, but can silently misrepresent the real problem.**
Restate, without jargon, what it means to "model" a real-world problem as one of the book's 7 combinatorial objects. Name one assumption this practice depends on (something that must hold about your real problem for the borrowed object's known algorithms to actually apply correctly). Identify the ground truth the Psychic Modeling war story exposes about the gap between "a model that superficially looks like the real requirement" and "a model that actually encodes the real requirement." Rebuild, using that ground truth, why the team's first set-cover model produced correct output for a *different*, over-constrained problem rather than for the real one. Find the boundary condition — stated precisely — that determines whether a quick hand-worked sanity check (like the one the client provided) is enough to catch this kind of modeling error, versus situations where it wouldn't be.
