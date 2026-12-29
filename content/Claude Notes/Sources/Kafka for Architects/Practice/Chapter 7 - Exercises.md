---
title: "Chapter 7 — Exercises"
tags: [book-notes, kafka, exercises]
---

# Chapter 7 — Exercises

Source chapter: [[Chapter 7 - Kafka interaction patterns]]
Answers: [[Chapter 7 - Exercises - Answers]]

1. Your team wants to implement a synchronous "ask and wait" API call between two microservices using Kafka instead of HTTP, because "everything already goes through Kafka." Explain how you would implement this (correlation ID + one routing strategy), and what happens the moment the responding service instance crashes mid-request. Is this the right call?

2. A `ProfileService` currently exposes both a REST endpoint for reading profile data and a REST endpoint for updating it, both backed by the same database table. Reads have grown to 50x the volume of writes, and the read query has become a complex join across three tables. Walk through whether and how you would introduce CQRS here, including what changes on the write side, what changes on the read side, and what new operational risk you've just introduced.

3. A service rebuilds its full in-memory customer state by replaying its entire event-sourced topic from offset 0 on every restart. Startup now takes 40 minutes. Design a snapshotting solution: what gets stored where, what triggers a snapshot, and what exactly happens during the next restart.

4. You are designing a Kafka Connect pipeline to replicate an `orders` table (500M rows, growing, with an `updated_at` column but no hard deletes) into a `ORDERS` Kafka topic, and then from that topic into an analytics-only Postgres replica. Specify the source connector's tracking mode, the sink connector's write mode, and name one likely production problem from section 7.3.10 that this specific pipeline would be exposed to.

5. A `PaymentService` currently does: (1) write the payment record to its own Postgres database, then (2) publish a `PaymentCompleted` event to Kafka. A recent incident: the DB write succeeded, but the service crashed before the Kafka publish, so no downstream system ever found out the payment happened. Redesign this using the transactional outbox pattern — name every component involved and explain exactly which failure mode from the incident is now prevented, and which new failure mode is introduced in its place.

6. Explain, using the four-writes model from section 7.4.2 (Figure 7.25), why a Kafka transaction spanning `__consumer_offsets` plus three output topics is *not* the same guarantee as simply enabling `enable.idempotence=true` on the producer. What specifically would go wrong in the OrderService example if you only had idempotence and no transactions?
