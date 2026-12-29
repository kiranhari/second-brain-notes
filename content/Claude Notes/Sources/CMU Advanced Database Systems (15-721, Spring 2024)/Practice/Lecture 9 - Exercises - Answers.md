---
title: "Lecture 9 - Exercises - Answers"
tags: [exercises, database-systems, joins, course-notes]
---

# Lecture 9 — Exercises — Answers

Full worked answers for [[Lecture 9 - Exercises]].

## 1. When shared partitions could beat private partitions

Private partitioning's consolidation pass is expensive specifically because it crosses NUMA regions to gather every core's mini-partition into one final buffer. Shared partitioning's cost, by contrast, is latch contention during the write phase itself.

A scenario where shared partitions win: **a single-socket, single-NUMA-region machine with a small number of cores** (say, 4) and a **large number of output partitions** relative to core count (say, 64). On a single-NUMA-region machine, there is no cross-interconnect cost to pay during consolidation in the private scheme — but there also isn't one to avoid, so private partitioning's main selling point (avoiding NUMA-crossing writes) evaporates. Meanwhile, with 64 partitions and only 4 writer threads, the probability that any two threads try to write to the same partition's latch at the same moment is low (as the lecture's own classroom discussion establishes: more partitions relative to writer count reduces contention). In this regime, shared partitioning pays a small, rarely-contended latching cost and skips the consolidation pass entirely — while private partitioning still pays for maintaining 64 mini-partitions per core (256 total mini-partition buffers) and then merging them, even though there's no NUMA benefit to show for it. The private approach's fixed overhead (maintaining many small buffers, then a full consolidation pass) stops paying for itself once there's no interconnect cost to avoid and the latch contention it's avoiding is already low.

## 2. Histogram/prefix-sum invalidated by a concurrent size change

Radix partitioning's whole correctness argument rests on the prefix sum, computed from the histogram, correctly predicting every tuple's final offset *before* any writing begins. This requires the histogram pass and the write pass to observe the *same* input relation.

