---
title: "Lecture 9 - Quiz"
tags: [quiz, database-systems, joins, course-notes]
---

# Lecture 9 — Quiz

Multiple choice, three difficulty tiers. No answers here — see [[Lecture 9 - Quiz - Answers]].

## Medium

**M1.** Per the lecture, why is hash join generally preferred over sort-merge join in modern systems?
A. Sort-merge join cannot be parallelized across multiple cores
B. Hash join is faster in nearly all cases unless the data already happens to be sorted on the join key
C. Sort-merge join requires more memory than hash join in every scenario
D. Hash join is the only algorithm that supports non-equality join predicates

**M2.** What are the three phases of a hash join, in order, and which one is optional?
A. Scan, filter, materialize — scan is optional
B. Sort, merge, output — sort is optional
C. Partition, build, probe — partition is optional
D. Build, partition, probe — build is optional

**M3.** What distinguishes a "hardware-conscious" algorithm from a "hardware-oblivious" one, per the lecture?
A. Hardware-conscious algorithms only run on specialized database appliances
B. Hardware-oblivious algorithms cannot be parallelized at all
C. A hardware-conscious algorithm explicitly inspects and adapts to concrete hardware details like cache size and NUMA layout; a hardware-oblivious one ignores them and aims to work reasonably everywhere
D. Hardware-conscious algorithms always outperform hardware-oblivious ones regardless of hardware generation

**M4.** In non-blocking partitioning using private (per-core) mini-partitions, what extra cost does this approach pay that shared (global) partitioning avoids?
A. The need to take a latch on every single write
B. A second, consolidation pass that merges each core's mini-partitions into final partitions, which can cross NUMA regions
C. The requirement to compute a histogram before any writing begins
D. An inability to handle more partitions than there are cores

**M5.** What is the purpose of the histogram and prefix-sum passes in radix partitioning?
A. To sort the entire relation before partitioning begins
B. To precompute each tuple's exact final write offset so the actual write pass needs no synchronization
C. To estimate the selectivity of the join predicate
D. To determine how many threads should be allocated to the query

**M6.** According to the lecture's benchmark discussion (TPC-H Query 19), roughly what fraction of total query execution time does the hash join itself typically consume?
A. Over 70%
B. Around 40-50%
C. Roughly 10-15% or less
D. Exactly 0%, because materialization is free

**M7.** What is "sideways information passing" in the context of this lecture's probe phase discussion?
A. Passing the entire build-side relation to a different query running concurrently
B. Passing a Bloom filter built during the build phase over to the probe phase so non-matches can be cheaply ruled out before a real hash-table lookup
C. Passing partition boundaries from one radix pass to the next recursive partitioning pass
D. A technique for converting a hash join into a sort-merge join mid-query

## Hard

**H1.** Why does the lecture insist a parallel hash join must behave as if it uses a single logical hash table, even if implemented as multiple physical tables behind one interface?
A. To reduce total memory usage
B. To avoid false negatives, where a probe incorrectly misses a match because the relevant record ended up in a different, unchecked shard
C. Because most CPUs cannot address more than one hash table at a time
D. To guarantee the join preserves input row order

**H2.** What specific trick does HyPer use involving unused bits in a 64-bit pointer, per the lecture?
A. It stores a version number for MVCC inside the unused bits
B. It stores a 16-bit Bloom filter for that bucket's chain in the pointer's unused upper bits, since x86-64 hardware only uses 48 of the 64 bits
C. It stores the partition ID the pointer belongs to
D. It compresses the pointer itself to save memory, unrelated to Bloom filters

**H3.** How does Robin Hood hashing decide whether an incoming key should "steal" the slot of a key already resident there?
A. It always steals the slot if the incoming key has a smaller hash value
B. It compares the incoming key's current distance from its ideal slot to the resident key's distance from its ideal slot, and steals only if the incoming key's distance is larger
C. It steals only based on insertion timestamp — newer keys always win
D. It never steals; it always inserts at the next free slot regardless of distance

**H4.** What does Hopscotch hashing add on top of the Robin Hood hashing idea, per the lecture?
A. It replaces open addressing with chaining entirely
B. It bounds how far any entry can be moved from its ideal slot using fixed, cache-line-sized neighborhoods, declaring the table full if no room exists within a neighborhood
C. It eliminates the need for any hash function at all
D. It guarantees strictly O(1) inserts regardless of load factor

