---
title: "Chapter 11 — Exercises"
tags: [book-notes, kafka, exercises]
---

# Chapter 11 — Exercises

Source chapter: [[Chapter 11 - Operating Kafka]]
Answers: [[Chapter 11 - Exercises - Answers]]

1. Your team just added a fourth broker to a 3-broker cluster to relieve disk pressure on the existing three. A week later, disk usage on the original three brokers hasn't improved. Diagnose what was skipped, and name the exact tool/command category that fixes it.

2. You need to decommission broker 2 from a 5-broker cluster without causing any under-replicated partitions. Walk through the three ordered steps from the book, being specific about what must happen *before* the broker is shut down.

3. A payment-processing topic currently uses `acks=1` and `min.insync.replicas=1`. A log-collection topic uses `acks=all` and `min.insync.replicas=3`. Explain why this pairing is almost certainly backwards, using the durability-vs-availability framing from 11.3.2.

4. Your consumer application's `fetch.min.bytes` and `fetch.max.wait.ms` are both set high (to favor throughput), but a downstream SLA requires sub-200ms end-to-end latency for a subset of urgent messages. What's the architectural tension here, and what would you change first?

5. Design a disaster recovery architecture for a startup that (a) can only afford two data centers, and (b) can tolerate a few minutes of downtime during failover but cannot tolerate any data loss on its financial ledger topic. Which of the three architectures in 11.4.1 best fits, and what does it NOT fully deliver that you'd need to compensate for separately?

6. A dashboard shows zero under-replicated partitions and healthy consumer lag, yet a business stakeholder reports that 3% of payment-confirmation events never show up downstream. What category of metric (per 11.2.1) is most likely missing from the monitoring setup, and what would you add?
