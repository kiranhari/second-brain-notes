---
title: "Chapter 6 - Exercises"
tags: [book-notes, algorithms, practice]
---

# Chapter 6 — Exercises

Applied practice questions for [[Chapter 6 - Breadth-First Search]]. No answers here — see [[Chapter 6 - Exercises - Answers]].

1. You're building a "degrees of connection" feature for a professional-networking app: given two users, find the shortest chain of mutual connections between them. Walk through whether BFS is the right tool, and identify which graph property (weighted/unweighted, directed/undirected) you'd need to confirm first.

2. Trace `search(graph, "you")` by hand on the book's own graph (`you → alice, bob, claire`; `bob → anuj, peggy`; `alice → peggy`; `claire → thom, jonny`; all others → `[]`), using `person_is_seller(name) = name[-1] == 'm'`. Write out the contents of `search_queue` and `searched` after each iteration of the while loop, and state which node is returned.

3. A colleague implements BFS using a plain Python `list` with `list.pop(0)` instead of `collections.deque` with `popleft()`. Explain what happens to the algorithm's correctness and its running time, and justify your answer using Big O.

4. Design a graph (in plain English, nodes and edges only, no code) with at least one cycle where forgetting the `searched` set would cause an infinite loop — be specific about which two (or more) nodes point back to each other.

5. Suppose you need not just "is there a path," but "what is the exact shortest path" (the sequence of nodes), using the book's own `search()` function as a starting point. Describe, step by step, what you'd add to the algorithm to reconstruct that path once a match is found.

6. The book contrasts a queue (FIFO) with a stack (LIFO) but doesn't implement a stack-based graph search in this chapter. Reasoning only from "a stack processes the most-recently-added item first," explain why running the mango-seller search with a stack instead of a queue could find a seller that is *not* the closest one in the network.
