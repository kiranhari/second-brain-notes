---
title: "Lecture 1 - Exercises - Answers"
tags: [practice, exercises, cmu-adb, lecture1, answers]
---

# Lecture 1 — Exercises — Answers

See the questions in [[Lecture 1 - Exercises]].

## 1. Shared-nothing vs. shared-disk decision factors
Three concrete, lecture-grounded factors on each side:

**Favor shared-nothing when:**
- You need the raw latency shared-nothing offers, and the lecture is explicit that shared-nothing "potentially is faster" because everything is local — if your workload is latency-critical and your data volume is bounded/predictable, you may not need the flexibility shared-disk buys you.
- You can tolerate (or already have tooling for) the operational burden of manual data redistribution on scale events — if your cluster size is genuinely static, shared-nothing's main weakness never gets exercised.
- You need full control over physical data placement for reasons outside the lecture's scope (e.g., regulatory requirements about exactly which physical disks/regions hold which data) — shared-disk hands this control to a cloud vendor's object store semantics.

**Favor shared-disk when:**
- Your compute and storage scaling needs are decoupled — e.g., bursty query concurrency against a fairly stable total data volume. The lecture's central claim is that this decoupling is the main driver of shared-disk's adoption.
- You want to avoid building your own replication/fault-tolerance layer for persistent data — shared-disk systems get this "for free" from the object store (S3's durability SLA), per §15 of the note.
- You expect to benefit from the underlying object store's own ongoing improvements (the lecture's S3 Select example) without re-engineering your system every time the vendor ships something new.

A reasonable decision rule: if you can clearly name a recurring scaling event (adding/removing compute capacity) that would be expensive under shared-nothing, shared-disk almost always wins today, per the lecture's own explanation of why the entire industry converged there over the last decade — the exception is genuinely latency-bound, stable-footprint workloads where shared-nothing's speed advantage is worth the operational cost.

