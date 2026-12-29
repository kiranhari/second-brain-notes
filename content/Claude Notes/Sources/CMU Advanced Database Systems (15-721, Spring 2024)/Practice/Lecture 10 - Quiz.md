---
tags: [practice, quiz, cmu-adb, lecture10]
---

# Lecture 10 — Quiz

Related note: [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]]

No answers here — see [[Lecture 10 - Quiz - Answers]] for the key and explanations.

## Medium

**M1.** According to the lecture, binary (pairwise) joins are the preferred approach specifically when:
A. The input tables are already sorted on the join key
B. The join operator's output is smaller than its inputs
C. The join key spans more than two attributes
D. The query optimizer cannot determine a join order

**M2.** What is the core reframing that a multi-way join uses, compared to a binary join?
A. It joins tables in parallel across multiple machines instead of one
B. It compares attributes across all participating tables at once, rather than joining whole tables pairwise
C. It avoids using any index or sorted structure entirely
D. It always joins the two smallest tables first

**M3.** In Leapfrog Triejoin, what does an iterator do when its current value is less than the maximum value other iterators are currently pointing at?
A. It restarts from the beginning of its sorted list
B. It leapfrogs forward to the next value in its own list that is ≥ that maximum
C. It signals that no match is possible anywhere in the dataset
D. It merges with the other iterators into a single combined list

**M4.** In the per-table trie structure used by Leapfrog Triejoin, what does each level of the trie correspond to?
A. One row (tuple) of the table
B. One physical storage page
C. One attribute in the join key
D. One worker thread assigned to that table

**M5.** What is the key practical difference Umbra's hash trie introduces compared to the original Leapfrog Triejoin's trie?
A. It stores 64-bit hashes of attribute values instead of the raw values themselves
B. It eliminates the need for a global attribute evaluation order
C. It replaces the trie with a B+-tree
D. It only works for single-attribute joins

**M6.** Per the lecture, what happened to the companies/people behind LogicBlox?
A. LogicBlox is still an independent company using the same Datalog engine unchanged
B. LogicBlox was acquired, and former key people went on to found RelationalAI
C. LogicBlox merged with Neo4j to form a joint graph-database company
D. LogicBlox's technology was open-sourced and became the basis for DuckDB

**M7.** What new SQL standard feature does this lecture cite as a key practical motivation for needing efficient worst-case optimal joins in mainstream relational engines?
A. Window functions
B. SQL/PGQ (Property Graph Queries)
C. Common table expressions (CTEs)
D. The MERGE statement

## Hard

**H1.** The lecture offers an alternative to a circular online definition of "worst-case optimal join." Per Pavlo's alternative definition, a worst-case optimal join is one where:
A. Its runtime is always O(log n) regardless of input
B. Its runtime, under the worst possible query/data scenario, is still better than every binary join ordering
C. It never needs to materialize any intermediate result under any circumstance
D. It is provably faster than any other algorithm on every possible input, not just the worst case

**H2.** Why, according to the Umbra authors' reasoning described in the lecture, are nested hash tables (as used in EmptyHeaded) less attractive than a trie for a multi-way join, despite hash tables working well for ordinary binary hash joins?
A. Hash tables cannot store integer keys, only strings
B. Many nested hash-table lookups cause more random-access CPU cache thrashing and per-lookup collision bookkeeping than one binary join's single hash table
C. Hash tables require the data to already be sorted, which defeats their purpose
D. Hash tables cannot be built incrementally, only all at once

**H3.** What is the purpose of the "singleton" bit stored in Umbra's tagged pointers?
A. It marks whether a trie node has been deleted
B. It flags that a trie level has exactly one entry, allowing a fast-path pointer straight to the bottom, skipping that intermediate node
C. It records whether the attribute at that level is a primary key
D. It indicates whether the node should be replicated across NUMA regions

**H4.** Why does Umbra populate only the root and leaf levels of a trie up front, leaving intermediate levels unexpanded until needed (lazy expansion)?
A. To guarantee deterministic query results across runs
B. Because fully materializing nested structures for every table at once under large multi-way joins would create excessive memory pressure
C. Because x86-64 hardware cannot address more than 48 bits at a time
D. Because the join attributes are not known until query execution begins

