---
title: "System Design Interview — Cheat Sheet"
tags: [book-notes, cheat-sheet, system-design]
---

# System Design Interview — cheat sheet

One dense, low-prose reference page. Built incrementally as each chapter is finished. Every entry links back to the chapter where it is explained in full.

## Chapter 1: Scale From Zero to Millions of Users

| Term | One-line definition | See |
|---|---|---|
| Load balancer | Distributes traffic across web servers, removes the web tier's SPOF | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| Master/slave replication | Master handles writes, slaves handle reads; a slave is promoted if the master dies | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| Read-through cache | On a miss: query DB, store result in cache, return it | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| LRU / LFU / FIFO | Cache eviction policies: least-recently-used, least-frequently-used, first-in-first-out | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| CDN | Geographically distributed edge servers caching static content | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| Sticky sessions | Pins a client's requests to one server; adds overhead, fragile on failure | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| Stateless web tier | Session state lives in a shared store; any server answers any request | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| GeoDNS | Routes a user to the data center nearest their location | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| Message queue | Decouples producer and consumer; neither needs to be online simultaneously | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| Sharding | Splitting one database into independently managed pieces by a sharding key | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| Sharding key / partition key | The column(s) that determine how rows distribute across shards | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| Celebrity / hotspot problem | Excessive load on one shard from a small number of very popular rows | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |
| Resharding | Redistributing data after adding/removing shards; plain modulo hashing reshuffles almost everything | [[Chapter 1 - Scale From Zero to Millions of Users\|Ch1]] |

### If you're trying to do X, see technique Y

| If you need to... | Use | Chapter |
|---|---|---|
| Remove the web tier's single point of failure | Load balancer + 2+ web servers | 1 |
| Remove the database's single point of failure | Master/slave replication | 1 |
| Reduce repeated expensive reads | Read-through cache | 1 |
| Reduce static-asset latency globally | CDN | 1 |
| Scale the web tier horizontally without session bugs | Stateless web tier + shared session store | 1 |
| Serve international users with low latency and survive a regional outage | Multi-data-center + geoDNS | 1 |
| Decouple a slow background task from the request path | Message queue | 1 |
| Scale past a single database server's capacity | Sharding, with a carefully chosen sharding key | 1 |
| Minimize data movement when adding/removing shards | Consistent hashing (Chapter 5, flagged in Ch1) | 1, 5 |

## Chapter 2: Back-of-the-Envelope Estimation

| Term | One-line definition | See |
|---|---|---|
| Back-of-the-envelope estimation | Rough capacity/performance estimate used to sanity-check a design, not an exact calculation | [[Chapter 2 - Back-of-the-Envelope Estimation\|Ch2]] |
| Powers of two | KB~10^3, MB~10^6, GB~10^9, TB~10^12, PB~10^15 | [[Chapter 2 - Back-of-the-Envelope Estimation\|Ch2]] |
| Latency numbers (Jeff Dean) | Relative speed ranking: memory > network (same DC) > disk > cross-region | [[Chapter 2 - Back-of-the-Envelope Estimation\|Ch2]] |
| Availability "nines" | 99% / 99.9% / 99.99% / 99.999%, each one roughly a 10x downtime reduction | [[Chapter 2 - Back-of-the-Envelope Estimation\|Ch2]] |
| SLA | A provider's formal uptime promise to a customer | [[Chapter 2 - Back-of-the-Envelope Estimation\|Ch2]] |
| Peak QPS | Rule of thumb: roughly 2x average QPS | [[Chapter 2 - Back-of-the-Envelope Estimation\|Ch2]] |
| Five-step estimation template | Assumptions, avg QPS, peak QPS, storage, round and label units | [[Chapter 2 - Back-of-the-Envelope Estimation\|Ch2]] |

### If you're trying to do X, see technique Y (Chapter 2)

| If you need to... | Use | Chapter |
|---|---|---|
| Decide if a design choice actually matters | Ask: would a 10x-wrong number change the design? | 2 |
| Size a service's request load | QPS formula, doubled for peak | 2 |
| Size a service's storage footprint | Per-item size times items/day times retention | 2 |

