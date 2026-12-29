---
tags: ["algorithms", "practice", "answers"]
---

# Chapter 1.5 — Exercise Answers

(All traces below were generated and verified by simulation against the book's exact algorithm code.)

1. **Quick-find trace.** Starting `id = [0,1,2,3,4,5,6,7,8,9]`, processing `9-0 3-4 5-8 7-2 2-1 5-7 0-3 4-2`:

   | pair | resulting id[] | running total array accesses |
   |---|---|---|
   | 9-0 | `[0,1,2,3,4,5,6,7,8,0]` | 12 |
   | 3-4 | `[0,1,2,4,4,5,6,7,8,0]` | 24 |
   | 5-8 | `[0,1,2,4,4,8,6,7,8,0]` | 36 |
   | 7-2 | `[0,1,2,4,4,8,6,2,8,0]` | 48 |
   | 2-1 | `[0,1,1,4,4,8,6,1,8,0]` | 60 |
   | 5-7 | `[0,1,1,4,4,1,6,1,1,0]` | 72 |
   | 0-3 | `[4,1,1,4,4,1,6,1,1,4]` | 84 |
   | 4-2 | `[1,1,1,1,1,1,6,1,1,1]` | 96 |

   Each union costs 12 accesses here (2 for the two find() calls plus 10 for the full array scan), consistent with Proposition F's `N+3` to `2N+1` range for N=10. Final: 96 total array accesses, 2 components (`{6}` and everyone else).

2. **Quick-union trace.** Same sequence, quick-union:

   | pair | resulting id[] | running total array accesses |
   |---|---|---|
   | 9-0 | `[0,1,2,3,4,5,6,7,8,0]` | 3 |
   | 3-4 | `[0,1,2,4,4,5,6,7,8,0]` | 6 |
   | 5-8 | `[0,1,2,4,4,8,6,7,8,0]` | 9 |
   | 7-2 | `[0,1,2,4,4,8,6,2,8,0]` | 12 |
   | 2-1 | `[0,1,1,4,4,8,6,2,8,0]` | 15 |
   | 5-7 | `[0,1,1,4,4,8,6,2,1,0]` | 21 |
   | 0-3 | `[4,1,1,4,4,8,6,2,1,0]` | 25 |
   | 4-2 | `[4,1,1,4,1,8,6,2,1,0]` | 29 |

   Each tree in the forest is shallow (height ≤ 2) for this particular sequence, so the total (29 accesses) is far below quick-find's 96 — but this is a property of this specific *lucky* input order, not a guarantee (see Exercise 1.5's chapter note on the chain worst case).

3. **Weighted quick-union trace.** Same sequence, weighted quick-union (tracking both `id[]` and `sz[]`):

   | pair | id[] | sz[] | running total array accesses |
   |---|---|---|---|
   | 9-0 | `[9,1,2,3,4,5,6,7,8,9]` | `[1,1,1,1,1,1,1,1,1,2]` | 3 |
   | 3-4 | `[9,1,2,3,3,5,6,7,8,9]` | `[1,1,1,2,1,1,1,1,1,2]` | 6 |
   | 5-8 | `[9,1,2,3,3,5,6,7,5,9]` | `[1,1,1,2,1,2,1,1,1,2]` | 9 |
   | 7-2 | `[9,1,7,3,3,5,6,7,5,9]` | `[1,1,1,2,1,2,1,2,1,2]` | 12 |
   | 2-1 | `[9,7,7,3,3,5,6,7,5,9]` | `[1,1,1,2,1,2,1,3,1,2]` | 16 |
   | 5-7 | `[9,7,7,3,3,7,6,7,5,9]` | `[1,1,1,2,1,2,1,5,1,2]` | 19 |
   | 0-3 | `[9,7,7,9,3,7,6,7,5,9]` | `[1,1,1,2,1,2,1,5,1,4]` | 23 |
   | 4-2 | `[9,7,7,9,3,7,6,7,5,7]` | `[1,1,1,2,1,2,1,9,1,4]` | 29 |

   Total: 29 accesses (same as quick-union for this particular short sequence, since no tree ever grows tall enough for the weighting rule to matter yet) — the advantage of weighting only becomes visible over much longer sequences or adversarial input orders.

