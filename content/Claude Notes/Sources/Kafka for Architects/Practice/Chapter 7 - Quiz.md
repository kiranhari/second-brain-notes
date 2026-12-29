---
title: "Chapter 7 — Quiz"
tags: [book-notes, kafka, quiz]
---

# Chapter 7 — Quiz

Source chapter: [[Chapter 7 - Kafka interaction patterns]]
Answers: [[Chapter 7 - Quiz - Answers]]

## Medium

**M1.** In the "smart endpoints, dumb pipes" pattern, where does processing logic live?
A) Inside the Kafka broker
B) Inside the sidecar proxy
C) At the producer/consumer endpoints
D) Inside the service mesh control plane

**M2.** What does CQRS stand for?
A) Command Queue Replication Strategy
B) Command Query Responsibility Segregation
C) Consumer Quorum Read Service
D) Centralized Query Routing System

**M3.** In Kafka's tiered storage, where does "hot" data reside?
A) In Amazon S3
B) On the local disks of the Kafka broker
C) In the Schema Registry
D) In the `connect-offsets` topic

**M4.** Which internal Kafka Connect topic stores connector configuration data?
A) `connect-statuses`
B) `connect-offsets`
C) `connect-configs`
D) `__consumer_offsets`

**M5.** What is the default value of the producer property `enable.idempotence` since Kafka 0.11.0?
A) false
B) true
C) It has no default and must always be set explicitly
D) It only applies to transactional producers

**M6.** What does a tombstone message (null value) cause a JDBC sink connector to do?
A) Insert a new row with null values
B) Throw an unrecoverable error
C) Delete the database record matching the message's key
D) Skip the message silently with no effect

## Hard

**H1.** Why does the book call ESB (enterprise service bus) an antipattern?
A) It cannot perform data transformation
B) It centralizes logic into a development bottleneck and is a logical single point of failure even when clustered
C) It is incompatible with REST APIs
D) It requires Kafka to function at all

**H2.** A service instance using manual partition assignment for the Kafka request-response pattern crashes. What happens to its in-flight requests?
A) Kafka automatically reassigns the partition and recovers the request context
B) The requests are automatically retried by the broker
C) No automatic recovery happens — custom logic must handle it, since manual assignment has no failover
D) The requests are routed to a dead-letter topic automatically

**H3.** Why can't a JDBC source connector in `incrementing` mode alone detect that an existing row was updated?
A) Incrementing mode polls too infrequently to see updates
B) Incrementing mode only tracks new rows via an ever-increasing key/sequence column, which doesn't change when an existing row is modified
C) JDBC connectors never support update detection under any mode
D) Incrementing mode requires a timestamp column to function at all

**H4.** What is the key architectural difference between the classic (eager) Kafka request-response broadcasting strategy and the dedicated-reply-topic strategy?
A) Broadcasting uses one shared response topic filtered per-instance via separate consumer groups; dedicated topics give each instance its own isolated topic
B) They are functionally identical
C) Dedicated topics require manual partition assignment while broadcasting does not
D) Broadcasting cannot use correlation IDs

**H5.** In the transactional outbox pattern, what specifically is guaranteed to be atomic?
A) The outbox row insert and the publish to Kafka
B) The business-table write and the outbox-table insert, because they share one database transaction
C) The relay's publish and its subsequent delete/mark-published step
D) Nothing is ever atomic in this pattern

## Very Hard

**V1.** Why does the chapter say Kafka Connect's shared worker-level `group.id` applies even to source connectors, which act as producers rather than consumers?
A) It's a documentation error — source connectors don't actually use group.id
B) It coordinates Connect *worker* membership and task redistribution across the cluster, which is a separate concern from any embedded consumer group a connector might also use internally
C) Source connectors secretly consume from the source system using Kafka's consumer protocol
D) It only applies when Schema Registry is enabled

**V2.** A stream-processing app enables Kafka transactions for its read-process-write pipeline but a downstream consumer is reading with `isolation.level=read_uncommitted`. What is the practical consequence?
A) No consequence — isolation level only affects producers
B) The consumer may see output records from a transaction that later gets aborted, defeating the exactly-once guarantee from that consumer's point of view
C) The consumer will throw an exception on startup
D) The transaction will be forcibly aborted by the broker

**V3.** Why does producer idempotence alone fail to prevent the specific failure described in the OrderService four-writes example (section 7.4.2), where a crash occurs between writing `Billing`/`Shipment` and writing `Inventory`/committing the offset?
A) Idempotence only guarantees correctness within one producer-partition relationship; it has no mechanism for coordinating atomic visibility across multiple independent writes to different topics
B) Idempotence doesn't work with Avro-serialized messages
C) Idempotence is disabled by default so this scenario can't occur
D) `acks=all` would have prevented this if set correctly, with no transaction needed

**V4.** Per the chapter, why doesn't the transactional outbox pattern actually eliminate the dual-write problem rather than just relocate it?
A) Because Kafka itself still requires 2PC to work correctly
B) Because the relay's publish-to-Kafka step and its own cleanup (delete/mark-published) step are two separate operations with no inherent atomicity between them, even though the original business-write + outbox-insert pair is atomic
C) Because outbox tables cannot be written inside a database transaction
D) Because KIP-939 has already made this pattern obsolete
