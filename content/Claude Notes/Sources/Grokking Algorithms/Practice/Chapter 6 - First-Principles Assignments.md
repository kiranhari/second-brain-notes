---
title: "Chapter 6 - First-Principles Assignments"
tags: [book-notes, algorithms, practice, first-principles]
---

# Chapter 6 — First-Principles Assignments

Derive and defend the chapter's core claims yourself, mirroring the note's own first-principles breakdown. No answers here — see [[Chapter 6 - First-Principles Assignments - Answers]].

### Assignment 1 — BFS's shortest-path guarantee
1. Restate, in one jargon-free sentence, the claim that "BFS finds the shortest path."
2. Name one assumption this claim depends on.
3. Argue what would happen to BFS's shortest-path guarantee if that assumption were false.
4. Identify the ground truths (more basic facts about queues, ordering, or graph structure) that must hold for the claim to be true at all.
5. Find one realistic situation where BFS's shortest-path guarantee would shrink to nothing or produce a misleading answer.

### Assignment 2 — "A queue is what makes BFS correct, not just convenient"
1. Restate this claim plainly, without using the words "FIFO" or "queue."
2. Name an assumption implicit in treating insertion order as a stand-in for distance-from-start.
3. What ground truth about how nodes get discovered (via which other node enqueues them) makes insertion order a reliable proxy for ring number?
4. Rebuild the argument for why swapping the queue for a stack would break the shortest-path guarantee, from those ground truths.
5. Find the boundary: describe a realistic situation where using a stack instead of a queue would still happen to produce the correct shortest path by coincidence, even though it isn't guaranteed to.

### Assignment 3 — The `searched` set as a correctness requirement, not an optimization
1. Restate the claim "the `searched` set prevents infinite loops" in one sentence.
2. Name the assumption that makes infinite loops possible in the first place (i.e., what property of some graphs makes this a real risk rather than a theoretical one).
3. What ground truths about cycles in directed graphs explain why a cycle specifically (not just a large graph) is what triggers this risk?
4. Rebuild, from those ground truths, an argument for why the `searched` set must be checked *before* a node is processed, not only *after*.
5. Find a boundary case: a real-world graph-modeling scenario where you might initially think a cycle is impossible, but it secretly exists anyway.

### Assignment 4 — O(V+E) as a necessary, not merely typical, complexity
1. Restate the claim that BFS is O(V+E) in one plain sentence.
2. Name the assumption behind treating "one unit of work per edge followed" as the dominant cost (as opposed to, say, per-comparison cost of `person_is_seller`).
3. What ground truth about adjacency-list representations explains why following every edge costs exactly O(E) total, rather than more?
4. Rebuild, from first principles, why a *dense* graph (many edges relative to nodes) makes the E term matter much more than the V term, while a *sparse* graph makes them comparable.
5. Find the boundary: under what circumstances would O(V+E) actually undersell BFS's real-world cost (i.e., where per-node or per-edge work isn't actually O(1))?
