---
title: "System Design Interview, Volume 2 — Cheat Sheet"
tags: [book-notes, cheat-sheet, sources/system-design-interview-vol2]
---

# System Design Interview, Volume 2 — Cheat Sheet

One-page, low-prose quick reference. Every entry links back to the chapter note where it's explained in full. See [[System Design Interview Volume 2 - MOC|the MOC]] for the full chapter list.

## Chapter 1 — [[Chapter 1 - Proximity Service]]
- **Geohash** — base32-encoded interleaved lat/long bits; prefix match ≈ proximity, but has edge/boundary bugs.
- **Quadtree** — recursive spatial tree, adapts cell size to data density.
- **Google S2** — projects the sphere onto a cube, Hilbert-curve-orders cells; avoids geohash's distortion near poles.
- **Rule of thumb**: don't shard a table reflexively — check actual working-set size first.

## Chapter 2 — [[Chapter 2 - Nearby Friends]]
- **Fan-out** — one location update broadcast to all nearby subscribers; the load-bearing capacity calculation of the chapter.
- **Stateless messages, stateful subscriber registry** — the pub/sub design's key distinction, generalizes beyond Redis.
- **WebSocket** — persistent connection enabling server-push for real-time location updates.

## Chapter 3 — [[Chapter 3 - Google Maps]]
- **Map tile** — a cacheable, pre-rendered square of map imagery at a fixed zoom level.
- **Routing tile (fine/medium/coarse)** — hierarchical road-graph granularity matched to query scope.
- **Discretizing continuous space into a grid** — the one idea underlying tiles, geohash, and routing graphs alike.

## Chapter 4 — [[Chapter 4 - Distributed Message Queue]]
- **Write-ahead log (WAL)** — append-only, sequential-disk-write durability mechanism.
- **ISR (In-Sync Replicas)** — the set of replicas caught up enough to be eligible for leader election.
- **ACK levels (0/1/all)** — a durability/latency/cost dial, not a fixed setting.
- **At-most-once vs. at-least-once** — distinguished by whether the consumer commits its offset *before* or *after* processing.

## Chapter 5 — [[Chapter 5 - Metrics Monitoring and Alerting System]]
- **Time-series database (TSDB)** — purpose-built for write-heavy, read-spiky, recency-skewed metrics data.
- **Build vs. buy** — the chapter's explicit stance: buy alerting/visualization in most real organizations.
- **Push vs. pull collection** — pull (Prometheus-style) scales better than commonly assumed; see [[System Design Interview Volume 2 - Links]].

## Chapter 6 — [[Chapter 6 - Aggregate Ad Click Events]]
- **Watermark** — a timestamp threshold below which late-arriving events are considered too late to include.
- **Map → Aggregate → Reduce** — the chapter's streaming pipeline shape, built on Kafka input and Cassandra output.
- **Exactly-once via full distributed transaction** — the heavier mechanism contrasted with Ch11's lighter idempotency-key approach.

## Chapter 7 — [[Chapter 7 - Hotel Reservation System]]
- **Per-date-per-room-type inventory table** — makes availability and overbooking checks a one-line comparison.
- **Idempotency key** — kills double-booking caused by double-clicks/retries.
- **Optimistic locking** (not pessimistic) — correct choice for hotel booking's low-contention race condition.

## Chapter 8 — [[Chapter 8 - Distributed Email Service]]
- **Denormalized NoSQL metadata store, partitioned by `user_id`** — never relational, never a general blob store, for email metadata.
- **LSM-tree-based search index** — custom or Elasticsearch, for full-text email search.
- **Email deliverability** — the chapter's honest admission that the hardest part is reputational/relationship-based, not architectural.

## Chapter 9 — [[Chapter 9 - S3-like Object Storage]]
- **Data store vs. metadata store** — mirrors the UNIX inode/data-block split.
- **Erasure coding (e.g., 8+4)** — 11-nines durability at ~50% storage overhead, vs. 3x replication's 6 nines at 200% overhead.
- **Denormalized listing table** — solves efficient prefix-listing over a flat, sharded namespace.

