---
title: "Chapter 2.4 — Exercises — Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 2.4 — Exercises — Answers

1. Inserting `P, Q, E, S, O, S` one at a time with `swim()` after each:
   - Insert P: `[P]`
   - Insert Q: `[P,Q]` → Q > parent P → swim → `[Q,P]`
   - Insert E: `[Q,P,E]` → E < parent Q → stays → `[Q,P,E]`
   - Insert S: `[Q,P,E,S]` → S at index 4, parent index 2 is P → S > P → swim → `[Q,S,E,P]`; now index 2, parent index 1 is Q → S < Q → stop → `[Q,S,E,P]`
   - Insert O: `[Q,S,E,P,O]` → O at index 5, parent index 2 is S → O < S → stop → `[Q,S,E,P,O]`
   - Insert S (2nd): `[Q,S,E,P,O,S]` → index 6, parent index 3 is E → S > E → swim → `[Q,S,S,P,O,E]`; now index 3, parent index 1 is Q → S > Q → swim → `[S,S,Q,P,O,E]`
   Final array (1-indexed): `[S, S, Q, P, O, E]`.
2. An increasing-order array is **not** a valid max-heap in general (the last element, the largest, would be a leaf whose parent must be `>=` it — violated whenever the array has more than one element). A decreasing-order array **is** always a valid max-heap: every parent index is smaller than every child index, so every parent's value (earlier in a decreasing sequence) is automatically `>=` every child's value.
3. For `S O R T E X A M P L E` (1-indexed, 11 elements), `sink()` is called for `k = 5, 4, 3, 2, 1` (N/2 = 5 down to 1). Exact intermediate arrays depend on tie-breaking but the key point to verify when tracing by hand: after `sink(5)` only the subtree rooted at 5 can change; after `sink(4)` only the subtree rooted at 4; and so on, with `sink(1)` last, touching potentially the whole array. The reference implementation `Heap.java` in `Examples/` prints each intermediate state if you add a debug `StdOut.println` inside the construction loop — recommended as a hands-on check.
4. Proposition Q: `delMax()` uses at most `2 lg N` compares. For N = 1,000,000, `lg(1,000,000) ≈ 19.93`, so the bound is about `2 × 19.93 ≈ 39.86`, i.e., **at most 40 compares** (rounding up since compares are discrete and the bound uses `⌊lg N⌋` in the precise derivation).
5. A complete binary tree fills every level fully except possibly the last, which fills left to right with no gaps. Each level `i` (0-indexed from the root) holds up to `2^i` nodes, so a tree of height `h` holds between `2^h` and `2^(h+1) - 1` nodes. Solving for the height that fits exactly N nodes gives `h = ⌊lg N⌋`. Because `swim()`/`sink()` each move at most one step per level, and there are only `⌊lg N⌋` levels, both operations are bounded by O(log N) compares — the structural fact (completeness) is exactly what guarantees the logarithmic height, which is exactly what guarantees the logarithmic operation cost.
6. Leaving the old reference in the vacated slot would prevent the garbage collector from reclaiming that object even though the heap logically no longer contains it — exactly the "loitering" problem first raised for the resizing-array stack in Section 1.3. Nulling the slot lets the object be garbage collected as soon as nothing else references it.
