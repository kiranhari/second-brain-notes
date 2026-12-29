---
tags: [algorithms, searching, quiz]
source: "Algorithms, 4th Edition — Sedgewick & Wayne"
chapter: "3.5"
---

# Chapter 3.5 — Quiz

Related: [[Chapter 3.5 - Applications]] | Answers: [[Chapter 3.5 - Quiz - Answers]]

## Medium

**M1.** What is the primary difference between a "dictionary client" and an "indexing client," as the book defines them?

A) A dictionary client only works with strings; an indexing client works with any type
B) A dictionary client maps one value per key; an indexing client maps many values per key
C) A dictionary client uses hashing; an indexing client uses a red-black BST
D) A dictionary client is read-only; an indexing client supports insertion

**M2.** `SparseVector.dot()` iterates over `st.keys()`. What does this guarantee about its running time?

A) It is always O(N), where N is the full dimension of the vector
B) It is O(log N), since `keys()` is built on a balanced tree
C) It is proportional to the number of nonzero entries stored, regardless of the vector's full dimension
D) It depends on how many entries of the *argument* array `that` are nonzero

**M3.** `WhiteFilter` and `BlackFilter` both build a `HashSET<String>` from a file given as a command-line argument. What is this set used for?

A) To store every word seen so far on standard input, for deduplication
B) To store the words from the file, used as the allow/deny criterion for words read from standard input
C) To cache results between runs of the program
D) To sort the words from standard input before printing them

## Hard

**H1.** In `LookupIndex`, two symbol tables `st` and `ts` are built in a single pass over the input file. If the input line is `Serine,TCT,TCA,TCG`, which of the following correctly describes the state *after* processing just that one line?

A) `st` maps `Serine` to a queue containing `TCT, TCA, TCG`; `ts` maps each of `TCT`, `TCA`, `TCG` individually to a queue containing `Serine`
B) `st` maps each of `TCT`, `TCA`, `TCG` to `Serine`; `ts` maps `Serine` to a list of codons
C) Both `st` and `ts` map `Serine` to the same queue object containing the three codons
D) `st` and `ts` are identical after this line, since the data is symmetric

**H2.** Why does the book recommend using a hash table (`HashST`) as the underlying structure for `SparseVector`, rather than an array indexed directly by position?

A) Arrays can't hold `double` values efficiently in Java
B) A direct array would need to be allocated at full dimension N, defeating the purpose of exploiting sparsity, even though only a few entries are ever set
C) Hash tables are always faster than arrays for any workload
D) `SparseVector` needs ordered iteration over indices, which arrays don't support

**H3.** `FileIndex` stores, for each word, a `SET<File>` of files that contain it. Suppose the word "the" appears in every one of 1,000 indexed files, hundreds of times in each. What is the size of the set `st.get("the")` after indexing all 1,000 files?

A) 1,000 — one entry per distinct file, regardless of how many times the word recurs within a file
B) Equal to the total number of occurrences of "the" across all files (likely tens of thousands)
C) 1 — since `SET` deduplicates everything down to a single representative
D) Undefined behavior, since `SET<File>` requires `File` to implement `hashCode()`, which it doesn't

## Very Hard

**VH1.** Consider modifying `SparseVector` to use a red-black BST (`ST<Integer, Double>`) instead of a hash table, with no other changes to `dot()`. For a vector with `k` nonzero entries out of dimension `N` (k ≪ N), what is the asymptotic effect on `dot()`'s running time compared to the hash-table version?

A) No effect — both are O(k) because `keys()` visits exactly the stored entries either way; only the constant factor changes to O(k log k) for building versus O(k) raw storage
B) The red-black BST version becomes O(N) because trees always visit every possible index
C) The red-black BST version's `dot()` is Θ(k log k) instead of Θ(k), since each of the k lookups done inside `get()` during iteration costs O(log k) instead of O(1) expected — the number of *stored entries visited* is unchanged, only the per-access cost changes
D) The hash-table version is actually slower because hash tables require resizing

**VH2.** The book states that representing the web's link matrix as per-row `SparseVector` objects sped up PageRank's core computation "by a factor of 10 billion or 100 billion or more." Which of the following best explains *why* the speedup factor itself scales with N (rather than being some fixed constant improvement)?

A) Because hash tables get proportionally faster as N grows
B) Because the gap between O(N²) (dense) and O(N + nonzeros) (sparse) cost grows without bound as N grows, for a fixed small average nonzeros-per-row — the dense cost grows quadratically while the sparse cost grows only linearly, so their ratio (the "speedup factor") is itself a function of N that increases as N increases
C) Because Java's garbage collector performs better on sparse data structures at scale
D) Because PageRank's eigenvector computation converges faster for sparse matrices regardless of multiplication cost

**VH3.** Suppose you need a `SET` that supports both fast membership testing *and* efficient "give me all elements in ascending order" queries, for a workload where insertions vastly outnumber range/sorted-order queries (roughly 1000:1). Which underlying implementation choice for `SET` is best justified, and why?

A) `HashSET` always, since insertions dominate and hashing has the best average-case insert cost
B) `SET` backed by a red-black BST, since it's the only one of the two that supports sorted-order iteration at all — and its O(log n) insert cost, while asymptotically worse than hashing's O(1) expected, is a bounded, predictable cost paid on every insert in exchange for keeping the rare sorted queries cheap and simple, rather than needing an expensive explicit sort only when such a query actually happens
C) Neither — a sorted array should be used instead, since it supports both operations in O(1)
D) It depends entirely on the key type, not on the operation mix
