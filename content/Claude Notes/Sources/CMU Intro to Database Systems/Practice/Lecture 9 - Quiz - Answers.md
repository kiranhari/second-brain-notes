# Lecture 9 — Quiz Answers

Related note: [[Lecture 9 - Vector Indexes Inverted Indexes Skip Lists and Bloom Filters]] · Quiz: [[Lecture 9 - Quiz]]

## Medium

**M1. Answer: B**
An index gives an exact location for a key (or at least a starting point); a filter can only answer set membership — does the key exist, yes or no — and never tells you where. (A) is false — speed depends on use case. (C) is false, filters work on any hashable key. (D) is false — filters, not indexes, are the ones that can return false positives.

**M2. Answer: B**
A bloom filter is guaranteed to never produce a false negative — if it says "doesn't exist," it's correct. It *can* produce false positives (A is wrong), does not support deletion (C is wrong), and only answers membership, never location (D is wrong).

**M3. Answer: B**
Deleting a key means clearing the bits its hashes point to, but those same bit positions are very likely shared with other keys still in the filter (bits are a shared, overlapping resource across all inserted keys). Clearing them risks causing those other keys' lookups to incorrectly report "doesn't exist" — a false negative, which breaks the filter's one hard guarantee. (A), (C), (D) are not the lecture's stated reason.

**M4. Answer: C**
Skip lists use randomness: for each key inserted, a coin is flipped (conceptually) at each level to decide whether that key also gets a "tower" entry at the next level up. This is explicitly contrasted with B+Trees' deterministic rebalancing (B is the wrong mechanism, describing the alternative). (A) and (D) describe deterministic schemes the lecture does not use for skip lists.

**M5. Answer: B**
Span is defined in the lecture as the number of bits/digits a trie represents per level (how wide each node's branching factor is). (A) describes dataset size, not span. (C) describes fan-out's downstream effect on height, not span itself. (D) is unrelated (that's a bloom filter parameter).

**M6. Answer: B**
An inverted index tokenizes a column's values into individual terms and maps each term to a posting list of record IDs containing that term — this is exactly what lets it answer "find records containing word X," which a whole-value index (B+Tree, trie) cannot do. (A) describes a B+Tree-style whole-value index, the opposite of inverted. (C) and (D) are false.

## Hard

**H1. Answer: B**
Vertical compression (truncating straight-line paths to leaf pointers) throws away some of the key's original bits, so matching down to a leaf only means the key *might* exist — you must follow the pointer to the real record to confirm, creating a possible false positive if that confirmation fails. (A) is false — inserts are still supported, with possible node re-expansion. (C) is too strong — radix trees often outperform B+Trees for large keys/point lookups. (D) is false — lookup is still O(k) in the (possibly shorter, compressed) path length.

**H2. Answer: B**
Insert proceeds bottom-up: the bottom-level pointer is rewired first (making the key immediately findable via a full bottom-level scan even with no upper guideposts yet), then upper levels are wired as dictated by the coin flips. Delete proceeds top-down: upper-level pointers are unhooked first (so new readers stop seeing the key from the top down), with the bottom-level unlink happening last. (A), (C), (D) all invert or flatten this asymmetric ordering, which the lecture explicitly calls out as reversed between the two operations.

**H3. Answer: B**
GIN converts a term's posting list from a flat array into its own B+Tree once the number of matching records crosses a threshold — avoiding a sequential scan through an ever-growing flat array for high-frequency terms. (A) is false — small posting lists stay as flat arrays. (C) and (D) misattribute the trigger.

**H4. Answer: B**
Both structures use a coin flip to probabilistically decide whether an item "survives" to a higher structural level, which means higher levels hold progressively fewer entries and support fast coarse-grained traversal before dropping to denser lower levels for fine-grained search. (A) is the opposite — neither uses deterministic splits/merges for this. (C) is false, both are typically kept in memory for this behavior to be fast. (D) is false — both are explicitly probabilistic/approximate in their construction or results.

**H5. Answer: B**
A trie traversal fails immediately the moment the needed digit/bit is absent at the current node — no need to traverse further. A B+Tree, by contrast, must walk all the way down to a leaf node before it can confirm a key truly doesn't exist, since inner-node guideposts alone (even stale ones) can't rule a key out. (A) is too strong — length still matters. (C) is false. (D) is not a real mechanism described in the lecture.

**H6. Answer: C**
The lecture explicitly raises this as an open question with "no good answer" — whether to filter on the scalar qualifier before or after the embedding/ANN search is a genuine unresolved trade-off, not a settled best practice. (A) and (B) each claim a universal rule the lecture explicitly denies exists. (D) misstates the lecture, which discusses combining both inside one lookup.

## Very Hard

**VH1. Answer: B**
A counting bloom filter generalizes bits into small counters so a delete can decrement rather than destructively clear a shared bit. A cuckoo filter takes a different approach entirely: it stores a compact fingerprint (a short hash-derived tag, not the raw key or raw bits) in a cuckoo-hash-style bucket structure, and deletion simply removes that fingerprint from its bucket. (A) and (C) are false — both genuinely support delete, by different mechanisms. (D) misattributes the actual structural difference (fingerprint storage vs. counters), which is unrelated to hash function count.

**VH2. Answer: B**
Because each edge's weight contributes to a cumulative offset computation that assumes a fixed, sorted set of terms, inserting a term that would shift alphabetical ordering (and thus every downstream offset) would require recomputing the entire graph's weights — prohibitively expensive per-insert. Lucene instead batches new terms into a fresh, separately-frozen FST and periodically merges multiple FSTs together in a background job, removing duplicate term storage across generations. (A), (C), (D) all misdescribe the actual immutable-batch-and-merge strategy described in the lecture.

**VH3. Answer: B**
IVF's drift comes from a genuine data-distribution shift: new embeddings get assigned to the nearest *existing* centroid even as that assignment becomes progressively less representative of the overall data, degrading accuracy until clusters are rebuilt/retrained. Skip lists have no analogous drift concept — each key's tower height is decided once, independently, at insertion time via a coin flip, and never needs to be revisited or "retrained" as more keys are added; the structure's average-case balance holds up purely statistically across many independent coin flips. (A), (C), (D) all misattribute or invert the actual mechanisms.

**VH4. Answer: B**
Even in a non-unique index, compression still means a leaf match is only a "maybe" — the system must still chase the pointer to verify a real match against the original tuple, exactly as in the unique case. But because multiple tuples can share the same key, the system additionally has to continue traversing/scanning all entries associated with that key (not just confirm-and-stop after one match), since the compressed path alone cannot tell you how many real matches exist. (A), (C), (D) all either deny the extra work or incorrectly claim radix trees can't support non-unique indexing.

**VH5. Answer: B**
Pavlo's claim about relational systems beating graph databases is about which *architecture* executes exact, deterministic graph traversal (e.g., SQL:2023 property graph queries, columnar/matrix-style execution over adjacency representations) more efficiently — it says nothing about trading away correctness for speed via randomness or approximation, which is the defining feature of the bloom-filter/skip-list/HNSW pattern elsewhere in this lecture. (A) and (C) incorrectly import the approximate/probabilistic framing into a claim that's actually about deterministic execution efficiency. (D) is an unrelated, invented qualifier.