## Chapter 3: A Framework for System Design Interviews

| Term | One-line definition | See |
|---|---|---|
| The 4-step framework | Understand/scope, high-level design, deep dive, wrap up | [[Chapter 3 - A Framework for System Design Interviews\|Ch3]] |
| "Being Jimmy" | Answering fast without understanding requirements first; the chapter's named anti-pattern | [[Chapter 3 - A Framework for System Design Interviews\|Ch3]] |
| Depth calibration | Going deep only on the 1-2 components that actually discriminate skill, not everything you know | [[Chapter 3 - A Framework for System Design Interviews\|Ch3]] |
| 45-minute time budget | Step 1: 3-10 min, Step 2: 10-15 min, Step 3: 10-25 min, Step 4: 3-5 min | [[Chapter 3 - A Framework for System Design Interviews\|Ch3]] |
| "Never say it's perfect" | Every real system has a next scale curve, failure mode, or operational concern | [[Chapter 3 - A Framework for System Design Interviews\|Ch3]] |

### If you're trying to do X, see technique Y (Chapter 3)

| If you need to... | Use | Chapter |
|---|---|---|
| Turn an unbounded prompt into a tractable one | Step 1 clarifying questions | 3 |
| Decide how deep to go on a component | Match depth to what the interviewer signals, not personal interest | 3 |
| Close out an interview strongly | Name a bottleneck/next-scale-curve item yourself in Step 4 | 3 |

## Chapter 4: Design a Rate Limiter

| Term | One-line definition | See |
|---|---|---|
| Rate limiter | Caps the number of client requests allowed over a period; excess calls blocked | [[Chapter 4 - Design a Rate Limiter\|Ch4]] |
| Token bucket | Fixed-capacity bucket refilled at a steady rate; allows bursts up to bucket size | [[Chapter 4 - Design a Rate Limiter\|Ch4]] |
| Leaking bucket | FIFO queue drained at a strictly fixed outflow rate | [[Chapter 4 - Design a Rate Limiter\|Ch4]] |
| Fixed window counter | Per-window counter; simple but has an edge-of-window doubling bug | [[Chapter 4 - Design a Rate Limiter\|Ch4]] |
| Sliding window log | Stores every request timestamp; perfectly accurate, memory-heavy | [[Chapter 4 - Design a Rate Limiter\|Ch4]] |
| Sliding window counter | Weighted blend of current and previous window counts; production sweet spot | [[Chapter 4 - Design a Rate Limiter\|Ch4]] |
| HTTP 429 | "Too many requests" response code for a throttled client | [[Chapter 4 - Design a Rate Limiter\|Ch4]] |
| Race condition (read-check-write) | Unsafe under concurrency; fix with atomic ops (Lua/sorted sets), not locks | [[Chapter 4 - Design a Rate Limiter\|Ch4]] |
| Hard vs soft rate limiting | Hard never exceeds the threshold; soft tolerates brief overage | [[Chapter 4 - Design a Rate Limiter\|Ch4]] |

### If you're trying to do X, see technique Y (Chapter 4)

| If you need to... | Use | Chapter |
|---|---|---|
| Tolerate legitimate traffic bursts | Token bucket | 4 |
| Enforce a strictly fixed output rate | Leaking bucket | 4 |
| Stay fair at window boundaries, cheaply | Sliding window counter | 4 |
| Guarantee a rolling window never exceeds the limit | Sliding window log | 4 |
| Keep a shared counter correct under concurrency | Atomic ops (Lua script / Redis sorted set), not locks | 4 |
| Sync rate-limit state across multiple instances | Centralized Redis store, not sticky sessions | 4 |

## Chapter 5: Design Consistent Hashing

