# Lecture 12 — Exercises

Related note: [[Lecture 12 - Hash Joins Sort-Merge Joins and Nested Loop Join Algorithms]] · Answers: [[Lecture 12 - Exercises - Answers]]

1. Explain, step by step, why block nested loop join is "not asymptotically better" than naive nested loop join, yet is dramatically faster in practice. Use the lecture's own cost formulas for both.

2. A table R has 2,000 pages/200,000 tuples; table S has 300 pages/30,000 tuples. You have 52 buffer pages available. Compute the I/O cost of a block nested loop join (a) with S as the outer table and (b) with R as the outer table. Which should the optimizer pick, and why does this match the lecture's "put the smaller table outer" rule?

3. Trace through a sort-merge join on two small sorted tables where the inner table has a run of three tuples sharing the same join key, and the outer table has two different tuples that each need to match against that whole run. Show exactly when backtracking is triggered and what the "last value" tracking is protecting against.

4. A query joins R and S where R's join key is declared unique (a primary key). Explain why the sort-merge join in this case never needs to backtrack, and what specifically about uniqueness makes that true.

5. Walk through why a Grace (partitioned) hash join is guaranteed correct — i.e., why a matching pair of tuples from R and S can never end up compared in two different partitions, nor skipped because they landed in different partitions. Use the determinism of the hash function explicitly.

6. A hybrid hash join detects that one partition is receiving a disproportionate share of tuples (skew) and is small enough to fit in memory. Explain what it does differently from a plain Grace hash join for that one partition, and why this specific partition is also a good candidate for an in-memory nested loop join rather than building a hash table for it.
