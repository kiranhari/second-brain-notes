---
title: "System Design Interview, Volume 2 — MOC"
tags: [book-notes, moc, sources/system-design-interview-vol2]
---

# System Design Interview, Volume 2 — Map of Content

> [!cite] Source
> Alex Xu & Sahn Lam, *System Design Interview: An Insider's Guide, Volume 2*.

This is the entry point for all 13 chapter notes, built as an exhaustive, cross-linked "bible" for each chapter so the original book never needs to be reopened.

## Chapters

| # | Chapter | One-line takeaway |
|---|---|---|
| 1 | [[Chapter 1 - Proximity Service]] | Collapses 2D lat/long search into a 1D index (geohash / quadtree / S2) to avoid the expensive intersection of two separately-indexed range queries. |
| 2 | [[Chapter 2 - Nearby Friends]] | Looks like Chapter 1 but is push-based and stateful, because friend locations change every few seconds — a pub/sub fan-out problem, not a cacheable read problem. |
| 3 | [[Chapter 3 - Google Maps]] | Three loosely-coupled problems (location ingestion, tile rendering, pathfinding) solved by the same trick as Chapter 1: subdivide the world into geohash-addressable tiles. |
| 4 | [[Chapter 4 - Distributed Message Queue]] | A Kafka-grade message queue is really an append-only, replicated, partitioned log store, where every design choice exists to maximize sequential disk I/O and network batching. |
| 5 | [[Chapter 5 - Metrics Monitoring and Alerting System]] | Metrics are write-heavy, read-spiky time-series data — recognizing that access pattern, and buying (not building) alerting/visualization, is the chapter's real lesson. |
| 6 | [[Chapter 6 - Aggregate Ad Click Events]] | Counts ad clicks exactly-once and near-real-time via Kafka → Map/Aggregate/Reduce → Cassandra, using watermarks for late data and a full distributed transaction for exactness. |
| 7 | [[Chapter 7 - Hotel Reservation System]] | A relational DB chosen for ACID guarantees, a per-date-per-room-type inventory table, an idempotency key, and optimistic locking solve booking/overbooking cleanly. |
| 8 | [[Chapter 8 - Distributed Email Service]] | Gmail-scale email is a custom denormalized NoSQL metadata store plus S3 attachments plus decoupled send/receive queues — the real challenge is storage scale and deliverability, not throughput. |
| 9 | [[Chapter 9 - S3-like Object Storage]] | Mirrors the UNIX inode/data-block split (metadata store vs. data store); solves durability with erasure coding and prefix-listing with a denormalized table. |
| 10 | [[Chapter 10 - Real-time Gaming Leaderboard]] | Rejects relational-DB ranking for Redis sorted sets (skip list + hash table), then scales via fixed-range partitioning to preserve exact rank. |
| 11 | [[Chapter 11 - Payment System]] | The challenge is correctness under failure, not scale: exactly-once = at-least-once (retry) + at-most-once (idempotency key), double-entry ledger, async reconciliation as the last line of defense. |
| 12 | [[Chapter 12 - Digital Wallet]] | 1M TPS balance transfers: progresses from naive Redis sharding → 2PC/TC/C/Saga → Event Sourcing → a Raft-replicated, CQRS-fronted, Saga-coordinated final design. |
| 13 | [[Chapter 13 - Stock Exchange]] | Microsecond-latency exchange design inverts the book's usual "scale out" instinct — collapse the critical path onto one server, `mmap` instead of network, reusing Chapter 12's Event Sourcing + Raft pattern over shared memory. |

## How the chapters build on each other

```mermaid
flowchart TB
    C1[Ch1: Proximity Service] --> C2[Ch2: Nearby Friends]
    C1 --> C3[Ch3: Google Maps]
    C4[Ch4: Distributed Message Queue] --> C6[Ch6: Aggregate Ad Click Events]
    C4 --> C5[Ch5: Metrics Monitoring]
    C7[Ch7: Hotel Reservation] --> C11[Ch11: Payment System]
    C11 --> C12[Ch12: Digital Wallet]
    C12 --> C13[Ch13: Stock Exchange]
    C9[Ch9: S3-like Object Storage] -.RocksDB/LSM reused.-> C8[Ch8: Distributed Email Service]
    C9 -.consensus reused.-> C12
    C9 -.consensus reused.-> C13
    C10[Ch10: Real-time Gaming Leaderboard] -.sharding-breaks-one-query pattern.-> C9
```

