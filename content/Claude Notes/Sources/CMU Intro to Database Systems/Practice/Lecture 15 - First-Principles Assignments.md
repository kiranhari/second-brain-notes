# Lecture 15 — First-Principles Assignments

Related note: [[Lecture 15 - Database Query Optimizers Part 1]] (see "First-principles breakdown") · Answers: [[Lecture 15 - First-Principles Assignments - Answers]]

For each assignment: (1) restate the claim with no jargon, (2) name one assumption it depends on and what breaks if it's false, (3) identify the ground truths required for the claim to hold, (4) rebuild the argument in your own words, (5) find one realistic boundary condition where it stops working.

### Assignment 1 — Relational algebra guarantees rule-based safety
**Claim**: "A rule-based transformation (predicate pushdown, cross-join elimination, constant folding) never needs a cost model because relational algebra guarantees it's always correct and never worse."

### Assignment 2 — Join ordering is irreducibly a cost problem
**Claim**: "No fixed rule can ever reliably decide the best join order across all possible queries and data distributions — only a cost model, fed by real statistics, can."

### Assignment 3 — Rule-count vs. wall-clock stopping criteria
**Claim**: "Counting the number of transformation rules applied, rather than measuring elapsed wall-clock time, is what makes a cost-based search's output deterministic."

### Assignment 4 — SARGability is necessary but not sufficient
**Claim**: "An index being SARGable for a predicate is necessary for the optimizer to even consider using it, but it is never sufficient on its own to guarantee the optimizer will choose it."

### Assignment 5 — Left-deep-tree pruning trades optimality for tractability
**Claim**: "Restricting the search to left-deep join trees only can cause an optimizer to miss the truly optimal plan, in exchange for a tractable search space."