**H5.** What guarantee does cuckoo hashing provide that distinguishes it from Robin Hood and Hopscotch hashing, per the lecture?
A. Guaranteed O(1) inserts
B. Guaranteed O(1) lookups — exactly two candidate slots to check, because two independent hash functions are used
C. Guaranteed zero collisions for any key set
D. Guaranteed the table never needs to be resized

**H6.** Per the lecture's account, what happened to at least two real companies (QuestDB and InfluxDB) after adopting Robin Hood hashing based on community/forum suggestions?
A. Both reported dramatic, sustained performance improvements with no downsides
B. Both reportedly found it made performance worse in practice and reversed the change, despite published benchmark papers reporting it as an improvement
C. Both were legally required to remove it due to a patent dispute
D. Neither company ever actually implemented it despite considering it

## Very Hard

**V1.** The lecture's classroom discussion establishes that the *total* summed distance-from-ideal-slot across all keys in a Robin Hood hash table is mathematically the same as in an equivalent plain linear-probing table. Given this, what determines whether Robin Hood hashing actually helps a specific real workload?
A. Nothing — Robin Hood hashing can never help if total distance is unchanged
B. Whether the specific keys that are looked up most frequently happen to have shorter distances after Robin Hood's rebalancing than they did under plain linear probing — a property of the workload's access pattern, not provable from the key set alone
C. Only the total number of keys in the table, independent of which ones are queried
D. Whether the table was built using chained hashing instead of open addressing

**V2.** A system builds radix partitions for both the build-side and probe-side relations independently, each using the same radix function. What specific invariant must hold between the two independent partitioning passes to preserve join correctness?
A. The two relations must be partitioned into the same number of partitions, but the specific radix-to-partition mapping may differ between them
B. Any tuple with a given join-key value must be routed to the same partition number on both the build side and the probe side, using the identical radix function and partition count on both sides
C. Only the build-side relation needs to be partitioned; the probe side can remain unpartitioned
D. The build and probe relations must be partitioned using different hash functions to avoid correlated skew

**V3.** The lecture reports that hash join consumes roughly 10-15% or less of total TPC-H Query 19 execution time, and uses this to argue simple (non-partitioned, linear-probing) implementations are "good enough" for most systems. Which of the following would most directly undermine this specific argument for a *different* query, without contradicting the TPC-H Q19 measurement itself?
A. A query where scan, filter, and materialization costs are unusually small relative to an expensive, heavily-skewed join, shifting the join's share of total time much higher than in Q19
B. Running the same TPC-H Query 19 on a faster CPU, which would proportionally speed up every phase equally
C. Switching the TPC-H benchmark from scale factor 1 to scale factor 10 without changing the query or data skew
D. Measuring wall-clock time instead of CPU cycles for the same TPC-H Query 19 workload

**V4.** The lecture states that ClickHouse implements one *logical* string hash table as four separate internal tables bucketed by string length, each independently tuned. What is the most direct performance rationale for this design, per the lecture's framing, rather than using one generic hash table for all string lengths?
A. It avoids wasting cache locality and hashing efficiency on a one-size-fits-all approach, letting short strings be handled more cheaply than long ones
B. It is required because ClickHouse's query planner cannot determine string length ahead of time otherwise
C. It allows ClickHouse to support more than 2^32 unique string values
D. It eliminates the need for a hash function entirely for strings under 8 bytes

**V5.** Suppose a system uses software write-combine buffers during radix partitioning, batching tuples in a small local buffer before flushing to a remote partition offset. Why does this not reintroduce the same "two writes per tuple, plus a consolidation pass" cost that private (per-core) mini-partitioning pays, even though both involve an intermediate local buffer?
A. Write-combine buffering actually does reintroduce that exact cost; the lecture is incorrect to distinguish them
B. Radix partitioning has already precomputed each tuple's unique final destination via the prefix sum, so the write-combine buffer is purely a batching/amortization layer before one single, already-determined final placement — unlike private mini-partitioning, which needs a genuinely separate consolidation pass to merge *multiple cores'* data into one shared final partition
C. Write-combine buffers are flushed to a random partition chosen at flush time, not a precomputed one
D. Write-combine buffers eliminate the need for a histogram pass entirely
