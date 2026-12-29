---
tags: ["algorithms", "practice", "answers"]
---

# Chapter 1.5 — Quiz Answers

## Medium
- **M1.** B
- **M2.** B
- **M3.** B
- **M4.** B
- **M5.** B

## Hard
- **H1.** B — this is exactly the pathological chain-building input the chapter describes as quick-union's worst case, producing ~N² total array accesses.
- **H2.** B — this is Proposition H's inductive proof in brief.
- **H3.** B — path compression flattens the tree as a side effect of find(), speeding up all future lookups for the nodes it touches.
- **H4.** B — the cell-probe lower bound is a theorem, independent of implementation language or hardware.
- **H5.** B — a cumulative average responds slowly to new data once many high-cost early operations have already been baked into the running total; this is exactly what the amortized-cost plots in the chapter illustrate.

## Very Hard
- **V1.** B — using sz[p] instead of sz[find(p)] reads a stale/irrelevant size once p is no longer itself a root, and this bug is easy to miss on short test sequences where few sites get absorbed into larger trees before being referenced again in a later union.
- **V2.** B — Ackermann's extreme growth rate means its inverse is correspondingly extremely flat; this is the general relationship between any function and its inverse (the faster one grows, the slower the other grows), so the claim is fully consistent, not contradictory.
- **V3.** B — this is the canonical balanced-doubling construction from the chapter's own worst-case weighted quick-union figure, and Proposition H proves no sequence can exceed height lg(size) for any tree the algorithm builds.
