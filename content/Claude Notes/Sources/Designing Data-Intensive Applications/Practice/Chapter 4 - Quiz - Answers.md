---
title: "Chapter 4 - Quiz - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 4
tags: [book-notes, quiz, answers, ddia]
status: done
---

# Chapter 4 - Quiz - Answers

Answer key and explanations for [[Chapter 4 - Quiz]].

## Medium

**M1. Correct: B.** An index is an additional structure derived from the primary data, used purely to speed up queries. (A) describes a backup, a different concept. (C) and (D) are unrelated mechanisms the chapter never equates with indexing.

**M2. Correct: B.** The memtable is the in-memory sorted structure holding the most recent writes, before being flushed to disk as an SSTable. (A) describes an SSTable instead. (C) and (D) are unrelated structures.

**M3. Correct: B.** A tombstone marks a key as deleted so that compaction knows to discard earlier values for that key. (A) overstates it, deletion isn't instant or permanent until compaction propagates the tombstone fully. (C) and (D) are invented, unrelated functions.

**M4. Correct: A.** This is the chapter's own stated core distinction: B-trees overwrite fixed-size pages in place; LSM-trees write immutable, append-only segments merged later. (B) is false, both are used across OLTP and other contexts, the analytics/OLTP split is a separate topic. (C) is false, both support range queries, just with different performance characteristics. (D) is an invented, false claim about memory-only operation.

**M5. Correct: B.** Column-oriented storage means storing each column's values contiguously, instead of storing whole rows together. (A), (C), and (D) are unrelated, invented mechanisms.

**M6. Correct: B.** A vector embedding is a floating-point array representing a document's position in an abstract, semantic similarity space. (A), (C), and (D) are unrelated, invented definitions.

## Hard

**H1. Correct: A.** The chapter is explicit: if a Bloom filter says a key is absent, the engine can safely skip that SSTable, since it's certain not to contain the key. (B) is the opposite case, a "probably present" result requires an actual lookup, not a skip. (C) and (D) are unrelated, invented conditions.

**H2. Correct: B.** The chapter specifically attributes the HDD-vs-SSD difference to mechanical head movement: a random write on an HDD requires physically repositioning the disk head, taking milliseconds, an eternity computationally, while SSDs lack this specific mechanical limitation (though they still have a smaller sequential-vs-random gap for other reasons). (A) is false, HDDs can perform random writes, just more slowly. (C) is an invented, false claim. (D) is an invented, unsupported claim about write-ahead logs.

**H3. Correct: B.** The chapter's own reasoning: a query only needs 3 of 150 columns, and column-oriented storage lets it load only those 3 columns' bytes, instead of all 150, directly reducing disk I/O regardless of row count. (A) misattributes the benefit to row filtering, a separate mechanism. (C) is an invented, unrelated claim. (D) is false, column stores still use indexes and sort order.

**H4. Correct: B.** The chapter states this directly: columns must be sorted as whole rows together, because reconstructing a row relies on the kth entry in every column belonging to the same original row; independent per-column sorting would destroy that correspondence entirely. (A) invents an unsupported trade-off. (C) and (D) are invented, unrelated claims.

**H5. Correct: B.** Full-text/postings-list indexes match exact terms (or close variants via edit distance), they have no built-in notion of semantic closeness between different words with similar meaning, which is precisely why the chapter introduces vector embeddings as a separate technique for true semantic search. (A) is false, inverted indexes are built specifically for text. (C) and (D) are invented, unrelated claims.

## Very Hard

**V1. Correct: A.** The chapter's stated rule of thumb: every additional 5 bits per key reduces the false-positive probability roughly tenfold, so going from 10 to 20 bits per key (two additional 5-bit increments) should reduce the false-positive rate by roughly 10×10, about 100-fold. (B) ignores the chapter's explicit bits-per-key relationship. (C) inverts the direction, more bits should mean fewer, not more, false positives. (D) contradicts the chapter directly, which ties false-positive rate explicitly to bits allocated per key.

**V2. Correct: B.** The chapter states this directly: because LSM segment files are immutable once written, a snapshot just needs to record which segment files existed at that point in time, without needing to actually copy them, as long as they aren't later deleted. (A) is backwards, the chapter specifically notes that B-trees' overwritten pages make efficient snapshotting *harder*, not easier. (C) contradicts the chapter's explicit point about immutability's snapshot advantage. (D) is an invented, unrelated claim about compression.

**V3. Correct: B.** The chapter states directly that in most LSM storage engines, a deleted record may still exist in higher levels until the tombstone has propagated through all compaction levels, which can take a long time, a genuine compliance concern the chapter names explicitly. (A) is an invented, false claim about B-tree deletion. (C) contradicts the chapter's own stated caveat. (D) is an invented, unrelated claim about column stores.

**V4. Correct: C.** The chapter lists this explicitly as shared ground between both approaches: preferring sequential over random memory access, using tight inner loops to keep the CPU pipeline busy, and exploiting parallelism (multithreading, SIMD). (A) is the opposite of what's stated. (B) misdescribes vectorized processing, which specifically *does* use predefined operators, just applied in batches. (D) contradicts the chapter's explicit point that both approaches can operate directly on compressed data without decoding it first.

**V5. Correct: B.** The chapter explains that sorting is applied to whole rows in sort-key priority order, so the *first* sort key (region here) ends up with the longest runs of identical consecutive values after sorting, directly enabling the most effective run-length-style compression; later sort keys get progressively more "jumbled" and compress less well. (A) misattributes the mechanism to distinct-value count rather than sort position. (C) is an invented, unsupported datatype claim. (D) contradicts the chapter's explicit point that sort order materially affects compression effectiveness.
