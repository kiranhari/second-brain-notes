# Lecture 14 — Exercises

Related note: [[Lecture 14 - Parallel Query Engine Architectures]] · Answers: [[Lecture 14 - Exercises - Answers]]

1. Compare process-per-worker and thread-per-worker process models on three axes: communication cost between workers, fault isolation when one worker crashes, and historical reason each approach was originally adopted. Name one real system that still uses each.

2. A system supports inter-query parallelism but not intra-query parallelism (the lecture's MySQL example). Explain precisely what this means for a single query running on a machine with 64 cores, and contrast it with a system that supports both.

3. Walk through the lecture's parallel grace hash join example: table A is partitioned into 3 disjoint chunks and 3 workers build a shared hash table in parallel. Explain why a gather/exchange barrier is required before any worker can begin probing with table B, and what could go wrong (be specific) if that barrier were removed.

4. Explain the difference between the "distribute" and "repartition" exchange operators, and describe a concrete scenario where you would want a repartition operator to reduce (not just redistribute) the number of parallel streams.

5. A query's table lives entirely in S3-style object storage rather than local disk. Explain, using the lecture's own CPU-vs-I/O framing, why simply adding more CPU worker threads to this query's plan might not improve its runtime at all.

6. Design (in prose) a RAID choice for two different systems: (a) a bank's core ledger database, (b) a personal blog's SQLite-backed comment store. Justify each choice using the lecture's durability/performance/capacity trade-off triangle.
