---
title: "Lecture 6 - Quiz"
tags: [quiz, cmu-db, lecture6]
---

# Lecture 6 — Quiz

## Medium

1. Which of the following best characterizes an OLTP workload compared to OLAP?
   A. Few operations, each touching a huge amount of data, mostly reads
   B. Many operations, each touching a small amount of data, mix of simple reads and writes
   C. Few operations, each extremely complex, run only once a year
   D. Many operations, each requiring a full table scan

2. In the N-ary Storage Model (row store), how are a tuple's attributes physically arranged?
   A. Spread across separate pages, one page per attribute
   B. Stored contiguously together within a page
   C. Stored only in a separate dictionary structure
   D. Stored in sorted order by attribute name

3. What is the primary performance problem row stores have with analytical queries?
   A. They cannot use indexes at all
   B. Unneeded attributes for a tuple get read into memory anyway because they're stored with the needed ones
   C. They cannot perform aggregations
   D. They require a separate database engine entirely

4. What does PAX stand for, and what does it do?
   A. Partition Attributes Across — horizontally partitions tuples into row groups, then stores data column-by-column within each group
   B. Parallel Attribute eXchange — distributes attributes across multiple physical machines
   C. Page Allocation eXtension — a technique for allocating larger buffer pool pages
   D. Primary Attribute indeX — an index structure for primary keys only

5. Why must all compressed values in a columnar compression scheme be fixed-length?
   A. Fixed-length values compress better than variable-length ones in general
   B. The database needs to compute direct offsets to jump to a given tuple's position within a column array
   C. Disk drives can only write fixed-length blocks
   D. SQL requires all column types to be fixed-length by standard

6. What is the defining feature of run-length encoding (RLE)?
   A. It stores a small integer code in place of each repeated string value
   B. It replaces a run of repeated values with a single (value, offset, length) triplet
   C. It stores only the difference between consecutive values
   D. It maintains one bitmap per distinct value

## Hard

1. Why does the lecture explicitly warn against embedding tuple IDs directly within column values (as Data Allegro did) to support row reconstruction in a column store?
   A. It makes updates impossible
   B. It requires maintaining a separate index to map IDs to positions, adding overhead and complexity the fixed-length-offset approach avoids
   C. It is illegal under most storage patents
   D. It only works for columns containing floating-point numbers

2. A column of boolean values is heavily skewed (95% "no", 5% "yes") but stored in random, unsorted order across tuples. What happens if you apply run-length encoding directly to this column without sorting first?
   A. RLE achieves near-perfect compression regardless of order
   B. RLE may produce output that is the same size or larger than the original, because frequent short runs each still require a full (value, offset, length) triplet
   C. RLE automatically sorts the data internally before compressing
   D. RLE cannot be applied to boolean columns at all

3. In bit-packing with a patch table ("mostly encoding"), why is a sentinel value (e.g., all bits set to 1) used instead of simply storing every value's real width when an outlier appears?
   A. To keep all packed values at the same fixed narrow width, with only outliers paying the cost of an extra patch-table lookup
   B. Because sentinel values are required by the SQL standard
   C. To make the compressed data lossy
   D. Because all-ones patterns compress better than other bit patterns

4. Why does the lecture claim that choosing the single best column to sort a table by, in order to maximize compressibility (e.g., for RLE) across *all* columns, is an NP-hard problem?
   A. Because sorting itself is an NP-hard operation
   B. Because a sort order that clusters repeated values well for one column can scatter the values of other columns, and there is no efficient way to find the globally optimal trade-off across all columns simultaneously
   C. Because NP-hardness only applies to string columns
   D. Because dictionaries cannot be sorted in less than exponential time

5. Why does keeping a dictionary encoding's code-to-value mapping sorted by original value (order-preserving) matter for query execution, beyond just saving space?
   A. It allows range and prefix predicates on the original value (e.g., `BETWEEN`, `LIKE 'and%'`) to be translated into a code range and evaluated as fast integer comparisons on the compressed column
   B. It is required for the dictionary to be lossless
   C. It allows the dictionary to be stored without any index at all
   D. It eliminates the need for a patch table in bit-packing

