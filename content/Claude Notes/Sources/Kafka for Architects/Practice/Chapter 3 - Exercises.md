---
tags: [book-notes, kafka, exercises]
---

# Chapter 3 — Exercises

Related note: [[Chapter 3 - Kafka clients and message production]]

1. Your team runs a producer with `acks=all` and `min.insync.replicas=1` on a topic with `replication.factor=3`. Explain, step by step, why this configuration may not actually protect you from data loss the way "all" sounds like it should, and what you would change.

2. A producer sends messages to a topic with no key specified. Trace through what the default partitioner (`UniformStickyPartitioner`) actually does across three consecutive `send()` calls that each fill a batch. What guarantee do you lose compared to key-based partitioning, and why might that be an acceptable tradeoff in some systems but not others?

3. Design a partitioning and acknowledgment strategy for a new "OrderEvents" topic where (a) all events for a given order ID must be processed in the order they occurred, and (b) losing an order event would cause a real financial discrepancy. Justify your choices for `acks`, `min.insync.replicas`, and the partition key.

4. A producer application crashes with unsent, unacknowledged batches still in `buffer.memory`. What happens to those messages? Whose responsibility is recovery, and what would you build into the application to reduce the blast radius of this failure mode?

5. Explain why Kafka's listener model (`listeners`, `advertised.listeners`, `listener.security.protocol.map`) needs three distinct concepts rather than just one `bootstrap.servers`-style address list, using the book's `INTERNAL`/`EXTERNAL`/`INTERBROKER` example.

6. A teammate proposes raising `retries` to a very large number "so we never lose a message on a retriable error." Explain why this alone does not guarantee a message is never dropped or delayed indefinitely, and name the properties that actually bound retry behavior in practice.
