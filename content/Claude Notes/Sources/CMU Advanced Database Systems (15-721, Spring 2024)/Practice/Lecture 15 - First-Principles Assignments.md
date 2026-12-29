---
title: "Lecture 15 - First-Principles Assignments"
tags: [first-principles, database-systems, query-optimization, course-notes]
---

# Lecture 15 — First-Principles Assignments

Answers: [[Lecture 15 - First-Principles Assignments - Answers]].

## Assignment 1 — Derive the cost-vs-flexibility tradeoff from scratch

Without referring back to the lecture note, reconstruct from first principles why a database system might need *multiple* different AQO techniques (rather than just always using "the best one"). Start from the single premise that pre-execution cardinality estimates can be wrong, and work out: (a) what the cheapest possible corrective action would look like, (b) what the most flexible possible corrective action would look like, and (c) why these two extremes cannot both be cheap and flexible at the same time. Use your own reasoning, not recalled lecture content, to arrive at something resembling the lecture's three-category structure.

## Assignment 2 — Design a minimal reversion mechanism for a system you know

Pick a real or toy database-like system you have actually used or built (even something as simple as a script that repeatedly runs the same parameterized query, or an ORM with query caching). Design, on paper, the minimal data structure and decision rule needed to add reversion-based plan correction to it, assuming it currently has no such capability. Be concrete: what exactly gets recorded, when, and what triggers a revert? Identify one real risk your design introduces (e.g., stale history, a plan that was good on old data but not new data) that the lecture's own description does not explicitly address.

## Assignment 3 — Build the undecidability argument for sub-plan equivalence

The lecture states that determining whether two arbitrary logical sub-plans are equivalent is undecidable, but doesn't walk through why. Attempt your own first-principles sketch: consider what it would mean for a general "are these two relational-algebra expressions always equivalent over all possible database instances" checker to exist, and connect this to a known undecidable or extremely hard problem you're aware of (it doesn't have to be a perfect formal proof — the goal is to reconstruct the intuition for *why* this kind of general equivalence-checking is fundamentally different from, say, checking whether two sorted lists contain the same elements).

## Assignment 4 — Apply the star-schema boundary condition to a non-star case

Quickstep's look-ahead technique only works for star schemas. Pick (or invent) a snowflake schema or an arbitrary acyclic join graph with at least four tables where dimension tables are *not* independent of each other (e.g., one dimension table's selectivity depends on which other dimension table has already been joined). Explain, from first principles, exactly where naively applying Quickstep's "build Bloom filters, sample selectivity, reorder" logic would give a misleading reordering decision in your example, and propose (even informally) what additional information the system would need to make a correct decision in that case.
