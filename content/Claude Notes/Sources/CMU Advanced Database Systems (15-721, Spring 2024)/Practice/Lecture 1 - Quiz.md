---
title: "Lecture 1 - Quiz"
tags: [practice, quiz, cmu-adb, lecture1]
---

# Lecture 1 — Quiz

No answers here — see [[Lecture 1 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what was the primary limitation of running analytical queries directly on a classic row-store database system designed for operational workloads?
A. Row stores cannot represent NULL values correctly
B. An analytical query reading only a subset of columns still has to fetch entire rows/pages, pulling in unneeded data
C. Row stores cannot be partitioned across multiple nodes
D. Row stores do not support SQL's GROUP BY clause

**M2.** What does the lecture say a "data cube" required, in terms of how it was created and kept up to date?
A. It updated itself automatically on every write to the underlying tables
B. An administrator had to define it, and a human had to manually trigger refreshes (e.g., a cron job)
C. It was generated once at database creation time and never changed afterward
D. It required a dedicated GPU to compute the aggregations

**M3.** Per the lecture, what is the key structural difference between a plain "data lake" and a "Lakehouse"?
A. A data lake only supports unstructured data, while a Lakehouse only supports structured data
B. A Lakehouse uses a completely different storage medium than a data lake
C. A data lake requires someone to separately tell a catalog what files were written; a Lakehouse provides a more unified front end that handles ingestion and catalog bookkeeping together
D. A data lake is always on-premises, while a Lakehouse is always cloud-hosted

**M4.** In the lecture's six-part architecture diagram, which component is explicitly said to be responsible for knowing the contents of scanned data files, rather than the planner or the I/O service?
A. The catalog
B. The execution engine
C. The scheduler
D. The SQL parser

**M5.** What does the lecture identify as the main operational advantage of shared-disk over shared-nothing architecture?
A. Shared-disk always produces faster query latency
B. Shared-disk removes the need for a query optimizer entirely
C. Compute nodes become stateless, so scaling compute up or down doesn't require moving data, unlike shared-nothing's need to redistribute data across nodes
D. Shared-disk eliminates the need for a catalog service

**M6.** According to the lecture, why can't persistent data stored in an object store like S3 be updated in place?
A. S3 encrypts all data, making in-place edits impossible
B. S3 objects are immutable — any change requires rewriting the entire object
C. S3 only accepts append-only writes larger than 1GB
D. S3 does not support binary data, only text

**M7.** What does the lecture say about reusing intermediate query results across different queries?
A. Every major OLAP system does this by default to save computation
B. No known system actually does this, because it's functionally equivalent to defining a materialized view
C. It is only possible in shared-nothing architectures
D. It requires a dedicated GPU-based cache layer

## Hard

**H1.** The lecture names Snowflake's catalog implementation as a specific example of a broader point about catalog services. What is that example, and what point does it illustrate?
A. Snowflake uses a flat text file for its catalog, illustrating that catalogs can be simple
B. Snowflake uses FoundationDB, an entirely separate transactional database, illustrating that the catalog itself is a hard sub-problem requiring real database guarantees
C. Snowflake has no catalog at all, illustrating that catalogs are optional in shared-disk systems
D. Snowflake replicates its catalog across every compute node, illustrating that catalogs must be fully decentralized

**H2.** Per the lecture, why does a query plan represented as a DAG have an advantage over one represented as a tree, specifically for nested queries/subqueries?
A. A DAG uses less memory to store than a tree of the same size
B. A DAG allows one computed sub-result to feed two or more different downstream consumers, which a tree (one parent per node) cannot represent
C. A DAG can only be executed on distributed systems, which are always faster
D. A tree cannot represent joins, while a DAG can

**H3.** The lecture describes a specific tradeoff around predicate pushdown to an object store (e.g., S3 Select). Under which condition does the lecture say pushdown can actually end up *more* expensive than fetching and caching data locally?
A. When the predicate is a simple equality filter
B. When the same block of data is going to be used repeatedly across many different queries with different predicates, resulting in repeated fetches instead of one cached fetch
C. When the object store is located in the same region as the compute layer
D. When the file format is Parquet rather than ORC

**H4.** According to the lecture, what happened when Yellowbrick (originally a shared-nothing, on-premises appliance vendor) converted to a cloud-based shared-disk architecture?
A. They found cloud object storage was faster than their appliance hardware, requiring no changes
B. They found the object store was slower than they were used to, and rewrote large parts of the storage-access stack themselves (custom S3 client over DPDK, custom UDP protocol)
C. They abandoned the shared-disk model and reverted to shared-nothing entirely
D. They switched exclusively to using NFS mounts for all storage access

**H5.** Per the lecture, what is the practical difference between a generic container orchestrator like Kubernetes and the "coordinator" component an OLAP system needs above its workers?
A. They are functionally identical; Kubernetes can be used as the coordinator directly
B. Kubernetes only tracks whether a pod process is alive, not what it's doing internally; the database system has to build its own visibility into worker execution stage and data volumes
C. Kubernetes can only manage single-node deployments, while a coordinator manages distributed ones
D. The coordinator is responsible for billing, while Kubernetes is responsible for scheduling

**H6.** The lecture states that per-query intermediate-data volume has "no reliable correlation" with which two things, based on a cited Snowflake paper analyzing real production queries?
A. The time of day the query ran and the user who submitted it
B. The size of the persistent input data being read and the query's execution time
C. The SQL dialect used and the number of joins in the query
D. The cloud region and the compute instance type

## Very Hard

**V1.** A student in the lecture asks whether it's always better to push a predicate down to the storage layer when the capability (like S3 Select) is available. Based on Pavlo's answer, what is the deeper principle at stake, beyond just "sometimes caching is cheaper"?
A. Predicate pushdown is a strictly dominant strategy and the student's premise was simply wrong
B. The right choice depends on data access patterns that are hard to know in advance (how often a given block will be reused across differently-filtered queries), which is part of why this kind of decision-making is valuable enough that people pay for managed database products
C. Predicate pushdown should never be used because object stores charge unpredictably for it
D. The decision should always default to caching, since S3 round trips are always slower than local computation

**V2.** The lecture argues that shared-disk architecture's dominance is best explained by which kind of reasoning, based on Pavlo explicitly acknowledging shared-nothing "potentially is faster"?
A. A pure performance argument — shared-disk wins because it is computationally faster in every case
B. A pure security argument — shared-disk wins because object stores enforce better access control
C. An economic/operational argument — shared-disk's engineering and operational savings (no self-managed replication, flexible compute scaling, inherited vendor improvements) outweigh an acknowledged raw-latency disadvantage
D. A historical-accident argument — shared-disk won purely because Stonebraker endorsed it first

**V3.** The lecture describes two explicit reasons why the planner should not itself scan raw files, and why the I/O service should not independently interpret file contents. What is the shared underlying principle behind both design decisions?
A. Both components lack sufficient network bandwidth to perform scans
B. File-content knowledge (parsing, decoding, statistics) should live in exactly one place — the execution engine, which already performs scans — to avoid duplicated, potentially diverging logic across components
C. Only the catalog is legally permitted to read file contents, for compliance reasons
D. The planner and I/O service run on different programming languages than the execution engine, making shared logic impossible

**V4.** Based on the lecture's discussion of consistent hashing (used by Snowflake to reassign compute-node responsibility when scaling), what is the core problem this technique solves, as contrasted with naive `hash(key) % num_nodes` partitioning?
A. Consistent hashing eliminates the need for a catalog entirely
B. Naive modulo hashing requires almost all keys to be reassigned when the number of nodes changes, while consistent hashing only reassigns a small fraction (close to 1/new_node_count) of keys
C. Consistent hashing guarantees zero data movement under any scaling event
D. Consistent hashing is only usable in shared-nothing systems, not shared-disk ones
