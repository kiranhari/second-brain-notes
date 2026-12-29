---
title: "Lecture 2 - Quiz"
tags: [practice, quiz, cmu-adb, lecture2]
---

# Lecture 2 — Quiz

No answers here — see [[Lecture 2 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, why doesn't an OLAP system typically need a B+tree or similar point-lookup data structure for its primary access pattern?
A. OLAP systems never support WHERE clauses
B. OLAP's primary access pattern is sequential scans over large chunks of data for aggregate information, not finding individual tuples
C. B+trees are too slow to build during bulk loads
D. OLAP systems only ever query a single column at a time

**M2.** What is the defining structural difference between NSM (row store) and DSM (pure column store)?
A. NSM uses pages; DSM has no concept of pages at all
B. NSM stores a tuple's attributes contiguously; DSM stores each attribute's values contiguously across tuples
C. DSM only works with fixed-size tables; NSM supports dynamic schemas
D. NSM is used only by OLAP systems; DSM is used only by OLTP systems

**M3.** Why does DSM require values within a column to be fixed-length, per the lecture?
A. Variable-length values cannot be compressed at all
B. Fixed length lets the system compute offsets with simple arithmetic to jump directly to a given row's value in another column file
C. The underlying file system requires all files to contain fixed-size records
D. Fixed length is required only for string columns, not numeric ones

**M4.** What does PAX add on top of pure DSM, according to the lecture?
A. It removes the need for any metadata in the file
B. It reintroduces tuple-level spatial locality by grouping a batch of tuples (a row group) and laying out that batch's data by column within the group
C. It eliminates the need for dictionary encoding
D. It converts all data back to row-oriented storage for faster writes

**M5.** Why do Parquet and ORC store file metadata (the footer) at the end of the file rather than the beginning?
A. End-of-file metadata loads faster on spinning disks
B. The metadata's final size isn't known until all data is written, and the underlying append-only file systems (HDFS/S3) don't support in-place updates to already-written bytes
C. It is a legacy requirement from the original HDF5 scientific-computing format
D. Placing metadata at the end allows the file to be read in parallel by multiple threads simultaneously

**M6.** What is the key distinction between an index and a filter, as the lecture defines them?
A. An index is probabilistic; a filter is always exact
B. An index tells you where something is (or that it exists with a location); a filter only tells you whether something could exist or definitely doesn't, without location
C. Indexes are used only in OLTP; filters are used only in OLAP
D. There is no real difference; the terms are used interchangeably in the lecture

**M7.** What does a Bloom filter guarantee, according to the lecture?
A. No false positives, but possible false negatives
B. No false negatives, but possible false positives
C. Both false positives and false negatives are possible with equal probability
D. Neither false positives nor false negatives are possible

## Hard

**H1.** A column chunk's dictionary in Parquet exceeds 1MB partway through being written. What happens next, per the lecture?
A. The entire column chunk is discarded and rewritten using ORC's format instead
B. Parquet stops dictionary-encoding that column chunk and falls back to plain (uncompressed) encoding for the remaining values
C. Parquet automatically switches to run-length encoding exclusively for the rest of the chunk
D. The write operation fails with an error requiring manual intervention

**H2.** Why does ORC only dictionary-encode strings while Parquet dictionary-encodes essentially all types (including floats), and what did the lecture's own real-data research find about this difference?
A. ORC's choice is correct because floats never benefit from dictionary coding — this is settled and uncontroversial
B. ORC's string-only approach follows "common sense" (repetition is expected in strings, not numbers), but the lecture's own research found Parquet's blanket approach often compresses float-heavy workloads (like ML weights) better than expected
C. Parquet dictionary-encodes floats only as a fallback when RLE fails, never as a primary strategy
D. The difference is purely cosmetic and has no measurable effect on compression or query performance

**H3.** In the real-data study the lecture cites, Parquet was found to be consistently faster than ORC on realistic query workloads (scans, range scans, point queries) even though ORC sometimes compressed better. What is the mechanistic explanation the lecture gives for this?
A. Parquet files are always smaller in absolute byte count, which trivially makes every operation faster
B. ORC's support for four candidate encoding schemes per chunk requires runtime branching to determine which scheme is active, and this branching causes CPU branch mispredictions that outweigh ORC's compression advantage
C. ORC's library implementation has a licensing restriction that artificially throttles read throughput
D. Parquet always uses fewer row groups than ORC, so there is simply less data to scan per query

**H4.** Per the lecture's discussion of row-group sizing trade-offs, what specifically goes wrong with an extremely large row group (tens of gigabytes), beyond the (dismissed) concern about running out of disk space?
A. Zone maps become close to useless because their value range spans too much of the data, and the entire oversized row group must be pulled into memory before processing can begin
B. Large row groups cannot be read from S3 at all, only from local file systems
C. Large row groups require every column to use the same encoding scheme
D. Large row groups make dictionary encoding mandatory for every column in that row group

**H5.** What is "record shredding," as introduced via the Dremel paper, and how does it differ from treating nested/semi-structured data as an opaque text blob?
A. It converts nested data to CSV before storage, matching the lecture's general CSV recommendation
B. It splits every level of a nested document's path into its own separate column, accompanied by repetition and definition level columns, so queries can scan flattened columns directly instead of re-parsing the full nested structure on every access
C. It requires flattening all nested data into a single wide row with one column per possible nested field across the entire dataset's schema
D. It is a compression algorithm applied after the data has already been stored as JSON text

## Very Hard

**V1.** The lecture describes a hypothetical (not implemented in Parquet/ORC) scheme where a file format exposes its dictionary directly to the query engine, citing Google's Artus format as a real example. For a query `SELECT COUNT(*) FROM t WHERE name = 'Zara'`, if the dictionary for the relevant column chunk does NOT contain the value `'Zara'` at all, what can the query engine correctly conclude, and why is this different from what a Bloom filter alone could tell it?
A. It can conclude `'Zara'` might still exist, because dictionaries can have collisions just like Bloom filters
B. It can conclude with certainty that no row in that chunk has `name = 'Zara'`, because the dictionary is the literal exhaustive set of distinct values present — unlike a Bloom filter, there is no false-positive risk in this direction, since the dictionary isn't probabilistic
C. It can conclude the chunk must be corrupted, since every value should always appear in the dictionary
D. It can conclude only that `'Zara'` doesn't start with the same prefix as any dictionary entry, nothing more

**V2.** The lecture argues that block compression (Snappy/Zstandard) "made sense in 2013... but doesn't make sense anymore" on modern hardware. Which of the following best captures the actual logical structure of this argument as presented in the lecture, including its evidentiary basis?
A. The lecture directly benchmarked Snappy on/off on identical modern hardware and reported the exact latency delta
B. The argument is inferred from a hardware-trend premise (CPU now comparatively scarcer than I/O bandwidth) combined with the independently measured finding that ORC's extra decode-time branching (a different source of CPU overhead, not block compression itself) already erodes a compression-ratio advantage — the block-compression claim itself is argued from the same hardware-trend logic but not isolated as its own measured variable in this lecture
C. The argument rests entirely on the 1MB dictionary-size cutoff measured in the real-data study
D. The lecture's claim is based on a controlled experiment comparing Parquet with Snappy against Parquet with Zstandard only, with no claim made about removing block compression entirely

**V3.** Suppose a column chunk uses a sorted dictionary and byte-offset-based codes (not position-based with a hash table), as Arrow is described as doing. A student's reasoning in the lecture was "you could have an array that's the opposite of the array, like an index," intending to avoid needing a hash table for position-based codes — and the lecture says this doesn't work. Why not, per the mechanical reason given?
A. Because Arrow never uses sorted dictionaries, making the premise invalid
B. Because dictionary entries are variable-length (e.g., strings of different lengths), so a simple fixed-stride reverse-index array can't correctly map a position back to a byte location without effectively re-deriving the offsets anyway
C. Because reverse-index arrays are only valid for numeric dictionaries, never string dictionaries
D. Because sorted dictionaries make position-based lookup faster than offset-based lookup, eliminating the need to solve this problem at all

**V4.** The lecture's cited real-data research used Arrow's implementations of Parquet and ORC specifically "because they wanted the best-performing available implementation in C++," rather than the original reference libraries. What complication does the lecture explicitly acknowledge this introduced for the study's conclusions?
A. None — Arrow's implementations were found to perfectly match the original Java reference implementations in every respect
B. Arrow's own implementations had uneven feature support (e.g., missing SIMD support in places, a notably weaker ORC implementation than its Parquet implementation), making a truly apples-to-apples comparison between the formats genuinely difficult to construct
C. Arrow does not support ORC at all, so the ORC results in the study were simulated rather than measured
D. The Arrow implementations were written in Python, introducing interpreter overhead that invalidated all timing comparisons
