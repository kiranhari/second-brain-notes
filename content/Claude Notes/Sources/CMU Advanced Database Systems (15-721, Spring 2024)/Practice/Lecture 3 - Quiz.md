---
title: "Lecture 3 - Quiz"
tags: [practice, database-systems, quiz]
---

# Lecture 3 — Quiz

Multiple-choice, three tiers. No answers in this file — see [[Lecture 3 - Quiz - Answers]].

## Medium

**M1.** In Dremel-style record shredding, what does the *definition level* of a stored value represent?
A. The total nominal nesting depth of the value's path in the schema, regardless of what's present
B. How many optional/repeated fields on the value's path are actually present (non-null)
C. The number of times the value's immediate parent field has repeated so far
D. The byte offset of the value within its column chunk

**M2.** Per the lecture, why were Parquet and ORC designed to rely heavily on heavyweight general-purpose compression (Z-standard, Snappy)?
A. Because CPUs in 2011-2012 could not perform SIMD operations at all
B. Because network and disk I/O were the dominant bottleneck relative to CPU at the time they were designed
C. Because the formats needed to guarantee byte-for-byte reversibility, which only block compressors provide
D. Because row stores require block compression to achieve any columnar benefit

**M3.** What is the core idea behind BtrBlocks's encoding selection process?
A. It always applies Z-standard first, then layers a lightweight encoding on top
B. It samples part of each column chunk and greedily tries all applicable lightweight encodings to pick the best one
C. It requires the user to manually specify the encoding scheme for each column ahead of time
D. It uses a fixed, static lookup table based solely on the column's declared SQL type

**M4.** What distinguishes FSST from traditional whole-string dictionary encoding?
A. FSST only works on numeric columns, not strings
B. FSST requires decompressing the entire column before any value can be read
C. FSST replaces frequently occurring substrings (up to 8 bytes) with single-byte codes, rather than mapping an entire string to one code
D. FSST eliminates the need for a symbol table entirely

**M5.** In the roaring bitmap scheme described in the lecture, what determines whether a given chunk is stored as a bitmap versus as an array of integers?
A. The total number of chunks in the column
B. Whether the chunk's key range starts at an even or odd number
C. Whether the number of set positions within that chunk crosses a density threshold
D. The data type of the column being indexed

**M6.** Why can't a column encoded with run-length encoding (RLE) be decoded directly using SIMD instructions?
A. RLE requires a data-dependent loop to expand a run of arbitrary length, which SIMD lanes can't express
B. RLE only works on string columns, and SIMD only supports integers
C. RLE values are always larger than a SIMD register can hold
D. RLE encoding is not deterministic, so results would differ between runs

**M7.** What is the primary design goal of FastLanes, as distinct from BtrBlocks?
A. FastLanes is a complete, self-contained file format meant to replace Parquet entirely
B. FastLanes focuses on maximizing SIMD data parallelism through tuple reordering, rather than being a full file format
C. FastLanes eliminates the need for any encoding scheme by storing raw values only
D. FastLanes is designed exclusively for string compression

## Hard

**H1.** A column chunk has a `Name` group that repeats three times in one document, where the second repetition contains a `Language` group that itself repeats twice. What repetition level would the *second* `Language`'s `Code` field receive, per the lecture's corrected understanding?
A. 0, because it's the first `Language` repetition of this particular `Name` occurrence
B. 1, because only the `Name` field has repeated so far
C. 2, because the repetition level records the depth of the structure that most recently repeated, which here is the `Language` level
D. 3, because three total repeated groups have occurred across the whole document

**H2.** Why does BtrBlocks deliberately avoid naive random sampling (picking individual scattered positions) when selecting an encoding scheme for a 64,000-value chunk?
A. Random sampling would make run-length encoding look artificially worse than it would perform on the real data, since it misses contiguous runs
B. Random sampling is computationally more expensive than scanning the entire chunk
C. Random sampling cannot be implemented without violating the chunk's row-group boundaries
D. Random sampling always produces exactly 64 values regardless of chunk size, which is too few to be meaningful

**H3.** A column of 32-bit integers is bit-sliced. A query filters `WHERE col < 1000` (a value whose top 22 bits, out of 32, are all zero). For a given tuple whose top 22 bits are *not* all zero, at what point can the engine determine this tuple cannot match, without the trick breaking correctness?
A. Only after inspecting all 32 bit slices, since early bits alone are never sufficient
B. As soon as it finds any one of those top 22 bit-slice positions where the tuple's bit is set to 1 while the predicate's corresponding bit is 0, since that proves the tuple's value exceeds the threshold
C. Only if the tuple's value is odd, since bit-slicing only works on odd integers
D. Never — bit-slicing cannot support range predicates, only equality

**H4.** Dictionary encoding and FSST are both string-compression techniques, but they target different weaknesses. Which statement correctly distinguishes when FSST offers a genuine advantage over dictionary encoding?
A. FSST is strictly worse than dictionary encoding in every case, so it should never be chosen
B. FSST helps most when cardinality is low and most values repeat exactly, which is exactly dictionary encoding's best case too
C. FSST helps when values share common substrings but don't repeat as whole strings often enough for dictionary encoding to compress well, and when partial/prefix matching needs to avoid full decompression
D. FSST only helps when the column contains exclusively numeric data represented as strings

