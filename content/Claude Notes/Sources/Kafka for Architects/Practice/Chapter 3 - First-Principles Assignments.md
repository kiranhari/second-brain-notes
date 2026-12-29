---
tags: [book-notes, kafka, first-principles]
---

# Chapter 3 — First-Principles Assignments

Related note: [[Chapter 3 - Kafka clients and message production]] (see "First-principles breakdown" section) · Answers: [[Chapter 3 - First-Principles Assignments - Answers]]

For each assignment: (1) restate the claim in one jargon-free sentence, (2) name one assumption it depends on and argue what happens if that assumption is false, (3) identify the more basic ground truths that would have to hold for the claim to be true, (4) rebuild the argument in your own words without the book's terminology, (5) find one realistic boundary condition where the claim stops holding or backfires.

## Assignment 1 — "`acks=all` is the strongest durability guarantee Kafka offers"

## Assignment 2 — "Partitioning by key preserves message ordering"

## Assignment 3 — "The large default value of `retries` means a producer will keep trying indefinitely until it succeeds"

## Assignment 4 — "Idempotent producers (`enable.idempotence=true`) deliver messages exactly once, in order, without duplicates"

## Assignment 5 — "Different listeners let you apply different security postures to the same physical Kafka service"
