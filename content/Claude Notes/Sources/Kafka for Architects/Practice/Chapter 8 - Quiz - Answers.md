---
title: "Chapter 8 — Quiz — Answers"
tags: [book-notes, kafka, quiz]
---

# Chapter 8 — Quiz — Answers

Source chapter: [[Chapter 8 - Designing streaming applications]]
Quiz: [[Chapter 8 - Quiz]]

## Medium

**M1.** B) KStream and KTable — the chapter names these as the two core abstractions provided by the Kafka Streams DSL: KStream for continuous event streams, KTable for stateful table-like views.

**M2.** B) RocksDB — the book states the state data is kept in memory, "by default using RocksDB for persistence."

**M3.** B) `<application_id>-<store_name>-changelog` — given explicitly as the deterministic naming format for changelog topics.

**M4.** C) Sliding window — the book specifies sliding windows are "specific to join operations" and are "calculated based on the difference in event timestamps."

## Hard

**H1.** B) They must be copartitioned: same partition count and same key/partitioning strategy — this is the explicit copartitioning requirement for joins.

**H2.** C) Only a new Orders event that finds a matching key in the table — "a new incoming order triggers the join operation... updates to the Customer table do not trigger a reprocessing of the already processed orders."

**H3.** B) Profile updates alone wouldn't trigger a new output, letting the aggregate go stale — this is precisely the limitation the book identifies for stream-table joins in the ODS context, violating the "always reflects current profile data" requirement.

**H4.** A) Join without the copartitioning requirement, since the full table is replicated to every task — "GlobalKTables are immutable and serve as a read-only view for the application, ensuring fast lookups without partitioning constraints."

## Very Hard

**V1.** B) Kafka Streams' partitioning is Kafka's own partitioning; Flink's partitioning is a logical, in-memory concept independent of Kafka — stated directly: "stream partitioning is a logical concept that governs how data is distributed in memory... independent of Kafka or any other external system."

**V2.** B) The entire task as an atomic unit — partition assignment, state stores, and the topology instance — moves together — "Tasks are immutable in terms of their structure. If an application instance fails, the entire unit... is reassigned to a different application instance."

**V3.** C) It produces no exception at all — the data loss is silent, making it hard to detect without deliberately monitoring for it — "Unlike typical errors, these issues do not trigger exceptions, making them especially challenging to identify and debug."
