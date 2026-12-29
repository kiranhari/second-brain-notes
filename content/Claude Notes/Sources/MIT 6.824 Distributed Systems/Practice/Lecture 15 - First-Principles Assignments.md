---
title: "Lecture 15 — First-Principles Assignments"
tags: [practice, mit-6824, lecture15, first-principles]
---

# Lecture 15 — First-Principles Assignments

Derive and defend, don't just recall. No answers here — see [[Lecture 15 - First-Principles Assignments - Answers]]. Mirrors the note's own first-principles breakdown in [[Lecture 15 - Big Data Spark]].

### Assignment 1 — Recompute vs. replicate
1. Restate, in one jargon-free sentence, Spark's claim that "recomputing a lost partition from lineage is a cheaper fault-tolerance strategy than replicating all intermediate data."
2. Name one assumption this claim depends on.
3. Argue concretely what would happen to this claim's truth if that assumption were false.
4. Identify the ground truths (the more basic facts about computation/storage/networking) that would have to hold for the claim to be true in general.
5. Find one realistic situation (not already discussed in the note) where this claim would stop holding or would backfire.

### Assignment 2 — Immutability and determinism
1. Restate, in one sentence with no Spark jargon, why RDDs must be immutable and transformations deterministic.
2. Name one assumption this requirement depends on.
3. What would go wrong, concretely, if a single transformation in a long lineage graph were allowed to consult an external mutable source (e.g., a live database row) as part of its computation?
4. Rebuild the argument for immutability/determinism from first principles, without using the words "RDD," "lineage," or "Spark."
5. Find the boundary: describe one class of real computations where this constraint would make Spark fundamentally unsuitable, no matter how it's tuned.

### Assignment 3 — Narrow vs. wide as a fundamental distinction
1. State plainly what separates a narrow transformation from a wide one, without referencing any specific Spark API call.
2. Name an assumption that must hold for a transformation to be classified as narrow.
3. What ground truth about networks and data placement makes a wide transformation inherently more expensive than a narrow one, regardless of implementation cleverness?
4. Rebuild, from those ground truths, why a long lineage graph consisting entirely of narrow transformations can always be fused into one streaming pass per worker, while a wide transformation can never be fused away.
5. Find a boundary case: is there a transformation that looks like it should need a shuffle, but — under specific circumstances — doesn't? (The note mentions one concrete example from the lecture.)

### Assignment 4 — Lazy evaluation and optimization
1. State plainly the claim: "building the entire computation graph before running any of it lets Spark find optimizations it couldn't otherwise find."
2. Name one assumption underlying this claim (something about what kind of program structure Spark is looking at).
3. What's the ground truth about information availability that explains why an eagerly-executing system (one that runs each step as soon as it's declared) could not find the same optimizations?
4. Rebuild the claim in plain language, independent of "lineage graph" terminology.
5. Find a boundary: describe a hypothetical program shape where lazy evaluation would provide little or no optimization benefit over eager execution.