**H5.** Why does FastLanes's "uniform transpose layout" reordering of tuples not violate any correctness guarantee a SQL application is entitled to rely on?
A. Because SQL applications are required by the standard to always specify ORDER BY
B. Because the relational model treats a relation as an unordered set, so no particular physical tuple order is ever guaranteed unless ORDER BY is used
C. Because FastLanes only reorders tuples within a single row, never across rows
D. Because the reordering is reversed before any query ever sees the data, so logically nothing changes

**H6.** In the lecture's worked BtrBlocks selection-overhead discussion, why is exhaustively trying every encoding scheme against the *entire* dataset (rather than a 1% sample) judged infeasible at real bulk-load scale?
A. Because most encoding schemes are mutually exclusive and cannot be compared directly
B. Because the computational cost of trying all schemes scales with data volume, making it cost-prohibitive at scales like a full petabyte load
C. Because only a sample can be stored in a file's footer
D. Because exhaustive search would require network access unavailable during bulk loading

## Very Hard

**V1.** Suppose a column chunk's "true" best encoding (evaluated against the full 64,000 values) is dictionary encoding with a 3% residual of genuinely unique outlier strings, but BtrBlocks's 1% sample happens to draw proportionally more outliers than the chunk's real outlier rate. What is the most precise description of the likely consequence?
A. The query will return incorrect results, since the wrong encoding corrupts data
B. BtrBlocks may select a less space-efficient but still correct encoding scheme for this chunk, trading some compression ratio for the (accepted) risk of an unrepresentative sample
C. The database will refuse to load the chunk at all until the sampling parameters are changed
D. BtrBlocks will automatically fall back to Z-standard whenever the sample looks unusual

**V2.** The lecture notes that FastLanes's SIMD-decoded delta-encoded output must be "sprayed" out to specific memory offsets during decoding, rather than written contiguously. Why is this scatter step necessary, given that FastLanes already reordered the data for SIMD-friendly *decoding*?
A. It isn't necessary; it's an optional optimization the paper mentions but doesn't require
B. Because the physical storage order (optimized for decode-time SIMD access) differs from the logical output order tuples need to occupy to preserve correct correspondence with other columns' offsets, so results must be un-reordered on the way out
C. Because SIMD registers cannot write their results to memory at all without an intermediate scatter operation
D. Because delta encoding always produces more output values than input values, requiring extra space

**V3.** Consider combining two techniques from this lecture: bit-slicing for early-predicate-exit, and FSST-style substring compression, applied to the *same* string column. Which statement best captures why this combination is conceptually awkward, based on the mechanisms described in the lecture?
A. Bit-slicing is defined over fixed-width integer bit positions across values of uniform width; FSST produces byte-level codes of effectively variable "meaning" per column (different symbols convey different substring lengths), so there is no single, meaningful per-position bit-slice to build without first picking a fixed-width encoded representation and sacrificing FSST's main benefit (partial matching without full decode)
B. The two techniques are entirely incompatible because FSST cannot be applied to any column that will later be queried
C. Bit-slicing can only be applied to columns with fewer than 256 distinct values, which excludes any column FSST would be used on
D. There is no conceptual tension; the lecture describes them as designed to be used together by default

**V4.** A student argues that because roaring bitmaps avoid false positives (unlike Bloom filters), they must also be more space-efficient than Bloom filters for every use case. Evaluate this reasoning against what the lecture actually establishes about roaring bitmaps.
A. The argument is correct: no false positives implies strictly better space efficiency in all cases
B. The lecture establishes that roaring bitmaps are exact set-membership structures requiring storage proportional to the actual data indexed (even if compressed/adaptive), whereas Bloom filters trade a tunable false-positive rate for a fixed, often much smaller, memory footprint — so neither dominates the other; roaring bitmaps and Bloom filters serve different accuracy/space tradeoffs, not a strict ordering
C. The argument is correct because roaring bitmaps use less memory than any array-based representation
D. The lecture states Bloom filters are strictly obsolete and should never be used instead of roaring bitmaps

**V5.** The lecture states that bit-weaving's horizontal layout pays "a one-bit penalty per tuple" for its padding bit. Combined with the earlier material on definition/repetition levels in record shredding (also described as "extra columns" with their own storage cost), what general principle do both techniques illustrate about physical-layer design tradeoffs?
A. Both techniques prove that extra metadata should always be avoided, since it adds overhead
B. Both techniques illustrate that a modest, bounded storage overhead paid for every value is frequently an acceptable price for enabling an otherwise-impossible fast operation (early predicate short-circuiting; avoiding full re-parsing of nested data) — the physical layer is free to spend bytes on structure the logical/SQL layer never sees
C. Both techniques only make sense for columns under 64,000 values
D. Both techniques were abandoned in practice because the overhead proved too costly, per the lecture