## 2. Tracing a GROUP BY query through the architecture
1. **Parser**: tokenizes the SQL string into an intermediate representation (table/column names as unresolved tokens, operators, literals).
2. **Binder** (part of the planner): resolves `orders`, `customer_id`, `amount`, `region` against the **catalog** — confirms the table exists, the columns exist and have known types, and rewrites the query into canonical form if needed. This is the first catalog touchpoint.
3. **Optimizer** (part of the planner): also consults the **catalog** for statistics (row counts, column cardinality/selectivity estimates for `region = 'EU'`) to cost different physical plans (e.g., whether to push the `region = 'EU'` filter before or during the scan, which join/aggregation strategy to pick for the `GROUP BY`). Produces a physical plan, ideally a DAG.
4. **Scheduler**: receives the physical plan and consults the **catalog** again — this time to find *where* the `orders` data physically lives (which files, on which nodes/object-store paths) and who in the cluster is responsible for executing against it.
5. **Execution engine**: receives dispatched work, requests data blocks from the **I/O service** (which may hit local disk or an object store) to perform the sequential scan + filter (`region = 'EU'`) + aggregation (`GROUP BY customer_id, SUM(amount)`). As it scans, it may derive new statistics about the actual data and update the **catalog** with them (the lecture's §9 point: the execution engine, not the planner or I/O service, owns this responsibility, to avoid duplicating scan logic).
6. The final aggregated result flows back up through the execution engine to the user.

The catalog is touched at binding (schema resolution), optimization (statistics for costing), scheduling (physical data location), and potentially again after execution (updated statistics) — it is the one piece of shared infrastructure every other component depends on, matching the lecture's characterization of it as "pivotal."

## 3. Partial consistent-hash reassignment failure
If the catalog update for a ring-rebalancing event only partially completes (some keys reassigned to the new node, others still pointing at their old owner), you get a **split-brain view of data ownership**: different components (or the same component at different times) could disagree about which node is authoritative for a given key's data. Concretely, this could cause:
- **Duplicate work or missed data**: a scheduler consulting a stale catalog snapshot might dispatch a scan to the old node for data that's now considered "owned" by the new node (or vice versa), either double-counting or silently missing rows for a query spanning the affected keys.
- **Inconsistent results across concurrent queries**: one query running against the pre-update catalog state and another against the post-update state could return different answers for the same logical request, with no error raised — a correctness bug, not a visible crash.

This is exactly why the lecture insists reassignment happen "in a transactional manner on your catalog": the reassignment needs to be atomic (all affected key ranges flip ownership together, or none do) so no window exists where the catalog's view of ownership is self-contradictory. Without that guarantee, a partial failure during rebalancing produces exactly the kind of silent, intermittent correctness bug that's hardest to debug — similar in spirit to the uncoordinated interleaving bugs seen in concurrent systems generally (two readers of catalog state, caught mid-update, see different "truths").

## 4. Planner directly inspecting files instead of using the execution-engine scan path
The concrete engineering cost is **duplicated scanning logic maintained in two places**, with no guarantee they stay consistent. The lecture's own example — "an ANALYZE command in SQL is just a sequential scan" — makes the point directly: file-format parsing, decompression, handling of embedded semi-structured payloads, and footer/metadata interpretation (per §17) all have to be implemented once for the execution engine's scans and, under this alternative design, implemented *again*, independently, for the planner's own file inspection. Any bug fix, format-version upgrade, or new encoding support added to one scanning implementation has to be manually ported to the other or the two paths silently diverge — e.g., the planner's statistics could reflect an older understanding of a file's structure than what the execution engine actually reads at execution time, producing optimizer decisions based on stale or wrong assumptions. This is the same "lowest common denominator" cost the lecture names generally for decomposed-but-overlapping responsibilities (§8): the fix is to have exactly one component (the execution engine, since it already scans) own file-content knowledge, and have every other component (including the planner, via the catalog) consume that knowledge secondhand.

## 5. Persistent vs. intermediate data in a real pipeline
Example: a nightly Spark job that reads raw event logs, performs a multi-stage join + aggregation, and writes a daily summary table to S3.
- **Genuinely persistent**: the final daily summary table written to S3. This is the pipeline's source of record for downstream dashboards/queries — it needs the durability guarantees of the storage layer (replication, backup, versioning), exactly as the lecture's persistent-data category implies.
- **Genuinely intermediate**: the shuffle output between the join stage and the aggregation stage (Spark's own shuffle files). This data has no value once the job completes successfully — it exists purely to pass state between pipeline stages within a single run, matching the lecture's intermediate-data category exactly.

What goes wrong if you treat them identically:
- **Over-protecting the intermediate data**: if the shuffle files were written to durable, replicated, versioned S3 storage "just to be safe," you'd pay real latency and cost for guarantees you don't need — exactly the "costs money, it's slow" problem the lecture names for writing intermediate data to S3 unnecessarily (§12). Local/ephemeral disk is both cheaper and faster for this.
- **Under-protecting the persistent data**: if the daily summary table were instead treated as disposable scratch space (e.g., written to a node's local disk with no replication), a single node failure after the job completes could silently destroy your actual deliverable, with no object-store-provided durability to fall back on — the opposite failure mode, and the more dangerous one, since it looks fine until the exact moment a node dies.

## 6. When blanket predicate pushdown backfires
Scenario: a BI dashboard with 50 analysts, each running slightly different filtered queries (different date ranges, different region filters) against the *same* underlying large Parquet file in S3 throughout the business day. If the query engine always pushes each analyst's individual filter down via an S3-Select-style mechanism, every single query triggers its own S3-side filtering pass over (potentially) the same underlying blocks, repeatedly paying S3's per-request/per-byte-scanned cost and round-trip latency for data that substantially overlaps across queries. Per the lecture's own caveat (§13): "it may be the case that the block of data you need it's going be used over and over again... therefore I'm making now multiple requests to S3... whereas it would have been cheaper just to go get it once, cache it, then do all my filtering locally." The fix in this scenario: fetch the file (or its relevant row groups) into a local/shared cache once, and let the 50 analysts' varying filters run against the cached copy locally — turning N round trips with pushdown into 1 round trip plus N cheap local filters.
