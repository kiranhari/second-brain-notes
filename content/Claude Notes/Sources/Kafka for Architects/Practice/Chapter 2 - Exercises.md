---
title: "Chapter 2 - Exercises"
tags: [book-notes, kafka, practice]
---

# Chapter 2 — Exercises

Applied questions on [[Chapter 2 - Kafka cluster data architecture]]. Answers: [[Chapter 2 - Exercises - Answers]].

1. You're designing a topic called `OrderEvents` that carries order-lifecycle events (created, paid, shipped, cancelled). A business rule requires that events for the same order are always processed in the order they occurred. Explain how you would choose the partitioning key, and what would go wrong if you instead partitioned by `region`.

2. A topic has replication factor 3 and `min.insync.replicas` set to 2. Trace through what happens, step by step, if (a) one broker holding a replica goes down, and then (b) a second broker holding a replica of the same partition also goes down, while a producer keeps sending messages the whole time.

3. Your team currently has a topic with 4 partitions and a key-based partitioning strategy (keyed by customer ID). Traffic has grown and you want to increase it to 12 partitions. Design the safe migration process, explaining why a naive "just update the partition count" approach would break things.

4. You're asked to design a topic for a `CurrentInventoryLevels` use case, where only the latest stock count per SKU matters, old counts are irrelevant, and the data must survive consumer restarts without replay from an external database. Decide: streaming or compacted topic? Justify your choice and specify the key.

5. A consumer application team complains that one of their Kafka consumer instances is "doing way more work" than its siblings in the same consumer group, even though the topic has an even number of partitions and an even number of consumer instances. Using the chapter's "East/Central/West" partition-skew example as a model, diagnose at least two plausible root causes.

6. Explain, using only concepts from this chapter, why a Kafka partition's design (immutable, append-only, sequential offsets) makes log compaction (section 2.5) harder to implement than it would be in a system that supported in-place updates by key.
