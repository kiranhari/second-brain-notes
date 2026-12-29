---
title: "Chapter 6.5 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 6.5 — Exercises
Unit note: [[Chapter 6.5 - Reductions]]

1. **The three-step reduction recipe.** Write out, in your own words, the three steps required to show that problem A reduces to problem B. Apply them concretely to "finding the median reduces to sorting."

2. **Reduction cost.** The book notes that finding the median directly is linear-time, but reducing it to sorting costs linearithmic time. Explain why a reduction can cost strictly more than the best direct algorithm, and why that extra cost is often still worth it.

3. **Bipartite matching, step by step.** Walk through the bipartite-matching-to-maxflow reduction: what do the source and sink represent, why does every edge get capacity 1, and why does the integrality property (from [[Chapter 6.4 - Network-Flow Algorithms]]) matter for interpreting the result as a valid matching?

4. **Maslow's hammer, concretely.** Describe a realistic scenario (from software engineering, not necessarily this book) where defaulting to a familiar problem-solving model would be a Maslow's-hammer mistake — i.e., where a different, better-fitting approach exists but might be overlooked.

5. **Why LP is the "parent" model.** Explain why the book says linear programming doesn't need the "useful in its own right" justification that it gives for sorting, shortest paths, and maxflow.
