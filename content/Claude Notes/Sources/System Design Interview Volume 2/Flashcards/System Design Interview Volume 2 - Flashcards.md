---
title: "System Design Interview, Volume 2 — Flashcards"
tags: [book-notes, flashcards]
---

# System Design Interview, Volume 2 — Flashcards

One running deck for the whole source, formatted for the **Obsidian Spaced Repetition** community plugin (`st3v3nmw/obsidian-spaced-repetition`). Install via Settings → Community plugins → browse → "Spaced Repetition" — this file is plain Markdown and works for reading even without the plugin installed.

## Chapter 1 — Proximity Service
#flashcards/system-design-interview-vol2/ch1

Why does indexing latitude and longitude as two separate columns fail to make nearby-search fast?::Each index returns a large candidate set; intersecting two large sets is expensive, because a B-tree index is fundamentally a 1D structure.

Geohash::A base32 string encoding lat/lon by recursively quartering the world and interleaving longitude/latitude bits; shared prefix implies closeness (not the converse).

What does a geohash's shared prefix guarantee, and what doesn't it guarantee?
?
Shared prefix guarantees closeness. It does NOT guarantee the converse — close points can have no shared prefix at all (the boundary issue).

Quadtree::An in-memory tree that recursively subdivides the world into 4 quadrants until each leaf holds at most N businesses; adapts cell size to local density.

What is the fix for geohash's boundary issue (close points sharing no prefix)?::Always query the current geohash cell plus its 8 neighboring cells, not just the current cell alone.

Google S2::Maps a sphere to a 1D index via a Hilbert space-filling curve; strong for geofencing (irregular areas) and adjustable-precision region covers.

Why is the LBS (location-based service) easy to scale horizontally?::It is stateless and read-only (no write requests), so adding more servers requires no coordination of shared state.

Why is raw (latitude, longitude) a bad cache key?::GPS coordinates jitter even when stationary, so the "same" location produces slightly different coordinates on each read, causing cache misses.

What is the chapter's rule for deciding whether to shard the geospatial index table, versus using read replicas?::Calculate the actual working-set size first; if it fits comfortably on one server, use read replicas (simpler) rather than sharding (adds application-layer complexity) unless write throughput, not size, is the real bottleneck.

What does the "next-day-effective" business agreement enable in the caching design?::It allows the cache to be refreshed by a nightly batch job instead of requiring synchronous cache invalidation on every business update.

Geohash vs. quadtree — which one natively adapts cell size to business density?:::Quadtree

Which of geohash or quadtree is simpler to implement, needing no tree structure at all?:::Geohash

Hilbert curve::A space-filling curve with the property that points close together on the curve are close together in the original 2D/3D space — the basis for Google S2's indexing.

## Chapter 2 — Nearby Friends
#flashcards/system-design-interview-vol2/ch2

Why can't Nearby Friends reuse Chapter 1's Proximity Service architecture directly?::Proximity Service's data (businesses) is static and cacheable/pull-based; Nearby Friends' data (friend locations) changes constantly and must be pushed to subscribers in near real time.

Why is peer-to-peer connectivity rejected for Nearby Friends?::Mobile devices have flaky connections and tight power budgets, making many simultaneous persistent direct connections impractical.

What is the role of TTL in the Redis location cache?::Auto-purges a user's cached location after inactivity; refreshed on every location update.

Why doesn't the location cache need durable storage?::The feature only cares about a user's current location — losing it briefly on a crash just means a short acceptable refill gap.

What is the chapter's conclusion about the pub/sub cluster's bottleneck resource?::CPU/network throughput (pushing ~13M messages/sec), not memory (~200GB fits on ~2 servers).

Why is the Redis pub/sub cluster treated as stateful despite messages never being persisted?::The per-channel subscriber list is real state tied to a specific server; moving it during a resize requires coordinated resubscription across all affected clients.

What technique maps a pub/sub channel to a specific server in this design?::Consistent hashing (a hash ring), with the current ring stored in a service discovery component (etcd or ZooKeeper).

Draining (in the context of removing a stateful WebSocket node)::Marking a node so no new connections route to it, while letting existing connections close naturally before removal.

