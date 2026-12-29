---
title: "Chapter 8 — Exercises"
tags: [book-notes, kafka, exercises]
---

# Chapter 8 — Exercises

Source chapter: [[Chapter 8 - Designing streaming applications]]
Answers: [[Chapter 8 - Exercises - Answers]]

1. You're asked to build a service that counts the number of failed login attempts per user, reset every 10 minutes of continuous activity, but closed early if the user goes quiet for 2 minutes. Which window type fits, and why would a tumbling window be the wrong choice here?

2. An `Orders` topic (8 partitions, keyed by `orderId`) needs to be joined with a `Payments` topic (8 partitions, keyed by `paymentId`). The join condition is `order.id = payment.order_id`. Walk through exactly what has to change before this join will work correctly, and name the Kafka Streams operation responsible.

3. A teammate proposes joining a `Transactions` stream directly against a `Profiles` KTable to build the Customer 360 view, since "it's simpler than aggregating first." Explain concretely what breaks, using the specific trigger rule for stream-table joins.

4. Your Kafka Streams application has a stateful aggregation step. Describe, in order, what happens to the state store contents if the application instance holding that task crashes and is restarted on a different node, and name the two Kafka Streams features (one default, one optional) that make recovery fast.

5. Compare ksqlDB and Kafka Streams on exactly one axis: resource isolation. Why does the book call out ksqlDB's isolation as weaker, and in what way is that is a direct consequence of its own architecture (not just "it's newer/worse")?

6. A windowed aggregation using a 1-hour tumbling window with no grace period configured is producing suspiciously low counts during a period of known network instability upstream. Diagnose the likely cause and the one-line fix, referencing why this specific failure mode produces no exception.
