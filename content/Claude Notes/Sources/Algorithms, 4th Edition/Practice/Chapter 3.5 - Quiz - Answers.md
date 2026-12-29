---
tags: [algorithms, searching, quiz, answers]
source: "Algorithms, 4th Edition — Sedgewick & Wayne"
chapter: "3.5"
---

# Chapter 3.5 — Quiz — Answers

Related: [[Chapter 3.5 - Applications]] | Questions: [[Chapter 3.5 - Quiz]]

## Medium

**M1. Answer: B**
A dictionary client (`LookupCSV`) is a direct `get()`/`put()` wrapper — one value per key, "last write wins." An indexing client (`LookupIndex`, `FileIndex`) stores a collection (Queue or SET) as the value, so one key legitimately maps to many values. (A) is false — both can work with any type of key. (C) is false — the choice of hash table vs. BST is independent of dictionary-vs-index; either kind of client can be built on either implementation. (D) is false — both support insertion as part of building the table.

**M2. Answer: C**
`st.keys()` returns only the keys that were actually `put()` into the hash table — i.e., the nonzero entries — never the full theoretical dimension N. So the loop's iteration count equals the number of nonzero entries stored in *this* vector, independent of N and independent of the argument array `that`. (D) is a trap: the loop visits `this`'s nonzero entries and indexes into `that` at each — it never depends on how sparse `that` is, since dense array access is O(1) regardless.

**M3. Answer: B**
Both `WhiteFilter` and `BlackFilter` read the file named on the command line into a `HashSET`, then use that set as the test for every word read from standard input — `WhiteFilter` keeps words that *are* in the set, `BlackFilter` keeps words that are *not*. (A) describes `DeDup`'s behavior, not these two.

## Hard

**H1. Answer: A**
The loop processes each value in the line after the key: for each of `TCT`, `TCA`, `TCG`, it enqueues the value onto `st.get("Serine")`'s queue, and separately enqueues `"Serine"` onto `ts.get(value)`'s queue for that specific codon. So `st` ends up with one key (`Serine`) mapping to a queue of all three codons, while `ts` ends up with *three* separate keys (one per codon), each mapping to its own queue containing just `Serine`. (C) is wrong because `st`'s queue and each of `ts`'s three queues are different `Queue` objects — nothing is shared. (D) is wrong because `st` and `ts` have different key sets (`{Serine}` vs. `{TCT, TCA, TCG}`) and are never identical.

**H2. Answer: B**
The entire motivation for `SparseVector` is that N can be enormous (billions) while the number of actually-used entries is tiny. Allocating a plain `double[N]` array would require O(N) memory and O(N) time just to zero-initialize it, regardless of how many entries are ever set — exactly the cost the sparse representation exists to avoid. (D) is false — `dot()` never needs sorted order over indices, it just needs to visit the stored ones in any order.

**H3. Answer: A**
`SET<File>` is a mathematical set of `File` objects — adding the same file again (because the word recurred within that file) is a no-op after the first addition, since `contains` will be true and the underlying `put` just overwrites the same key with the same dummy value. So the set's size equals the number of *distinct files* containing the word, not the number of occurrences — in this scenario, exactly 1,000. (D) is a distractor: `File`'s `hashCode()`/`equals()` are in fact well-defined (based on the pathname string), so there's no actual issue — but note this vault's `FileIndex` uses a private `Comparable` `FileName` wrapper around the filename string specifically to work with the ordered `SET<Key extends Comparable<Key>>` API, sidestepping the question of `java.io.File`'s own equality semantics entirely.

## Very Hard

**VH1. Answer: C**
Switching the underlying structure doesn't change *how many* entries exist or are visited — `keys()` still returns exactly the k stored entries either way, so the number of loop iterations is identical. What changes is the cost of each access *within* that structure: a hash table gives O(1) expected per `get`, while a red-black BST gives O(log k) per `get` (k, not N, since only k entries are ever stored). So total cost becomes Θ(k · log k) instead of Θ(k) — asymptotically worse by a logarithmic factor in the number of *stored* entries, but still utterly unrelated to N. (A) is subtly wrong: it correctly notes the number of entries visited doesn't change, but misattributes the slowdown to "building" rather than to per-access `get()` cost during the dot product itself.

**VH2. Answer: B**
Dense cost is Θ(N²); sparse cost is Θ(N + nonzeros), and for a web-link-style matrix the average nonzeros per row is a small constant c, so total nonzeros ≈ c·N, making sparse cost Θ(N). The ratio N²/N = N — so the speedup factor is literally N itself (up to constants), which is why it scales into the billions as N scales into the billions; it isn't a fixed multiplier like "10x faster," it's a relationship that gets more extreme the larger the problem gets. (D) is a distractor that confuses the convergence rate of the PageRank *algorithm* (an iterative numerical method, governed by the matrix's spectral properties) with the cost of each individual multiplication step, which is what sparsity actually affects.

**VH3. Answer: B**
`HashSET` cannot support sorted-order iteration at all — hashing deliberately scrambles order, so "give me all elements ascending" would require an explicit O(n log n) sort every single time that query is made, with no help from the data structure's own organization. A red-black-BST-backed `SET` keeps a consistent O(log n) cost on every insert (the 1000-to-1 common case) in exchange for O(n) sorted traversal being essentially free (no separate sort step) whenever the rare query happens — trading a small, predictable, and bounded insert overhead for making the rare operation simple to get right and inexpensive, rather than optimizing the common operation and leaving the rare one re-paying a full sort cost every time it's needed. (C) is wrong because a sorted array's *insert* is O(n) (must shift elements), far worse than either hashing or a red-black BST for an insert-heavy workload.