Why does a friend cap (e.g., 5,000) prevent hotspots in this design, but wouldn't for a follower model?::Friendship is bidirectional and symmetric, bounding everyone's fan-out equally; a follower model has no cap on one account's fan-in, concentrating load on a single channel/server.

What is the Erlang/BEAM alternative to Redis pub/sub proposed in this chapter?::Model each active user as a lightweight (~300 byte) Erlang process with native subscription semantics, replacing the entire pub/sub cluster with a distributed Erlang application — better technical fit, but a niche hiring pool.

How does the "nearby random person" extension reuse Chapter 1's geohash?::Creates one pub/sub channel per geohash cell; users subscribe to their current cell plus its 8 neighbors to handle the same boundary issue from Chapter 1.

## Chapter 3 — Google Maps
#flashcards/system-design-interview-vol2/ch3

Routing tile::A geohash-addressable chunk of the road graph (nodes = intersections, edges = roads), with references to connected neighboring tiles, stored in object storage.

Why does the world's road network need to be broken into routing tiles?::Representing the entire world as one graph would consume too much memory and be too large for pathfinding algorithms (Dijkstra/A*) to run efficiently.

Hierarchical routing tiles::Three resolution levels (local, arterial, highway), cross-referenced, so pathfinding search scope stays bounded regardless of trip length.

Why does the design pre-generate and CDN-cache map tiles instead of rendering them on demand?::The (location, zoom level) combination space is effectively unbounded, making on-the-fly generation a huge, largely uncacheable server load.

What CAP theorem tradeoff does the chapter make for user location data, and why?::Availability + partition tolerance over strong consistency (hence Cassandra) — a location is already stale the instant a newer one arrives, so strong consistency buys little.

What is the risk of computing geohash-to-tile-URL mapping on the client rather than the server?::It hardcodes the encoding scheme into every deployed app; changing it later requires a slow, risky fleet-wide app update.

Vector tiles (as an optimization over raster map tiles)::Sending path/polygon vector data instead of pre-rasterized images — compresses better and scales smoothly during zoom instead of pixelating.

What is the ancestor-chain tile-tracking optimization (Figure 20) for, and why is it faster than the naive approach?::Determining which active navigators are affected by a traffic incident; it replaces an O(n × m) full-route scan with a cheap, roughly constant-size containment check against each user's short list of coarser ancestor tiles.

Why does the chapter choose WebSocket over SSE for live navigation updates?::WebSocket supports bidirectional communication, which may be needed for "last-mile delivery" features; SSE is server-to-client only.

What four delivery protocol options does the chapter compare for pushing live updates to the client, and which two are ruled out first?::Mobile push notification, long polling, WebSocket, SSE — push notifications (payload size limits, no web support) and long polling (heavier server footprint than WebSocket) are ruled out first.

## Chapter 4 — Distributed Message Queue
#flashcards/system-design-interview-vol2/ch4

Partition (in a distributed message queue)::A topic shard; an ordered, append-only FIFO queue with a monotonically increasing offset.

Offset::A message's position within its partition; (topic, partition, offset) uniquely identifies a message.

Why does a WAL (write-ahead log) beat a database for message queue storage?::The workload is write-heavy and read-heavy but almost purely sequential with no update/delete — a WAL exploits sequential disk I/O performance a general-purpose database doesn't optimize for.

What constraint within a consumer group preserves per-partition ordering despite parallel consumption?::A single partition can only be consumed by one consumer within that group at a time.

In-sync replica (ISR)::A replica caught up closely enough to the leader, per a configured lag threshold; the leader is always trivially in its own ISR.

ACK=all vs. ACK=1 vs. ACK=0::ACK=all waits for every current ISR member (safest, slowest); ACK=1 waits only for the leader to persist (can lose data if the leader fails before replication); ACK=0 doesn't wait at all (fastest, highest loss risk).

What specifically distinguishes at-most-once from at-least-once delivery semantics?::Whether the consumer commits its offset before processing (at-most-once — may lose messages) or after successfully processing (at-least-once — may duplicate, never silently loses).

