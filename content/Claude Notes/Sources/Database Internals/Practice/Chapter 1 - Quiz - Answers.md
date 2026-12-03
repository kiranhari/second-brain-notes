---
title: "Chapter 1 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 1 — Quiz — Answers

Questions in [[Chapter 1 - Quiz]].

## Medium

1. **C — Query optimizer.** The query parser only parses/validates; the optimizer is explicitly the component that eliminates redundant query parts and selects the cheapest execution plan using statistics and data placement.
2. **B — RAM volatility (lack of durability).** The chapter states this directly: RAM prices falling makes memory more attractive, but volatility (not cost alone) is named as the main limiting factor, since crashes/power loss destroy unprotected RAM contents.
3. **B — Other fields in the same rows get paged in unnecessarily.** Row-oriented storage keeps whole records together in a block; fetching one column still pages in the whole block, wasting I/O on fields you didn't ask for.
4. **C — The data's physical order follows the index's key order.** This is the chapter's precise definition of "clustered," independent of whether the index is primary or secondary (though secondary indexes are nonclustered by definition).
5. **B — The hash value of the record's key.** Hash-organized files place records into buckets keyed by the key's hash value, not by timestamp, size, or schema order.

## Hard

6. **B.** This mirrors the chapter's own decision rule directly: aggregates over a subset of columns across many rows favor column-oriented storage, even when the primary OLTP engine remains row-oriented for point queries. The question isn't "replace one with the other" — it's recognizing each workload's natural fit.
7. **B.** In an IOT, the data record lives inside the index itself; once the key is located during the index traversal, the record is already found — no second file access is needed, unlike a separate data file design.
8. **B.** Direct offsets are fast to read but brittle to write: any record relocation (compaction, defragmentation) requires updating every index that references it directly, which is exactly the cost primary-key indirection avoids by only updating the primary index.
9. **C — Bitcask.** Bitcask (and WiscKey) deliberately store records in append/arrival order rather than preserving key order, trading range-scan efficiency for write-time simplicity and speed — a direct example of the "ordering" axis being intentionally sacrificed.
10. **B.** Wide column stores (BigTable-style) group related columns into column families stored separately, but store data row-wise *within* each family, optimized for retrieval by key — a fundamentally different goal from an analytical column store's single-column full scans.

## Very Hard

11. **B.** The hybrid design is optimized for the common case (offset still valid → one seek, no indirection cost) while accepting the indirection cost only in the rarer case where the record has actually moved — a classic "optimize for the expected case, fall back for the exception" design.
12. **B.** The "wide and short" tree argument is grounded in disk seek cost being the dominant penalty to minimize. NVMe SSDs substantially narrow the gap between random and sequential access cost, directly weakening (though not eliminating — block-level I/O granularity still matters) the specific justification the chapter gives, which was written with HDD-era assumptions more implicit than stated.
13. **B.** Copy-on-write is only crash-safe if there's a durable, atomic signal (a log entry, or an atomically-swapped pointer) establishing the new page as authoritative *before* the old page can be reclaimed — otherwise a crash mid-way leaves an ambiguous state. Immediately deleting the old page (A) would make the design strictly less safe, not more.
14. **B.** Concurrent garbage collection is only safe if in-flight reads can consistently resolve to either the pre-GC or post-GC location until the switch is both atomic and durable — this is an invariant about read/write coordination, not a property of file organization (A, C) or storage medium (D).
15. **B.** "Column-oriented" in name only (logical grouping without true contiguous physical storage) won't produce SIMD gains, because vectorized instructions need values of the same type genuinely adjacent in memory/disk — the difference described is about physical layout fidelity to the columnar model, not distribution, tombstones, or indexing.