| Term | One-line definition | See |
|---|---|---|
| Hash ring | Servers and keys mapped onto the same ring; a key belongs to the first server clockwise from it | [[Chapter 5 - Design Consistent Hashing\|Ch5]] |
| Virtual nodes | Multiple ring positions per physical server, smooths out uneven distribution | [[Chapter 5 - Design Consistent Hashing\|Ch5]] |
| Locality of change | Only keys in the arc near a membership change get redistributed; everything else is untouched | [[Chapter 5 - Design Consistent Hashing\|Ch5]] |
| Jump consistent hash | Zero-state alternative; only supports append/remove-from-end | [[Chapter 5 - Design Consistent Hashing\|Ch5]] |
| Rendezvous (HRW) hashing | Zero-state, arbitrary removal; lookup cost scales with node count | [[Chapter 5 - Design Consistent Hashing\|Ch5]] |
| Maglev | Precomputed O(1) lookup table; rebuild on membership change | [[Chapter 5 - Design Consistent Hashing\|Ch5]] |

### If you're trying to do X, see technique Y (Chapter 5)

| If you need to... | Use | Chapter |
|---|---|---|
| Minimize data movement when servers join/leave | Consistent hashing with virtual nodes | 5 |

## Chapter 6: Design a Key-Value Store

| Term | One-line definition | See |
|---|---|---|
| CAP theorem | Pick 2 of consistency, availability, partition tolerance; CA cannot exist in practice | [[Chapter 6 - Design a Key-Value Store\|Ch6]] |
| Quorum (N, W, R) | N=replicas, W=write quorum, R=read quorum; W+R>N guarantees strong consistency | [[Chapter 6 - Design a Key-Value Store\|Ch6]] |
| Vector clock | Per-server version counters attached to data, used to detect concurrent-write conflicts | [[Chapter 6 - Design a Key-Value Store\|Ch6]] |
| Gossip protocol | Decentralized failure detection via peer-to-peer heartbeat propagation | [[Chapter 6 - Design a Key-Value Store\|Ch6]] |
| Sloppy quorum / hinted handoff | Temporary-failure handling; a healthy neighbor absorbs a down node's load, hands it back later | [[Chapter 6 - Design a Key-Value Store\|Ch6]] |
| Merkle tree | Hash tree enabling cheap detection of exactly which data diverges between two replicas | [[Chapter 6 - Design a Key-Value Store\|Ch6]] |
| SSTable | Sorted, on-disk key-value file; written during cache flush in the write path | [[Chapter 6 - Design a Key-Value Store\|Ch6]] |
| Bloom filter | Probabilistic structure ruling out SSTables that definitely lack a key (no false negatives) | [[Chapter 6 - Design a Key-Value Store\|Ch6]] |

### If you're trying to do X, see technique Y (Chapter 6)

| If you need to... | Use | Chapter |
|---|---|---|
| Guarantee strong consistency in a quorum system | Set W + R > N | 6 |
| Resolve concurrent write conflicts | Vector clocks | 6 |
| Detect node failure without a central authority | Gossip protocol | 6 |
| Cheaply verify two large replicas match | Merkle tree root-hash comparison | 6 |

## Chapter 7: Design a Unique ID Generator in Distributed Systems

| Term | One-line definition | See |
|---|---|---|
| Snowflake ID | 64-bit ID: 1 sign + 41 timestamp + 5 datacenter + 5 machine + 12 sequence bits | [[Chapter 7 - Design a Unique ID Generator in Distributed Systems\|Ch7]] |
| UUID | 128-bit, fully random, zero-coordination; not time-sortable | [[Chapter 7 - Design a Unique ID Generator in Distributed Systems\|Ch7]] |
| Ticket server | Centralized auto_increment source; simple but a single point of failure | [[Chapter 7 - Design a Unique ID Generator in Distributed Systems\|Ch7]] |
| ULID / KSUID | 128-bit, timestamp-prefixed, zero-coordination alternatives to snowflake | [[Chapter 7 - Design a Unique ID Generator in Distributed Systems\|Ch7]] |

### If you're trying to do X, see technique Y (Chapter 7)

| If you need to... | Use | Chapter |
|---|---|---|
| Generate unique, time-ordered, compact 64-bit IDs with no per-request coordination | Twitter snowflake | 7 |

