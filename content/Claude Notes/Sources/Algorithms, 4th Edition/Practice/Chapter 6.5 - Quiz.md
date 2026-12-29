---
title: "Chapter 6.5 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 6.5 — Quiz
Unit note: [[Chapter 6.5 - Reductions]] · Answers: [[Chapter 6.5 - Quiz - Answers]]

## Medium

**M1.** What does it mean for problem A to "reduce to" problem B?
A. A and B are proven to have identical running times
B. An algorithm that solves B can be used (via transform-solve-transform-back) to build an algorithm that solves A
C. B is always a special case of A
D. A must be solved before B can even be attempted

**M2.** Which three properties define a "problem-solving model" according to the book?
A. Fast, simple, well-documented
B. Useful in its own right, has efficient algorithms, many problems reduce to it
C. Open-source, widely taught, language-independent
D. Deterministic, recursive, comparison-based

**M3.** What is "Maslow's hammer," as used in this section?
A. A specific NP-complete problem named after Maslow
B. The risk of over-applying one familiar problem-solving model to every new problem, at the cost of missing better-fitting approaches
C. A theorem about hash table load factors
D. The tool the book recommends for building B-trees

## Hard

**H1.** In the bipartite-matching-to-maxflow reduction, why does every edge (source-to-student, student-to-company, company-to-sink) get capacity exactly 1?
A. It is an arbitrary simplification with no bearing on correctness
B. Capacity 1 everywhere forces each vertex to carry at most one unit of flow, which directly encodes "each student/company matched at most once"
C. Capacity must always equal the number of vertices in a flow network
D. Higher capacities would make the maxflow algorithm run faster

**H2.** Why does the book say reducing "finding the median" to sorting can cost more than solving it directly?
A. Sorting algorithms are always slower than any direct algorithm, with no exceptions
B. A reduction's target algorithm (sorting) wasn't designed specifically for your problem, so it does extra work (fully ordering every element) beyond what's strictly necessary (identifying just the middle value) — finding the median directly can be done in linear time, while sorting costs linearithmic time
C. Finding the median has no known efficient direct algorithm, so this comparison is moot
D. The book states reduction never costs more than a direct solution

**H3.** What specifically makes the integrality property (from [[Chapter 6.4 - Network-Flow Algorithms]]) relevant to the bipartite-matching reduction?
A. It is not relevant; the reduction works regardless of integrality
B. It guarantees that, since all capacities in the matching network are integers, an integer-valued maxflow exists and is found — ensuring the flow translates cleanly into a real all-or-nothing matching rather than nonsensical fractional matches
C. It guarantees the matching will always be a perfect matching (every student matched)
D. It only applies to undirected flow networks, not the directed network used here

## Very Hard

**V1.** The book proves that shortest paths and maxflow both reduce to linear programming (Proposition K), and notes that reduction is transitive. What does this transitivity imply about everything listed under Proposition H (reduces to sorting) and Proposition I (reduces to shortest paths)?
A. Nothing — transitivity only applies within a single proposition
B. Nothing in Proposition H's list is affected, since sorting itself doesn't reduce to LP in this chapter; but everything in Proposition I's list (reducing to shortest paths) also reduces to LP, since shortest paths reduces to LP
C. Every problem in both Proposition H and Proposition I's lists automatically also reduces to LP, with no further proof needed
D. Transitivity means LP must also reduce back to sorting

**V2.** Why does the book introduce "load balancing on two processors" as a problem that does NOT reduce to linear programming, right before transitioning into the intractability discussion?
A. It is an unrelated aside with no connection to what follows
B. It motivates the natural follow-up question — is there an even more general, still-efficiently-solvable model? — which sets up the chapter's transition into exploring the boundary of efficient solvability (P, NP, and NP-completeness)
C. Load balancing is actually solvable by sorting alone, contradicting the rest of the chapter
D. It proves that P = NP, since no reduction to LP exists
