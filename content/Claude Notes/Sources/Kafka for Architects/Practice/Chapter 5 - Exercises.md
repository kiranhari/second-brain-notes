---
title: "Chapter 5 — Exercises"
tags: [book-notes, kafka, exercises]
---

# Chapter 5 — Exercises

Linked from: [[Chapter 5 - Kafka in real-world use cases]]

1. **Design the trade-off.** Customer360Service currently uses a plain (non-compacted) `PROFILES` topic (Figure 5.1) and keeps its own durable database. Your team is considering switching to the compacted-topic pattern (Figure 5.2) so Customer360Service can drop its durable store and use an in-memory database instead. Walk through what changes operationally and what new risk this introduces, and state whether you'd recommend the switch.

2. **Pick the tool.** You need to replicate a slowly-changing `country_codes` reference table from a PostgreSQL database into Kafka, with no custom application code. Name the Kafka Connect component(s) you'd use, and explain whether you'd use snapshot-based replication or CDC, and why.

3. **Trace a failure.** A log-collection pipeline uses Fluentd → Kafka → Kafka Connect sink → Elasticsearch (Figure 5.7). The Elasticsearch cluster goes down for two hours. Using what this chapter says about Kafka's role as an intermediary buffer, explain what happens to the log data during that outage and what happens once Elasticsearch comes back.

4. **Spot the mismatch.** A team wants to use Kafka to guarantee that each "send welcome email" task is picked up and processed by exactly one worker out of a pool of ten, with the message removed once handled. Explain why this is a poor natural fit for Kafka's design, referencing the specific section(s) of this chapter, and name two ways to work around it (one Kafka-native, one by switching platforms).

5. **Explain the surprising order.** Two producers send messages to the same Kafka partition. Producer A sends at 10:00:00 with 5 seconds of network latency; Producer B sends at 10:00:01 with 1 second of latency. Using Figure 5.11's logic, state the order these messages will actually be stored in on the broker, and explain in your own words why Kafka's ordering guarantee does not prevent this.

6. **Large payloads.** Your `Transactions` topic needs to occasionally carry a 15 MB PDF receipt attachment. Describe both solution patterns this chapter names for large messages, and explain which one the book calls "preferred" and why — including the one real risk it introduces.