6. Why is PAX described as solving a problem that pure DSM has, while still preserving DSM's main analytical advantage?
   A. PAX eliminates compression entirely, making queries faster by avoiding decompression overhead
   B. PAX keeps a tuple's attributes close together (within one row group) for cheaper full-row reconstruction, while still storing data column-by-column within that row group so column-skipping for partial-column queries still works
   C. PAX stores every tuple twice, once as a row and once as a column, doubling storage but eliminating all read costs
   D. PAX removes the need for row groups entirely by using a single global column layout

## Very Hard

1. A column store engine processes a query with predicate `WHERE name LIKE 'and%'` against a dictionary-encoded, order-preserving `name` column. Describe the two-step process the engine can use to evaluate this without decompressing the entire column, and identify the one case where it must still touch the original (undictionary-encoded) data.
   A. It must always fully decompress the column first; dictionary encoding provides no benefit for LIKE predicates
   B. It translates the prefix bound into a code range by scanning the (small) sorted dictionary, then scans the compressed column using fast integer comparisons against that code range; it only needs the original string values if the query must return the actual name values (not just a count or boolean match)
   C. It applies the LIKE predicate directly to the integer codes without consulting the dictionary at all, since codes are always alphabetically meaningful
   D. It decompresses only the first matching row and infers the rest by extrapolation
   
2. Consider a table compressed with delta encoding on a near-monotonic timestamp column, further composed with RLE on the resulting deltas. Explain structurally why this composition can achieve a smaller result than either scheme applied alone, using the lecture's own 320-bit to 96-bit example as a reference point for the kind of effect being described (not the exact numbers).
   A. Delta encoding converts absolute values into small, often-repeating differences; RLE then collapses runs of identical deltas (e.g., many consecutive "+1" steps) that would not have been identical in the original absolute-value column, producing compression neither scheme could achieve alone
   B. RLE must always run before delta encoding, and running them in the reverse order described is not actually valid
   C. The two schemes achieve identical compression on their own; composing them has no measurable additional benefit
   D. Delta encoding and RLE cannot be legally composed because both require fixed-length output independently

3. Explain why, structurally, a column store engine can apply a bitwise AND or vectorized bit-shift instruction across a bitmap-encoded column to compute an aggregate (e.g., "count where is_dead = yes") faster than scanning an equivalent integer-encoded column value-by-value, per the lecture's framing.
   A. Bitmaps are always smaller in total bytes than integer columns, so the speed difference is purely due to less data being read from disk
   B. Modern CPUs can process a wide vector of bits in very few instructions (bit-shifting/vectorized operations), whereas comparing individual integer values one at a time requires a separate comparison instruction per value
   C. Integer columns cannot be vectorized under any circumstances due to CPU architecture limitations
   D. Bitmaps eliminate the need for any aggregation logic since the answer is precomputed at write time

4. Why does the lecture frame InnoDB's "mod log" per compressed page as conceptually similar to the delta/mod areas seen in LSM-tree storage (Lecture 5), despite InnoDB not being a log-structured engine?
   A. Both defer applying a change to the "true," fully-materialized/decompressed form of the data, instead appending the change cheaply and reconciling it later — only InnoDB restricts this pattern to a single page's mod log rather than a whole log-structured tree
   B. Both require the same exact file format (SS-tables) to function
   C. InnoDB's mod log is literally implemented using RocksDB internally
   D. Both techniques are deprecated and no longer used in production systems

5. A table's `age` column is declared as a 32-bit integer but bit-packed down to 8 bits for all values except one outlier of 999999, which is patched. A new row is inserted with age value 300 (which also doesn't fit in 8 bits, but isn't the same as the existing patched value). What must happen, and why can't the engine simply reuse the existing sentinel/patch-table entry for 999999?
   A. The new value must get its own patch-table entry at its own offset, because the patch table maps specific offsets to specific outlier values — it is not a single shared slot for "any outlier," so a different outlier value needs its own entry even though both trigger the same sentinel bit pattern
   B. The entire column must be re-bit-packed to a wider fixed width to accommodate 300, abandoning bit-packing entirely
   C. The value 300 can be silently rounded down to fit 8 bits without any precision loss
   D. The new row cannot be inserted at all until the outlier 999999 is removed
