---
title: "Chapter 4 — Exercises — Answers"
tags: [book-notes, kafka, exercises]
---

# Chapter 4 — Exercises — Answers

Source chapter: [[Chapter 4 - Creating consumer applications]]

## 1. Scaling beyond partition count
A partition can only ever be assigned to one consumer instance within a group at a time (section 4.1, 4.2.1). With 6 partitions and 8 instances, the extra 2 instances receive **no partitions at all** and sit idle. This isn't an error — the chapter explicitly notes "some of them will not receive any partitions, rendering them idle." The scaling ceiling here is the partition count, not the instance count; to actually use more instances, you must increase partitions (and that has its own downstream effects — ordering guarantees are per-partition, so adding partitions after the fact changes how keys map to partitions for *new* data).

## 2. Auto-commit crash scenario
With `enable.auto.commit=true` (default), offsets commit on a timer regardless of whether processing actually finished (section 4.2.4, 4.3.6). If the crash happens *before* the next scheduled auto-commit, the group resumes from the **last successfully auto-committed offset**, which is *before* the crashed batch — so those records get reprocessed. This is actually the safer direction (re-processing, not skipping) in this specific timing, but it is a coincidence of timing, not a guarantee: if the auto-commit had fired in between finishing processing and the crash, you'd instead skip ahead past unprocessed data. The practical consequence either way: the application must be idempotent, because auto-commit timing relative to processing completion is not something you control.

## 3. Cross-topic correlation strategy
Use the **RangeAssignor** (the default) — section 4.2.9 and Figure 4.12. Because both topics have the same customer-ID key and (assuming) the same partition count, Kafka's partitioner routes same-key records to same-index partitions in each topic, and RangeAssignor assigns same-index partitions across topics to the same consumer instance. Keying matters because the co-partitioning trick only works if both producers use the *same key* for the same logical entity — otherwise there's no guarantee a given customer's invoice and profile data land on correlated partition indexes at all.

## 4. Rolling deploy and session timeout
No — a 20-second restart is well under the 45-second `session.timeout.ms`, so **no rebalance should be triggered purely by the timeout** as long as heartbeats resume before that window closes (section 4.2.7). But a *graceful* shutdown still notifies the coordinator on exit, which *does* trigger a rebalance immediately regardless of timeout — that's the real trigger here, not the timeout. The most direct fix for *this exact scenario* (short, routine, repeated restarts) is **static group membership** (`group.instance.id`, section 4.2.8): a statically-identified consumer that leaves and rejoins within `session.timeout.ms` gets its previous assignment back with no rebalance at all, which addresses both the graceful-exit trigger and any borderline timeout case.

## 5. Ordering and failure modes
Write-DB-then-commit-offset (the ordering described) is vulnerable to **message duplication**: if the process crashes or the commit fails after the DB write succeeds, the message is reprocessed on restart, and the DB write happens again (section 4.3.7). The alternative ordering — commit-offset-then-write-DB — instead risks **data loss**: if the DB write fails after the offset is already committed, Kafka considers the message processed and it will never be retried, even though the database never actually got the update. Neither ordering is strictly safe without additional mechanism (idempotent writes, a dedup key, or an external transactional outbox) — Kafka alone provides no distributed transaction across the two systems.

## 6. Compression for encrypted Avro
The chapter's guidance (section 4.4) is clear on both axes here: Avro is an already size-optimized binary format, so it sees comparatively little compression benefit versus a text format like JSON; and compressing already-encrypted data is actively pointless, since encryption removes the statistical redundancy compression relies on, while still costing CPU. The combination of binary-and-encrypted makes compression a net loss for this specific topic — the chapter would suggest `compression.type=none` (or leaving it off) rather than paying the CPU cost for negligible-to-zero size benefit.
