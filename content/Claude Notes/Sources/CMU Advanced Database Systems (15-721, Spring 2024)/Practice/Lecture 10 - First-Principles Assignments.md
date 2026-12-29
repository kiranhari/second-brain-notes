---
tags: [practice, first-principles, cmu-adb, lecture10]
---

# Lecture 10 — First-Principles Assignments

Related note: [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]] (see "First-principles breakdown" section for Claude's own analysis — do your own derivation below before checking that section or the answers file).

For each assignment: (1) restate the claim in one jargon-free sentence, (2) name one assumption it depends on and argue what breaks if that assumption is false, (3) identify the ground truths the claim actually rests on, (4) rebuild the argument in your own words from those ground truths, (5) find one realistic boundary case where the claim stops holding or backfires.

## Assignment 1 — "Worst-case optimal joins are asymptotically better than binary joins for blow-up-prone queries"

Interrogate the central claim of this lecture: that a multi-way/worst-case-optimal join algorithm is asymptotically better than any binary join plan on queries whose intermediate results would otherwise balloon (cyclic/graph-pattern queries like the triangle query used throughout).

## Assignment 2 — "Comparing attributes instead of whole tuples avoids wasted work"

Interrogate the claim underlying the entire multi-way join reframe (§1-2): that grabbing a single attribute at a time for comparison, across all tables at once, avoids the wasted computation a binary join pays for.

## Assignment 3 — "Hashing attribute values instead of storing them is a safe optimization"

Interrogate Umbra's hash-trie design choice (§7): that replacing raw attribute values with 64-bit hashes in the trie is safe and effective, because collisions are rare enough to handle with a final tuple-level check.

## Assignment 4 — "Lazy materialization is worth its probe-time cost"

Interrogate the lazy-expansion claim (§10): that deferring trie-level construction until a traversal actually needs it is a net win, despite adding some overhead at probe time (checking the expansion bit, potentially allocating mid-traversal) that a fully pre-built trie wouldn't pay.

## Assignment 5 — "A system needs both binary and multi-way joins, chosen per query"

Interrogate the lecture's closing practical claim (§11): that no single join-algorithm choice is correct for all queries, and a real system must support both binary and worst-case-optimal joins with an optimizer deciding per-join which to use.