## Chapter 8: Design a URL Shortener

| Term | One-line definition | See |
|---|---|---|
| Base62 conversion | Encoding an already-unique ID in a 62-character alphabet (0-9, a-z, A-Z); collisions are structurally impossible | [[Chapter 8 - Design a URL Shortener\|Ch8]] |
| Hash + collision resolution | Hash a long URL, truncate, detect and retry on collision; needs a Bloom filter to stay cheap | [[Chapter 8 - Design a URL Shortener\|Ch8]] |
| 301 vs 302 redirect | Permanent (cached, lower server load) vs temporary (not cached, full click analytics) | [[Chapter 8 - Design a URL Shortener\|Ch8]] |
| hashValue length | Smallest n such that 62^n covers the full projected URL volume (n=7 for 365 billion) | [[Chapter 8 - Design a URL Shortener\|Ch8]] |

### If you're trying to do X, see technique Y (Chapter 8)

| If you need to... | Use | Chapter |
|---|---|---|
| Guarantee no collisions when generating short codes | Base62 conversion over a unique ID (Chapter 7) | 7, 8 |
| Minimize server load for a popular link | 301 redirect | 8 |
| Track every click on a link | 302 redirect | 8 |

## Chapter 9: Design a Web Crawler

| Term | One-line definition | See |
|---|---|---|
| URL Frontier | Holds URLs to be downloaded; splits into front queues (priority) and back queues (politeness) | [[Chapter 9 - Design a Web Crawler\|Ch9]] |
| Politeness | Never flood one host; one page at a time per host, with an inter-download delay | [[Chapter 9 - Design a Web Crawler\|Ch9]] |
| Content Seen? / URL Seen? | Two separate dedup checks, by content hash and by URL, to avoid redundant work and infinite loops | [[Chapter 9 - Design a Web Crawler\|Ch9]] |
| Spider trap | A page (often an infinitely repeating path) designed to send a crawler into an infinite loop | [[Chapter 9 - Design a Web Crawler\|Ch9]] |
| robots.txt | The Robots Exclusion Protocol; tells crawlers which paths they may fetch | [[Chapter 9 - Design a Web Crawler\|Ch9]] |

### If you're trying to do X, see technique Y (Chapter 9)

| If you need to... | Use | Chapter |
|---|---|---|
| Avoid overwhelming one host while crawling in parallel | Back queues (one queue per host) | 9 |
| Crawl important pages first | Front queues and a Prioritizer | 9 |
| Distribute crawl load across downloader servers | Consistent hashing (Chapter 5) | 5, 9 |
| Detect duplicate content cheaply at scale | Hash-based comparison, not raw text | 9 |

## Chapter 10: Design a Notification System

| Term | One-line definition | See |
|---|---|---|
| Per-channel message queue | One queue per notification type (iOS, Android, SMS, email) so one provider's outage never blocks another channel | [[Chapter 10 - Design a Notification System\|Ch10]] |
| Exactly-once delivery | Not achievable in a distributed system; design for at-least-once plus a dedupe check instead | [[Chapter 10 - Design a Notification System\|Ch10]] |
| Dedupe check | Compare an event ID against already-seen IDs; discard if seen before sending | [[Chapter 10 - Design a Notification System\|Ch10]] |
| Notification template | Preformatted message with parameter slots; consistency, fewer errors, saves time at scale | [[Chapter 10 - Design a Notification System\|Ch10]] |
| appKey/appSecret | Authenticates push notification requests on iOS/Android | [[Chapter 10 - Design a Notification System\|Ch10]] |

### If you're trying to do X, see technique Y (Chapter 10)

| If you need to... | Use | Chapter |
|---|---|---|
| Stop one provider's outage from blocking other notification channels | A distinct message queue per channel | 10 |
| Avoid sending the same notification twice | Event-ID-based dedupe check | 10 |
| Stop annoying users into disabling notifications | Per-channel opt-in settings plus rate limiting | 10 |
| Know when workers can't keep up with volume | Monitor queued/unprocessed notification count | 10 |

