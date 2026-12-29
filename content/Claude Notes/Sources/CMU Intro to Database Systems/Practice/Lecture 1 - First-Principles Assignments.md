---
title: "Lecture 1 — First-Principles Assignments"
tags: [course-notes, databases, first-principles]
---

# Lecture 1 — First-Principles Assignments

No model answers here — see [[Lecture 1 - First-Principles Assignments - Answers]]. For each assignment: restate the claim plainly, name an assumption it depends on, identify the ground truths involved, rebuild the argument from those ground truths, and find the boundary condition where the claim stops holding.

1. **Claim**: "The relational model's declarative interface (saying what you want, not how to get it) is strictly better than a procedural/navigational interface."
   Restate the claim, name the assumption it's silently relying on, identify what has to be true for that assumption to hold, rebuild the argument step by step, and find a scenario where the claim's advantage disappears or reverses.

2. **Claim**: "You should always introduce a synthetic/surrogate primary key instead of a natural key."
   Restate the claim, name the assumption, identify the ground truth about real-world identifiers that motivates it, rebuild the argument, and find a boundary case where a natural key is actually the better choice.

3. **Claim**: "A relation is just an unordered set of tuples, so there's no such thing as 'the first row' of a table."
   Restate the claim, name the assumption, identify the ground truth in the relational model's original definition that supports it, rebuild the argument, and find the boundary where real SQL systems quietly violate this claim in practice.

4. **Claim**: "Query execution order shouldn't matter to the programmer, because the system will always find the optimal plan."
   Restate the claim, name the assumption, identify the ground truth about what an optimizer actually does (and doesn't guarantee), rebuild the argument, and find the boundary where this claim breaks down in real systems.

5. **Claim**: "Because nearly every database system students can name is relational, the relational model is objectively the correct way to model data for any application."
   Restate the claim, name the assumption, identify the ground truth (or lack of one) behind "objectively correct," rebuild a more defensible version of the argument, and find the boundary case (a data shape or workload) where the relational model is a poor fit.
