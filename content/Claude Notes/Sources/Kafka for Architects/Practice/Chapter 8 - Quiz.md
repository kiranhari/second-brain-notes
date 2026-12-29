---
title: "Chapter 8 — Quiz"
tags: [book-notes, kafka, quiz]
---

# Chapter 8 — Quiz

Source chapter: [[Chapter 8 - Designing streaming applications]]
Answers: [[Chapter 8 - Quiz - Answers]]

## Medium

**M1.** Which two core abstractions does the Kafka Streams DSL provide?
A) Producer and Consumer
B) KStream and KTable
C) Topic and Partition
D) Source and Sink

**M2.** By default, what underlying storage engine does Kafka Streams use for local state stores?
A) MySQL
B) RocksDB
C) Redis
D) An in-memory HashMap with no persistence

**M3.** What is the naming convention for a Kafka Streams changelog topic?
A) `<store_name>-<application_id>`
B) `<application_id>-<store_name>-changelog`
C) `changelog-<application_id>`
D) `<store_name>-backup`

**M4.** Which window type is specifically used for stream-stream joins, based on the difference between two events' timestamps?
A) Tumbling window
B) Session window
C) Sliding window
D) Hopping window

## Hard

**H1.** What must be true of two topics before they can be joined in Kafka Streams?
A) They must have the same retention period
B) They must be copartitioned: same partition count and same key/partitioning strategy
C) They must both be compacted topics
D) They must share the same consumer group

**H2.** In a stream-table join between an Orders stream and a Customers table, which event triggers a new output result?
A) Only an update to the Customers table
B) Either a new Orders event or a Customers table update, symmetrically
C) Only a new Orders event that finds a matching key in the table
D) Neither — stream-table joins never produce output

**H3.** Why did the book reject a direct Transactions-stream-to-Profiles-table join for the Customer 360 ODS?
A) Stream-table joins are not supported by Kafka Streams
B) Profile updates alone wouldn't trigger a new output, letting the aggregate go stale
C) The two topics have different partition counts that cannot be reconciled
D) Transactions and Profiles use incompatible serialization formats

**H4.** What does a `GlobalKTable` allow you to do that a regular `KTable` does not?
A) Join without the copartitioning requirement, since the full table is replicated to every task
B) Store unlimited data with zero memory cost
C) Update the table from multiple topics simultaneously
D) Skip the changelog topic entirely

## Very Hard

**V1.** What is the key architectural difference in how Kafka Streams and Apache Flink handle partitioning?
A) They are functionally identical
B) Kafka Streams' partitioning is Kafka's own partitioning; Flink's partitioning is a logical, in-memory concept independent of Kafka
C) Flink has no concept of partitioning at all
D) Kafka Streams partitions only by key hash, while Flink partitions only by round robin

**V2.** A Kafka Streams task fails and is reassigned to a healthy instance. Which statement correctly describes what is reassigned?
A) Only the input partition assignment; the state store and topology must be rebuilt from scratch by a human
B) The entire task as an atomic unit — partition assignment, state stores, and the topology instance — moves together
C) Only the topology instance; partitions remain with the failed instance until it restarts
D) Nothing is reassigned; the task is simply dropped and reprocessed from the beginning of the topic

**V3.** Late-arriving data that falls outside a window's grace period is dropped. Why does the book emphasize that this specific failure mode is unusually dangerous compared to a typical application error?
A) It causes the entire Kafka Streams application to crash immediately
B) It raises an exception that is easy to miss in logs
C) It produces no exception at all — the data loss is silent, making it hard to detect without deliberately monitoring for it
D) It only affects tumbling windows, never other window types
