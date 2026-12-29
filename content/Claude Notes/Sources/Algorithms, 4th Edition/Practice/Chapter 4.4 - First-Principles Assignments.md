---
title: "Chapter 4.4 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 4.4 — First-Principles Assignments
Unit note: [[Chapter 4.4 - Shortest Paths]] · Answers: [[Chapter 4.4 - First-Principles Assignments - Answers]]

**1. The generic shortest-paths algorithm's order-independence.**
Restate, in one sentence with no jargon, why it doesn't matter what order you relax edges in, as long as you keep going until none is eligible. Name the one assumption (about reachable negative cycles) this entire argument depends on. Identify the ground truth about distTo[] values (what kind of quantity they always represent, even mid-computation) that makes the "it can only decrease finitely many times" argument work. Rebuild the proof in your own words from that ground truth. Find the exact point in the proof where a reachable negative cycle would break the "finitely many times" claim, and explain concretely why.

**2. Why topological order beats greedy-by-distance for DAGs.**
Restate, without naming either algorithm, the one structural guarantee topological order gives you that greedy-by-distance (Dijkstra's) does not. Name the assumption about digraph structure (acyclicity) this guarantee depends on. Identify the ground truth about what "finalized, never changes again" actually requires in each of the two approaches — in other words, what has to be true for a value to be safely treated as permanent. Rebuild, in your own words, why topological order's guarantee is purely structural (about edge direction) while Dijkstra's guarantee is purely numerical (about weight sign) — and why that difference is exactly why one tolerates negative weights and the other doesn't. Find the boundary: describe what would have to change about a DAG's edges for Dijkstra's numerical guarantee to also hold despite negative weights being present.

**3. Why the arbitrage problem reduces to negative-cycle detection.**
Restate, in plain language with no logarithms mentioned, why "can you convert currency s back to itself and end up with MORE than you started with" is the same shape of question as "is there a cycle whose edges multiply to something greater than 1." Name the assumption about the completeness of the conversion table (which pairs of currencies can convert directly) that the simple complete-graph version of this reduction depends on. Identify the ground truth about logarithms (the one algebraic property) that makes a multiplicative path-weight problem convertible into an additive one. Rebuild, in your own words, the full chain of transformations: from "rate product > 1 is profitable" to "log of rate product > 0" to "negative log sum < 0" to "this is a negative-weight cycle in the transformed digraph." Find the boundary: describe one situation (hinted at in the book's own text) where this reduction's simple complete-graph assumption would need to be relaxed, and what tool (from earlier in the book) would be needed to handle the resulting case.
