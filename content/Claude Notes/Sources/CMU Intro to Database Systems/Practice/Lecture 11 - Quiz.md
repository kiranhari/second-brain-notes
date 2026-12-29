# Lecture 11 — Quiz

Related note: [[Lecture 11 - Sorting and Aggregation Algorithms]] · Answers: [[Lecture 11 - Quiz - Answers]]

## Medium

**M1.** In the external merge sort worked example, why does a merge pass never need to bring in more than one page at a time from each of the two input runs being merged?
A) Because the buffer pool automatically caches every page forever
B) Because each run is already sorted, so once a page's contents are consumed there's no need to revisit it
C) Because record IDs make page re-reads unnecessary
D) Because the output buffer is large enough to hold both entire runs

**M2.** What is a "run," as the term is used for external sorting in this lecture?
A) A single query's entire execution plan
B) A sorted (or to-be-sorted) chunk of key-value pairs produced by one pass
C) A B+Tree traversal from root to leaf
D) A single page's physical disk offset

**M3.** What distinguishes "early materialization" from "late materialization" when building sorted runs?
A) Early materialization stores only a record ID; late stores the full tuple
B) Early materialization is used only for hash tables; late is used only for sorting
C) Early materialization carries the full tuple in the run; late materialization carries only a record ID/pointer
D) They are two names for the exact same technique

**M4.** When is Top-N heap sort an appropriate choice instead of a full external merge sort?
A) Whenever the table has more than one page
B) When the query has an `ORDER BY` with a `LIMIT`, bounding the needed output size
C) Whenever a secondary index exists on the sort key
D) Whenever the aggregation uses `AVG` instead of `COUNT`

**M5.** Why does external hashing aggregation use two different hash functions (one for partitioning, one for the in-partition hash table)?
A) Because a single hash function cannot be computed twice
B) Because reusing the same function for both steps would just preserve the first function's collision groupings, not spread keys further
C) Because the second hash function must always be cryptographically secure
D) Because record IDs require a different hash function than keys do

**M6.** According to the lecture, what determines whether scanning an existing B+Tree index can substitute for a full external sort?
A) Whether the index is a hash index
B) Whether the table is clustered on that index, so leaf-order traversal reads tuples with sequential I/O
C) Whether the index was built before or after the data was loaded
D) Whether the query uses `DISTINCT`

## Hard

**H1.** A table has N=64 pages and a buffer budget of B=5 pages for two-way (K=2) external merge sort. How many total passes are required, per the lecture's formula?
A) 5
B) 6
C) 7
D) 8

**H2.** For the same table (N=64, B=5), if K-way merge is used with K=4 (using B−1 input buffers per merge pass after pass zero's runs of size B), roughly how does the total pass count compare to the two-way case?
A) It increases, because more inputs per pass means more comparisons
B) It stays exactly the same, since N and B are unchanged
C) It decreases, because run size grows by a factor of K instead of 2 each pass
D) It becomes undefined, since K-way merge cannot use K=4

**H3.** During phase 1 of external hashing aggregation, why is the "shape" of the I/O pattern described as the opposite of external merge sort's pass zero?
A) External sort's pass zero fans one input out to many partitions, while hashing fans many runs into one
B) External sort's pass zero reads many small runs and merges to one; hashing's phase 1 reads one input and fans out to many partitions
C) They are actually identical in shape, just using different hash functions
D) External sort's pass zero never writes to disk, unlike hashing's phase 1

**H4.** A query plan already contains a sort operator feeding a `GROUP BY`'s aggregation step for an unrelated `ORDER BY` clause in the same query. Per the lecture's stated reasoning, what is the most likely optimizer choice for computing the aggregate?
A) Build a brand-new hash table regardless, since hashing is always strictly faster
B) Piggyback the aggregation onto the existing sorted scan, since the sort is already being paid for
C) Run both a sort-based and hash-based aggregation and pick whichever finishes first
D) Refuse to compute the aggregate until the index is rebuilt

## Very Hard

**V1.** Consider two-way external merge sort on N pages with buffer budget B=3. The lecture states total I/O cost is 2N per pass, and total passes are 1+⌈log₂N⌉. For N=1,000,000 pages, roughly how many total page I/Os does the full sort require (closest order of magnitude)?
A) About 2 million
B) About 20 million
C) About 40 million
D) About 2 billion

**V2.** A junior engineer claims: "Since hashing is generally faster than sorting for aggregation on modern hardware, a query optimizer should always prefer a hash-based `GROUP BY` plan over a sort-based one, with no exceptions." Which single scenario from the lecture most directly refutes the word "always" in this claim?
A) A `GROUP BY` on a column with very few distinct values
B) A `GROUP BY` in the same query as an `ORDER BY` on the same key, where a sort is already mandatory elsewhere in the plan
C) A `GROUP BY` on a numeric column instead of a string column
D) A `GROUP BY` over a table small enough to fit entirely in the buffer pool

**V3.** In the MotherDuck talk's dual-execution model, a query has a filter and aggregation that can run entirely against cloud-resident data, followed by a join against a small local dataset. Per the talk's own reasoning about where network overhead is paid, which part of this query plan is most likely to run locally rather than in the cloud?
A) The filter and aggregation, because they touch the most data
B) The entire query, because MotherDuck never splits a query across two execution sites
C) The join against the small local dataset, because it avoids transferring the larger cloud-side data home before it has been reduced by the filter/aggregation
D) Nothing runs locally; MotherDuck's model requires all computation in the cloud instance
