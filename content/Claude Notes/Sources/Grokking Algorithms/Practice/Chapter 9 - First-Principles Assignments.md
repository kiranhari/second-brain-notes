---
title: "Chapter 9 - First-Principles Assignments"
tags: [book-notes, algorithms, practice, first-principles]
---

# Chapter 9 — First-Principles Assignments

Derive and defend the chapter's core claims yourself, mirroring the note's own first-principles breakdown. No answers here — see [[Chapter 9 - First-Principles Assignments - Answers]].

### Assignment 1 — The key invariant: "the cheapest unprocessed node can never get cheaper"
1. Restate, in one jargon-free sentence, the claim that once Dijkstra's algorithm finds the cheapest remaining node, that node's cost is final.
2. Name the one assumption this claim depends on.
3. Argue what would happen to the claim if that assumption were false.
4. Identify the ground truths (more basic facts about how costs accumulate along a path) that must hold for the claim to be true at all.
5. Find one realistic situation outside the book's examples where this assumption could silently fail.

### Assignment 2 — "Dijkstra's algorithm is greedy, not exhaustive"
1. Restate this claim plainly, without using the word "greedy."
2. Name an assumption implicit in trusting a decision made early (processing a node) without ever revisiting it.
3. What ground truth about non-negative edge weights makes "never revisit" a safe strategy rather than a risky shortcut?
4. Rebuild the argument for why Bellman–Ford has to give up this shortcut (repeating relaxation passes instead of processing each node once) to handle negative weights correctly.
5. Find the boundary: describe a graph where Dijkstra's algorithm and Bellman–Ford would produce identical output, despite using very different strategies.

### Assignment 3 — Non-negative cycles are harmless; negative cycles break the problem itself
1. Restate the claim "a cycle made of non-negative edges can never help find a shorter path" in one sentence.
2. Name the assumption that makes this claim fall apart the moment a cycle's total weight becomes negative.
3. What ground truth about repeated addition explains why looping a non-negative cycle only ever adds cost, while looping a negative cycle can make a "path" cheaper without limit?
4. Rebuild, from that ground truth, why a graph with a reachable negative-weight cycle doesn't even have a well-defined "shortest path" to certain nodes.
5. Find a boundary case: a real-world graph-modeling scenario (not travel time, not money) where you might not expect a negative-weight cycle, but one could silently exist.

### Assignment 4 — Running time: O(V²) is a consequence of the chosen data structure, not of the algorithm's logic
1. Restate the claim that Dijkstra's algorithm's O(V²) running time (as the book implements it) comes from *how* the cheapest node is found, not from the core relax-neighbors logic itself.
2. Name the assumption behind treating "one O(V) scan per processed node" as the dominant cost, rather than, say, the cost of relaxing edges.
3. What ground truth about heaps (binary trees stored as arrays, with O(log n) insert/extract-min) explains why swapping in a priority queue changes the complexity to O((V+E) log V) without changing the algorithm's actual decisions?
4. Rebuild, from first principles, why a dense graph (E close to V²) makes the heap-based version's advantage over the array-scan version shrink, while a sparse graph (E close to V) makes the heap-based version's advantage large.
5. Find the boundary: under what circumstances would the simpler O(V²) array-scan version actually be a *reasonable* engineering choice over the more complex heap-based version, despite having worse asymptotic complexity?