Why is "decreasing partition count" not a shortcut to reclaiming storage space?::A decommissioned partition must stay readable until its retention period expires, since consumers may still need to read its data; only then can its storage actually be freed.

Why does the chapter recommend over-provisioning replicas temporarily when adding a new broker?::To avoid ever having fewer durable copies than the configured minimum during the transition — the old replica stays live until the new one fully catches up.

Why filter messages by metadata tags on the broker instead of by payload content?::Payload filtering requires expensive decryption/deserialization on the broker and risks exposing sensitive payload data; tag-based filtering is cheap and payload-blind.

## Chapter 5 — Metrics Monitoring and Alerting System
#flashcards/system-design-interview-vol2/ch5

What uniquely identifies a time series?::Its metric name, plus an optional set of labels/tags, with an array of (value, timestamp) pairs.

Why is the metrics workload described as "write-heavy, read-spiky"?::Metrics are written constantly at high frequency; visualization and alert queries arrive in bursts depending on usage, not steadily.

Cardinality (of a time-series label)::How many distinct values a label can take; must stay low for a time-series database's label indexes to remain efficient.

Why does the chapter recommend a purpose-built time-series database over a general-purpose database for metrics?::Time-window aggregate queries are awkward in SQL, label-based querying needs dedicated per-tag indexes, and relational engines aren't tuned for sustained heavy-write workloads.

