---
tags: ["algorithms", "practice", "quiz"]
---

# Chapter 1.5 — Quiz

## Medium

**M1.** In quick-find, what invariant does the `id[]` array maintain?
- A. `id[i]` is the parent of site `i`
- B. `id[p] == id[q]` if and only if p and q are in the same component
- C. `id[i]` is the depth of site `i`
- D. `id[i]` is always equal to `i`

**M2.** Why is quick-find's `union()` operation expensive?
- A. It must call `find()` recursively
- B. It must scan and potentially relabel every entry in the `id[]` array
- C. It allocates a new array on every call
- D. It must sort the array first

**M3.** In quick-union, what does `find(p)` return?
- A. `id[p]` directly
- B. The root of the tree containing p, found by following parent links
- C. The size of the tree containing p
- D. The number of components

**M4.** What is the key rule that distinguishes weighted quick-union from plain quick-union?
- A. Weighted quick-union uses path compression
- B. Weighted quick-union always attaches the root of the smaller tree under the root of the larger tree
- C. Weighted quick-union stores components as arrays instead of trees
- D. Weighted quick-union never merges trees of the same size

**M5.** What does Proposition H guarantee about weighted quick-union?
- A. find() always takes exactly 1 array access
- B. The depth of any node is at most lg N, for N total sites
- C. union() is always faster than find()
- D. No node is ever a root

## Hard

**H1.** Quick-union is run on the input sequence 0-1, 0-2, 0-3, ..., 0-(N-1) (site 0 connects to every other site, in order). What is the height of the resulting tree, and why?
- A. O(log N), because quick-union always balances
- B. N - 1, because each union attaches a new leaf directly to site 0's growing chain, and the find() implementation as given follows id[0] upward through the whole chain each time
- C. 1, because site 0 is always the root
- D. 0, because all unions are no-ops after the first

**H2.** Why does weighted quick-union's size-based attachment rule guarantee logarithmic height, even in the worst case?
- A. It doesn't; the guarantee only holds on average
- B. Combining a tree of size i with a tree of size j (i ≤ j) increases the depth of only the smaller tree's nodes by 1, and by induction the height of any resulting tree of size k never exceeds lg k
- C. It rebalances the entire tree on every union
- D. It limits the number of unions to log N

**H3.** What does path compression change about find()'s implementation, and what effect does it have on future find() calls for the same nodes?
- A. It changes nothing about future calls; it is purely cosmetic
- B. It adds a second pass that relinks every node visited during the walk-to-root directly to the root, so future find() calls for those same nodes become O(1)
- C. It removes the need for a sz[] array entirely
- D. It sorts the forest by tree size

**H4.** According to the book, why can no algorithm guarantee amortized constant-time union-find operations under the cell-probe model?
- A. Because computers are too slow
- B. This is a proven theoretical lower bound result independent of any specific algorithm's implementation
- C. Because Java does not support constant-time array access
- D. Because N must always be known in advance

**H5.** The book's amortized-cost plots for a 625-site test input show quick-find's cumulative average cost staying near 625 for most of the run. Why does it stay high even as more connected() calls (versus union() calls) occur later in the run?
- A. Because quick-find's find() itself gets slower over time
- B. Because the cumulative average over the whole run so far is weighted down only slowly by new cheap connected() calls, after many expensive early union() calls already pushed the average high
- C. Because mediumUF.txt is specifically designed to be adversarial
- D. Because the sz[] array degrades quick-find's performance

## Very Hard

**V1.** Suppose you implement weighted quick-union but by mistake compare `sz[p]` and `sz[q]` (the sizes of the trees rooted at `p` and `q` themselves, as array indices) instead of `sz[i]` and `sz[j]` (the sizes of the trees rooted at `i = find(p)` and `j = find(q)`). What specifically breaks, and under what circumstances would this bug go undetected by casual testing?
- A. Nothing breaks; sz[p] and sz[find(p)] are always equal
- B. If p is not already a root, sz[p] reflects whatever single-node or outdated size was recorded for p when it was itself a root before being absorbed into another tree, not the current size of its entire tree — this would only surface as a bug on sequences where a non-root site is later used in a union after multiple intervening merges, which casual testing on short random examples might never exercise
- C. The program would throw an ArrayIndexOutOfBoundsException immediately
- D. This bug only affects find(), not union()

**V2.** The book states that weighted quick-union with path compression has amortized cost bounded by the inverse Ackermann function, "less than 5 for any conceivable practical value of N." Given that the (direct, non-inverse) Ackermann function grows faster than any primitive recursive function, explain in your own words why the *inverse* Ackermann function staying under 5 for all practical N is not a contradiction, but is in fact exactly what you'd expect from inverting an extremely fast-growing function.
- A. It is a contradiction; the book is wrong
- B. Because the Ackermann function grows so explosively fast, its inverse grows correspondingly extremely slowly — to make the (very fast-growing) Ackermann function's output reach even astronomically large numbers takes only a tiny input, so the inverse function's value stays minuscule for any input size that could ever physically occur
- C. Because the inverse Ackermann function only applies to union-find, not general computation
- D. Because Ackermann's function is not actually computable

**V3.** Construct (describe, don't need to fully trace) an input sequence for weighted quick-union, with N = 8 sites, that achieves the maximum possible height of lg 8 = 3, and explain why no sequence of unions on 8 sites could produce a weighted-quick-union tree taller than that.
- A. Union 0-1, 1-2, 2-3, 3-4, 4-5, 5-6, 6-7 in that order — any order works since weighted quick-union ignores input order entirely
- B. Pair up all 8 singletons into 4 size-2 trees (height 1), merge those into 2 size-4 trees (height 2), merge those into 1 size-8 tree (height 3) — no sequence can exceed this because Proposition H proves height ≤ lg(size) for every tree the algorithm can ever build, and lg 8 = 3 is the ceiling for a tree spanning all 8 sites
- C. Height 7 is achievable by chaining 0 under 1 under 2 under... under 7
- D. The maximum achievable height for weighted quick-union is always N - 1, same as plain quick-union
