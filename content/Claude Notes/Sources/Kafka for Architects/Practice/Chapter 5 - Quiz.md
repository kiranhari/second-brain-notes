---
title: "Chapter 5 — Quiz"
tags: [book-notes, kafka, quiz]
---

# Chapter 5 — Quiz

Linked from: [[Chapter 5 - Kafka in real-world use cases]] · Answers: [[Chapter 5 - Quiz - Answers]]

## Medium

**M1.** In the compacted-topic pattern (Figure 5.2) for Customer360Service, what does Kafka retain for each key?
A. Every historical version of the value, forever
B. Only the most recent value for each key
C. Only values older than the retention period
D. A random sample of values per key

**M2.** Which component in Kafka Connect is responsible for pulling data *from* a source system like PostgreSQL and inserting it into Kafka?
A. Sink connector
B. Schema registry
C. Source connector
D. Consumer group coordinator

**M3.** What is the default value of `message.max.bytes` in Kafka?
A. 1 MB exactly
B. 1,048,588 bytes (~1 MiB)
C. 10 MB
D. Unlimited by default

**M4.** Which phrase does the book use to describe Kafka's architectural philosophy regarding broker-side logic?
A. Smart endpoints / dumb pipes
B. Dumb endpoints / smart pipes
C. Stateless brokers / stateful bookies
D. Thick client / thin broker

**M5.** In Apache Pulsar's architecture, which component is responsible for actually storing message data?
A. The Pulsar broker
B. Apache Zookeeper
C. Apache Bookkeeper (via bookies)
D. The producer application's local disk

**M6.** According to the chapter, what is the primary focus for a dedicated logging-only Kafka cluster's nonfunctional requirements?
A. Low latency above all else
B. Throughput rather than latency
C. Strict exactly-once delivery
D. Minimizing the number of brokers

## Hard

**H1.** A team wants Kafka to guarantee that only one of several competing consumers processes any given message, with the message removed after processing, matching traditional queue semantics. Why is this described as "challenging" in Kafka?
A. Kafka doesn't support multiple consumers reading the same topic at all
B. Kafka is pub-sub by design and tracks offsets per partition per group, not per-message delivery state, so true point-to-point requires manual partition assignment
C. Kafka messages cannot be deleted once written, under any configuration
D. Kafka requires a commercial license to enable queue semantics

**H2.** Why does the book recommend running a *separate* Kafka cluster for log data rather than sharing the cluster used for business transaction data?
A. Logging requires a different wire protocol than Kafka supports by default
B. Log data and business data have different nonfunctional priorities (throughput vs. latency, tolerance for loss), so isolating them protects latency-sensitive workloads from logging's resource demands
C. Kafka clusters can only have one retention policy per cluster, and logs always need infinite retention
D. Log topics cannot be replicated, so they need an unreplicated cluster

**H3.** In the "referenced messages" pattern for large payloads, what specific failure mode does the book call out as a caveat?
A. The external store might run out of disk space before Kafka does
B. The reference message might arrive at the broker out of order
C. If the Kafka message expires before being consumed, the external store can retain orphaned data with no valid pointer remaining
D. Consumers cannot deserialize reference messages without a schema registry

**H4.** Why can Figure 5.11's scenario (message sent earlier arriving later) happen even though Kafka preserves per-partition ordering?
A. Kafka's ordering guarantee is about broker-arrival order, not the original send time across independent producers, so differing network latencies can reverse the practical arrival order
B. Kafka only guarantees ordering for messages from a single producer instance, and the guarantee was violated in this scenario due to a bug
C. The two messages were sent to different partitions, so no ordering guarantee applied
D. Kafka reorders messages internally based on priority headers

**H5.** What is the core architectural difference the book identifies between Apache Kafka and Apache Pulsar?
A. Pulsar doesn't support partitioned topics, while Kafka does
B. Pulsar separates stateless message-processing brokers from a dedicated storage layer (Apache Bookkeeper), while Kafka brokers are stateful and store partitions directly
C. Pulsar does not support the publish-subscribe pattern
D. Kafka uses Zookeeper while Pulsar has never used any metadata store

## Very Hard

**VH1.** A topic has a single partition to guarantee global ordering for a flash-sale use case. What trade-off does this specific design choice force, according to section 5.2.10?
A. None — single partitions have no downside in Kafka
B. It sacrifices the parallelism and scalability benefits that multiple partitions would otherwise provide
C. It forces the topic into compacted retention mode automatically
D. It disables replication for that topic

**VH2.** Combining ideas from 5.1.1 and 5.2.5: why is it risky to rely purely on a non-compacted, non-"forever-retention" Kafka topic as Customer360Service's only historical record of profile changes (as in Figure 5.1, not Figure 5.2)?
A. It isn't risky — Kafka topics never expire data unless explicitly deleted by an admin
B. Non-compacted topics still expire messages per the retention policy regardless of compaction, so once retention passes, that change history is permanently gone unless a durable store (or compaction/forever-retention) was also used
C. Non-compacted topics automatically convert to compacted topics once they exceed a size threshold
D. Profile events in a non-compacted topic are automatically deduplicated, removing the need for history

**VH3.** A fraud-detection pipeline (Figure 5.8) needs to compute a running total of each customer's spend *across all of today's transactions*, before deciding if a new transaction is fraudulent. Why does section 5.2.2 (partitioned data) make this harder than it looks if `Transactions` has multiple partitions keyed by transaction ID rather than customer ID?
A. It doesn't make it harder; Kafka automatically aggregates across partitions for any consumer
B. If transactions are keyed by transaction ID, a given customer's transactions could land on different partitions and be read by different consumer instances, so no single instance would see that customer's full running total without separate aggregation logic (or repartitioning by customer ID)
C. Kafka cannot support fraud-detection use cases under any partitioning scheme
D. This problem only occurs if the topic uses compaction

**VH4.** The chapter frames RabbitMQ as "dumb endpoints / smart pipes" and Kafka as "smart endpoints / dumb pipes." Applying this to the content-based-routing limitation in 5.2.3, which statement best explains *why* Kafka needs an extra service (e.g., Kafka Streams) to achieve something RabbitMQ does natively?
A. Kafka Streams is required because Kafka brokers cannot run any software at all
B. RabbitMQ's exchanges inspect and route by message content as a broker-side responsibility, while Kafka deliberately keeps that logic out of the broker for throughput reasons, so the same capability must be implemented in a separate consumer-side (stream-processing) service in Kafka's architecture
C. Kafka Streams is a RabbitMQ product that was ported to Kafka
D. Content-based routing is impossible in both systems without a third-party plugin

**VH5.** Azure Event Hubs, Amazon Kinesis, and Kafka all support partition-like constructs. Which statement correctly distinguishes a real constraint unique to Kinesis among the three, per the chapter?
A. Kinesis has no concept of partition keys
B. Kinesis caps retention at a maximum of 7 days and uses fixed, non-configurable replication/fault-tolerance settings, unlike Kafka's fully configurable retention and replication factor
C. Kinesis does not guarantee ordering within a shard
D. Kinesis cannot be used with managed On-Demand autoscaling
