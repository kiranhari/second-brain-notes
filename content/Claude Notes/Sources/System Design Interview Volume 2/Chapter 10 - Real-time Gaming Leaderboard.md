---
title: "Chapter 10 - Real-time Gaming Leaderboard"
source: "System Design Interview, Volume 2"
author: "Alex Xu, Sahn Lam"
chapter: 10
tags: [system-design, sources/system-design-interview-vol2, chapter/10, redis, ranking, caching]
status: complete
---

> [!cite] Source
> Alex Xu & Sahn Lam, *System Design Interview: An Insider's Guide, Volume 2*, Chapter 10: "Design a Real-time Gaming Leaderboard," pages 372–405.

## One-line takeaway
Design a real-time monthly game leaderboard (5M DAU, 25M MAU) by rejecting the natural-seeming relational-database approach (rank queries over millions of rows are too slow) in favor of **Redis sorted sets** — a hash-table-plus-skip-list structure giving O(log n) insert, update, and rank-lookup — then scale past single-node Redis via **fixed-range partitioning** (not consistent hashing), because range partitioning is the only scheme that keeps "fetch top 10" and "find this user's rank" both cheap at scale.

## Why this matters
This chapter is the book's cleanest "wrong-tool-first, then right-tool" teaching moment: it shows *exactly* why a relational database — the default choice in [[Chapter 7 - Hotel Reservation System|Chapter 7]] — fails catastrophically for a workload that's superficially similar (small-ish structured data, simple updates) but has one different characteristic: the query that matters (**rank**) requires global ordering information that a B-tree index alone can't cheaply provide. It's also the best worked example in the book of a **skip list**, a data structure most engineers know by name but rarely see explained concretely, and of the general "sharding breaks global rank; percentile is the practical substitute" trade-off.

## Direct quotes
> "SQL databases are not performant when we have to process large amounts of continuously changing information. Attempting to do a rank operation over millions of rows is going to take 10s of seconds, which is not acceptable."

> "Sorted sets are more performant than a relational database because each element is automatically positioned in the right order during insert or update, as well as the fact that the complexity of an add or find operation in a sorted set is logarithmic: O(log n)."

> "In real life, telling a player that they are in the top 10-20% might be better than showing the exact rank at eg. 1,200,001."

## The chapter in full

### Step 1 — Requirements

**Scoring model:** +1 point per match won; a new monthly tournament/leaderboard starts each month. **Functional requirements:** show the top 10 players; show a specific user's rank; (bonus) show players 4 positions above/below a given user. Tied scores get the same rank (tie-breaking is a bonus topic). **Must be real-time** — a batched/delayed leaderboard is explicitly unacceptable.

**Non-functional requirements:** real-time score updates reflected immediately; general scalability/availability/reliability.

**Back-of-the-envelope:** 5M DAU, 25M MAU, 10 matches/player/day. Average ~50 scoring users/second, with a 5x peak multiplier → **250 users/sec peak**. QPS for scoring a point: 50×10=500 average, 2,500 peak. QPS for fetching the top-10 leaderboard (loaded once per session): ~50. The read (fetch leaderboard) and write (score a point) QPS are both modest in absolute terms — the real challenge isn't raw throughput, it's the **shape** of the query (global rank) that breaks naive approaches.

### Step 2 — High-level design

