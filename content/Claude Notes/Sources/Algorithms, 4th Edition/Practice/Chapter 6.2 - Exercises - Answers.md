---
title: "Chapter 6.2 — Exercises — Answers"
tags: [book-notes, algorithms, exercises, answers]
---

# Chapter 6.2 — Exercises — Answers
Questions: [[Chapter 6.2 - Exercises]]

1. **Three-level capacity.** The root holds up to `a` links (kept in internal memory); each of those links can point to an internal node with up to `2b` links; each of those can point to an external page with up to `2c` items. Maximum items ≈ `a × 2b × 2c = 4abc`.

2. **Extending to an ordered symbol table.** You'd need: (a) external pages to store key-value pairs (not just keys) and support `get`/ordered iteration over their contents; (b) a `size()` tracked at each internal node (count of items in its subtree) to support `rank()`/`select()` in `O(log_M N)` by descending the tree, subtracting the sizes of earlier siblings at each level; (c) `min()`/`max()` as simple leftmost/rightmost descents; (d) `floor()`/`ceiling()` as a search that, instead of failing on a miss, tracks the last key seen that was `<=`/`>=` the target during the descent. The core recursive search/insert/split structure stays the same — only the bookkeeping at each node needs extending.

3. **Probes with caching.** Since the root (and likely the first level or two of internal nodes) is accessed on literally every search, and T is a fixed cache size, the top levels of the tree are the most likely nodes to always remain in the cache (highest access frequency), effectively letting those probes cost 0 once warmed up — reducing the *average* per-search probe count by roughly the number of top levels that fit in the cache, while the bottom (external) level, which is rarely revisited for the same specific page, still costs close to its full probe count. In the limit (T capturing the whole top of the tree), the effective probe count approaches just 1 (the final external-page probe).

4. **Order-M choice.** Proposition B's bound is `log_M(N)` to `log_(M/2)(N)`, and `log_M(N) = ln(N)/ln(M)` — so height is inversely proportional to `ln(M)`, not to `M` itself. Doubling M only adds `ln(2)` to the denominator's `ln(M)` term, which is a *diminishing* absolute reduction in height as M grows larger (going from M=2 to M=4 roughly doubles `ln(M)`, but going from M=1000 to M=2000 only adds a small relative increase to `ln(M)` ≈ 6.9 → 7.6). This is exactly why the book settles on "M in the hundreds or thousands" as the sweet spot — well past that, further increases in M buy diminishing height reduction while increasing the fixed per-page scan cost (CPU work within an already-loaded page) and wasted space (per Yao's ~44%-unused result).

5. **Why a sentinel.** A true sentinel, defined once and never updated, guarantees that the leftmost routing position always correctly represents "smaller than everything possible," regardless of what gets inserted later — there is no value small enough to ever invalidate it, so no bookkeeping is needed to keep it accurate. Using "the current minimum of the leftmost child" instead ties correctness to a value that can change on every insertion into that subtree, requiring it to be propagated and kept in sync everywhere it's used as a threshold — exactly the kind of invariant that's easy to silently violate (as this unit's bug demonstrated) when a new, smaller key is inserted deep in a subtree whose recorded "minimum" lives several levels up and isn't automatically updated.
