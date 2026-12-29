## Lecture 19 — Exercises
See [[Lecture 19 - Snowflake Data Warehouse Internals]]. Answers: [[Lecture 19 - Exercises - Answers]]

1. Snowflake deliberately chose a shared-disk architecture with no explicit shuffle service and no per-task fault tolerance (kill-and-restart instead). Explain why this combination of choices is internally consistent — i.e., why the *absence* of a shuffle service actually makes the kill-and-restart failure model more defensible, not less.

2. Compare Snowflake's ingestion-time type inference for semi-structured data (VARIANT/ARRAY/OBJECT) against Dremel's and Photon's runtime type inference. Under what concrete workload conditions would each approach be clearly superior to the other?

3. Walk through, in your own words, exactly why a work-stealing worker in Snowflake must re-fetch stolen data from S3 rather than from the struggling peer's local cache — and identify one scenario where this rule could still make the overall query slower, not faster.

4. The lecture describes zone maps as Snowflake's only pruning statistic (no histograms, no sketches). Explain why evaluating a compound expression like `EXTRACT(YEAR FROM date_col) = 2024` against a zone map is fundamentally harder than evaluating `col > 1234`, and describe Snowflake's solution to that difficulty.

5. Using the Databricks/Snowflake TPC-DS benchmark feud (§10) as your case study, write a short checklist (4-6 items) you would apply before trusting any vendor-published database benchmark comparison.

6. (Optional, deeper) Flexible compute lets Snowflake borrow idle capacity from other customers' virtual warehouses. Explain why this mechanism could *not* be implemented the same way in a classic shared-nothing, on-premises data warehouse, tying your answer back to the shared-disk vs. shared-nothing distinction from [[Lecture 1 - Modern OLAP Database Systems]].
