---
tags: [practice, quiz, answers, cmu-adb, lec21]
---

# Lecture 21 — Quiz: Answers

Companion note: [[Lecture 21 - Yellowbrick Data Warehouse System]]. Questions: [[Lecture 21 - Quiz]].

## Medium

**M1. B — A shared-nothing appliance using FPGA acceleration.**
The lecture states Yellowbrick began (2014) as an on-prem appliance, originally shared-nothing, with custom FPGA acceleration for hashing/Bloom filters, decompression, and row-to-column transposition. (A) describes the cloud version's category, not the original. (C) ignores the FPGA acceleration explicitly named. (D) names the wrong accelerator type — Yellowbrick used FPGAs, not GPUs.

**M2. B — Postgres 9.5.**
The lecture states Yellowbrick started as a fork of Postgres 9.5, written in C++, retaining the Postgres front end, parser, and catalog. (A), (C), and (D) are all other systems named elsewhere in the course but not the one Yellowbrick forked.

**M3. B — A write-back cache.**
Pavlo explicitly characterizes the worker-node caching behavior as a write-back cache (data fetched from the object store, populated into cache, object store remains source of record) — this is his evidence against the paper's own "shared-nothing" label. (A) is the opposite caching model. (C) and (D) aren't described in the lecture at all.

**M4. B — Exactly one pod maps to exactly one node, to avoid hardware-access conflicts.**
The lecture states this explicitly as a deliberate departure from standard Kubernetes practice — needed because a worker pod takes over the node's hardware for low-level optimizations, and two pods sharing a node would conflict. (A) describes normal Kubernetes behavior, which Yellowbrick avoids. (C) and (D) aren't supported by the transcript.

**M5. B — Converts a vectorized columnar batch into row-oriented form before a hash join or inter-worker transfer.**
This is the transpose operator's stated purpose: early materialization to row format so the receiving side's working set fits in L3 cache. (A) reverses the direction. (C) and (D) are not described in the lecture.

**M6. B — To allow LLVM, which is single-threaded per compilation unit, to compile independent pieces in parallel.**
Explicitly stated: LLVM's core compiler is single-threaded for a given compilation unit, so Yellowbrick splits plans into fragments compiled in parallel, then dynamically links them. (A), (C), and (D) are not given as reasons in the lecture.

**M7. C — Rendezvous (highest random weight) hashing.**
Stated explicitly and walked through in detail (§9). (A) is Snowflake's technique, explicitly contrasted against Yellowbrick's choice. (B) is the naive baseline both real schemes improve on. (D) isn't mentioned.

**M8. B — MySQL InnoDB's young/old two-list LRU scheme.**
Pavlo explicitly says Yellowbrick's approximate LRU description "smells a lot like" MySQL's eviction policy, detailing the young-list/old-list mechanism. (A), (C), and (D) describe different eviction strategies not attributed to Yellowbrick in the lecture.

## Hard

**H1. B — Because the described write-back caching behavior implies the object store, not local disk, is the system of record.**
This is exactly Pavlo's stated reasoning: a genuinely shared-nothing system wouldn't need to fetch data back from a separate store, since it would already permanently own it locally. (A), (C), and (D) are not the reasoning given — (D) is also factually wrong, since the paper does use the term.

**H2. B — Simpler implementation and O(n) lookup for consistent hashing's O(log n) lookup and more complex ring management.**
This is the explicit tradeoff walked through in the Q&A: Rendezvous hashing is O(n) per lookup (hash against every worker) but simpler to implement; consistent hashing is O(log n) via the ring but has slower initialization/rebalancing and more implementation complexity. (A) reverses the direction. (C) and (D) are not the tradeoffs the lecture names.

**H3. B — To align with Linux huge-page sizing and comfortably fit within L3 cache.**
Stated explicitly in §13: the 2MB chunk size is deliberately chosen to match Linux's 2MB huge-page size while also being small enough to sit in L3 cache (tens of megabytes). (A), (C), and (D) are not given as reasons and don't match the actual numbers discussed.

