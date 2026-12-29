---
title: "Chapter 1 - First-Principles Assignments - Answers"
tags: [book-notes, kafka, first-principles, answers]
---

# Chapter 1 — First-Principles Assignments — Answers

Model answers to [[Chapter 1 - First-Principles Assignments]].

## 1. Restate the claim
If every change is written down, in order, on a shared, append-only record that nothing erases, then any number of independent readers can walk through that record at their own pace — including starting over from the beginning — without ever needing to coordinate with the writer or with each other.

## 2. Name an assumption
The ack-and-retransmit mechanism assumes that a *lost acknowledgment* (not a lost message) is a possible failure mode — i.e., the broker might successfully store the message, but the confirmation back to the producer gets lost or times out. If that's true, the producer's only safe response is to resend, which means **the broker (or a downstream consumer) might now receive the same logical message twice.** The real consequence: without deduplication (e.g., idempotent producer settings, or idempotency keys handled by the consumer — not detailed in this chapter but implied by "could the same message be processed multiple times?" in 1.1.1), a retransmit-on-no-ack strategy can silently produce duplicate processing, e.g., double-charging a customer if the message was "charge $50" and got applied twice.

## 3. Identify the ground truths
For pub-sub decoupling (1.4.1) to actually work, these need to be true:
- **Durable storage independent of any single consumer's liveness** — if the broker only held a message in memory until the first consumer read it, a second, slower subscriber would never see it. The book's "replicated" and "persistent" language (1.3.1, 1.4.2) is what makes multiple independent subscribers possible at all.
- **The producer does not need to know who will eventually consume the message** — this is stated directly in 1.4.1 ("producers... are typically unaware of the consumers") and is a design choice, not just an incidental fact; without it, adding a new subscriber would require changing the producer.
- **The network/broker layer can tolerate a subscriber being offline or slow without blocking the producer or other subscribers** — implied by "these subscribed services can dynamically appear or disappear" (1.1.1) and the whole resilience-to-downtime argument. If one slow consumer could block the broker or other consumers, decoupling would be fiction.

## 4. Rebuild the argument
Step 1: Kafka brokers treat every message as an opaque array of bytes — they do not deserialize or interpret it (1.5.1, stated directly).
Step 2: This is a deliberate trade-off for speed and flexibility — the broker does less work per message, and it stays agnostic to whatever data format any given team wants to use.
Step 3: Because the broker never looks inside a message, it cannot itself verify or enforce "this message has fields X, Y, Z of these types" — there is nothing in the broker's responsibilities that checks structure.
Step 4: But producers and consumers still need to *agree* on structure to interoperate (a consumer has to know how to parse what a producer sent) — this need doesn't go away just because the broker opts out of it.
Step 5: Therefore the agreement on structure has to be managed by something other than the broker — a separate, companion service that both sides can consult.
Step 6: That companion service is the Schema Registry — storing, versioning, and serving schemas so producers and consumers can independently validate/deserialize correctly, without the broker's involvement.

## 5. Find the boundary
The general boundary condition: **Kafka's architecture is optimized for sequential, write-once, mostly-read-by-replay access to a stream of events — not for random-access, predicate-based retrieval across the full dataset.** Any workload that needs to ask "give me the subset of all historical data matching condition X" (geographic proximity, arbitrary filters, joins across unrelated keys, aggregations on demand) sits outside this design, because answering it would require scanning and interpreting message content at query time — exactly the job the broker explicitly opts out of (see assignment 4). The practical implication, which the book gestures at but doesn't fully spell out: these workloads need a *derived* store (a database, search index, or materialized view built by a consumer) sitting alongside Kafka, not Kafka itself as the query target.