## Chapter 10 — [[Chapter 10 - Real-time Gaming Leaderboard]]
- **Redis sorted set (ZSET)** — hash table + skip list, O(log n) insert/update/rank-lookup.
- **Fixed-range partitioning** (not consistent hashing) — the only scheme keeping both "top 10" and "my rank" cheap at scale.
- **Percentile instead of exact rank** — the practical fallback once sharding breaks the single global rank query.

## Chapter 11 — [[Chapter 11 - Payment System]]
- **Exactly-once = at-least-once (retry) + at-most-once (idempotency key)** — the chapter's central, most reusable formal decomposition.
- **Double-entry ledger** — the system of record; a zero-sum invariant across debit/credit entries.
- **Reconciliation** — asynchronous comparison against PSP settlement files, the last line of defense against inconsistency.

## Chapter 12 — [[Chapter 12 - Digital Wallet]]
- **2PC / TC/C / Saga** — three distributed-transaction protocols, increasing in operational flexibility and decreasing in strict atomicity guarantees.
- **Command / Event / State / State Machine** — Event Sourcing's four core terms; only the Event list must be durable.
- **CQRS** — one write-side State Machine, many independent read-only State Machines.
- **"Regenerable + sufficient" test** — decides what needs strong (Raft) reliability: only the Event list passes both parts.

## Chapter 13 — [[Chapter 13 - Stock Exchange]]
- **Sequencer** — stamps strictly sequential IDs on orders and executions; makes the matching engine deterministic and replayable.
- **`mmap` over `/dev/shm`** — zero-disk, zero-network cross-process messaging, sub-microsecond.
- **CPU-pinned single-threaded application loop** — eliminates context switches and lock contention for stable tail latency.
- **Functional determinism vs. latency determinism** — same result on replay, vs. stable per-operation timing; independent properties.

## If you're trying to do X, see technique Y

| If you're trying to... | See technique | Chapter |
|---|---|---|
| Index 2D location data efficiently | Geohash / quadtree / S2 | [[Chapter 1 - Proximity Service\|Ch1]] |
| Fan out frequent real-time updates to subscribers | Pub/sub with stateful subscriber registry | [[Chapter 2 - Nearby Friends\|Ch2]] |
| Cache a huge world map or similar large static dataset | Discretize into a tile grid | [[Chapter 3 - Google Maps\|Ch3]] |
| Decide a durability/latency trade-off is "tunable" | ACK-level / ISR dial | [[Chapter 4 - Distributed Message Queue\|Ch4]] |
| Choose storage for write-heavy, spiky time-series data | Purpose-built TSDB | [[Chapter 5 - Metrics Monitoring and Alerting System\|Ch5]] |
| Count/aggregate a stream exactly-once | Watermarks + distributed transaction | [[Chapter 6 - Aggregate Ad Click Events\|Ch6]] |
| Prevent double-booking/double-submission | Idempotency key + optimistic locking | [[Chapter 7 - Hotel Reservation System\|Ch7]] |
| Store petabyte-scale per-user structured data | Denormalized NoSQL, partitioned by user ID | [[Chapter 8 - Distributed Email Service\|Ch8]] |
| Guarantee durability against hardware failure cheaply | Erasure coding | [[Chapter 9 - S3-like Object Storage\|Ch9]] |
| Rank millions of entities with fast lookups | Redis sorted set | [[Chapter 10 - Real-time Gaming Leaderboard\|Ch10]] |
| Guarantee exactly-once execution under retries | Retry (at-least-once) + idempotency key (at-most-once) | [[Chapter 11 - Payment System\|Ch11]] |
| Make historical state fully reconstructible/auditable | Event Sourcing | [[Chapter 12 - Digital Wallet\|Ch12]] |
| Decide what data needs strong replication | "Regenerable + sufficient" test | [[Chapter 12 - Digital Wallet\|Ch12]] |
| Eliminate network/disk latency from a critical path | `mmap`-backed shared memory | [[Chapter 13 - Stock Exchange\|Ch13]] |

## Related
- [[System Design Interview Volume 2 - MOC]]
- [[System Design Interview Volume 2 - Canvas]]
- [[Flashcards/System Design Interview Volume 2 - Flashcards|System Design Interview Volume 2 - Flashcards]]
- [[System Design Interview Volume 2 - Links]]
