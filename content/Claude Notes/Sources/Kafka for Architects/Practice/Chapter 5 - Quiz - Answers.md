---
title: "Chapter 5 — Quiz — Answers"
tags: [book-notes, kafka, quiz, answers]
---

# Chapter 5 — Quiz — Answers

Linked from: [[Chapter 5 - Kafka in real-world use cases]] · Quiz: [[Chapter 5 - Quiz]]

## Medium

**M1. B — Only the most recent value for each key.**
Compaction's entire point is to retain the latest value per key and remove older versions. A is the "forever retention" pattern, not compaction. C inverts the rule. D isn't how compaction works at all.

**M2. C — Source connector.**
Source connectors pull from a source system and produce into Kafka (Figure 5.4). A (sink connectors) does the opposite — pulls from Kafka, writes to a destination. B and D are real Kafka ecosystem concepts but aren't described as doing this in the chapter.

**M3. B — 1,048,588 bytes (~1 MiB).**
Stated explicitly in 5.2.6. A is close but imprecise (and the real default is slightly over 1MB, not exactly). C and D aren't the stated default.

**M4. A — Smart endpoints / dumb pipes.**
This is the exact phrase the book uses for Kafka in 5.3.1; B is RabbitMQ's label, not Kafka's. C and D are plausible-sounding but not the book's terminology.

**M5. C — Apache Bookkeeper (via bookies).**
Explicitly named as the storage layer; brokers (A) are stateless and don't store data; Zookeeper (B) stores metadata, not message content; D isn't part of Pulsar's design.

**M6. B — Throughput rather than latency.**
Stated directly in 5.1.3's implementation challenges. A inverts the priority; C and D aren't the stated rationale.

## Hard

**H1. B.**
The chapter explains Kafka's consumer-group model tracks offsets at the partition/group level, not per-individual-message delivery state the way a queue does — true point-to-point requires explicit partition assignment as a workaround. A is false (multiple consumers/groups reading one topic is normal). C is false — retention-based deletion does happen. D is fabricated.

**H2. B.**
5.1.3 explicitly separates logging's throughput-first, loss-tolerant priorities from business data's latency-sensitive, loss-intolerant priorities, recommending isolation for exactly this reason. A, C, and D are not stated and are each technically wrong (Kafka supports one wire protocol regardless of use case; retention is configurable per topic; log topics can absolutely be replicated).

**H3. C.**
This is the exact caveat named for the referenced-messages pattern (5.2.6) — an expired Kafka reference can leave orphaned data in the external store. A, B, and D are not mentioned as risks of this specific pattern.

**H4. A.**
Figure 5.11 demonstrates that Kafka's ordering guarantee applies to the order messages are *written to the broker*, not to the order they were *sent* by independent producers — differing network latency can flip practical arrival order. B is false — this isn't framed as a bug, it's expected behavior. C is wrong — the scenario is about the same partition. D is fabricated.

**H5. B.**
This is the chapter's stated "main architectural difference" in 5.3.2. A is false — Pulsar does support partitioned topics. C is false — Pulsar implements pub-sub just like Kafka. D is false — Pulsar explicitly uses Zookeeper for metadata.

## Very Hard

**VH1. B.**
5.2.10 states directly that single-partition global ordering sacrifices the parallelism/scalability benefits multiple partitions provide. A is false — there is a real, named trade-off. C and D are fabricated; neither compaction nor replication is automatically tied to partition count.

**VH2. B.**
5.1.1 states plainly that once retention expires, there is no record of historical changes and no ability to audit or revert — this applies to the plain (non-compacted, non-forever) topic in Figure 5.1. A is false — Kafka topics do expire data per retention policy by default. C and D describe behavior Kafka does not have.

**VH3. B.**
5.2.2 states directly that data in different partitions can't be assumed processed together by the same consumer instance — if transactions are keyed by transaction ID rather than customer ID, a given customer's transactions can be scattered across partitions and consumer instances, breaking any naive per-consumer running-total approach without extra aggregation (or repartitioning by customer ID, i.e., using the customer as the key as the chapter's own Figure 5.1 pattern does). A is false — Kafka does not auto-aggregate across partitions. C is an overstatement; fraud detection is a named real use case (Figure 5.8), just not this specific cross-partition aggregation without care. D is irrelevant — compaction doesn't change this partitioning problem.

**VH4. B.**
This directly applies the "smart endpoints/dumb pipes" (Kafka) vs. "dumb endpoints/smart pipes" (RabbitMQ) framing from 5.3.1 to the content-based-routing gap named in 5.2.3: RabbitMQ's exchanges do this natively as a broker responsibility; Kafka deliberately avoids broker-side content logic for throughput, so the equivalent capability (e.g., via Kafka Streams or Flink) has to live in a separate processing layer instead. A, C, and D are all fabricated and contradict stated facts (Kafka brokers do run software; Kafka Streams is Apache's own library, not a RabbitMQ product; the chapter states real solutions exist in Kafka's ecosystem, they're just not broker-native).

**VH5. B.**
Named explicitly in 5.3.3: Kinesis has a maximum 7-day retention period, 3 fixed replicas, and preconfigured, non-changeable fault-tolerance settings — a real constraint the chapter calls out that isn't described the same way for Kafka (fully configurable retention/replication) or the other cloud services. A, C, and D contradict what's stated (Kinesis does use partition keys mapping to shards; ordering is guaranteed within a shard; On-Demand mode is explicitly named as supporting autoscaling).
