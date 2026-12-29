---
title: "Chapter 3 — Quiz — Answers"
tags: [book-notes, algorithm-design-manual, quiz, answers]
---

# Chapter 3 — Quiz — Answers
Questions: [[Chapter 3 - Quiz]]

## Medium

**M1. B.** The chapter's opening classification: contiguous structures (arrays, matrices, heaps, hash tables) are single slabs of memory with index-computable addresses; linked structures (lists, trees, graph adjacency lists) are distinct memory chunks bound together by pointers. (A) is false in general — each family wins on different operations. (C) and (D) invent distinctions the book never makes.

**M2. B.** The book's specific trick: instead of shifting all elements after the deleted one (which would cost Θ(n)), overwrite the deleted slot with the array's *last* element and decrement the count `n` — both constant-time operations. (A) is false — deletion is discussed explicitly. (C) contradicts the book's own stated O(1)* result. (D) is a fabricated mechanism.

**M3. B.** The book is explicit: the `Delete` operation is given a pointer `x` to the node to delete, but splicing it out requires the *predecessor's* `next` pointer to be updated — a singly-linked list has no way to find that predecessor except walking from the head (O(n)), while a doubly-linked list has a direct `prev` pointer (O(1)). (A) is false — both support deletion, just at different costs. (C) and (D) are fabricated mechanisms.

**M4. B.** This is the book's three-case deletion procedure (Figure 3.4): a node with two children is relabeled with the key of its in-order successor (the leftmost descendant of its right subtree), reducing the problem to deleting that successor node, which has at most one child — a case already solved. (A) and (C) misstate the actual procedure. (D) is a fabricated, unnecessary step.

**M5. B.** The book's stated trick across all three backing structures: maintain an extra pointer/index to the current minimum, update it in O(1) whenever a newly inserted value beats the cached minimum, and on `Delete-Minimum`, do an honest re-scan to find the new minimum — but fold that re-scan's cost into the delete operation's own (already linear or logarithmic) budget rather than paying for it separately. (A), (C), (D) all misstate or contradict the book's actual mechanism.

## Hard

**H1. A.** The book states this directly: inserting keys already in sorted order via the naive insertion algorithm (`insert(a)`, then `insert(b)`, `insert(c)`, ...) produces a skinny, linear-height tree using only right pointers — effectively a linked list, with search/insert/delete all degrading to O(n) instead of the O(log n) a balanced tree would give. (B) is false — plain BST insertion has no self-balancing. (C) is the opposite of the truth. (D) is a fabricated size threshold.

**H2. B.** The book describes exactly this combination: a bounded-height priority queue (array of buckets, since strip lengths are hardware-capped at 256) kept the longest remaining strip at the top and supported efficient priority reduction, while a dictionary mapping each triangle to its current queue position let the program quickly find and update entries invalidated by each peeled strip. (A), (C), (D) each name only one structure, missing the combination the book emphasizes as the actual key to the speedup.

**H3. B.** The book's own explanation: even though the hash table dropped per-lookup cost from O(k log n) to O(k), each of the roughly `k` straddling checks per concatenation still independently cost O(k), because a generic hash table gives no way to exploit the fact that consecutive queries (e.g. `BCDE` right after `ABCD`) differ by only one character and land nowhere near each other in the table — exactly the gap a suffix tree's pointer-to-longest-proper-suffix structure was brought in to close. (A) is false — string keys work fine with hashing in general; the issue was a different structural limitation. (C) and (D) are fabricated and contradict the book's narrative (the hash table version was a clear speed improvement, just not enough).

**H4. B.** The chapter's rolling-hash update formula does exactly this: subtract the outgoing character's weighted contribution, multiply by the base `α` to shift remaining digits, and add in the incoming character — four arithmetic operations, independent of pattern length `m`. (A) describes the naive, slow approach the rolling hash is specifically designed to avoid. (C) and (D) are fabricated constraints.

**H5. B.** The book states this directly: a naive suffix tree builds an explicit path of length `k` for every suffix of length `k`, which sums to `Θ(n²)` nodes in the worst case — the compressed suffix tree fixes this by referring back into the original string instead of explicitly representing long character-node paths, achieving linear space. (A), (C), (D) are fabricated explanations not given in the war story (suffix trees work fine on DNA's 4-letter alphabet, and the actual problem was a space complexity issue, not language or raw speed).

## Very Hard

**V1. B.** Both war stories follow the identical loop: profile to find the single operation dominating runtime (longest-strip-identification; dictionary string search), understand specifically *why* the current structure's assumptions break for that exact access pattern (naive re-walks ignore prior work; a generic hash table can't exploit adjacency between consecutive queries), then adopt a structure whose strengths target that specific weakness — repeating the cycle as needed (priority queue + dictionary; BST → hash table → suffix tree → compressed suffix tree). (A), (C), (D) all contradict the book's actual, iterative, profiling-driven approach.

**V2. B.** This is the book's own derivation: the cost of recopying is dominated by a sum like `Σ i·n/2^i`, which — because the weighting decreases geometrically even as `i` increases — converges to a small constant multiple of `n` (specifically bounded by `2n`) rather than growing with the number of doublings (`log n`) or blowing up to `n²`. (A) is false — doublings genuinely happen, just rarely relative to total insertions. (C) overstates the guarantee (most operations are O(1), but not literally every single one). (D) describes a different, non-doubling reallocation strategy the book doesn't use.

**V3. B.** The book frames hashing's worst-case bounds as genuinely "dismal" specifically because a hash function's real-world performance depends on how well it distributes the *actual* key set across table slots — an adversary (or unlucky real data) that forces many keys into the same bucket degrades every chained operation toward O(n), even though this is statistically rare for well-behaved hash functions on typical data, which is why the chapter still calls hashing "pragmatically... often the best" dictionary choice despite this caveat. (A) contradicts the book's own enthusiastic endorsement of hashing's practical value. (C) is false — the chapter explicitly distinguishes expected vs. worst case in its own table. (D) is false — the chapter discusses extensive practical applications (document dedup, plagiarism detection, auctions).

**V4. B.** The book explicitly revisits Chapter 1's "recursive objects" framing in Section 3.1.3, applying it concretely to the structures just built: chopping the first element off a list leaves a smaller list, and splitting an array at position k leaves two smaller arrays — this recursive-decomposition view is precisely what underlies efficient divide-and-conquer algorithms (the book names quicksort and binary search) operating on these concrete structures. (A) contradicts the book's own explicit callback. (C) misreads the analogy as an identity claim. (D) is a fabricated size threshold.
