# Lecture 9 — Quiz

Related note: [[Lecture 9 - Vector Indexes Inverted Indexes Skip Lists and Bloom Filters]] · Answers: [[Lecture 9 - Quiz - Answers]]

## Medium

**M1.** What is the key functional difference between an "index" and a "filter" as defined at the start of this lecture?
A) An index is always faster than a filter
B) A filter only answers set membership (yes/no); an index gives the exact location of the matching data
C) A filter can only be used on numeric columns
D) An index never returns false positives, while a filter always does

**M2.** Which guarantee does a bloom filter make, without exception?
A) It never returns a false positive
B) It never returns a false negative
C) It supports deletion natively
D) It always returns the exact location of a key

**M3.** Why can a plain bloom filter not support key deletion?
A) Deletion is disallowed by the API for licensing reasons
B) Clearing a key's bits could also clear bits shared by other still-present keys, introducing false negatives
C) Bloom filters are stored on read-only media
D) Deleting a key would require rehashing the entire structure

**M4.** In a skip list, what determines whether a given key gets a pointer ("tower" entry) at a higher level?
A) The order in which keys were inserted
B) A deterministic rebalancing rule, exactly like a B+Tree
C) A coin flip performed at insertion time for that key
D) The key's numeric value modulo the number of levels

**M5.** What does the "span" of a trie refer to?
A) The total number of keys stored
B) The number of bits/digits represented at each level of the trie
C) The height of the resulting tree
D) The number of hash functions used

**M6.** What is the defining idea of an inverted index?
A) It stores the entire column value as the index key, like a B+Tree
B) It builds an index on individual terms/words extracted from a column, mapping each term to a posting list of matching records
C) It only works on numeric columns
D) It replaces the need for a page directory

## Hard

**H1.** A radix tree is a vertically compressed trie. What new behavior does this compression introduce that an uncompressed trie does not have?
A) It can no longer support inserts
B) Reaching a leaf node may be a false positive, requiring a follow-up pointer-chase to confirm the key truly matches
C) It becomes slower than a B+Tree for all workloads
D) It loses the O(k) lookup property entirely

**H2.** A skip list insert and a skip list delete proceed in opposite structural order. Which statement correctly describes this?
A) Both insert and delete work top-down
B) Insert links the new key bottom-up (bottom level first, so it's safely findable even before upper towers are wired); delete unlinks top-down (upper pointers first, then the bottom)
C) Both insert and delete work bottom-up
D) Insert works top-down; delete works bottom-up

**H3.** Postgres's GIN index converts a term's posting list from a flat array into another B+Tree. Under what condition does this conversion happen, and why?
A) It happens immediately on index creation, regardless of term frequency
B) It happens once the number of records matching that term exceeds a threshold, to avoid an expensive sequential scan through a very long flat array
C) It happens only when the table is vacuumed
D) It never happens — GIN posting lists are always flat arrays

**H4.** The lecture states that HNSW's layered graph structure "smells like" a skip list. What specific mechanism do the two structures actually share?
A) Both use deterministic splits and merges to stay balanced
B) Both assign items to higher structural levels via a coin flip, so higher levels hold progressively fewer entries and support faster coarse-grained traversal
C) Both are stored exclusively on disk
D) Both guarantee exact, non-approximate results

**H5.** Why does a trie/radix tree outperform a B+Tree specifically for point lookups on keys that do NOT exist in the data set?
A) Tries never need to check more than one node regardless of key length
B) A trie can stop immediately at the first digit/bit that has no matching branch, while a B+Tree must still traverse to a leaf node to confirm a key's absence
C) B+Trees cannot represent absent keys at all
D) Tries store a bloom filter at the root for this exact purpose

**H6.** A vector index query also wants to filter on a scalar metadata column (e.g. `year > 2005`) alongside the embedding similarity search. What does the lecture say about the best order to apply these two conditions?
A) Always filter on the scalar condition first, then run the embedding search
B) Always run the embedding search first, then filter on the scalar condition
C) There is no universally correct order — it's explicitly left as an open trade-off
D) The two conditions must always be applied in separate queries

## Very Hard

**VH1.** A cuckoo filter and a counting bloom filter both support deletion. What is the structural difference in how each achieves this?
A) They are identical in implementation
B) A counting bloom filter replaces each bit with a small counter that can be decremented; a cuckoo filter stores a small fingerprint of the key (not the raw bits) in cuckoo-hash buckets, and removes the fingerprint on delete
C) Neither actually supports true deletion
D) A cuckoo filter uses more hash functions than a counting bloom filter, which is the only difference

**VH2.** Lucene's Finite State Transducer (FST) dictionary is immutable once built. Combine this fact with the lecture's described maintenance strategy to explain why inserting one new term does NOT trigger an in-place edit of the existing FST.
A) Lucene silently drops new terms until the next major version
B) Because edge weights encode cumulative offsets into a sorted dictionary, inserting a term that changes alphabetical ordering would require recomputing every downstream weight — so new terms instead accumulate into a fresh FST that's later merged with older ones in the background
C) FSTs are rebuilt from scratch on every single insert, which is why they're considered immutable
D) Lucene stores terms unsorted specifically to avoid this problem

**VH3.** IVF-based vector indexes and skip lists both face a "drift" or "imbalance" problem as new data is inserted over time. Compare the two: what causes drift in each, and how does each system's described mitigation differ?
A) Both drift for the same reason (hash collisions) and are both fixed by rehashing
B) IVF drifts because new embeddings are assigned to existing centroids that no longer reflect the data's true distribution (fixed by building new partitions and periodically merging/retraining); skip lists don't "drift" in this sense at all — each key's level assignment is independently randomized at insertion and never needs retraining
C) Skip lists drift because of centroid imbalance; IVF never drifts because K-means is deterministic
D) Neither structure has any maintenance concern after initial construction

**VH4.** A radix tree is used as an index (not a filter) for a non-unique secondary index, where multiple tuples can share the same key. After a compressed-path lookup lands on a leaf pointer, what ADDITIONAL work is required compared to a unique index case, and why does this relate to the §4 "false positive from compression" mechanism?
A) None — non-unique indexes behave identically to unique ones at the leaf
B) The system must still verify the matched key against the original tuple (as with any compressed radix tree lookup) AND then continue scanning/following all entries for that key, since compression only confirms "maybe this key," not "this is the only match"
C) Non-unique indexes cannot be built on radix trees at all
D) The compression step is skipped entirely for non-unique indexes

**VH5.** The lecture argues relational systems with native property-graph query support can outperform dedicated graph databases. Using the first-principles reasoning from this lecture's note (probabilistic/approximate structures trade exactness for speed), explain why this particular claim is NOT an instance of that same trade-off pattern.
A) It is the same trade-off — relational systems also return approximate results for graph queries
B) It is a different kind of claim entirely: it's about which storage/query-engine architecture executes exact, deterministic graph traversal more efficiently (e.g. via columnar/matrix-style execution), not about trading correctness for speed via randomness or approximation
C) Property graph queries are inherently probabilistic, just like bloom filters
D) The claim only holds for single-threaded graph traversal
