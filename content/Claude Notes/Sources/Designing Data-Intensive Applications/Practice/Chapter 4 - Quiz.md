---
title: "Chapter 4 - Quiz"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 4
tags: [book-notes, quiz, ddia]
status: done
---

# Chapter 4 - Quiz

Multiple choice. No answers here, check [[Chapter 4 - Quiz - Answers]] once you've picked an answer for each. Chapter note: [[Chapter 4 - Storage and Retrieval]].

## Medium

**M1.** Per the chapter, what is an index?
A. A copy of the entire database kept for backup purposes
B. An additional structure, derived from primary data, that speeds up queries
C. A compression algorithm applied to stored values
D. A network protocol used between database replicas

**M2.** What is a memtable?
A. A file of key-value pairs sorted by key, stored on disk
B. An in-memory, sorted structure holding the most recent writes
C. A cache of query results shared across clients
D. The on-disk root page of a B-tree

**M3.** What does a tombstone record do in an LSM storage engine?
A. Permanently and instantly deletes a key from every segment
B. Marks a key as deleted, so compaction discards its earlier values
C. Reserves disk space for a future write
D. Prevents a key from ever being written again

**M4.** Per the chapter, what is the main design difference between B-trees and LSM-trees?
A. B-trees overwrite fixed-size pages in place; LSM-trees write immutable, append-only segments
B. B-trees are used only for analytics; LSM-trees are used only for OLTP
C. B-trees cannot support range queries; LSM-trees can
D. LSM-trees always run entirely in memory; B-trees always run on disk

**M5.** What is the core idea behind column-oriented storage?
A. Encrypting each column with a separate key
B. Storing all values from each column contiguously, instead of row by row
C. Replacing SQL with a column-specific query language
D. Storing only the first and last row of each column

**M6.** What is a vector embedding?
A. A compressed version of a relational table
B. A floating-point array representing a document's position in a semantic similarity space
C. A type of B-tree used specifically for text data
D. An index that stores only unique values in a column

## Hard

**H1.** A database can safely skip an entire SSTable without reading it from disk, based only on a quick check. What makes this possible, and what must be true?
A. A Bloom filter check says the key is definitely absent from that SSTable
B. A Bloom filter check says the key is probably present in that SSTable
C. The SSTable has not yet been compacted
D. The SSTable's sparse index contains every key

**H2.** A write-heavy application runs on spinning hard disks. Per the chapter, why would an LSM-tree likely outperform a B-tree here, more so than on modern SSDs?
A. HDDs cannot perform random writes at all
B. The gap between sequential and random write speed is especially large on HDDs, due to mechanical head movement
C. B-trees are incompatible with spinning disks
D. LSM-trees do not require a write-ahead log on HDDs

**H3.** A data warehouse query touches only 3 of a fact table's 150 columns but scans a billion rows. Why does the chapter say column-oriented storage helps here specifically?
A. It reduces the number of rows that match the query's WHERE clause
B. It allows the query to load only the 3 needed columns' bytes, instead of all 150
C. It converts the query into a graph traversal automatically
D. It eliminates the need for any indexes entirely

**H4.** Per the chapter, why is sorting a column store by whole rows (not independently per column) essential?
A. Independent per-column sorting is faster but uses more disk space
B. Without a shared row order across columns, you could no longer tell which values across different columns belonged to the same original row
C. SQL requires columns to be sorted alphabetically by column name
D. Independent sorting would violate the primary key constraint

**H5.** A team needs semantic "find similar documents" search, not exact keyword matching. Per the chapter, why is a regular inverted index (postings list) not the right tool for this?
A. Inverted indexes only work with numeric data, not text
B. An inverted index matches exact terms; it has no concept of semantic similarity between different words
C. Inverted indexes cannot be compressed
D. Inverted indexes require a graph database to function

## Very Hard

**V1.** Two systems have identical Bloom filter false-positive rates, but System A allocates 10 bits per key and System B allocates 20 bits per key. Per the chapter's stated rule of thumb, what should be true?
A. System B's false-positive rate should be roughly 100 times lower than System A's
B. System A and System B should have identical false-positive rates regardless of bits per key
C. System B's false-positive rate should be roughly 100 times higher than System A's
D. Bits per key has no effect on false-positive rate, only the number of hash functions does

**V2.** A storage engine needs to support instant, consistent point-in-time snapshots (e.g., for backups) with minimal extra work. Per the chapter's reasoning about immutability, which engine family has a structural advantage here, and why?
A. B-trees, because pages are small and easy to copy
B. LSM-trees, because segment files are immutable once written, so a snapshot just needs to record which files existed at that moment
C. Neither has any advantage; snapshotting always requires a full data copy
D. Column-oriented stores, because they compress better than row stores

**V3.** A compliance team needs assurance that a deleted user's data is fully gone from disk soon after a deletion request. Per the chapter, which storage engine family requires more careful handling to meet this requirement quickly, and why?
A. B-trees, because deleted pages are immediately zeroed out
B. LSM-trees, because a tombstone's effect may take a long time to propagate through all compaction levels, leaving old values on disk in higher levels
C. Neither engine family has any deletion-propagation delay
D. Column-oriented stores, because compression prevents any deletion at all

**V4.** A team is deciding between query compilation (JIT-compiled code per query) and vectorized processing (batch operators over column data) for their analytical engine. Per the chapter, what do both approaches have in common at the CPU level, despite differing implementations?
A. Both rely exclusively on random memory access patterns
B. Both avoid function calls entirely by never using operators
C. Both lean on sequential memory access, tight inner loops, and hardware parallelism to run efficiently on modern CPUs
D. Both require the data to be decompressed into row format before processing

**V5.** A table is sorted first by `region`, then by `date`, then by `customer_id` in a column store. Per the chapter's compression reasoning, which column should compress best, and why?
A. customer_id, because it has the most distinct values
B. region, because being the first sort key gives it the longest runs of repeated consecutive values
C. date, because dates are inherently more compressible than other data types
D. All three columns compress identically regardless of sort order
