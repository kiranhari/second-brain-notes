## Lecture 20 — Exercises
See [[Lecture 20 - DuckDB Embedded Database System]] for the full note. Answers: [[Lecture 20 - Exercises - Answers]]

1. A data scientist currently downloads a 5 GB Parquet file from S3 to their laptop and crunches it with pandas. Walk through, step by step, what changes about this workflow if they instead point DuckDB at the file directly (locally) versus running the same query through MotherDuck against the file still sitting in S3 — and explain which specific lecture mechanism (embedded-process data sharing, or the remote-compute cost model) makes each path work the way it does.

2. The lecture explains why DuckDB switched from a pool-based (pull/Volcano) execution model to a push-based one around 2021. Explain, using the specific example of a leaf operator blocked on a remote HTTP fetch, exactly why the pull-based model structurally cannot pause and resume a different pipeline in the meantime — and why the push-based model can.

3. DuckDB's "unified vector format" normalizes flat, constant, and dictionary vectors into one shared in-memory representation. Explain, in your own words, what problem this solves (tie your answer to the "combinatorial explosion" the lecture names) and why the sequence vector type is treated as an exception.

4. A colleague argues: "MotherDuck is just a distributed version of DuckDB, like a smaller Snowflake." Correct this claim using what the lecture actually says about MotherDuck's architecture, and explain the one concrete capability a truly distributed system would have that MotherDuck (as described in the lecture) does not.

5. Design a scenario (a specific query and data-size combination) where MotherDuck's transfer-cost-only decision model would make a choice that a computational-complexity-aware optimizer might disagree with. What would go wrong, and why does the lecture suggest MotherDuck doesn't weigh computational cost in this decision?

6. DuckDB keeps its core binary small and relies on an extension ecosystem (ICU, Postgres/SQLite attach, MotherDuck) rather than bundling everything by default. Compare this design philosophy explicitly to the core-minimalism discussion in the Databricks Photon lecture referenced in this note, and explain one engineering cost this approach imposes in exchange for its benefits.
