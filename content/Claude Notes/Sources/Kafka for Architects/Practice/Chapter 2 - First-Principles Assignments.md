---
title: "Chapter 2 - First-Principles Assignments"
tags: [book-notes, kafka, practice, first-principles]
---

# Chapter 2 — First-Principles Assignments

Derivation/assumption-challenging assignments, mirroring the chapter's own [[Chapter 2 - Kafka cluster data architecture#First-principles breakdown|first-principles breakdown]]. No answers here — see [[Chapter 2 - First-Principles Assignments - Answers]].

Each assignment follows the same five-step shape: restate the claim, name an assumption, identify ground truths, rebuild the argument, find the boundary.

### Assignment 1 — "Partitioning gives you parallelism"
1. Restate, in one sentence with no Kafka jargon, the claim that splitting a topic into partitions improves throughput.
2. Name one assumption this claim depends on.
3. What ground truths about computing/networking would have to hold for this claim to actually be true?
4. Rebuild the argument from those ground truths, in your own words, without using the word "partition."
5. Find a realistic boundary condition where adding more partitions would *not* improve — or would actively hurt — throughput.

### Assignment 2 — "Replication gives you fault tolerance"
1. Restate the claim that having 3 copies of a partition on 3 different brokers protects against data loss.
2. Name one assumption baked into "different broker" being a sufficient safety boundary.
3. What ground truths about failure independence would have to hold?
4. Rebuild the argument from fundamentals, independent of the terms "replica," "leader," or "follower."
5. Find a boundary condition where RF=3 across 3 brokers would *fail* to prevent data loss despite looking safe on paper.

### Assignment 3 — "Keys preserve ordering"
1. Restate the claim that using the same key for related messages guarantees they're processed in order.
2. Name one assumption this depends on regarding the *producer* and/or *partition count*.
3. What ground truths about hashing and log structure make this claim true?
4. Rebuild the argument in plain language, without using the word "key."
5. Find a boundary condition where keying consistently would still fail to deliver the ordering guarantee a team actually needs.

### Assignment 4 — "Compaction keeps only what matters"
1. Restate the claim that a compacted topic behaves like an always-current key-value store.
2. Name one assumption about *timing* (when compaction runs) that this claim glosses over.
3. What ground truths about Kafka's immutable, append-only log structure make compaction necessary (rather than a simple overwrite)?
4. Rebuild the argument for why compaction is *eventually* consistent with "latest value per key," not *immediately* consistent.
5. Find a boundary condition (a real sequence of events) where a consumer reading a compacted topic could observe a key's value that is NOT actually the latest one the producer sent.

### Assignment 5 — "min.insync.replicas is what actually delivers durability"
1. Restate the claim that replication factor alone doesn't guarantee durable writes — `min.insync.replicas` does the real work.
2. Name one assumption about producer acknowledgment behavior (`acks` settings, covered more in chapter 3) that this claim implicitly depends on.
3. What ground truths about asynchronous replication and lag make RF alone insufficient?
4. Rebuild the argument for why "RF=3, min ISR=2" is meaningfully different from "RF=3" with no min-ISR consideration at all.
5. Find a boundary condition where even `min.insync.replicas=2` with RF=3 would still fail to prevent a durability gap.