**H4. B — THP merges pages in the background without the application's knowledge, blocking access during reorganization and risking wide invalidation on small writes.**
This is the exact mechanism Pavlo warns about: THP's background reorganization blocks the process during the merge, and any small write within a merged region invalidates assumptions across the whole region. (A) is factually backwards (THP merges *into* larger pages, same end size as regular huge pages). (C) is false — THP exists on Linux. (D) misdescribes THP, which operates transparently/automatically, the opposite of requiring explicit opt-in.

**H5. A — Yellowbrick requires all data to be explicitly loaded/managed by the system before querying; it cannot query arbitrary files sitting in an object store in-situ.**
Stated explicitly as the key structural difference from Dremel/BigQuery, Databricks, and Iceberg-enabled Snowflake — Yellowbrick is not a Lakehouse system in this sense. (B), (C), and (D) are not supported by the lecture; (D) is directly contradicted since the whole point is that Yellowbrick's model differs from Snowflake's Iceberg integration.

**H6. B — To eliminate the kernel-space memory copy that standard OS-mediated I/O otherwise requires.**
Stated explicitly as the reason for custom NVMe/NIC drivers running in user space. (A), (C), and (D) are not given as reasons in the lecture; (D) is also false since the lecture confirms containers did not block these optimizations.

**H7. B — Query plan quality differences across systems aren't accounted for, so the comparison can't explain *why* performance differs.**
This is Pavlo's central critique in §20: several compared systems use different execution strategies (C++ compilation vs. not; Photon vs. plain Spark SQL for Databricks) and the benchmark can't surface whether a result reflects architecture or just plan quality/instance-tier choice for that run. (A) is not raised as an issue (scale factor was held at 1 across systems per the lecture). (C) is false — cost-per-hour normalization is explicitly discussed. (D) is not stated or implied.

## Very Hard

**V1. B — Certain single-threaded coordination steps (e.g., a final result combine) may require isolating one query at a time, and workers could plausibly start a next query's early stages while finishing the current one's combine step.**
This is explicitly flagged by Pavlo as speculative ("I'm speculating, I don't know") but is the partial justification he offers in the extended Q&A. (A), (C), and (D) are not mentioned anywhere in the lecture.

**V2. B — Because of Amdahl's law — scheduling overhead is a small fraction of total query time, so even a huge improvement to it yields a much smaller overall speedup.**
Pavlo invokes Amdahl's law directly: the 500x figure applies specifically to the scheduling-overhead portion of total query time, not to overall query runtime, since scheduling was never the dominant cost. (A) is not stated — the figure is presented as a real (if narrow) claim. (C) is false. (D) is not supported by the transcript.

**V3. B — It reduces lock/latch contention on the receiving hardware device, since there's no generic shared inbound queue being contended over.**
This is the explicit benefit Pavlo attributes to addressing a specific CPU thread rather than a generic mailbox. (A), (C), and (D) are not claims made in the lecture.

**V4. A — The custom allocator and scheduler claims (100x, 500x) describe narrow sub-component speedups, not end-to-end gains, and the team couldn't identify which single optimization mattered most when asked directly.**
This combination is exactly the first-principles breakdown's central evidence against an uncritical reading of "custom engineering = speed": component-level multipliers don't translate proportionally to end-to-end results (confirmed by the modest ~20% average network improvement), and the team's own inability to rank which optimization mattered most undercuts any confident causal story. (B), (C), and (D) are all false per the transcript (the custom S3 client was ~3x faster, not slower; no claim about competitor infrastructure is made; real benchmark numbers are presented, which is in fact praised as unusual for this arc).

**V5. B — Yellowbrick used DPDK; Pavlo recommends eBPF (noting io_uring could help too) today.**
Stated explicitly in the closing synthesis (§21): Pavlo says he would favor eBPF over DPDK today, and notes io_uring might help in comparable situations. (A), (C), and (D) all invert or misstate the actual technologies named.

**V6. B — One query in the TPC-DS workload, which transferred unusually large data volumes, showed roughly a 70% improvement.**
This is the specific counterpoint Pavlo raises to the "only ~20% on average" framing — the benefit scales with how much data a query actually moves, and the data-heavy outlier query shows a much larger gain. (A), (C), and (D) are not mentioned in the lecture.
