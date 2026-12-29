---
tags: [practice, first-principles, cmu-adb, lec21]
---

# Lecture 21 — First-Principles Assignments

Companion note: [[Lecture 21 - Yellowbrick Data Warehouse System]] (see its "First-principles breakdown" section for Claude's own version of this same exercise). Answers: [[Lecture 21 - First-Principles Assignments - Answers]].

For each assignment: (1) restate the claim in one jargon-free sentence, (2) name one assumption it depends on and argue what happens if that assumption is false, (3) identify the ground truths the claim would need to rest on, (4) rebuild the argument in your own words without the source's own terminology, (5) find one realistic boundary condition where the claim would stop holding or would backfire.

## Assignment 1 — The core claim
**Claim**: "Yellowbrick's low-level, OS-avoiding engineering (custom allocator, scheduler, drivers, network protocol) is what makes it fast."

## Assignment 2 — The L3-cache-residency goal
**Claim**: "Keeping query-processing data resident in L3 cache as continuously as possible is the unifying design goal behind Yellowbrick's transpose operator, 2MB chunk sizing, and huge-page usage."

## Assignment 3 — Rendezvous hashing's simplicity tradeoff
**Claim**: "Rendezvous hashing's O(n) lookup cost is an acceptable tradeoff for its implementation simplicity, given Yellowbrick's deployment context."

## Assignment 4 — The managed-storage choice
**Claim**: "Requiring data to be explicitly loaded into Yellowbrick's own managed format, rather than supporting in-situ Lakehouse-style querying, is a reasonable architectural choice for an analytical database."

## Assignment 5 — Query-plan quality over low-level engineering
**Claim**: "Query optimizer/plan quality matters more for overall system performance than any of the low-level OS-bypass engineering covered in this lecture."
