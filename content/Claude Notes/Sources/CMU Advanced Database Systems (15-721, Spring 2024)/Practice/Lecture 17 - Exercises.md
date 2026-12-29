## Lecture 17 — Exercises
See [[Lecture 17 - Google BigQuery and Dremel]] for the full note. Answers: [[Lecture 17 - Exercises - Answers]]

1. A query joins a 50-row lookup table against a 2-billion-row fact table. Walk through, stage by stage, what the coordinator would observe in the shuffle service, and what decision it would make, and why that decision is only possible because of how BigQuery's architecture differs from a classic worker-to-worker MapReduce pipeline.

2. Suppose a worker processing Stage 2 of a query dies halfway through its task. Trace exactly what has to be true about (a) the task itself and (b) the shuffle service's contents for the system to recover correctly without restarting the whole query. What would break if either property were missing?

3. A colleague argues: "BigQuery's unconditional per-stage shuffle is strictly worse than Snowflake's only-when-needed shuffle, because it adds overhead to every single query." Argue the other side — construct a scenario where unconditional shuffling is the better design choice, grounded in what this lecture says the shuffle actually buys you.

4. The lecture describes Capacitor as supporting predicate/expression evaluation directly on compressed data, without decompressing first. Explain, in your own words, why this is architecturally harder to do with a general-purpose block compressor (Z-standard, Snappy) than with Capacitor's own columnar design — tie your answer back to what you know about opaque vs. transparent compression from earlier lectures in this course.

5. Design a scenario (a specific query shape and data distribution) where BigQuery's "basic cost-based optimizer, enabled only for materialized views" would make a meaningfully worse choice than a system with full, reliable statistics. What concretely goes wrong, and at what stage does it go wrong?

6. Impala deliberately broke from "true" disaggregated storage by installing an execution component directly on each HDFS data node. Explain the specific tradeoff this bought them relative to Dremel/BigQuery's pure pull-from-shared-storage model, and describe a workload where Impala's choice would clearly win, and one where it would clearly lose.
