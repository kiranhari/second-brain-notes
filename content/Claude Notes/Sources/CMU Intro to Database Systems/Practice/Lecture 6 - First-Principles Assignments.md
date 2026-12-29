---
title: "Lecture 6 - First-Principles Assignments"
tags: [first-principles, cmu-db, lecture6]
---

# Lecture 6 — First-Principles Assignments

1. **Derive the column-store I/O win from scratch.** Starting only from the premise "an I/O operation costs the same whether it reads 1 attribute or all attributes of a tuple's page," and the premise "a query only needs K out of N total attributes of a table," derive an expression for the fraction of wasted I/O a row store (NSM) pays for such a query versus a pure column store (DSM). Then explain, from first principles, why PAX's row-group-then-column-chunk hybrid does *not* fully recover DSM's savings in the general case — identify specifically what extra cost PAX reintroduces relative to pure DSM, and why that cost is still usually worth paying.

2. **Ground compression-ratio limits in redundancy, not algorithm choice.** Argue from first principles why no lossless compression algorithm, however clever, can shrink a column of N genuinely random (uniformly distributed, no repeats, no correlation) fixed-width integers below roughly N times their bit-width. Then use this to explain precisely why the lecture's claim ("columnar data compresses better than row data") is really a claim about *reduced entropy/redundancy from domain homogeneity*, not a claim that any particular algorithm (RLE, dictionary, etc.) is inherently superior — i.e., show that if a column's values were truly random within their domain, none of this lecture's five named schemes would help at all.

3. **Identify the boundary condition where dictionary encoding's insert cost dominates its read benefit.** The lecture states dictionary encoding is popular partly because "OLAP data is mostly immutable," making expensive dictionary re-sorts on insert rare in practice. Construct a workload description (insert rate, dictionary cardinality, and read/write ratio) under which an order-preserving dictionary's insert-time re-compression cost would exceed the query-time benefit of keeping it sorted, and state which specific part of the system (the dictionary itself, the compressed column, or the patch/overflow mechanism) would need to change to make dictionary encoding viable again under that workload.