**H5.** Per the lecture's TPC-H-style benchmark discussion (§11), what is the practical implication for building a real database system that might run both blow-up-prone and ordinary joins?
A. The system should always use a worst-case optimal join, since it can never be worse than a binary join
B. The system should always use a binary join and never implement a worst-case optimal join at all
C. The system needs to support both algorithms and have the optimizer decide, per join, which one to use based on statistics/heuristics
D. The system should convert every query into a graph pattern and use only WCOJs for graph queries

**H6.** What specific comparison does the DuckDB/Umbra vs. Neo4j benchmark (§13) illustrate, per the lecture?
A. That specialized graph databases are always faster for graph workloads than any relational engine
B. That a relational engine with WCOJ support, vectorization, and compression beat Neo4j by a wide margin on a graph-pattern benchmark, despite Neo4j's funding and brand recognition
C. That Neo4j and DuckDB perform identically once compression is enabled
D. That WCOJs are only useful in Datalog-based systems, not SQL-based ones

**H7.** What does "factorization," as described in the lecture, store instead of fully materializing every duplicate tuple?
A. A compressed binary representation of each individual tuple
B. The unique values plus a counter column recording how many times that tuple would have appeared
C. A hash of each duplicate tuple, discarding the original values entirely
D. Only the first and last occurrence of each duplicate tuple

## Very Hard

**V1.** A query joins four tables in a cycle, but one of the four join attributes happens to be a primary key on one side and a foreign key on the other (i.e., one of the four "edges" in the cycle is actually a PK/FK relationship, while the other three are not). Based on the lecture's own heuristic framing (§11), what is the most defensible characterization of this query's risk profile?
A. The presence of any PK/FK edge guarantees the whole query is safe for a binary join regardless of the other three edges
B. The query likely still carries real blowup risk from the three non-key edges, since the PK/FK edge alone bounds only its own step, not the other cyclic dependencies
C. The query cannot be processed by a worst-case optimal join at all, since not all edges are symmetric
D. The query is guaranteed to perform identically under binary and multi-way joins

**V2.** The lecture notes that the original Leapfrog Triejoin and EmptyHeaded approaches "timed out" on the highly-connected Twitter graph in the cited benchmark, while Umbra's lazy hash trie completed. What is the most precise explanation for why, combining §8-§10's mechanics?
A. Umbra's approach is asymptotically faster in Big-O terms for all inputs, which is why it completed
B. The eager approaches paid unavoidable memory-allocation/materialization cost proportional to the full nested structure's size regardless of how much of it the join actually needed, while lazy expansion ties allocation cost to what traversal actually touches
C. Umbra's approach uses a different, asymptotically smaller hash function output size
D. The eager approaches do not support 64-bit hashing, only Umbra's does

**V3.** Suppose you are choosing a single global attribute evaluation order for a multi-way join across four tables, and you discover that one attribute is extremely selective (filters out 99% of candidates) but appears last in a currently-chosen order, while a non-selective attribute appears first. Per the lecture's own reasoning about why attribute order matters (§2), what is the most likely consequence of leaving the order as-is?
A. No consequence — attribute order has no effect on worst-case optimal joins by construction
B. The algorithm will throw an error, since attribute order must always rank least-selective first
C. The join will do more wasted comparison work than necessary, since the highly selective attribute's pruning power is deferred instead of applied early
D. The query will silently return incorrect results

**V4.** A system implements worst-case optimal joins but has no mechanism to track per-attribute selectivity statistics, relying only on a rule "use WCOJ whenever a join is a self-join." Per the combination of this lecture's §11 heuristics discussion and the Hard-tier reasoning about PK/FK edges (V1), what is the most likely failure mode of this rule in practice?
A. It will never choose WCOJ when it should, since self-joins are rare
B. It will correctly identify all blowup-prone queries, since self-joins are the only cause of blowup
C. It may misclassify some non-self-join queries that are actually blowup-prone (e.g., joins on low-selectivity non-key attributes across different tables) as "safe for binary," since the rule only checks for self-joins, not the broader selectivity-driven cause of blowup
D. It will always perform worse than a purely binary-join-only system
