---
title: "Chapter 4 — First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 4 — First-Principles Assignments

Derive and defend, don't just recall. Answers: [[Chapter 4 - First-Principles Assignments - Answers]]

**A1. Claim to interrogate:** "The in-sync replica (ISR) mechanism reflects a direct, tunable tradeoff between durability and latency, rather than a fixed design decision."
1. Restate the claim in one jargon-free sentence.
2. Name one assumption it depends on, and argue what would change if that assumption were false.
3. What are the more basic ground truths (about networks and distributed confirmation, not about Kafka specifically) that have to hold for this claim to be true?
4. Rebuild the argument in your own words, without using the words "ISR," "ACK," or "Kafka."
5. Find a realistic situation where this tradeoff's usual framing (more replicas = more durable but slower) would stop holding cleanly.

**A2. Claim to interrogate:** "At-least-once delivery, combined with consumer-side deduplication, can practically approximate exactly-once semantics for many use cases."
1. Restate the claim plainly.
2. What assumption about the downstream system does this depend on?
3. What's the ground truth about what "duplicate" even means in a distributed system that makes deduplication possible at all?
4. Rebuild the argument in your own words.
5. Find the boundary — a realistic case where this approximation would fail even with correct deduplication logic.
