---
title: "Chapter 4.4 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 4.4 — Quiz
Unit note: [[Chapter 4.4 - Shortest Paths]] · Answers: [[Chapter 4.4 - Quiz - Answers]]

## Medium

**M1.** What does it mean to "relax" an edge v->w?
A. To remove it from the graph if it is not on any shortest path
B. To check whether going from s to v, then taking v->w, gives a shorter path to w than currently known, and update distTo[w]/edgeTo[w] if so
C. To reduce its weight to zero
D. To mark it as ineligible permanently

**M2.** What does `DirectedEdge` have instead of `Edge`'s `either()`/`other()` methods, and why?
A. Nothing different; the APIs are identical
B. `from()` and `to()`, because a directed edge's two vertices are no longer symmetric — one is fixed as the source, the other as the destination
C. A single `vertex()` method, since directed edges only have one vertex
D. `either()`/`other()` are still used, just renamed

**M3.** What is a shortest-paths tree (SPT)?
A. Any spanning tree of the digraph
B. A directed tree rooted at the source containing every reachable vertex, where every tree path is an actual shortest path in the digraph
C. The MST of the corresponding undirected graph
D. A tree with the fewest possible edges

**M4.** Under what condition does Dijkstra's algorithm correctly solve single-source shortest paths?
A. Only when the digraph is acyclic
B. Only when all edge weights are nonnegative
C. Only when the digraph is strongly connected
D. Always, regardless of edge weights

**M5.** What makes the topological-sort-based shortest-paths algorithm faster than Dijkstra's for DAGs?
A. It uses a more efficient priority queue implementation
B. It avoids priority-queue operations entirely, relying on topological order instead, giving O(E+V) instead of O(E log V)
C. It processes fewer edges than Dijkstra's would
D. It is not actually faster; they have identical running times

## Hard

**H1.** Why does Dijkstra's correctness proof break down the moment a negative edge weight is introduced?
A. It doesn't break down; Dijkstra's works correctly with any weights
B. The proof relies on the fact that once a vertex is dequeued (having the smallest distTo[] remaining), nothing processed later can improve it — true only because nonnegative weights guarantee a longer path can't become shorter; a negative edge can violate exactly this guarantee
C. Negative weights make the priority queue throw an exception
D. Negative weights are simply converted to zero internally, so the question doesn't apply

**H2.** Why does Proposition Q (the generic shortest-paths algorithm) not specify an edge-relaxation order, and why does that matter for understanding Dijkstra's, the DAG algorithm, and Bellman-Ford?
A. It's an oversight in the book; a specific order is actually required
B. Because correctness only depends on relaxing every edge until none is eligible — ANY valid order works; this means proving any specific algorithm correct reduces to just proving IT relaxes every edge to exhaustion, which is all three named algorithms' proofs actually do, each in its own valid order
C. Order doesn't matter because all three algorithms secretly use the same order internally
D. The generic algorithm is purely theoretical and has no bearing on any of the three implemented algorithms

**H3.** In the critical path method, why are LONGEST paths (not shortest) the relevant quantity for computing each job's earliest start time?
A. Because longest paths are always easier to compute than shortest paths
B. Because a job can only start once ALL its prerequisite chains have finished, and the slowest (longest) prerequisite chain is the actual bottleneck — the shortest chain finishing early doesn't help if a longer one hasn't
C. There is no real reason; shortest paths would work equally well
D. Longest paths are used only because the graph contains negative weights

**H4.** Why does Bellman-Ford's negative-cycle check specifically examine the `edgeTo[]` array (rather than, say, counting total relaxation calls) to detect a negative cycle?
A. Counting relaxation calls would also work identically; edgeTo[] is just a stylistic choice
B. If edgeTo[] still contains a cycle after enough passes' worth of relaxations, that cycle must be negative — a positive or zero-weight cycle could not survive the proof's pass-count argument (Proposition Y) without being broken by a successful relaxation; so a cycle in edgeTo[] after that many passes is direct structural evidence of negativity
C. edgeTo[] is examined only for performance reasons, not correctness
D. The check is unrelated to edgeTo[]; it only inspects distTo[] values