Pull model (metrics collection)::Collectors periodically fetch from a known endpoint (e.g., Prometheus's `/metrics`); easy to debug, clear health-check semantics, needs service discovery at scale.

Push model (metrics collection)::Agents on monitored hosts send data to a central collector (e.g., CloudWatch, Graphite); better for short-lived jobs and restrictive network/firewall setups.

Why does pull-based collection at scale need consistent hashing across multiple collectors?::To ensure each monitored server is pulled by exactly one collector, avoiding duplicate pulls from multiple collectors hitting the same server.

Why insert Kafka between the metrics collector and the time-series database?::To prevent data loss if the time-series database becomes temporarily unavailable — metrics are durably buffered in Kafka until consumers catch up.

What is the 85%-recency property cited from Facebook's research, and why does it matter?::At least 85% of queries target data from the past 26 hours — time-series database design should optimize for fast access to recent data given this access-pattern skew.

What are the three places metrics can be aggregated, and the key tradeoff of ingestion-pipeline aggregation?::Collection agent (client-side), ingestion pipeline (stream processing), and query side (at query time). Ingestion-pipeline aggregation reduces write volume but permanently loses raw-data precision and flexibility.

## Chapter 6 — Aggregate Ad Click Events
#flashcards/system-design-interview-vol2/ch6

RTB (Real-Time Bidding)::The ~100ms auction process that decides which ad is shown when a page loads; the source of the click events this chapter aggregates.

Why does the design store both raw click events and aggregated counts?::If a bug in the aggregation logic is found later, only raw data allows recomputing correct historical results; aggregated-only storage makes a bug permanent and unrecoverable.

Map / Aggregate / Reduce nodes::The three-stage DAG inside the aggregation service — Map transforms/keys events, Aggregate holds the running in-memory counters per key, Reduce merges partial results across nodes into the final value.

Why is there a second Kafka topic between the aggregation service and the database writer?::It lets the input-offset commit and the output write both happen inside Kafka's own transactional machinery, making the whole step atomic — which would be impossible if the service wrote straight to a different system like Cassandra.

Lambda architecture::Runs parallel batch and streaming (speed) layers and merges their output; major drawback is implementing the same business logic twice.

Kappa architecture::Uses a single stream-processing pipeline for both real-time and reprocessing; historical recomputation is done by replaying the event log through the same code. Chosen over Lambda in this chapter.

Watermark (streaming)::A threshold past which a time window is considered closed; events arriving after the watermark are dropped or routed to a separate late-data path. Resolves the trade-off between waiting for late data and bounding latency.

Tumbling window vs. sliding window::Tumbling = fixed-size, non-overlapping (fits "per minute" reporting); sliding = fixed-size but continuously advancing/overlapping (fits "last M minutes, updated often").

Why choose exactly-once over at-least-once delivery for ad click counting?::At-least-once risks double-counting (duplicate clicks over-bill advertisers); at-most-once risks undercounting (lost clicks under-bill) — billing accuracy makes exactly-once worth its extra implementation cost.

What is the flaw in "save the Kafka offset only after the database acknowledges the write"?::A crash between the ack and the offset-save still leaves the write already applied once; on restart the batch is reprocessed and the write is applied again, producing a duplicate.

What finally achieves true exactly-once semantics in this design?::Wrapping the read-offset commit, the processing, and the output write into a single atomic distributed transaction, so any crash mid-transaction rolls back the whole step rather than leaving a partial, duplicable state.

Why does Kafka partition by `ad_id`, and what risk does this create?::Partitioning by `ad_id` keeps one ad's events ordered on one worker for correct aggregation, but it caps that ad's maximum throughput at one partition's capacity and creates a hotspot risk if that ad goes viral.

Hotspot mitigation techniques named in the chapter::Dynamically allocating more aggregation nodes; Global-Local Aggregation (pre-aggregate locally, then merge); Split Distinct Aggregation (split one hot key's work across multiple sub-aggregators).

Why does ad click reconciliation have no external source of truth, unlike banking?::There is no independent ledger or bank statement to check against; the only anchor is an end-of-day batch recomputation from the same raw event log, compared against the real-time pipeline's output.

## Chapter 7 — Hotel Reservation System
#flashcards/system-design-interview-vol2/ch7

Why does a hotel guest reserve a room *type*, not a specific room?::The specific room number is assigned at check-in; the reservation itself only needs to guarantee a room of the requested type is available on the requested dates.

`room_type_inventory` table::Composite primary key `(hotel_id, room_type_id, date)`, storing `total_inventory` and `total_reserved`; one row per date makes range queries and per-day updates simple.

How is 10% overbooking implemented in the availability check?::By relaxing the comparison from `total_reserved + N <= total_inventory` to `total_reserved + N <= 110% * total_inventory`.

Idempotency key (reservation system)::A client-generated unique ID (`reservationID`), used as the reservation table's primary key, so a duplicate submission is rejected by the database's uniqueness constraint instead of creating a second reservation.

Lost-update race condition::Two transactions independently read the same pre-update row state (due to isolation hiding uncommitted writes), both pass their check, and both write — resulting in an over-commit neither individually caused.

Pessimistic locking::Locks a row on read; other transactions wait until the lock is released. Strong under heavy contention but doesn't scale and risks deadlocks — not recommended for this low-contention system.

Optimistic locking (version number)::Reads a version number before updating; the write only succeeds if the version is unchanged, otherwise the transaction aborts and retries. Fast under low contention, degrades badly under high contention.

Why version number over timestamp for optimistic locking?::Server clocks can drift over time, making timestamps unreliable for ordering; a version counter is unambiguous and monotonic.

Why is pessimistic locking not recommended for the hotel reservation system?::Reservation contention is low (~3 TPS), so paying a lock cost on every attempt is worse than optimistic locking's/constraints' "pay only on actual collision" cost, and locking also risks deadlocks and poor scalability.

Why does cache/database inconsistency not matter in this design?::Because the database always performs the final, authoritative inventory validation on every write regardless of what the cache said — a stale cache read can only lead to a harmless false-positive followed by a correct rejection, never silent overbooking.

Two-phase commit (2PC) vs. Saga::2PC is a blocking, all-or-nothing commit across nodes (strongly consistent, but a single failure blocks all progress); Saga is a chain of local transactions with compensating rollbacks on failure (non-blocking, but only eventually consistent).

Why does this design avoid needing 2PC or Saga?::Reservation and inventory data are stored in the same relational database within one service, so a single ACID transaction already guarantees atomicity across both — a deliberate trade-off against strict microservice-database-per-service purity.

## Chapter 8 — Distributed Email Service
#flashcards/system-design-interview-vol2/ch8

Why is email described as a storage-heavy application?::Back-of-the-envelope estimates show metadata and attachment storage both reach the petabyte scale per year at 1-billion-user scale, dwarfing the throughput concerns of most other systems.

POP vs. IMAP::POP downloads and deletes email from the server (single-device access only); IMAP leaves email on the server and supports multi-device access, downloading headers first and bodies on demand.

Why is Cassandra rejected as the attachment store?::Its blob data type's practical size limit is far below its 2GB theoretical maximum (closer to 1MB), and large blobs also defeat row-cache memory efficiency — so attachments go to S3 instead.

Why are relational databases rejected for email metadata?::They're optimized for small row sizes, but emails routinely exceed 100KB with HTML; BLOB columns can store large data but don't support efficient search over unstructured blob content.

Denormalization for read/unread emails::Since NoSQL databases generally only support efficient queries on partition/clustering keys (and `is_read` is neither), the design splits `emails_by_folder` into separate `read_emails` and `unread_emails` tables, moving a row between them when status changes.

`TIMEUUID` as clustering key in `emails_by_folder`::Sorts emails chronologically within a partition, so the most recent emails naturally appear first without extra sorting logic.

Single primary per mailbox::The design keeps one primary per mailbox rather than multi-primary writes, trading availability (mailbox inaccessible during failover) for consistency (no conflicting/duplicate mail from split-brain writes).

Why is email search "more writes than reads"?::Every send, receive, or delete event triggers reindexing, but an actual search query only runs when the user presses "search" — the opposite ratio from most read-heavy systems.

Elasticsearch vs. custom LSM-tree search engine::Elasticsearch is faster to integrate but requires keeping two copies of data in sync (datastore + index); a custom LSM-tree-based engine keeps one copy of data and is easier to scale for the specific email use case, at the cost of significant engineering effort.

LSM tree (Log-Structured Merge-tree)::A write-optimized on-disk structure (used by Bigtable, Cassandra, RocksDB) where new data buffers in an in-memory level-0, then periodically merges down to disk levels — a good fit for email search's write-heavy reindexing pattern.

Email deliverability::The problem of actually getting a sent email into the recipient's inbox rather than the spam folder — solved through sender reputation (dedicated/warmed-up IPs, SPF/DKIM/DMARC authentication), not through throughput or correctness engineering.

Hard bounce vs. soft bounce vs. complaint::Hard bounce = permanently invalid recipient address; soft bounce = temporary delivery failure (e.g., recipient server busy); complaint = recipient explicitly reported the email as spam. Each is routed to a separate queue for independent handling.

## Chapter 9 — S3-like Object Storage
#flashcards/system-design-interview-vol2/ch9

UNIX inode analogy for object storage::The metadata store is the inode-equivalent (name/location info); the data store is the disk-block-equivalent (actual bytes), looked up by UUID via a network call instead of a block pointer.

Why does object storage separate the metadata store from the data store?::Object data is immutable and bulky; metadata is small and mutable — separating them lets each be optimized independently (different databases, different scaling strategies).

Why pack small objects into large append-only files instead of storing each as its own file?::Each file consumes at least one full disk block regardless of size (wasting space for sub-block objects) and can exhaust a filesystem's fixed inode capacity under millions of small files.

Placement service (object storage)::Determines which data nodes store an object via a virtual cluster map, monitors node health via heartbeats, and runs as a small Paxos/Raft consensus cluster since it's a critical coordination service.

Replication consistency/latency trade-off (3 policies)::Ack after all 3 replicas (strongest consistency, highest latency); ack after primary + 1 secondary (medium); ack after primary only (weakest, fastest, fully eventual).

3x replication durability::`1 - (annual failure rate)^3` ≈ 6 nines, assuming ~0.81% annual per-drive failure rate; costs 200% storage overhead.

Erasure coding ((8+4))::Splits data into 8 chunks + 4 parity chunks across 12 failure domains; tolerates up to 4 simultaneous failures, achieves ~11 nines durability at only 50% storage overhead — but costs more compute and slower reads (must touch multiple nodes even in normal operation).

Why is a relational database (not RocksDB) recommended for the `object_mapping` table?::The access pattern is write-once, read-many; B+tree-based relational engines favor read-heavy workloads, the opposite of Chapter 8's write-heavy email-search LSM-tree choice.

Checksums in object storage::Appended per-object and per-sealed-file (e.g., MD5); recomputed on read and compared to detect in-memory/in-transit data corruption, a failure mode distinct from outright node failure.

Why shard the `object` table by `hash(bucket_name, object_name)` rather than `bucket_id`?::Sharding by `bucket_id` risks hotspot shards from very large buckets; hashing the full URI components matches the dominant point-lookup access pattern and spreads load evenly.

Why does listing objects by prefix need a separate denormalized table?::The lookup-optimized sharding key scatters same-bucket objects across shards, making prefix listing and its pagination unwieldy; a separate table sharded by `bucket_id` isolates this one query pattern.

Object versioning via TIMEUUID::Overwriting inserts a new row with the same name but a new object_id and a larger TIMEUUID rather than updating in place; the current version is the row with the largest TIMEUUID for that name.

Multipart upload::Splits a large object into independently-uploaded, independently-checksummed (ETag) parts identified by an uploadID, so a network failure mid-upload doesn't require restarting the entire transfer.

## Chapter 10 — Real-time Gaming Leaderboard
#flashcards/system-design-interview-vol2/ch10

Why does a relational-database leaderboard fail at scale?::Computing rank requires comparing a user's score against every other row, which becomes a full scan/sort — tens of seconds at millions of rows, incompatible with real-time requirements.

Redis sorted set (ZSET)::A set of unique members each with a score, auto-sorted; internally a hash table (member→score, O(1)) plus a skip list (score→member, ordered, O(log n)).

Skip list::A sorted linked list with multiple levels of "express lane" pointers, each skipping roughly half the nodes of the level below — gives O(log n) search instead of a plain linked list's O(n), the same halving idea as binary search.

Core Redis leaderboard operations::`ZINCRBY` (increment/create score, O(log n)); `ZREVRANGE` (ranged fetch descending, O(log n+m)); `ZREVRANK` (a user's descending rank, O(log n)).

Why must the leaderboard score be set server-side, not client-side?::A client-set score is vulnerable to man-in-the-middle tampering; the game service validates the win and is the sole authority on scoring.

Fixed (range) partitioning for Redis leaderboard scaling::Shards by score range (e.g., 1-100, 101-200); top 10 = the top shard's sorted set; exact rank = local rank + counts of all higher shards (via O(1) `INFO keyspace`). Preferred because it preserves a path to exact rank.

Hash partitioning (Redis Cluster)::Shards via 16,384 hash slots (`CRC16(key) % 16384`), not consistent hashing; simplifies rebalancing but destroys cross-shard ordering, requiring scatter-gather for top-K and offering no clean path to exact global rank.

DynamoDB hot partition problem (leaderboard)::Using `game_name#{year-month}` as the partition key puts an entire month's data on one physical partition; fixed by write sharding (`user_id % N` appended to the key), trading lower per-partition load for higher read fan-out.

Why can't a sharded leaderboard easily compute exact global rank?::Each shard only has visibility into its own subset of data; an exact rank needs counts from every shard, a cost that scales with shard count rather than with the size of the answer.

Percentile ranking as a sharding fallback::A cron job precomputes per-shard score-distribution percentile cutoffs (assuming similar distributions across shards), letting the system answer "you're in the top 10-20%" cheaply instead of computing an expensive-to-impossible exact global rank.

How can a Redis leaderboard be recovered after a catastrophic outage?::Replay every historical win recorded (with timestamp) in MySQL as a `ZINCRBY` call, deterministically reconstructing the same leaderboard state offline.

## Chapter 11 — Payment System
#flashcards/system-design-interview-vol2/ch11

Pay-in flow vs. pay-out flow::Pay-in moves money from the buyer into the platform's own bank account (platform acts as custodian); pay-out later moves the seller's share from the platform's account to the seller's account once a pay-out condition (e.g., delivery) is met.

Why is `amount` transmitted as a string, never a double/float?::Floating-point precision varies across platforms, risking silent rounding errors; amounts can also be extremely large or extremely small, both awkward for fixed-precision binary floats.

Double-entry ledger::Every transaction is recorded as two equal, opposite entries (one debit, one credit); the sum of all entries across the system must always equal zero, giving end-to-end traceability and a built-in error-detection invariant.

Hosted payment page::The PSP, not the company, hosts the actual card-entry form (iframe/widget/SDK page); sensitive card data goes directly to the PSP, letting the company avoid PCI DSS compliance entirely.

Nonce vs. token in the hosted payment flow::The nonce (usually = payment_order_id) ensures exactly-once registration with the PSP; the token the PSP returns uniquely maps to that registration and later serves as an idempotency key if the request is retried.

Reconciliation (payment systems)::A periodic process comparing PSP/bank settlement files against the internal ledger (and checking internal services like ledger vs. wallet for agreement) — the "last line of defense" against inconsistency from asynchronous, multi-party communication.

Exactly-once decomposition (Chapter 11)::An operation is exactly-once if it is executed at-least-once (via retry) AND at-most-once (via idempotency) — the chapter's explicit formal statement of the pattern.

Idempotency key as database primary key::The idempotency key is used as (or enforced via) a unique/primary-key constraint; a duplicate insert simply fails at the database level, requiring no extra application-level deduplication logic.

Why is reconciliation needed even if the PSP supports idempotency?::Idempotency only prevents duplicate processing of a known repeated request; it doesn't catch silent divergence like a lost webhook or an incorrect PSP-side record — an external system's "success" should never be blindly trusted.

Retry queue vs. dead letter queue::Retryable (transient) failures go to a retry queue and are reattempted up to a threshold; once that threshold is exceeded, the message moves to a dead letter queue for manual debugging/investigation rather than endless retrying.

Why asynchronous communication is preferred for payment systems at scale::Synchronous HTTP chains create tight coupling, poor failure isolation, and poor elasticity; asynchronous (queue-based, single- or multi-receiver) communication trades some immediate consistency for scalability and failure resilience.

## Chapter 12 — Digital Wallet
#flashcards/system-design-interview-vol2/ch12

Why does 1 million TPS of transfers require ~2 million TPS of database capacity?::Every transfer requires two separate operations — a debit on one account and a credit on another.

Two-Phase Commit (2PC)::Coordinator-driven protocol: prepare phase asks all databases to ready the transaction (locks held throughout); commit phase commits (if all said yes) or aborts (if any said no). Slow under load; coordinator is a single point of failure.

Try-Confirm/Cancel (TC/C)::A compensating-transaction pattern where each phase is its own separately committed local transaction. Try reserves resources (e.g., deduct from sender); Confirm applies the matching effect (e.g., credit receiver) or Cancel reverses the Try — unlike 2PC, intermediate states are visible since each step already committed.

Why is "deduct first, NOP second" the only valid TC/C Try-phase order?::Crediting the receiving side first risks funds being drained before a Cancel could claw them back; doing both concurrently creates unresolvable ambiguity if only one side fails.

Saga pattern::Operations execute in strict linear order, each its own local transaction; on failure, compensating transactions roll back completed steps in reverse order. Coordinated via choreography (decentralized, event-reactive) or orchestration (central coordinator) — orchestration preferred as service count grows.

TC/C vs. Saga::Both are application-level compensating-transaction patterns; TC/C allows parallel execution of Try-phase operations, Saga requires strict linear execution. Use TC/C when latency-sensitive with many parallelizable operations; Saga otherwise (and it's the microservice-architecture default).

Command / Event / State / State Machine (Event Sourcing)::Command = unvalidated intended action; Event = validated, deterministic, past-tense fact; State = data derived by applying events; State Machine = deterministic logic that validates commands into events and applies events to state.

Why must Events (not Commands) be the durable, replicated artifact?::Event generation isn't guaranteed deterministic (may involve I/O or randomness), so replaying Commands might not reproduce the same Events; but the Event list is immutable fact, and applying it is guaranteed deterministic, so replaying Events always reconstructs the same State.

Reproducibility (Event Sourcing)::Because the event list is immutable and the apply-step deterministic, replaying events from the beginning always reconstructs the exact same historical state — the key advantage over plain distributed transactions, which can't explain why a balance is what it is.

CQRS (Command Query Responsibility Segregation)::One write-side State Machine processes commands into events; any number of independent read-only State Machines build their own customized views from the same event stream. Read views lag the write path (eventually consistent) but always catch up.

Why does only the Event list need strong (Raft) reliability, not Commands/State/Snapshots?::State and Snapshots are regenerable by replaying events; Commands can't guarantee reproducing the same Events. Only the Event list is both irreplaceable and sufficient to regenerate everything else.

Raft consensus (roles)::Leader, Candidate, Follower — at most one Leader accepts commands and replicates events; the cluster stays available as long as a majority of nodes are healthy (5 nodes tolerate 2 failures, 3 nodes tolerate 1).

Pull → reverse-proxy-pull → push (Event Sourcing client responsiveness)::Three iterations fixing Event Sourcing's async read-path latency: naive client polling (slow, risks overload) → reverse proxy polls on the client's behalf (simpler client, still not real-time) → read-only State Machine pushes status the instant it processes the event (real-time feel).

## Chapter 13 — Stock Exchange
#flashcards/system-design-interview-vol2/ch13

Limit order vs. market order::Limit order: fixed price, may partially fill or not fill at all. Market order: no price specified, executes immediately at the prevailing price — trades cost certainty for execution certainty.

L1 / L2 / L3 market data::L1 = best bid/ask price and quantity only. L2 = multiple price levels. L3 = price levels plus the queued order detail/quantity at each level.

Sequencer (stock exchange)::Stamps strictly sequential sequence IDs on both incoming orders and outgoing executions, doubling as a message queue and event store — what makes the matching engine's output deterministic and replayable.

Why must an order book's price level use a doubly-linked list, not a plain list?::A plain list needs O(n) to delete an arbitrary order; a doubly-linked list plus an auxiliary OrderID→Order map supports add (tail), match (head), and cancel (direct unlink) all in O(1).

Why does the low-latency exchange design put everything on one server?::Network round trips, even fast ones, are large relative to a microsecond-level latency budget; putting every critical-path component in the same memory space via mmap removes network and disk I/O entirely — the only way to truly eliminate that cost.

mmap over /dev/shm::A POSIX syscall mapping a file into process memory; when backed by /dev/shm (a memory-backed filesystem), access involves zero disk I/O, making cross-process messages sub-microsecond.

Application loop + CPU pinning::A single-threaded polling loop pinned to one dedicated CPU core per component — eliminates context switches and lock contention, at the cost of requiring careful bounding of each task's execution time.

Why does Chapter 12's Event Sourcing pattern work unchanged over mmap instead of network RPC?::Its correctness guarantee (replaying an immutable, ordered event log through deterministic logic always reproduces the same state) depends only on ordering and determinism, never on the transport mechanism carrying the events.

Hot-warm design::A standby instance processes the same event stream as the primary but stays silent (emits nothing) until promoted; on restart it recovers full state by replaying the event store, since Event Sourcing's determinism makes replay reliably accurate.

Why is Raft needed in addition to hot-warm replication?::Hot-warm only tolerates one instance failing; a correlated failure (e.g., a bug) could take down both the primary and its one warm backup, whereas Raft's majority-quorum model (⌊N/2⌋+1 of N nodes) tolerates multiple simultaneous failures.

Functional determinism vs. latency determinism::Functional determinism: replaying the same ordered events always yields the same result (a correctness property). Latency determinism: every operation takes a similarly stable amount of time (a performance-stability property, measured via 99th/99.99th percentile latency). A system can have one without the other.

Why is market-data distribution fairness a real design problem?::A publisher that always serves subscribers in the same connection order gives whoever connects first a repeatable informational edge; multicast fixes this structurally by broadcasting to the whole subscriber group at once rather than iterating through a list.

Colocation (stock exchange)::Renting rack space physically inside the exchange's data center to minimize cable-length propagation delay — framed as a legitimate paid service available to any participant, not a fairness violation, since it doesn't change the exchange's internal matching/processing logic.

What is the chapter's stated default recommendation for alerting and visualization systems?::Buy rather than build — off-the-shelf systems (e.g., Grafana, PagerDuty) already integrate well with popular time-series databases and notification channels.