**Real dependency notes:**
- Chapters 1–3 form a tight geospatial cluster: Chapter 1's "discretize continuous space into a 1D index" trick is reused directly in Chapters 2 and 3.
- Chapter 4 (message queue mechanics) is a direct prerequisite for Chapters 5 and 6's streaming pipelines.
- Chapters 11 → 12 → 13 form the book's clearest single throughline: Chapter 11 introduces exactly-once/idempotency: Chapter 12 extends it into full distributed-transaction protocols and Event Sourcing/Raft; Chapter 13 reuses that exact Event Sourcing/Raft pattern but swaps the transport from network RPC to local `mmap` shared memory.
- RocksDB/LSM-tree storage and consensus-based replication (Raft/Paxos) are the book's two most recurring mechanisms, each reused for a different purpose in Chapters 8, 9, 12, and 13.

## Vault structure built

```
System Design Interview Volume 2/
  Chapter 1-13 - <Title>.md          ← 13 chapter "bible" notes
  System Design Interview Volume 2 - MOC.md        ← this file
  System Design Interview Volume 2 - Canvas.canvas  ← skimmable visual board
  System Design Interview Volume 2 - Cheat Sheet.md ← one-page term/pattern reference
  System Design Interview Volume 2 - Study Plan.md  ← personalized schedule (built after asking)
  System Design Interview Volume 2 - Links.md       ← every external link, by chapter
  Images/                              ← 78 extracted figures (6 per chapter), ChN-FigX-Name.png
  Flashcards/
    System Design Interview Volume 2 - Flashcards.md ← running spaced-repetition deck, all 13 chapters
  Practice/
    Chapter N - Exercises.md / - Answers.md
    Chapter N - Quiz.md / - Answers.md
    Chapter N - First-Principles Assignments.md / - Answers.md
```

## Study-coverage overview

| Chapter | Exercises | Quiz tiers | First-Principles Assignments | Flashcards |
|---|---|---|---|---|
| 1–13 | 6 per chapter | Medium / Hard / Very Hard, ~3-5 per tier | 4-5 per chapter | 8-15 per chapter |

All 13 chapters have the full practice stack (78 practice files total) plus a shared, running flashcard deck tagged `#flashcards/system-design-interview-vol2/chN`.

## Other artifacts
- Flashcard deck (all 13 chapters): [[System Design Interview Volume 2 - Flashcards]]
- Cheat Sheet: [[System Design Interview Volume 2 - Cheat Sheet]]
- Canvas board: [[System Design Interview Volume 2 - Canvas]] — skimmable gist-card view of every chapter, for a glance without opening any note
- Links note (all external references, by chapter): [[System Design Interview Volume 2 - Links]]
- Study Plan: [[System Design Interview Volume 2 - Study Plan]] — 5-week interview-prep schedule, full practice stack on a spaced-review cadence

## Open questions consolidated across all chapters
- Whether to build a runnable `Examples/` artifact somewhere in the vault — raised repeatedly (Ch1's geohash encoder, Ch4's toy log, Ch9's erasure-coding demo, Ch12's Event Sourcing simulator, Ch13's order book) but never built. Worth picking one or two of the strongest candidates (the Event Sourcing simulator and the order book data structure are the most concrete) rather than all of them.
- Several chapters flagged a worthwhile dedicated cross-chapter note: comparing Ch7's brief 2PC/Saga mention against Ch12's detailed treatment; tracing "Event Sourcing across transports" between Ch12 (network/Raft-RPC) and Ch13 (mmap/Raft-shared-memory); and a short counter-example note on IEX's deliberate "speed bump" design against Ch13's "minimize latency everywhere" framing.

## The single recurring theme
**Match the engineering response to the actual dominant constraint, not to a default "best practice."** Nearly every chapter's central design choice is a direct, reasoned response to whichever constraint turns out to dominate — throughput (Ch4, Ch6), storage scale (Ch8, Ch9), exact-rank-at-scale (Ch10), correctness-under-failure rather than raw scale (Ch11), auditability (Ch12), or tail-latency variance (Ch13, the one chapter where "scale out" is explicitly the wrong answer). The book's strongest implicit lesson is that architectural patterns (sharding, replication, consensus, Event Sourcing) are tools selected by naming the real constraint first, never defaults applied uniformly.

## Most important recurring first-principles insight
**"Is this regenerable from something else I'm already protecting, and is it sufficient to regenerate everything downstream?"** — the test Chapter 12 makes explicit for deciding what needs strong reliability (only the Event list, not Commands/State/Snapshots) is really the same reasoning move used implicitly in Chapter 9 (replicate data, not re-derivable metadata caches) and Chapter 13 (only the Event list needs Raft, state is regenerable). It's the book's most reusable general-purpose heuristic for allocating a reliability/replication budget in any layered system.
