---
title: "Chapter 1 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 1 — Quiz

No answers here — see [[Chapter 1 - Quiz - Answers]].

## Medium

1. Which component is responsible for picking the cheapest execution plan among several logically equivalent ones?
   - A) Transport subsystem
   - B) Query parser
   - C) Query optimizer
   - D) Buffer manager

2. What is the main limiting factor on the growth of in-memory databases, according to the chapter?
   - A) CPU cost of serialization
   - B) RAM volatility (lack of durability)
   - C) Network bandwidth between nodes
   - D) Lack of SIMD support

3. In a row-oriented store, what is the main cost of a query that only needs one column across many rows?
   - A) The engine cannot execute the query at all
   - B) Other fields in the same rows get paged in unnecessarily
   - C) The query must be rewritten in a different language
   - D) The data must first be decompressed twice

4. What makes an index "clustered"?
   - A) It is built over more than one column
   - B) It stores a hash of the key instead of the key itself
   - C) The data's physical order follows the index's key order
   - D) It is always a secondary index

5. In a hash-organized file, what determines which bucket a record belongs to?
   - A) The record's insertion timestamp
   - B) The hash value of the record's key
   - C) The size of the record in bytes
   - D) The order fields were declared in the schema

## Hard

6. A team stores all customer data in one engine optimized for whole-record point queries, then adds a nightly batch job computing per-column aggregates over billions of rows. Which statement best reflects the chapter's guidance?
   - A) One engine should always be used for both workloads to avoid complexity
   - B) The aggregate workload would benefit from a column-oriented secondary store, since it scans few columns over many rows
   - C) Row-oriented storage is always faster regardless of query shape
   - D) The point-query workload should be moved to a column store instead

7. Why does index-organized table (IOT) storage save at least one disk seek compared to a separate index + data file design?
   - A) IOTs use less disk space overall
   - B) The data record is stored inside the index itself, so locating the key also locates the record
   - C) IOTs do not require a search key
   - D) IOTs always fit entirely in memory

8. A secondary index uses direct file offsets to reference records. What operational cost does this impose that primary-key indirection avoids?
   - A) Slower reads on every lookup
   - B) Every secondary index must be updated whenever the record's physical location changes
   - C) The primary index becomes unnecessary
   - D) Range scans become impossible

9. Which of these is an example of the chapter's "ordering" axis being deliberately violated for a write-time optimization?
   - A) An index-organized table
   - B) A B-Tree with sibling pointers
   - C) Bitcask, which appends records in arrival order rather than key order
   - D) A clustered primary index

10. What distinguishes a wide column store (e.g., BigTable, HBase) from an analytical column-oriented database (e.g., ClickHouse)?
    - A) Wide column stores cannot use compression
    - B) Wide column stores group columns into families and store data row-wise within each family, optimized for key-based lookup rather than whole-column scans
    - C) Analytical column stores cannot be distributed
    - D) There is no real difference; the terms are interchangeable

## Very Hard

11. A storage engine keeps both a file offset and a primary key for every secondary index entry, validating the offset first and falling back to a primary-key lookup only on a mismatch. What tradeoff is this hybrid design primarily optimizing for?
    - A) Guaranteeing zero disk seeks under all conditions
    - B) Fast-path reads when the offset is still valid, with a fallback cost paid only when records have actually moved
    - C) Eliminating the need for a primary index entirely
    - D) Making all secondary indexes clustered

12. The chapter argues disk-based storage structures often form "wide and short" trees. Under which condition does the underlying justification for this shape weaken the most?
    - A) When records are small
    - B) When the storage medium is an NVMe SSD with low random-access penalty relative to sequential access
    - C) When the engine uses column-oriented layout
    - D) When the dataset fits entirely in the OS page cache

13. A system uses copy-on-write to implement immutability: an updated page is written to a new location rather than overwritten in place. Which of the following is the most precise description of what must also be true for this to be safe under a crash?
    - A) The old page must be deleted immediately after the write starts
    - B) Some durable, atomic marker (e.g., a log entry or pointer swap) must indicate the new page is valid before any cleanup of the old page occurs
    - C) The file system must support in-place overwrites
    - D) The page must be smaller than one disk block

14. Garbage collection reclaims space from pages shadowed by tombstones or newer versions. Which design choice most directly determines whether this process can run concurrently with normal reads, without those reads observing inconsistent data?
    - A) Whether the engine uses a hash-organized file
    - B) Whether reads can be served from either the old or new location consistently until the switch is made durable and atomic
    - C) Whether the index is clustered
    - D) Whether the engine is in-memory or disk-based

15. Two systems both claim "column-oriented storage," but one shows strong gains from SIMD aggregation and the other shows none. What is the most likely underlying cause of the difference?
    - A) One system is distributed and the other is not
    - B) One system stores same-typed column values truly contiguously in memory/disk; the other only logically groups columns but still interleaves storage, preventing vectorized access
    - C) One system uses tombstones and the other does not
    - D) One system has a clustered index and the other does not