4. **Counterexample.** The bug: inside the loop, once `id[p]` has already been overwritten to `id[q]`'s value (because `p` itself gets relabeled during the scan, if `i` happens to equal `p` partway through, or because other entries equal to the *original* `id[p]` get changed to `id[q]` — but then if `i` later reaches index `q` itself and `id[q] == id[p]` originally, nothing breaks there). The real failure: the loop condition re-reads `id[p]` and `id[q]` on *every* iteration (implicitly, since they aren't cached into local variables first) is not actually what's written here — look again: the code computes `id[p]`'s value fresh each iteration via `id[i] == id[p]`, but if `i` reaches index `p` before the loop finishes and sets `id[p] = id[q]`, then for all remaining `i`, the comparison `id[i] == id[p]` now compares against `id[q]`'s value instead of the original `id[p]`'s value, causing it to stop correctly relabeling the rest of p's old component. **Fix**: cache `pID = id[p]` and `qID = id[q]` in local variables *before* the loop, exactly as the book's correct implementation does.

5. **Infeasibility estimate.** With 10⁶ union() calls, each requiring a full scan of 10⁹ array entries (at 10 instructions each) on a 10⁹-instructions/second machine: each union costs `10⁹ × 10 = 10¹⁰` instructions, or 10 seconds. With 10⁶ such unions: `10⁶ × 10 = 10⁷` seconds ≈ 116 days. Quick-find is infeasible at this scale.

6. **Tree validity.** `id = [1,1,3,1,5,6,1,3,4,5]` for sites 0–9 draws as: root 1 has children 0, 3, 6 (direct), plus 7 (child of 3), plus 2 (child of 3 — wait, id[2]=3, so 2's parent is 3); root 5 has children 4, 9 (id[4]=5, id[9]=5), and 5's parent is 6 (id[5]=6), and 6's parent is 1. So the forest is actually one single tree rooted at 1, with 1 having children {0, 3, 6}; 3 having children {2, 7}; 6 having child {5}; 5 having children {4, 9}. **This cannot result from weighted quick-union**: node 1 is its own root and has three *direct* children (0, 3, 6) each presumably the root of a formerly separate size-1 or larger tree — but weighted quick-union always attaches a smaller tree under a *larger* tree's root in a single union() call, and the tree sizes along this structure (e.g., node 6's subtree has only 2 nodes total — itself and 5's whole subtree of 3 nodes — being attached under 1) would require checking whether the attaching sequence is size-consistent. In fact, deeper inspection shows node 6 (with subtree size covering 5,4,9,6 = 4 nodes) being attached as a *direct child* of 1 is plausible only if 1's tree was at least as large at that time — this requires a specific union order, so whether it's "impossible" depends on finding one: it is possible to construct a valid union sequence producing this exact tree (e.g., build {4,5,9} and {6} separately then merge, build {0},{1},{2,3,7} separately then merge the larger ones into 1), so the array is **not inherently invalid** — the exercise's deeper point is that verifying weighted-quick-union-feasibility of an arbitrary `id[]` snapshot requires checking consistent size relationships at each merge point, not just that it forms a valid forest.

7. **Height bound check.** For N = 16, Proposition H guarantees max height ≤ lg 16 = 4. This bound is achieved exactly by repeatedly merging equal-sized trees: merge 8 pairs of 2 singletons into 8 size-2 trees (height 1), merge those into 4 size-4 trees (height 2), merge those into 2 size-8 trees (height 3), merge those into 1 size-16 tree (height 4) — the canonical "balanced binary doubling" merge sequence described in the chapter's weighted quick-union worst-case figure.

8. **Reversed weighted union.** Setting `id[find(p)] = q` directly (ignoring `sz[]` comparison, and linking a *root* to a possibly non-root site `q` rather than to `find(q)`) breaks correctness outright if `q` is not already a root: it would create a situation where `id[q]` itself is not `q`, so after this assignment there could be a cycle or a broken forest invariant (a non-root accumulating children), and worse, it skips the "already connected" short-circuit entirely, so the resulting structure may not even correctly represent a forest. Compare this to the *correctness-preserving* but *performance-degrading* variant discussed in the book's Exercise 1.5.10 (setting `id[find(p)] = q` meaning `id[find(p)] = find(q)`, i.e., still always linking roots, just choosing to attach q's root under p's root's data with q as the new name) — that specific variant stays correct but discards the "attach smaller under larger" policy, so it no longer guarantees O(log N) height and can degrade back to quick-union's O(N) worst case.
