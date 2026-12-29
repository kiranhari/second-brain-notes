---
title: "Chapter 9 — Exercises"
tags: [book-notes, algorithm-design-manual, exercises]
---

# Chapter 9 — Exercises
Unit note: [[Chapter 9 - Intractable Problems and Approximation Algorithms]]

1. **Trace a 3-SAT reduction.** Given the clause `C = {v1, v2}` (2 literals) from a general SAT instance, apply Section 9.4.1's `k=2` reduction rule to produce the equivalent 3-SAT clauses, naming the new variable you introduce. Explain in one sentence why the only way to satisfy both new clauses is to make at least one of `v1, v2` true.

2. **Get the reduction direction right.** You want to prove that a new problem, "Graph Doubling," is NP-complete. You already know Hamiltonian Path is NP-complete. Which direction must your reduction go — Hamiltonian Path → Graph Doubling, or Graph Doubling → Hamiltonian Path — to prove Graph Doubling is hard? Explain what you'd have actually proven if you built it the other way by mistake.

3. **Vertex Cover ↔ Independent Set, by hand.** Given a 5-vertex graph with edges `{(1,2), (2,3), (3,4), (4,5)}` (a simple path), find the minimum vertex cover by inspection, then state the corresponding maximum independent set using the `V - S` relationship from Section 9.3.2 — without searching for it separately.

4. **Run the 2-approximation vertex cover algorithm by hand.** Using the same 5-vertex path graph from question 3, trace `VertexCover(G)` from Section 9.10.1 if the algorithm happens to pick edge `(2,3)` first, then `(4,5)`. What cover does it return, and how does its size compare to the true optimum you found in question 3?

5. **Pick the right hardness source.** For each of the following target problems, name which of Skiena's 4 go-to source problems (3-SAT, integer partition, vertex cover, Hamiltonian path) you'd reach for first, and why: (a) a problem about selecting the smallest subset of sensors to cover every corridor in a building, (b) a problem about whether a delivery route can visit every warehouse exactly once before returning.

6. **Identify the approximation ratio.** The chapter proves vertex cover's greedy algorithm is within 2x optimal, the max-acyclic-subgraph permutation trick is within 2x optimal (i.e., ≥ half of optimal), and set cover's greedy algorithm is within `log n` times optimal. If `n = 1000`, roughly how many times worse than optimal could the set cover greedy algorithm's answer be in the worst case, compared to vertex cover's worst case? Which problem's approximation guarantee degrades as the instance grows, and which doesn't?
