---
title: "Chapter 12 - Quiz - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 12
tags: [book-notes, quiz, answers, ddia]
status: done
---

# Chapter 12 - Quiz - Answers

Answers to [[Chapter 12 - Quiz]].

## Medium

**M1. B.** An event is a small, immutable, timestamped fact describing something that happened, the streaming analogue of a batch record.

**M2. A.** Load balancing splits a topic's messages across consumers, one message per consumer. Fan-out sends every message to every consumer independently.

**M3. A.** Traditional brokers delete a message once it is acknowledged, so there is no copy left on the broker to replay later.

**M4. B.** An offset is a monotonically increasing sequence number assigned per message within one partition. The broker tracks how far each consumer has read by recording that consumer's offset.

**M5. B.** CDC makes the database itself the single source of truth for write order. Every downstream consumer applies changes in that same recorded order, so two systems can never disagree about which write happened first.

**M6. B.** Log compaction keeps only the most recent event for each key, discarding older, now-superseded events for that same key, which keeps disk usage tied to current data size.

## Hard

**H1. B.** A message meant for a now-crashed consumer gets redelivered later, but by then a different consumer may have already processed messages that were originally sent after it, producing an order the broker never intended.

**H2. A.** The outbox pattern still performs two writes, but both happen inside one atomic transaction against the same database, so they either both succeed or both fail together, unlike dual writes to two independently-ordered systems.

**H3. B.** The table side of a stream-table join conceptually needs the full history, since any past update to that record could still be the currently correct value, unlike a stream-stream join's genuinely bounded time window.

**H4. B.** The backlog built up during the outage gets processed in a short burst once the processor resumes, which looks, by processing-time measurement, exactly like a sudden spike, even though the real, event-time arrival rate never changed.

**H5. B.** A message can genuinely be processed more than once, for example after a retry, but the visible result is made to look as if it happened only once, which is why "effectively-once" describes the actual guarantee more honestly than "exactly-once."

## Very Hard

**V1. A.** The product rule shows that every change on one side of a join (posts, say) gets joined against the other side's current state (the current followers), and vice versa, which is exactly how a stream of changes to a materialized join is incrementally produced.

**V2. B.** Idempotence via a persisted offset only works if a retry replays the identical messages in the identical order, processing itself is deterministic, and no other node is concurrently changing the same piece of state at the same time. Break any of these and the same offset no longer reliably prevents a duplicate effect.

**V3. B.** A CDC event typically carries the full new value for its key, so only the newest one matters and older ones can be safely discarded. An event-sourced event typically expresses intent rather than a full value, so reconstructing current state requires replaying the complete history, which rules out simple key-based compaction.
