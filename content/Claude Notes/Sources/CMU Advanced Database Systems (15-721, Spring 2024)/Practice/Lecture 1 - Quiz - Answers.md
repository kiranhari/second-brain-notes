---
title: "Lecture 1 - Quiz - Answers"
tags: [practice, quiz, cmu-adb, lecture1, answers]
---

# Lecture 1 — Quiz — Answers

Questions in [[Lecture 1 - Quiz]].

## Medium

**M1. B** — Correct: the lecture states that OLAP queries reading a subset of columns still fetch entire rows/pages on a row store, pulling in unneeded data. A is wrong (NULL handling isn't mentioned). C is wrong (row stores can be partitioned; that's not the stated limitation). D is wrong (GROUP BY support isn't a row-store limitation at all).

**M2. B** — Correct, directly from the lecture: data cubes required an administrator to define them and a human to manually trigger refreshes (e.g., a nightly cron job). A is wrong — the lecture emphasizes they were explicitly *not* automatic. C is wrong — refreshes happened repeatedly, not once. D is wrong — no GPU requirement is mentioned; this predates GPU-accelerated databases entirely.

**M3. C** — Correct: the lecture's distinction is that a data lake requires someone to separately register written files with a catalog, while a Lakehouse unifies ingestion and catalog bookkeeping into one front end. A is wrong — both can handle various data types; that's not the distinguishing feature named. B is wrong — both typically use the same object-store medium (e.g., S3). D is wrong — neither is defined by on-prem vs. cloud in the lecture.

**M4. B** — Correct: the lecture explicitly rejects having the planner or I/O service inspect file contents, assigning that responsibility to the execution engine (which already performs scans). A is wrong — the catalog *stores* metadata the execution engine supplies, but doesn't itself scan files. C and D are not given this responsibility in the lecture.

**M5. C** — Correct, and this is the lecture's central architectural claim. A is wrong — the lecture explicitly says shared-nothing "potentially is faster." B is wrong — the optimizer is a separate concern entirely. D is wrong — shared-disk systems still rely heavily on a catalog.

**M6. B** — Correct: the lecture states object stores like S3 are immutable, so any change requires rewriting the entire object, which drives log-structured, append/compact storage designs. A, C, and D are not stated reasons in the lecture.

**M7. B** — Correct, a direct quote-paraphrase: no system reuses intermediate results across queries because doing so is "basically the same thing" as defining a materialized view. A is the opposite of what's stated. C and D are unsupported by the lecture.

## Hard

**H1. B** — Correct: Snowflake's use of FoundationDB (an entire separate transactional database) to implement its catalog is given as evidence that the catalog is a genuinely hard sub-problem requiring transactional/fault-tolerant/fast guarantees, not a simple bookkeeping afterthought. A, C, and D all misstate or invert the example.

**H2. B** — Correct: a tree has exactly one parent per node, so a shared sub-result (e.g., from a CTE or nested query) can't be computed once and fed to two different downstream consumers; a DAG can represent exactly that reuse. A is irrelevant to the lecture's point. C is false — distribution isn't the issue, structure is. D is false — trees can represent joins, just not the specific reuse pattern described.

**H3. B** — Correct, directly from the lecture's own example: repeatedly re-fetching filtered subsets of the same frequently-reused block via pushdown can cost more than fetching the block once and caching it locally. A, C, and D are not the condition given.

**H4. B** — Correct: Yellowbrick found the object store dramatically slower than their on-prem hardware and responded by rewriting their S3 client over Intel DPDK and switching to a custom UDP-based network protocol, among other changes. A is the opposite of what happened. C is false — they stayed on the shared-disk model, just engineered around its weaknesses. D is not mentioned and contradicts the DPDK/custom-client approach described.

**H5. B** — Correct: the lecture explicitly contrasts Kubernetes (which only sees whether a pod is alive) with the coordinator a database system must build itself to track worker execution stage and data volumes. A is false — they are explicitly distinguished. C and D are not claims made in the lecture.

**H6. B** — Correct: the lecture cites a Snowflake paper finding no reliable correlation between intermediate-data volume and either the size of the input data being processed or the query's execution time. A, C, and D are not the dimensions discussed.

## Very Hard

**V1. B** — Correct: Pavlo's point is that whether pushdown or local caching wins depends on access-pattern knowledge (will this block be reused across many different filters?) that's hard to know in advance — exactly the kind of decision-making sophistication that justifies paying for a managed database product that handles it well. A and D overstate a fixed rule that the lecture explicitly denies exists. C is not stated or implied.

**V2. C** — Correct: the lecture frames shared-disk's dominance as an economic/operational argument — engineering and operational savings outweighing an acknowledged raw-latency cost (shared-nothing "potentially is faster") — not a pure performance claim. A directly contradicts the lecture's own statement. B and D are not arguments made in the lecture.

**V3. B** — Correct: both design decisions (planner not scanning files directly, I/O service not independently interpreting contents) share the same underlying principle — file-content knowledge should live in one place (the execution engine) to avoid duplicated, potentially diverging logic, exactly as argued in the Exercises-Answers discussion of this same point. A, C, and D are fabricated justifications not present in the lecture.

**V4. B** — Correct: this is the exact problem demonstrated by this note's worked example — naive modulo hashing reassigns nearly all keys when the node count changes, while consistent hashing reassigns close to the theoretical minimum fraction (~1/new_node_count). A, C, and D overstate or misstate what consistent hashing actually guarantees (it reduces, but does not eliminate, data movement, and it isn't restricted to shared-nothing systems).
