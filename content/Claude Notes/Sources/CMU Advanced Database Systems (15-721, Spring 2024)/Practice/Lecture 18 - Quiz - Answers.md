## Lecture 18 — Quiz — Answers
See [[Lecture 18 - Databricks Photon and Spark SQL]] and [[Lecture 18 - Quiz]].

### Medium
**M1.** B — Photon is a library embedded inside Spark/the Databricks Runtime, providing fine-grained operator kernels, not a standalone system (§8).

**M2.** B — Spark's first version only exposed a low-level RDD API; SQL support arrived later, first via Shark, then native Spark SQL in 2015 (§3–5).

**M3.** A — SQL could only be used for a program's initial invocation; you couldn't intermix SQL and Spark-API/Scala code within the same program (§4).

**M4.** A — Disks got dramatically faster over time while the JVM's own garbage-collection and managed-memory overhead became the actual bottleneck, flipping the expected disk-bound assumption (§6–7).

**M5.** B — JNI lets JVM code invoke C++ Photon code by passing memory pointers within the same process, at ~23–25ns overhead per call (§8).

**M6.** B — A position list is a vector of still-valid tuple offsets within a batch, tracking which rows remain active after a filter, found to outperform an active-row bitmap except in near-fully-active cases (§13).

**M7.** B — Fused operators make per-operator query profiling very hard to convey to users, and Photon doesn't do code generation at all, so operator fusion (which requires codegen) is off the table for both reasons (§14).

### Hard
**H1.** B — Expression fusion combines multiple primitives within a single operator (horizontal fusion), unlike Hyper's operator fusion, which combines multiple operators across a pipeline (vertical fusion) (§14).

**H2.** B — Most queries have more data volume near the bottom of the plan; starting the Photon-injection search there maximizes the length of each contiguous all-Photon run before a boundary crossing, minimizing costly transitions where they'd matter most (§16).

**H3.** A — Spark pre-allocates more partitions than needed and consolidates underutilized ones (removing capacity); Dremel dynamically adds new partitions on overflow (adding capacity) — different mechanisms achieving the same end result (§18).

**H4.** B — Macro adaptivity operates at shuffle-stage boundaries using query-level statistics (worker rescaling, join-strategy switching); micro adaptivity operates within a single operator, switching implementation variants based on a specific batch's observed characteristics (§17).

**H5.** B — Reusing the existing JVM memory manager avoids duplicating memory-tracking/reporting infrastructure and keeps accounting centralized, even though Photon's computation itself runs in C++ (§15).

**H6.** A — Cloudera never had its own cloud offering despite its name, and AWS made more money running Hadoop than Cloudera did, a structural weakness independent of any single technical decision (§5).

### Very Hard
**VH1.** B — Catalyst would most likely run 1-2 in Photon, transition to Java for operator 3 (paying one adapter + one transition cost), then transition back to Photon for 4-5 — unless the data volume at that specific point in the plan is small enough that the transition costs outweigh the benefit of using Photon there at all, in which case the optimizer might leave more of the plan running in plain Java instead. The cost model is explicitly volume-weighted, not a blanket all-or-nothing rule (§16).

**VH2.** B — A new JVM/JIT engine remains operationally defensible when the team is small, the workload is narrow and predictable, and there's no multi-tenant production-debugging burden — precisely the conditions under which the organizational costs (specialized debugging tooling, hard-to-hire-for compiler-internals expertise) the lecture names would be much smaller, closer to CMU's own research-scale Hyper-style system than to Databricks's production service (§12).

**VH3.** B — The compaction process must actually scan and columnarize the data to write it into Parquet's columnar format in the first place; that mandatory scan is what makes computing and recording statistics in the catalog possible as a natural byproduct, not a separate add-on step (§22).

**VH4.** B — It's a win-win specifically when faster execution reduces total compute-hours enough to offset the higher per-hour Photon rate; it fails to hold for workloads dominated by very short queries (where transition/startup overhead dominates) or for query shapes Photon accelerates only modestly, consistent with the lecture's own TPC-H breakdown showing uneven, query-shape-dependent speedups (§20).

**VH5.** B — Photon optimizes for zero customer disruption and incremental, low-risk rollout, at the cost of permanently carrying JVM↔C++ transition overhead for any operator it never natively implements; Presto/Velox optimizes for a cleaner, fully-native execution core with no such per-operator transition tax, at the cost of a larger, riskier one-time migration effort for existing customers and code (§23).
