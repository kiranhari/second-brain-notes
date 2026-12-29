# Lecture 12 — Quiz

Related note: [[Lecture 12 - Hash Joins Sort-Merge Joins and Nested Loop Join Algorithms]] · Answers: [[Lecture 12 - Quiz - Answers]]

## Medium

**M1.** In this lecture's cost model for join algorithms, what is the primary thing being counted?
A) The number of key comparisons performed
B) Disk I/O (page reads and writes)
C) The number of CPU cycles used to build a hash table
D) Network bytes transferred between nodes

**M2.** In the naive nested loop join, what is the outer table scanned against?
A) The entire inner table, once per tuple in the outer table
B) A hash table built on the inner table
C) A sorted copy of the inner table
D) An index on the inner table's join key

**M3.** What determines which of the two tables should be placed as the "outer" table in a join?
A) Whichever table was created first
B) The smaller table, measured by number of pages
C) Whichever table has more distinct join-key values
D) Always the left-hand table as written in the SQL query

**M4.** In a basic hash join, what happens during the build phase?
A) Both tables are sorted on the join key
B) The outer/build table is scanned and inserted into a hash table
C) The inner table is scanned and compared tuple-by-tuple against the outer table
D) An index is constructed on the inner table

**M5.** Why must a hash join still perform a key comparison after a hash-table lookup finds a candidate?
A) Hash tables never actually store the original key
B) Hash functions aren't guaranteed to avoid collisions, so a hash match doesn't guarantee key equality
C) The comparison is required by the SQL standard
D) It's only needed when the join predicate isn't equality

**M6.** What is the purpose of the "last value" tracked during a sort-merge join's merge phase?
A) To know when to switch from external merge sort to in-memory sort
B) To detect when the inner cursor needs to backtrack and re-match a repeated outer key against duplicate inner values
C) To decide which table should be the outer table
D) To determine how many buffer pages are needed

## Hard

**H1.** Table R has 800 pages, table S has 200 pages. Using block nested loop join with 42 buffer pages (B=42), which configuration minimizes I/O cost, and why?
A) R as outer — larger tables should always be scanned first
B) S as outer — the smaller table should be the outer table, since the inner table gets rescanned once per outer block
C) It doesn't matter — block nested loop join cost is independent of which table is outer
D) Whichever table is already sorted should be outer

**H2.** A Grace (partitioned) hash join partitions both R and S using the same hash function and the same number of partitions, k. Why is this guaranteed not to miss any true matches?
A) Because every partition is small enough to fit in memory
B) Because the hash function is deterministic, so two tuples with equal join keys always land in the same partition number on both tables
C) Because the partitioning phase also sorts each partition
D) Because the probe phase rescans every partition against every other partition

**H3.** A partition in a Grace hash join still doesn't fit in memory after the first partitioning pass. What does the lecture say to do, and what is the known limiting case?
A) Give up and fall back to a full cross join
B) Recursively partition the overflowing bucket with a new hash function; this doesn't help if every key value in that bucket is identical
C) Always double the number of buffer pages until it fits
D) Switch the entire join to sort-merge join

**H4.** What specific condition makes a sort-merge join's merge phase need zero backtracking?
A) Both tables must be the same size
B) The join must use an index
C) The inner table's join key has no duplicate values for any value matched by the outer table
D) The tables must already be stored in a column-store format

**H5.** Why does the lecture say a Bloom-filter-assisted ("bloom join") hash join gives the biggest win specifically when the join is highly selective?
A) Bloom filters make the hash table itself smaller
B) Most probe-side tuples won't match anyway, so cheaply discarding them via the Bloom filter avoids the more expensive real hash-table probe and key comparison for the majority of tuples
C) Selective joins never need a hash table at all
D) Bloom filters eliminate the need for a build phase

**H6.** Why does the lecture recommend building block nested loop join before hash join when implementing a new database system from scratch, despite hash join usually winning on performance?
A) Hash join cannot be implemented correctly without first building nested loop join
B) Block nested loop join is simpler to implement correctly and serves as a necessary fallback, even though hash join is prioritized next for its larger performance win
C) SQL standards require nested loop join to be implemented first
D) Hash join requires sort-merge join to already exist

## Very Hard

**VH1.** A query optimizer must choose between a hash join (cost ≈ 3×(M+N)) and a sort-merge join (cost = sort cost + (M+N)) for two unsorted tables with no existing index on the join key, and the query has no `ORDER BY`. Based on the lecture's own worked numbers and reasoning, which should it pick, and what would flip that choice?
A) Sort-merge join always, because sorting is inherently more reliable
B) Hash join, because it avoids paying any sort cost at all — but if the data were already sorted on the join key, or an `ORDER BY` on that same key were also needed, sort-merge join could become competitive or preferable instead
C) It is undecidable without knowing the exact number of buffer pages
D) Hash join can never be used without an existing index

**VH2.** A hybrid hash join identifies one partition as unusually "hot" (skewed) and small enough to fit in memory. Contrast what it does with that partition against what a plain Grace hash join would do, and explain the specific I/O savings.
A) No difference — hybrid hash join and Grace hash join handle hot partitions identically
B) The hybrid version keeps that partition's hash table resident in memory the entire time (skipping its disk write and re-read), while Grace hash join would write and later re-read that partition from disk like every other partition
C) The hybrid version discards the hot partition entirely to avoid processing it
D) The hybrid version always converts the hot partition into a sort-merge join instead

**VH3.** The lecture states query cardinality/selectivity estimates are "always going to be really bad," making hash join the typical fallback. Combine this with the index nested loop join's undefined cost term C (§3c) to explain why an optimizer might sometimes wrongly choose nested loop join over hash join in production.
A) This never happens because optimizers always have perfect statistics
B) If the optimizer underestimates one table's true size (believing an index probe will be cheap and selective when it isn't), it may choose index nested loop join based on a falsely low estimate of C, when the actual run would have been cheaper as a hash join
C) Nested loop join is always chosen regardless of statistics, by design
D) C is always zero, so index nested loop join is always optimal when an index exists
