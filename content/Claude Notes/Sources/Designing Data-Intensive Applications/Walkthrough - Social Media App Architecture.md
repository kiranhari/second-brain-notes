---
title: "Walkthrough - Social Media App Architecture"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
tags: [book-notes, walkthrough, system-design, beginner-friendly, ddia]
status: complete
---

# Step-by-Step Walkthrough: Designing a Social Media App

> [!summary] Why this note exists
> Reading 14 chapters one by one can feel like collecting car parts without ever seeing the car. This note traces **one real system**—a social media app where users post updates, follow friends, scroll a home feed, and search—from start to finish, showing *exactly* where each DDIA chapter lives in practice.

## The Big Picture

```mermaid
flowchart LR
    U[Mobile / Web Client] -->|1. HTTPS + JSON/GraphQL| API[Stateless API Servers]
    API -->|2. Write Post\nOLTP| DB[(Primary DB\nSingle-Leader + Sharded)]
    API -->|3. Read Feed\nFast Lookup| Cache[(Feed Cache\nRedis / Materialized View)]
    DB -->|4. CDC Stream| Kafka[(Log-Based Broker\nKafka)]
    Kafka -->|5a. Fan-out to Followers| Worker[Feed Workers]
    Worker --> Cache
    Kafka -->|5b. Index Text & Embeddings| Search[(Search & Vector Index)]
    Kafka -->|5c. Archive & Aggregates| OLAP[(Data Warehouse / Lake)]
```

---

## Step 1: A User Taps "Post" (Write Path)

### 1.1 Request enters via API & Schema Encoding (Ch. 1, 5)
- The mobile app sends a `POST /posts` request over HTTPS (JSON or GraphQL) to a **stateless** backend server.
- Internally, microservices talk to each other using **Protocol Buffers (gRPC)** so schemas are compact and **backward/forward compatible** when one service deploys before another ([[Chapter 5 - Encoding and Evolution]]).
- To prevent duplicate posts if the user's Wi-Fi drops and the phone retries, the client attaches a unique **idempotency key** (`request_id`) generated when the user tapped Post ([[Chapter 13 - A Philosophy of Streaming Systems]]).

### 1.2 Storing the Post Safely (Ch. 1, 3, 4, 8)
- **Workload type:** This is classic **OLTP**—one small, fast point write ([[Chapter 1 - Trade-Offs in Data Systems Architecture]]).
- **Data model:** Posts and user profiles fit naturally in a **relational (SQL)** or **document** database, while the "who follows whom" network is conceptually a **graph** ([[Chapter 3 - Data Models and Query Languages]]).
- **On disk:** A **B-tree** (e.g., PostgreSQL) gives predictable reads, while an **LSM-tree** (e.g., Cassandra/RocksDB) absorbs massive write bursts sequentially ([[Chapter 4 - Storage and Retrieval]]).
- **Transactions:** Deducting a post quota or inserting the post + idempotency key + an `outbox` row happens inside one **ACID transaction** so you never get half-written state ([[Chapter 8 - Transactions]]).

---

## Step 2: Keeping Everything Else in Sync Without Fragile Dual Writes (Ch. 12, 13)

If the API server tried to write to PostgreSQL *and* Redis *and* Elasticsearch directly in code, a crash or network hiccup between calls would leave them permanently out of sync (**dual-write race**).

Instead:
1. PostgreSQL is the single **System of Record** (source of truth).
2. **Change Data Capture (CDC)** reads PostgreSQL's own write log and publishes a `PostCreated` event to **Kafka** ([[Chapter 12 - Stream Processing]]).
3. Redis (feed cache), Elasticsearch (search), and the Data Warehouse (analytics) are **derived data**—if any of them breaks, you can rebuild it from the system of record and the log ([[Chapter 1 - Trade-Offs in Data Systems Architecture]], [[Chapter 13 - A Philosophy of Streaming Systems]]).

---

## Step 3: Building the Home Feed — Fan-Out vs. Read-Time Merge (Ch. 2, 6, 7)