If a concurrent insert happens between the histogram pass and the write pass:
- The histogram will undercount the radix bucket the new tuple belongs to (it wasn't there yet when counted).
- The prefix sums computed from that histogram will therefore be wrong for every radix value *after* the affected one — each subsequent partition's starting offset was computed assuming one fewer tuple exists in an earlier bucket than actually will exist by the time the write pass runs.
- When the write pass executes, the newly-inserted tuple (now visible) gets hashed and routed to its radix bucket — but the offset ranges for that bucket and every later bucket are now one slot too small, causing either an out-of-bounds write (if the buffer was sized exactly to the original histogram) or, in a bounds-checked implementation, tuples silently overflowing into an adjacent partition's offset range and corrupting that partition's data.

This is exactly why hash join (and radix partitioning specifically) is normally run against a *frozen* snapshot of the input (e.g., behind a snapshot isolation level, or simply because the relation data has already been scanned and materialized into morsels before the join operator ever starts) — the two-pass algorithm has no mechanism to tolerate the input changing underneath it mid-algorithm, unlike, say, a single-pass hash table insert which can at least serialize against one new tuple at a time.

## 3. A query shape where hash join would dominate total query time

TPC-H Query 19's modest join share is explained by it spending comparable or larger time on scanning, filtering, and materializing wide output rows. A query shape that flips this: **a join between two already fully-scanned, narrow, in-memory tables with a highly selective predicate applied upstream, where the join itself has a pathologically skewed key distribution** — for example, joining a dimension table against a fact table on a foreign key where one dimension value (say, a single "unknown region" sentinel key) matches a very large fraction of the fact table's rows. In this case:
- Scanning and filtering are cheap (the predicate already ran, or there isn't one — the query is just "join these two tables and output everything").
- Materialization of filtered output is small relative to the raw join effort, because most of the *work* of the join is in probing and producing an enormous number of matches for the skewed key, not in the final row count necessarily being huge (though it likely is too).
- The skew means the join's hash table build and especially its probe phase (repeatedly re-walking a long chain or a huge match-list for the skewed key) dominates CPU time, with no competing cost elsewhere in the plan to dilute it.
The underlying principle: the lecture's 10-15% figure is a property of *that specific query's* relative cost balance (TPC-H Q19's scan/filter/materialize cost happens to be large), not a universal law about hash joins — any query that minimizes competing costs while maximizing join-side pathology (skew, huge build-side, expensive key comparisons) will shift the balance toward the join dominating.

## 4. A concrete Robin Hood hashing helps/hurts example

Take an 8-slot open-addressing table and insert keys A, B, C, D, E in that order, where A and E both hash to slot 0, and B, C, D hash to slots 1, 1, 1 respectively (deliberately clustering to make distances visible):
- Linear probing (no rebalancing): A→0, B→1, C→2 (bumped from 1), D→3 (bumped from 1), E→4 (bumped from 0, past A, B, C, D). E ends up 4 slots from home.
- Robin Hood hashing: as E is inserted and tries to settle into slot 0 (occupied by A, distance 0) it can't steal (equal distance); continuing along, it reaches slot 1 (C, distance 1 from its home of 1 — wait, C's home is 1, so C's distance there is 0)... the general effect after full rebalancing is that the *longest* individual distance in the table shrinks, and some keys with previously-short distances absorb a small amount of extra distance instead, flattening the distribution.

**Where this helps**: if the workload disproportionately looks up keys with originally long distances (in this example, E), Robin Hood's rebalancing directly reduces the *cost of the specific lookups that happen most often* — exactly the scenario where flattening the worst case pays off because that worst case is also the common case.

**Where this hurts**: if the workload disproportionately looks up keys that originally had short distances (A, B, C, which had distance 0 before rebalancing), Robin Hood hashing can *increase* those specific keys' distances slightly (since total distance is conserved, shrinking E's distance must lengthen someone else's), making the most frequently-accessed keys slower to find even though the table's *average* distance improved. This is precisely the mechanism behind the lecture's real-world QuestDB/InfluxDB anecdotes: a paper's aggregate benchmark (average-case improvement) doesn't guarantee an improvement for any specific production access pattern.

## 5. A cuckoo hashing infinite insertion cycle

Use a tiny 4-slot table (slots 0-3) with two hash functions: `h1(k) = k mod 4` and `h2(k) = (k + 2) mod 4`. Insert keys 0, 2, 4, 6 in that order:
- Insert 0: h1(0)=0, slot 0 empty → place 0 at slot 0.
- Insert 2: h1(2)=2, slot 2 empty → place 2 at slot 2.
- Insert 4: h1(4)=0, slot 0 occupied by 0. Evict 0, place 4 at slot 0. Now re-insert 0 using its *other* hash, h2(0)=2 — slot 2 occupied by 2. Evict 2, place 0 at slot 2. Re-insert 2 using h2(2)=0 — slot 0 occupied by 4 (just placed). Evict 4, place 2 at slot 0. Re-insert 4 using h2(4)=2 — slot 2 occupied by 0. Evict 0, place 4 at slot 2... this cycles between slots 0 and 2 forever between keys {0, 2, 4} (each has h1/h2 landing exactly on {0,2} given this deliberately degenerate pair of hash functions), never terminating.

**Detecting and breaking the cycle**: the insert algorithm must track, for the current insertion attempt, the sequence of (key, slot) evictions performed *during this single insert call*. If the number of evictions exceeds some bound (commonly set relative to log of the table size, or simply the table size itself as a safe upper bound), the algorithm concludes it has entered a cycle rather than making forward progress, and must **rehash the entire table** with new hash function seeds (not just insert the one problematic key) — this is the standard cuckoo-hashing resize/rehash trigger, distinct from a capacity-driven resize, and it's exactly the "the implementation must track visited slots to detect and break cycles" requirement the lecture's Section 14 names directly.

## 6. Two storage layouts supporting variable-length keys in open addressing

**Layout A — offset/pointer indirection.** Each fixed-size slot stores only a (hash, pointer-or-offset) pair pointing into a separate, append-only heap where the actual variable-length key (and payload) lives. Cost introduced: every lookup that needs to confirm an actual key match (beyond the cheap hash comparison) requires an extra pointer dereference / cache-line fetch into the separate heap — exactly the tradeoff the lecture's Section 15 describes for QuestDB's design, trading a larger, more scattered memory footprint for a table whose slots stay uniformly sized.

**Layout B — fixed-size inline prefix plus overflow pointer.** Each slot inlines the first *N* bytes of the key directly (enough to resolve most comparisons without indirection) plus a separate overflow pointer used only when the key exceeds *N* bytes or when the inline prefix alone can't disambiguate a collision. Cost introduced: keys shorter than *N* bytes waste some inline space (internal fragmentation), and keys needing the overflow path pay both the inline-prefix cost *and* the indirection cost of Layout A for the remainder — a genuine two-tier cost structure rather than a single uniform one, in exchange for making the (hopefully common) short-key case faster than full indirection would be.