## Chapter 11: Design a News Feed System

| Term | One-line definition | See |
|---|---|---|
| Fanout | Delivering a post to all of a user's friends/followers | [[Chapter 11 - Design a News Feed System\|Ch11]] |
| Fanout on write (push) | Pre-compute feed entries into every follower's cache at post time | [[Chapter 11 - Design a News Feed System\|Ch11]] |
| Fanout on read (pull) | Assemble the feed on demand at read time, nothing pre-computed | [[Chapter 11 - Design a News Feed System\|Ch11]] |
| Hotkey problem (news feed) | Write amplification: one post from a huge-follower account triggers writes proportional to follower count | [[Chapter 11 - Design a News Feed System\|Ch11]] |
| Hybrid fanout model | Push for most users, pull for celebrities/huge-follower accounts | [[Chapter 11 - Design a News Feed System\|Ch11]] |
| Five-layer cache (news feed) | News Feed, Content, Social Graph, Action, Counters | [[Chapter 11 - Design a News Feed System\|Ch11]] |

### If you're trying to do X, see technique Y (Chapter 11)

| If you need to... | Use | Chapter |
|---|---|---|
| Keep feed reads fast without pre-computing for everyone | Hybrid push/pull fanout, split by follower count | 11 |
| Avoid re-caching a whole feed when a post is edited | Store only post IDs in the feed cache, hydrate at read time | 11 |
| Enforce mute/privacy settings efficiently | Filter inside the fanout service, at write time, not at read time | 11 |

## Chapter 12: Design a Chat System

| Term | One-line definition | See |
|---|---|---|
| WebSocket | A persistent, bidirectional connection upgraded from an HTTP handshake | [[Chapter 12 - Design a Chat System\|Ch12]] |
| Long polling | Client holds a request open until a message arrives or it times out; weaker than WebSocket | [[Chapter 12 - Design a Chat System\|Ch12]] |
| Service discovery (chat) | Assigns an incoming client to the best available chat server | [[Chapter 12 - Design a Chat System\|Ch12]] |
| Stateful chat service | The one component in this chapter that must hold a persistent per-client connection | [[Chapter 12 - Design a Chat System\|Ch12]] |
| Local (per-conversation) message ID | A message ID unique and ordered only within one conversation, not globally | [[Chapter 12 - Design a Chat System\|Ch12]] |
| Presence heartbeat | Periodic client signal; a timeout window (not an instant flip) determines online/offline | [[Chapter 12 - Design a Chat System\|Ch12]] |

### If you're trying to do X, see technique Y (Chapter 12)

| If you need to... | Use | Chapter |
|---|---|---|
| Push data to a client without polling | WebSocket, upgraded from an HTTP handshake | 12 |
| Guarantee message order within a conversation cheaply | A local, per-conversation sequence number, not a global ID | 12 |
| Avoid a flickering online/offline indicator | A heartbeat with a timeout window | 12 |
| Store enormous, recency-skewed chat history | A key-value store (HBase, Cassandra) | 12 |

## Chapter 13: Design a Search Autocomplete System

| Term | One-line definition | See |
|---|---|---|
| Trie (prefix tree) | A tree storing strings so each root-to-node path is a prefix/word, used for fast prefix lookups | [[Chapter 13 - Design a Search Autocomplete System\|Ch13]] |
| Top-k caching per node | Storing each node's own top-k results directly on it, collapsing lookup to O(1) | [[Chapter 13 - Design a Search Autocomplete System\|Ch13]] |
| Capped prefix length | Bounding prefix length at a small constant so the find-node step is O(1) | [[Chapter 13 - Design a Search Autocomplete System\|Ch13]] |
| Trie Cache / Trie DB | In-memory snapshot (Trie Cache) backed by persistent storage (document or key-value store) | [[Chapter 13 - Design a Search Autocomplete System\|Ch13]] |
| Space-for-time tradeoff | Deliberately spending memory to avoid computation at query time | [[Chapter 13 - Design a Search Autocomplete System\|Ch13]] |
| Scheduled batch rebuild | Rebuilding the whole trie on a fixed cadence (e.g. weekly) and swapping it in, instead of live updates | [[Chapter 13 - Design a Search Autocomplete System\|Ch13]] |