When Alice opens her home feed, she wants to see posts from everyone she follows in under ~200 ms (**p95/p99 latency**, not just average! — [[Chapter 2 - Defining Nonfunctional Requirements]]).

- **Naive approach (read-time query):** Query all posts by the 500 people Alice follows and sort by time. Too slow under heavy load (**tail latency amplification** if one shard is slow).
- **Precomputed approach (fan-out on write):** When Bob posts, a Kafka worker pushes Bob's `post_id` into the cached timeline (**materialized view**) of each of Bob's followers. Reading Alice's feed becomes a single fast lookup!
- **The celebrity "hot key" problem (Ch. 2, 7):** If a celebrity has 50 million followers, pushing one post into 50 million caches creates a massive spike (**hot shard**). Real systems use a **hybrid**: fan-out on write for normal users, and merge celebrity posts at read time ([[Chapter 2 - Defining Nonfunctional Requirements]], [[Chapter 7 - Sharding]]).

### Making sure users see their own posts immediately (Ch. 6)
- The database uses **single-leader replication** (1 leader takes writes, followers serve reads).
- If Bob posts to the leader and immediately refreshes his profile from a lagging follower, his post seems to vanish! You prevent this with **read-your-writes consistency**—for example, routing Bob's own reads to the leader for a few seconds after he writes ([[Chapter 6 - Replication]]).

---

## Step 4: Scaling Past One Machine Safely (Ch. 7, 9, 10)

Once the app outgrows one database server:
1. **Sharding (Ch. 7):** Split data across servers by `user_id` using **hash sharding with a fixed number of shards** (never raw `hash(key) % N`, which forces ~75%+ of keys to move when you add servers).
2. **Distributed Failures (Ch. 9):** Background feed workers use **leases + fencing tokens** so if a worker freezes in a garbage-collection pause (becoming a **zombie**), it cannot overwrite newer feed state when it wakes up ([[Chapter 9 - The Trouble with Distributed Systems]]).
3. **Consensus (Ch. 10):** A consensus-backed service (**etcd / ZooKeeper**) handles leader election and shard ownership—never wall-clock (`NTP`) timestamps, which can jump backward ([[Chapter 10 - Consistency and Consensus]]).

---

## Step 5: Search, Recommendations, Analytics & Ethics (Ch. 4, 11, 14)

- **Keyword & Semantic Search (Ch. 4):** Kafka feeds an **inverted index** for exact words (`"coffee"`) and a **vector index (HNSW)** for semantic similarity (`"morning espresso"`).
- **Weekly Trends & ML Training (Ch. 1, 11):** Kafka archives raw events into an **object store (S3)** as Parquet files (**data lake**), where **batch/dataflow jobs (Spark/DuckDB)** compute weekly trends safely with **human fault tolerance** ([[Chapter 11 - Batch Processing]]).
- **Doing the Right Thing (Ch. 14):** Engagement-ranking models can create **feedback loops** (amplifying outrage) or become an **algorithmic prison** (auto-banning accounts with no appeal). Keep raw IP/location logs on a strict **TTL (data minimization)** and give users a human appeal path ([[Chapter 14 - Doing the Right Thing]]).

---

## Self-Check Questions (Use After Studying)

1. Why do we use **CDC + Kafka** instead of having the API server write to Postgres, Redis, and Elasticsearch directly? *(Hint: Ch. 12 & 13)*
2. Why does a celebrity with 50M followers break pure fan-out-on-write, and how do Ch. 2 and Ch. 7 solve it?
3. What happens if a user posts and immediately reloads from a follower replica? Which Ch. 6 guarantee fixes this?

## Related
- Hub: [[Designing Data-Intensive Applications - MOC]]
- Foundations: [[00 - Amateur's Foundation & Mental Models]]
- Decision Guide: [[Where Does This Go - Quick Reference]]
- Study Plan: [[Designing Data-Intensive Applications - Study Plan]]