**APIs:** `POST /v1/scores` (internal-only — called by game servers, never directly by the client, with `user_id` + `points`); `GET /v1/scores` (top 10, with rank/score per entry); `GET /v1/scores/{user_id}` (a specific user's rank/score).

**Architecture:** client → **Game Service** (validates the win, calls Leaderboard Service) → **Leaderboard Service** (updates the leaderboard store) ← client also queries the Leaderboard Service directly for reads (top 10, own rank).

**Two explicit design decisions, argued through (a recurring book pattern of presenting and rejecting a plausible alternative):**
- **Should the client set its own score directly?** No — a client-set score is vulnerable to a **man-in-the-middle attack**, where a modified client/proxy fabricates scores. The score must be set server-side, by the game service validating the win. (Exception noted: for a fully server-authoritative game like online poker, the server already knows the outcome with no client round-trip needed at all.)
- **Should a message queue sit between the game service and the leaderboard service?** Only if the score data is consumed by *multiple* downstream services (analytics, push notifications, other players in a multiplayer match) — in which case Kafka-style fan-out (as in [[Chapter 6 - Aggregate Ad Click Events|Chapter 6]]) makes sense. Since that's not an explicit requirement here, the design **skips the queue** — a good example of not adding infrastructure the stated requirements don't call for.

**Data model option 1 — relational database (deliberately shown to fail).** A simple `leaderboard(user_id, score)` table per month: win → `INSERT ... ON CONFLICT`-style upsert or an `UPDATE score = score + 1`. Finding a rank requires sorting/ranking the entire table:
```sql
SELECT (@rownum := @rownum + 1) AS rank, user_id, score
FROM leaderboard ORDER BY score DESC;
```
This **works at small scale but collapses at millions of rows**: ranking requires essentially sorting the whole table on every query (tens of seconds — utterly incompatible with "real-time"), and because the underlying data changes continuously, a cache can't meaningfully help either (any cached rank goes stale on the very next score update anywhere in the table). Adding an index + `LIMIT 10` speeds up the top-10 case alone, but still can't answer "what's *this* user's rank" without effectively a full table scan — the fundamental problem (computing a global rank requires knowing how everyone else's score compares) doesn't go away.

**Data model option 2 — Redis sorted sets (the chosen solution).** A **sorted set** (`ZSET`) is Redis's purpose-built structure for exactly this problem: a set of unique members, each with a score, automatically kept in sorted order. Internally implemented as a **hash table** (member → score, O(1) lookup) plus a **skip list** (score → member, ordered traversal and fast rank lookup).

**Skip lists, explained.** A skip list is a sorted linked list augmented with multiple levels of "express lane" pointers: level 1 skips every other node, level 2 skips every other level-1 node, and so on — the same divide-by-2 idea as binary search, but over a linked structure rather than an array. Searching the base list alone is O(n); with enough index levels, search becomes O(log n) (the book's example: reaching the right node in a 5-level skip list takes 11 hops instead of 62 in the plain linked list). This is exactly what gives sorted sets their logarithmic insert/update/rank-lookup complexity.

**Why sorted sets beat relational ranking, concretely:** an RDB needs a correlated subquery (`COUNT(*) WHERE score >= this score`) to compute rank — effectively a scan — every single time. A sorted set maintains rank information continuously, incrementally, as a structural property of the skip list itself, so a rank query is just a skip-list traversal, not a recomputation from scratch.

**The four Redis operations that build the whole leaderboard:**
- `ZINCRBY leaderboard_feb_2021 1 'mary1934'` — O(log n) — increments (or creates) a user's score.
- `ZREVRANGE leaderboard_feb_2021 0 9 WITHSCORES` — O(log n + m) — top 10, descending.
- `ZREVRANK leaderboard_feb_2021 'mary1934'` — O(log n) — this user's descending rank.
- `ZREVRANGE leaderboard_feb_2021 357 365` — fetches the 4-above/4-below bonus requirement trivially, once you already know a user's numeric rank position.

**Storage/capacity sizing:** worst case, all 25M MAU have an entry: 24-byte user ID + 2-byte score ≈ 26 bytes/entry × 25M ≈ **~650MB** — comfortably within one modern Redis server even with 2x overhead for the skip-list/hash-table structures. Peak write QPS (2,500/sec) is also well within a single Redis node's capacity. **Persistence/failure handling:** Redis supports disk persistence, but restarting a large instance from disk is slow, so the standard mitigation is a **read replica promoted to primary on failure** (plus a new replica attached afterward) — the same primary/replica failover pattern used throughout the book. Two supporting MySQL tables (`user` — profile info; `point` — per-win score+timestamp history) back the Redis leaderboard and, crucially, can **rebuild the entire Redis leaderboard from scratch** by replaying `ZINCRBY` once per recorded win, if Redis ever needs to be reconstructed after an outage.

### Step 3 — Deep dive

**Cloud/serverless deployment option.** As an alternative to self-managed Redis+MySQL, the chapter sketches an AWS-native design: **API Gateway** routes each of the three REST endpoints to a dedicated **AWS Lambda** function (`LeaderboardFetchTop10`, `LeaderboardFetchPlayerRank`, `LeaderboardUpdateScore`), each of which calls Redis/MySQL via AWS-provided clients. The explicit appeal of Lambda here is **not managing server provisioning/scaling at all** — the chapter's stated recommendation is to go serverless if building the game's infrastructure from scratch, since auto-scaling with DAU growth comes for free.

**Scaling Redis past one node.** At 500M DAU (100x the baseline), storage balloons to ~65GB and peak QPS to 250,000/sec — now genuinely requiring sharding. Two sharding strategies are compared:

- **Fixed (range) partitioning** — split by score range (e.g., 10 shards of 100 points each: 1–100, 101–200, …, 901–1000), with application code tracking which shard a given score currently lives in (a secondary cache mapping user→score helps avoid an extra MySQL lookup, and a user moving between score ranges must be explicitly migrated between shards). **Top 10 is trivially the top shard's sorted set.** A user's rank requires combining their local rank within their shard with the total player count in every higher shard — made tractable because Redis's `INFO keyspace` command returns a shard's key count in O(1). **This is the chapter's recommended approach.**
- **Hash partitioning (Redis Cluster)** — Redis Cluster shards via **hash slots** (16,384 total, assigned via `CRC16(key) % 16384`), not consistent hashing, which simplifies adding/removing nodes without redistributing all keys. But this breaks the ordering property that made sorted sets useful in the first place: **top-10 now requires a scatter-gather** — query every shard's local top 10, then merge/sort in the application — which gets slower as shard count grows (bounded by the slowest shard) and, worse, **provides no clean way to compute a user's global rank at all**, since rank information is now fragmented arbitrarily across shards with no relationship to score. This is why the chapter leans toward fixed partitioning: it preserves a tractable path to rank, hash partitioning does not.

**Alternative solution: NoSQL (DynamoDB).** For teams unfamiliar with Redis (or wanting a fully-managed store), a NoSQL database with the right properties — write-optimized, able to sort items within a partition by score — is a credible alternative; the chapter uses **DynamoDB** with a **global secondary index** (GSI, an alternate primary key over the same underlying data) as the worked example. The natural-seeming partition key `game_name#{year-month}` creates an immediate **hot partition** — the entire current month's leaderboard lands on one partition, since DynamoDB places items by partition key via consistent hashing. The fix is **write sharding**: append a partition number (`user_id % N`) to the partition key, spreading one logical month's data across N physical partitions — directly trading lower per-partition load for higher read complexity, since reading "this month's leaderboard" now means querying all N partitions and merging (the same scatter-gather trade-off as Redis Cluster hash partitioning). Choosing N is an empirical benchmarking question, not a formula — more partitions reduce per-partition load but increase scatter-gather fan-out cost.

**The honest limitation of any sharded design, and the practical fix: percentile instead of exact rank.** Neither sharding approach (Redis Cluster's hash slots, or DynamoDB's write-sharded partitions) gives a clean way to compute a user's *exact* global rank once data is sharded — fundamentally the same structural tension as [[Chapter 9 - S3-like Object Storage|Chapter 9]]'s "a sharding key good for one access pattern is bad for another." The chapter's pragmatic resolution: if score distributions are assumed roughly similar across shards, a periodic cron job can compute and cache percentile boundaries per shard (e.g., "90th percentile = score < 6500"), letting the system quickly answer "you're in the top 10–20%" — explicitly framed as often more useful to a real player than an exact, meaningless-at-scale number like "rank 1,200,001."

**Bonus topics:** **Tie-breaking** — a Redis hash mapping user ID → timestamp of their most recent winning score lets ties be broken by recency (earlier achiever ranks higher). A Redis hash also doubles as a **fast user-profile cache** (user_id → display info), avoiding a round-trip to MySQL on every leaderboard render. **Disaster recovery** — because every win is durably recorded in MySQL with a timestamp, a full Redis outage can be recovered by replaying every historical win through `ZINCRBY`, deterministically reconstructing the exact same leaderboard state offline.

## Core concepts

| Concept | What it is | Why it's here |
|---|---|---|
| Sorted set (`ZSET`) | Unique members, each with a score, auto-sorted | Redis's purpose-built leaderboard data type |
| Skip list | Multi-level "express lane" linked list | Gives sorted sets O(log n) insert/rank/search |
| `ZINCRBY` / `ZREVRANGE` / `ZREVRANK` | Score update / ranged fetch / rank lookup | The entire leaderboard API, in four ops |
| Server-side score authority | Client never sets its own score | Prevents man-in-the-middle score forgery |
| Why no message queue here | No stated multi-consumer requirement | Don't add infra the requirements don't call for |
| Fixed (range) partitioning | Shard by score range (1-100, 101-200, ...) | Preserves a tractable path to global rank |
| Hash partitioning (Redis Cluster hash slots) | 16,384 slots via `CRC16(key) % 16384` | Easy rebalancing, but breaks global rank/top-K |
| Scatter-gather | Query every shard, merge in application | Needed once sharded; slower, rank-unfriendly |
| Write sharding (DynamoDB) | Append `user_id % N` to the partition key | Fixes a hot-partition problem, adds read fan-out |
| Percentile ranking | Precomputed per-shard score-distribution cutoffs | Practical substitute for exact rank once sharded |
| Redis read replica failover | Promote replica on primary failure | Standard Redis HA pattern |
| MySQL as leaderboard source of truth | Records every win with timestamp | Enables full Redis-state reconstruction after an outage |

## Explain it simply (Feynman)
Imagine ranking a classroom of a million students by test score, re-ranked every time anyone retakes a test. If you keep everyone's scores in one plain list and re-sort the whole list from scratch every time someone asks "where do I rank?", that's incredibly slow once the list gets huge — exactly the relational-database problem. A skip list is like a library card catalog with "express" index cards: instead of flipping through every single card to find where a new score belongs, you jump through a few widely-spaced guide cards first to narrow down roughly where you are, then only search carefully within that narrow slice — turning a "check everyone" problem into a "check a handful of signposts" problem. Once you shard that classroom across ten separate buildings, though, you lose the easy "where do I rank among everyone" answer — now you can only cheaply say "where do I rank in my building," unless you're willing to ask every single building and combine the answers (which gets slow with more buildings). The honest fallback: tell the student "you're roughly in the top 20%" instead of pretending to know their exact rank among a million people.

## First-principles breakdown
**Why does the relational approach fail specifically at the *rank* query, when the write (increment score) is perfectly fine for an RDB at this scale?** A write (increment one row) is a local, O(1)-ish operation regardless of table size — it only ever touches the one row being updated. A rank query is fundamentally a **global** operation: by definition, a user's rank depends on comparing their score against every other row in the table, so naively it must be recomputed from the *entire* dataset on every request, with cost scaling with total row count, not with the size of the answer being returned. No index on `score` alone fixes this, because an index accelerates finding rows *matching* a condition, not counting how many rows exceed a given value cheaply — that still requires either a full scan or a specialized structure that tracks ordering as a first-class, incrementally-maintained property. A skip list is exactly that specialized structure: it keeps elements physically ordered at insert time, so a "how many elements are ranked above this one" query is answered by walking the skip list's own index levels (O(log n)) rather than recomputing a global comparison from scratch.

**Why does sharding — any kind of sharding — fundamentally break exact global rank, even when it doesn't break top-K or point lookups?** Rank is a property of the *entire* dataset's relative ordering, not of any single shard in isolation — a shard, by construction, only has visibility into its own subset of the data. Top-K (top 10) survives sharding reasonably well because you only need the few best-of-the-best, so scatter-gather over K items per shard is cheap regardless of total dataset size. But "this specific user's rank among everyone" requires knowing, for that one user, how many people across *every* shard rank above them — a quantity whose cost scales with the number of shards you must query and combine, not with any fixed small K. This is the same structural tension already seen in [[Chapter 9 - S3-like Object Storage|Chapter 9]]'s prefix-listing problem: sharding optimizes for operations that are naturally local (point lookups, small top-K), and any operation that's inherently global gets correspondingly more expensive or must be approximated (percentile) rather than computed exactly.

## Visual representation

### High-level design
![[Ch10-Fig2-HighLevelDesign.png]]

```mermaid
flowchart LR
    Client --> GameS[Game Service]
    GameS --> LeaderS[Leaderboard Service]
    LeaderS --> Store[(Leaderboard Store - Redis Sorted Set)]
    Client -->|fetch top 10 / own rank| LeaderS
```

### Skip list structure
![[Ch10-Fig9-SkipList.png]]

```mermaid
flowchart LR
    subgraph "Level 2 (express)"
        L2a((10)) --> L2b((45)) --> L2c((80))
    end
    subgraph "Level 1"
        L1a((10)) --> L1b((25)) --> L1c((45)) --> L1d((60)) --> L1e((80))
    end
    subgraph "Base list (sorted)"
        B1((10)) --> B2((18)) --> B3((25)) --> B4((33)) --> B5((45)) --> B6((52)) --> B7((60)) --> B8((70)) --> B9((80))
    end
```

### Fixed (range) partitioning
![[Ch10-Fig18-FixedPartition.png]]

```mermaid
flowchart LR
    S1["Shard 1: scores 1-100"]
    S2["Shard 2: scores 101-200"]
    S9["Shard 9: scores 801-900"]
    S10["Shard 10: scores 901-1000 (top players, used for top-10 query)"]
```

### Hash partitioning (Redis Cluster hash slots)
![[Ch10-Fig19-HashPartition.png]]

```mermaid
flowchart LR
    Key[key] --> Hash["CRC16(key) % 16384"]
    Hash --> N1["Node 1: slots 0-5500"]
    Hash --> N2["Node 2: slots 5501-11000"]
    Hash --> N3["Node 3: slots 11001-16383"]
```

### DynamoDB: denormalized leaderboard table vs. partition+sort key design
![[Ch10-Fig22-DenormalizedTable.png]]

![[Ch10-Fig23-PartitionSortKey.png]]

```mermaid
flowchart TB
    PK["Partition key: game_name#{year-month}#p{partition_number}"] --> SK["Sort key: score"]
    SK --> Note["Locally sorted within each partition -- scatter-gather needed across partitions for global top-K"]
```

## Worked example
Trace the fixed-partitioning scaling scenario at 500M DAU:
1. 10 shards cover score ranges `[1,100], [101,200], ..., [901,1000]`, each a separate Redis sorted set.
2. A player with score 150 wins a match, bringing their score to 151 — still within shard 2's `[101,200]` range, so a simple `ZINCRBY` on shard 2 suffices.
3. A different player with score 199 wins, reaching 201 — now outside shard 2's range. The secondary user→score cache detects this boundary crossing; the application removes them from shard 2 and inserts them (via `ZADD`) into shard 3 (`[201,300]`), updating the secondary cache.
4. A client requests the top 10: the application queries shard 10 (`[901,1000]`) directly via `ZREVRANGE ... WITHSCORES` — no scatter-gather needed, since by construction the highest-scoring shard always holds the global top performers.
5. A client requests a specific user's rank. The application computes their **local rank** within their own shard (`ZREVRANK`), then adds the **total player count of every higher-numbered shard** (each retrieved in O(1) via `INFO keyspace`) to get the global rank.
6. If this system had instead used hash partitioning (Redis Cluster) or DynamoDB's write-sharding, step 4 would require querying every shard's top 10 and merging in the application (scatter-gather, slower and harder to bound), and step 5 would have no clean exact answer at all — only a precomputed percentile estimate.

## Real-world implementation guide
- Real production gaming leaderboards (e.g., Riot Games, mobile game studios) commonly use exactly this Redis sorted-set pattern at the core, often layering a CDN or edge cache in front of the (rarely-changing) top-10 result specifically, since that single read is disproportionately hot compared to any individual user's own-rank lookup.
- The serverless (API Gateway + Lambda) variant described here is a reasonable real default for a new game studio without existing infrastructure — AWS ElastiCache for Redis plus Lambda is a documented, commonly deployed combination (cited directly in the chapter's reference material).
- A real implementation handling the tie-breaking bonus requirement would likely use a Redis sorted set's own score field cleverly — e.g., encoding `score * LARGE_CONSTANT - timestamp` as a single composite sort value — rather than maintaining a separate hash lookup, to keep tie-breaking a property of the sort order itself rather than a secondary lookup.

## What the source doesn't tell you (community research)
- **Redis Cluster's hash slot design** (16,384 fixed slots, not consistent hashing) is a deliberate simplification versus the consistent-hashing schemes used elsewhere in this book ([[Chapter 1 - Proximity Service|Chapter 1]], [[Chapter 9 - S3-like Object Storage|Chapter 9]]) — it trades some flexibility for much simpler slot-migration bookkeeping, and is worth understanding as a genuinely different sharding philosophy, not just "consistent hashing under another name."
- **Leaderboard design at real scale (e.g., mobile battle-royale games)** often adds a "seasonal decay" or "soft reset" mechanic the chapter doesn't cover, which interacts non-trivially with the monthly-leaderboard-reset model described here.
- **DynamoDB's adaptive capacity** feature (automatic hot-partition mitigation) has evolved since this book's writing and reduces, though doesn't eliminate, the need for manual write sharding in some cases — worth checking current AWS documentation before assuming write sharding is always required.

## Deeper commentary
This chapter's real lesson is about **matching a data structure's maintained invariants to the query that actually matters**. A relational database maintains strong consistency and flexible query support, but maintains *no* standing notion of "global rank" — every rank query recomputes that property from scratch. A sorted set maintains sort order as an ongoing structural invariant, continuously, at the cost of flexibility (you can't easily run arbitrary ad-hoc queries against it the way you can against SQL). The lesson generalizes well beyond leaderboards: whenever a system's hardest, most frequent query depends on a property that isn't naturally maintained by whatever generic datastore you reach for first, it's worth asking whether a specialized structure already exists that keeps that exact property as an invariant — rather than paying to recompute it from scratch on every read.

## In your own words
*(Use this space to restate, in your own words, why exact global rank survives fixed partitioning but not hash partitioning, and why percentile is the practical fallback once you can't avoid hash-style sharding.)*

## Practical takeaways
- [ ] When a system's core query is "global rank" or "global ordering," default to a structure that maintains ordering as an invariant (sorted set, skip list) rather than a general-purpose database that must recompute it per-query.
- [ ] Don't add infrastructure (message queues, extra services) the stated requirements don't call for — justify each component against an actual requirement, as this chapter explicitly does for the game-service-to-leaderboard-service queue decision.
- [ ] When sharding breaks an exact global computation (rank, total count), consider whether an approximate, precomputed answer (percentile) is actually good enough for the real use case before engineering a more complex exact solution.
- [ ] Prefer range/fixed partitioning over hash partitioning specifically when the query pattern needs ordering-aware operations (top-K, rank) to remain cheap after sharding.
- [ ] Keep a durable, replayable source of truth (here, timestamped MySQL win records) behind any fast-but-less-durable cache/store (Redis), so the cache can always be rebuilt deterministically after a failure.

## Questions / things to decide for your own vault
- Still-open across the book: build a runnable `Examples/` artifact — this chapter's natural candidate is a small skip-list implementation with a visualization of search-path length at different index levels, since the mechanism is concrete and compact enough to demo directly.
- Worth a dedicated note comparing this chapter's "sharding breaks exact global rank → use percentile" resolution against Chapter 9's "sharding breaks prefix listing → use a second denormalized table" resolution, as two different responses to the same underlying sharding tension (approximate the answer vs. pay for a second physical copy)?

## Practice
- [[Chapter 10 - Exercises]] / [[Chapter 10 - Exercises - Answers]]
- [[Chapter 10 - Quiz]] / [[Chapter 10 - Quiz - Answers]]
- [[Chapter 10 - First-Principles Assignments]] / [[Chapter 10 - First-Principles Assignments - Answers]]

## Video
- (Search: "Redis sorted sets leaderboard" / "skip list data structure explained" for supplementary walkthroughs — none embedded here.)

## Sources
See [[System Design Interview Volume 2 - Links]] for all external links collected across chapters.

## Footnotes
Book's own numbered references for this chapter (as printed in the chapter's endnotes), mapped where identifiable:
1. Man-in-the-middle attack
2. Redis sorted set source code (`t_zset.c`)
3. Skip list visualization source
4–7. Real-world Redis leaderboard build walkthroughs (Medium, AWS, RedisLabs)
8. AWS Lambda
9–10. Google Cloud Functions, Azure Functions
11. Redis `INFO` command
12–13. Redis Cluster hash slots, CRC16
14. AWS ElastiCache node sizing guide
15. Redis-benchmark
16–17. DynamoDB, DynamoDB global secondary indexes

*(Exact citation text/URLs preserved in [[System Design Interview Volume 2 - Links]] rather than duplicated here.)*

## Claude's pick
The "percentile instead of exact rank" resolution is the standout practical insight — it's a rare, explicit instance of the book admitting a hard technical problem (exact rank under sharding) doesn't need a hard technical solution, because the actual user-facing requirement (roughly, "how am I doing?") doesn't need the precision the naive version of the problem implies.

## Related
- [[Chapter 9 - S3-like Object Storage]] — the same "sharding breaks one specific global query" tension, resolved differently (a second denormalized table vs. an approximate percentile answer).
- [[Chapter 7 - Hotel Reservation System]] — the chapter that establishes relational databases as the default choice; this chapter shows the specific query shape (global rank) where that default breaks down.
- [[System Design Interview Volume 2 - Cheat Sheet]]