### If you're trying to do X, see technique Y (Chapter 13)

| If you need to... | Use | Chapter |
|---|---|---|
| Serve top-k prefix matches in O(1) | A trie with capped prefix length and per-node top-k caching | 13 |
| Keep a read-heavy structure fresh without slowing reads | A scheduled batch rebuild feeding an immutable cached snapshot | 13 |
| Shard a structure keyed by natural-language text | A shard map manager informed by real volume data, not naive equal ranges | 13 |

## Chapter 14: Design YouTube

| Term | One-line definition | See |
|---|---|---|
| Transcoding | Re-encoding raw video into compatible bitrates/formats for different devices and bandwidths | [[Chapter 14 - Design YouTube\|Ch14]] |
| Container vs. codec | Container (.mp4, .mov) holds video/audio/metadata together; codec (H.264, VP9, HEVC) compresses it | [[Chapter 14 - Design YouTube\|Ch14]] |
| DAG (directed acyclic graph) model | Represents a video's processing pipeline as configurable, parallelizable tasks instead of one fixed sequence | [[Chapter 14 - Design YouTube\|Ch14]] |
| GOP (Group of Pictures) | An independently playable, few-second video chunk; the unit the preprocessor splits on | [[Chapter 14 - Design YouTube\|Ch14]] |
| Resource manager | Task queue plus worker queue plus running queue plus scheduler, matching tasks to available workers | [[Chapter 14 - Design YouTube\|Ch14]] |
| Long-tail distribution | A few videos get most views, most get almost none; drives every cost-saving optimization in this chapter | [[Chapter 14 - Design YouTube\|Ch14]] |
| Pre-signed upload URL | Scoped, temporary permission letting only an authorized client upload to the right storage location | [[Chapter 14 - Design YouTube\|Ch14]] |

### If you're trying to do X, see technique Y (Chapter 14)

| If you need to... | Use | Chapter |
|---|---|---|
| Support different processing needs per upload without redesigning the pipeline | DAG-based transcoding architecture | 14 |
| Cut CDN cost for content with wildly uneven popularity | Long-tail-driven differential serving | 14 |

## Chapter 15: Design Google Drive

| Term | One-line definition | See |
|---|---|---|
| Block-level storage | Splitting a file into smaller, independently hashed, independently stored chunks | [[Chapter 15 - Design Google Drive\|Ch15]] |
| Delta sync | Syncing only the specific blocks that changed, not the whole file | [[Chapter 15 - Design Google Drive\|Ch15]] |
| ACID | Atomicity, Consistency, Isolation, Durability; native to relational DBs, what this chapter needs for strong consistency | [[Chapter 15 - Design Google Drive\|Ch15]] |
| Sync conflict rule | First-processed update wins; the loser is shown both versions to reconcile manually | [[Chapter 15 - Design Google Drive\|Ch15]] |
| Long polling (here) | Client holds a connection, reconnects on timeout or notification; chosen over WebSocket since this traffic is one-directional and infrequent | [[Chapter 15 - Design Google Drive\|Ch15]] |
| Cold storage | Cheap storage tier (e.g. S3 Glacier) for files inactive for months or years | [[Chapter 15 - Design Google Drive\|Ch15]] |

### If you're trying to do X, see technique Y (Chapter 15)

| If you need to... | Use | Chapter |
|---|---|---|
| Minimize bandwidth for large, frequently-edited files | Block-level storage plus delta sync | 15 |
| Guarantee every client sees the same file state | Relational database with native ACID | 15 |
| Control storage cost for version history | Deduplication, recency-weighted retention, cold storage | 15 |

## Related
- MOC: [[System Design Interview - MOC]]
- Flashcards: [[System Design Interview - Flashcards]]
- Links: [[System Design Interview - Links]]
