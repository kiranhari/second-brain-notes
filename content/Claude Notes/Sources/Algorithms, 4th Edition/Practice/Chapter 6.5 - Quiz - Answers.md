---
title: "Chapter 6.5 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 6.5 — Quiz — Answers
Questions: [[Chapter 6.5 - Quiz]]

## Medium
**M1. B.** A reduction means an algorithm for B can be reused, via transforming inputs/outputs, to solve A — exactly the book's three-step recipe. (A) overstates the relationship (running times need not match). (C)/(D) misstate the direction and nature of reduction entirely.

**M2. B.** The book explicitly states the three defining properties: useful in its own right, efficient algorithms exist, and many problems reduce to it. (A), (C), (D) are not the book's stated criteria.

**M3. B.** Maslow's hammer, as the book uses it, warns against over-applying one familiar model to every problem, potentially missing a better-fitting algorithm or model. (A) invents an unrelated problem. (C)/(D) are nonsensical distractors.

## Hard
**H1. B.** Uniform capacity 1 forces every vertex to carry at most one unit of flow total, which is exactly the constraint "matched at most once" that defines a valid matching. (A) understates the deliberate design choice. (C)/(D) invent unrelated rules.

**H2. B.** Sorting (the reduction's target) does more work than strictly necessary for finding just the median — it fully orders everything, costing linearithmic time, versus a direct linear-time algorithm (like quickselect) that only needs to find the middle value. (A) overstates this as a universal rule. (C) is false — efficient direct algorithms for median-finding do exist. (D) directly contradicts what the book says.

**H3. B.** The integrality property is exactly what justifies interpreting the maxflow's numeric result as a legitimate matching — without it, a maxflow solution could in principle contain fractional flow values that don't correspond to any real all-or-nothing match. (A) is false — it's central to the reduction's validity. (C) is false — the reduction doesn't guarantee a perfect matching, only a maximum one (which may leave some students or companies unmatched). (D) is false — the integrality property isn't restricted to undirected networks.

## Very Hard
**V1. B.** Since Proposition K specifically proves shortest paths and maxflow reduce to LP, and reduction is transitive, everything that already reduces to shortest paths (Proposition I's list) or to maxflow (Proposition J's list) also reduces to LP. Proposition H's list (reducing to sorting) is not automatically covered, since the chapter does not establish that sorting itself reduces to LP. (A) understates transitivity's real implication here. (C) overstates it by incorrectly including Proposition H's list. (D) misunderstands the direction of reduction — it does not run backward.

**V2. B.** Introducing a concrete problem that resists LP's reach is a deliberate narrative hinge: it motivates asking whether some even-more-general efficiently-solvable model exists, which is precisely the question that leads into the P-vs-NP discussion in [[Chapter 6.6 - Intractability]]. (A) misses this deliberate structural role. (C) is false — load balancing is not claimed to reduce to sorting. (D) is a non sequitur; failing to reduce one problem to LP says nothing about P vs. NP directly.