**H5.** The arbitrage reduction (Proposition Z) replaces each exchange rate `x` with the edge weight `-ln(x)`. Why negative log specifically, rather than just `1/x` or `-x`?
A. Negative log is arbitrary; any decreasing transformation would work identically
B. Multiplying rates along a conversion path needs to correspond to ADDING edge weights along that path (so shortest-path machinery, built for additive path weights, applies); logarithms convert multiplication into addition (ln(ab) = ln(a)+ln(b)), and the negation flips "rate > 1 is profitable" into "weight < 0 is profitable," aligning profitable cycles with negative-weight cycles
C. 1/x would work identically and is simpler to compute
D. The negative sign is purely cosmetic and could be omitted

## Very Hard

**V1.** A digraph has a cycle where some edges are positive-weight and some are negative-weight, and the cycle's total weight is exactly zero. Does this cycle make "shortest path" ill-defined for vertices it can reach, the way a strictly negative cycle does?
A. Yes, any cycle with at least one negative edge makes shortest paths ill-defined, regardless of total weight
B. No — Proposition W's condition is specifically about the cycle's TOTAL weight being negative; a zero-total-weight cycle doesn't let you generate arbitrarily low-weight paths by looping it (each loop adds exactly 0), so shortest paths remain well-defined even though individual edges are negative
C. It depends on whether the digraph is strongly connected
D. Zero-weight cycles always indicate a bug in the input data and should be rejected

**V2.** Suppose someone proposes "Strawman I" (add a large enough positive constant to every edge weight to eliminate negatives, then run Dijkstra's) and claims this works as long as the constant is large enough. What specifically breaks even for a very large constant?
A. Nothing breaks; a sufficiently large constant always fixes the problem
B. Different candidate paths between the same two vertices can have different numbers of edges; a uniform additive shift adds (constant × number of edges) to each path's total, which changes the RELATIVE ordering of paths with different edge counts no matter how large or small the constant is (as long as it's nonzero) — so the "shortest" path in the shifted graph is not generally the same as in the original
C. The constant only needs to be larger than the absolute value of the most negative edge; beyond that threshold it works perfectly
D. This strategy fails only when the graph has cycles

**V3.** Why is finding a negative cycle in a digraph with Bellman-Ford tractable (polynomial time), while finding the MOST negative cycle (best arbitrage) has no known efficient algorithm?
A. There is actually an efficient algorithm for the most negative cycle; the book is simply out of date
B. Certifying "at least one witness of property X exists" is frequently far easier than optimizing over the full space of witnesses to find the single best one — Bellman-Ford's termination condition naturally surfaces SOME negative cycle as a side effect of normal relaxation, but comparing all possible cycles' total weights to find the minimum is a combinatorially much larger search with no known shortcut
C. The most negative cycle problem is undecidable
D. Finding any negative cycle is actually just as hard; Bellman-Ford only appears efficient due to a hidden assumption

**V4.** The book states the development of a worst-case linear-time shortest-paths algorithm for sparse graphs (in the fully general, possibly-negative-weight case) "remains an open problem" as of its writing. Does Dijkstra's O(E log V) bound, or the DAG algorithm's O(E+V) bound, resolve this for the restricted cases they each apply to?
A. Yes, both fully resolve the open question for all cases
B. The DAG algorithm's O(E+V) bound DOES achieve linear time, but only for the restricted case of acyclic digraphs; Dijkstra's O(E log V) is linear-time-adjacent but not exactly linear, and more importantly neither one addresses the fully general case (cycles allowed, negative weights allowed, no restriction on structure) that the "open problem" framing specifically refers to
C. Dijkstra's resolves it fully since E log V is "close enough" to linear for all practical purposes
D. The open problem was actually about acyclic digraphs specifically, so the DAG algorithm already resolves it, making the book's framing outdated
