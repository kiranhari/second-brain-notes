---
title: "Chapter 6 - Aggregate Ad Click Events"
source: "System Design Interview, Volume 2"
author: "Alex Xu, Sahn Lam"
chapter: 6
tags: [system-design, sources/system-design-interview-vol2, chapter/6, streaming, kafka, mapreduce]
status: complete
---

> [!cite] Source
> Alex Xu & Sahn Lam, *System Design Interview: An Insider's Guide, Volume 2*, Chapter 6: "Design Ad Click Event Aggregation," pages 217–256.

## One-line takeaway
Design a system that counts how many times each ad gets clicked over time, in near real time and exactly once, by streaming raw click events through Kafka into a MapReduce-style aggregation pipeline (Map → Aggregate → Reduce) that writes rolled-up counts into Cassandra, using watermarks to handle late data and a full distributed transaction to make the count exact.

## Why this matters
This chapter is the clearest "exactly-once streaming aggregation" problem in the book. It is the direct real-world shape of billing-sensitive analytics: ad networks bill advertisers by the click or impression, so an off-by-a-few-percent counter is a real financial error, not a cosmetic one. The same architecture (Kafka → stream processor → OLAP store, with watermarks and windows) powers ad tech, fraud detection, usage metering, and real-time dashboards everywhere. It also directly extends [[Chapter 4 - Distributed Message Queue|Chapter 4]]'s Kafka internals and sits next to [[Chapter 5 - Metrics Monitoring and Alerting System|Chapter 5]]'s time-series ingestion — this chapter is "Chapter 5, but the correctness bar is exact billing-grade counts instead of approximate monitoring."

## Direct quotes
> "To avoid losing money, we need the counting to be precise. As you will see later in the deep dive section, this is a non-trivial problem to solve in a distributed setting."

> "RTB stands for real-time bidding programmatic method... the whole process usually completes within 100 ms."

> "The reason behind this is that if we only store the aggregated data and discover a bug in the aggregation logic later, there is no way to re-calculate the data because the raw data is lost forever."

> "Lambda architecture has two major drawbacks: it requires separate systems to run on both batch and streaming pipelines... [and] the business logic needs to be implemented twice."

## The chapter in full

### Background: real-time bidding (RTB)
Online advertising runs through **real-time bidding**: when a user loads a page, an ad exchange auctions the ad slot to advertisers in roughly 100 ms, the winning ad is shown, and every click on that ad becomes an event the system must count. Advertisers pay per click (or per impression), so click counts drive billing directly.

### Step 1 — Requirements

**Functional:**
- Aggregate the number of clicks for an `ad_id` within a configurable time range `M` minutes.
- Return the top 100 most-clicked ads every minute.
- Support filtering aggregated results by `ip`, `user_id`, and `country` (so advertisers can slice by geography/audience).

**Input log line (one per click):**
```
ad_id, click_timestamp, user_id, ip, country
```

**Non-functional:**
- Correctness is critical: billing depends on it — exact counts, not approximate.
- Must tolerate late-arriving and duplicate events gracefully (mobile clients, retries, network delay).
- Must stay available during partial system outages (a node down does not stop click counting).
- End-to-end latency of a few minutes is acceptable (this is not a sub-second dashboard requirement).

**Back-of-the-envelope:**
- 1 billion ad clicks/day → ~10,000 QPS average, ~50,000 QPS at peak (5x).
- Each click event is roughly 0.1 KB → ~100 GB/day of raw data, ~3 TB/month.

### Step 2 — High-level design

**Two read APIs** the aggregation service must answer:
1. `GET /ad/{ad_id}/aggregated_count?from=&to=` — total clicks for one ad in a window.
2. `GET /ad/topAds?count=100&window=1m` — most-clicked ads in the last window.

**Store both raw data and aggregated data.** It's tempting to discard raw events once they're counted, but if a bug is later found in the aggregation logic, raw data is the only way to recompute correct history — aggregated-only storage makes a bug unrecoverable. Raw data also enables ad-hoc queries the aggregation pipeline wasn't built for.

**Database choice: Cassandra for both.** Cassandra is chosen because: it's optimized for write-heavy workloads (clicks are an enormous write stream), it supports flexible schemas for evolving query patterns, and it scales horizontally via consistent hashing. An explicit alternative is also presented: store raw data in **S3 as columnar files (ORC/Parquet/Avro)** instead, which is cheaper at this scale and works well if raw data is mainly used for occasional batch reprocessing rather than ad-hoc point lookups.

**End-to-end data flow (async via two Kafka queues):**
```
Ad Click Events → Kafka (raw queue) → Log Watcher
→ Aggregation Service (Map → Aggregate → Reduce)
→ Kafka (second queue) → Database Writer → Cassandra
→ Query/Aggregation API
```
The **log watcher** reads raw click events off Kafka and republishes them for the aggregation service to consume — this decoupling lets the aggregation service scale independently and tolerate backpressure.

**Why a second Kafka queue between the aggregation service and the database writer?** This is the detail every other "just stream into a DB" design misses: without that second queue, achieving end-to-end exactly-once semantics is fundamentally harder, because the aggregation service's internal state and the database write aren't in the same transaction boundary. Routing the aggregated result back through Kafka lets the system commit the Kafka offset and the database write together as part of one coordinated step (expanded fully in the deep dive).

**The MapReduce-style aggregation service** is the heart of the design, built from three node types arranged as a DAG:
- **Map nodes** — read raw events and transform/filter them (e.g., extract the `ad_id` and a time bucket, or key on `ad_id,ip,country` for the filtered-count use case).
- **Aggregate nodes** — hold the actual rolling counters in memory, incrementing per key as events stream through.
- **Reduce nodes** — combine the aggregate nodes' partial outputs into the final result (e.g., sum per-ad partial counts into one true per-ad total, or merge per-node top-100 lists into one global top-100).

**Use case walkthroughs:**
- *Aggregate click counts for an ad over M minutes*: Map keys events by `(ad_id, time_bucket)`; Aggregate nodes increment per-key counters; Reduce merges counters sharing the same key across nodes.
- *Top 100 most-clicked ads per minute*: each Aggregate node keeps its own local top-N (e.g., via a min-heap) to avoid tracking every ad's exact count everywhere; Reduce nodes merge the per-node top-N lists into the global top 100 — this avoids a global counter becoming the bottleneck.
- *Filter by ip/user_id/country*: solved with a **star schema** — click facts in a central fact table joined against small filter dimension tables (ip, user, country), so filtering is a cheap join on low-cardinality dimensions rather than scanning the entire raw event stream per query.

### Step 3 — Deep dive

**Streaming vs. batching.** The chapter lays out a comparison: batch processing is simpler and has strong consistency per batch, but has high latency (hours) and poor support for real-time use cases; stream processing has low latency (seconds to minutes) and fits this chapter's "few minutes" SLA, at the cost of more complex correctness guarantees (exactly-once, late data, ordering). Given the non-functional requirement of a few minutes' latency, **streaming** is the right default here — unlike some systems where batch is acceptable, ad billing wants to settle reasonably fast.

**Lambda vs. Kappa architecture.** *Lambda* runs a batch layer and a speed (streaming) layer in parallel and merges their outputs — the batch layer is the source of truth for historical correctness, the speed layer gives low-latency approximate results that get corrected later. Its major drawback: **the same business logic must be implemented twice** (once in the batch framework, once in the streaming framework), which is a real engineering and maintenance tax, plus running two parallel systems. *Kappa* uses a single stream-processing pipeline for both real-time and reprocessing — to recompute history, you simply replay the event log (Kafka retains raw events) through the same pipeline from an earlier offset. **This design adopts Kappa**: one codebase, replay-based reprocessing, because the correctness fix for a discovered bug is "replay from Kafka with the fixed code," which only works because raw data was kept (tying back to Step 2's "store both raw and aggregated" decision).

**Event-time vs. processing-time, and watermarks.** *Event time* is when the click actually happened (in the client's clock); *processing time* is when the server receives/processes it. They diverge because of network delay, client buffering, retries, and clock skew. Using processing time is simpler but produces wrong-bucket counts whenever an event arrives late (it gets counted in the bucket it arrived in, not the bucket it happened in) — unacceptable for billing accuracy. Using event time is correct but raises the question "how long do we wait before closing a time window, since a late event might still show up?" The answer is the **watermark** technique: a watermark is a threshold ("we will not accept events older than event-time T once we've seen a signal that T has passed"); once the watermark passes a window's end, the window closes and emits its result, and anything arriving after that is either dropped or routed to a separate late-data correction path. This is the standard trade: a bigger watermark delay catches more late events but adds more end-to-end latency.

**Tumbling vs. sliding windows.** A *tumbling* window is fixed-size and non-overlapping (e.g., every distinct 1-minute bucket) — simple, and what "top 100 ads per minute" naturally wants. A *sliding* window is fixed-size but advances continuously / overlaps (e.g., "clicks in the last 5 minutes, recomputed every 10 seconds") — better suited to a continuously-moving "last M minutes" query, at the cost of more compute since each event can belong to multiple overlapping windows.

**Delivery semantics — why exactly-once over at-least-once.** At-least-once risks double-counting duplicates (a retried message gets counted twice, inflating billed clicks — money the advertiser is wrongly charged). At-most-once risks undercounting (a lost message is a lost click, undercharging and an incorrect business record). Because billing accuracy is explicitly the driving non-functional requirement, the chapter argues for **exactly-once**, even though it is the most expensive guarantee to implement correctly.

**The offset/duplication problem — walked through as four progressively-fixed iterations** (this is the chapter's signature deep-dive):
1. *Naive*: consumer processes a batch, then commits its Kafka offset. If the consumer crashes **after** processing but **before** committing the offset, on restart it re-reads and re-processes the same batch → duplicate counts.
2. *External offset storage (HDFS/S3)*: store the offset externally after each batch instead of relying on Kafka's own offset commit. Doesn't fully solve it — the processing and the offset write are still two separate, non-atomic steps, so a crash between them still duplicates.
3. *Save offset after ack*: only persist the offset after the downstream database confirms the write succeeded. Closer, but a crash between "database acked" and "offset saved" still reprocesses that batch, because the write already happened once and would happen again.
4. *Full distributed transaction*: wrap "process the batch," "write the aggregated result," and "commit the offset" into a single atomic transaction (e.g., via Kafka's own transactional producer/consumer API, or a two-phase-commit-style coordination across the aggregation service and the database writer). This is the actual, correct exactly-once mechanism — and it's precisely why Step 2 routes the aggregated output back through a **second Kafka topic**: the transaction can span "commit read offset on queue 1" and "commit write + offset on queue 2" as one unit, which would not be possible if the aggregation service wrote straight to Cassandra outside of Kafka's transactional guarantees.

**Scaling the message queue.** Use `ad_id` as the Kafka partition key so all events for one ad land on the same partition (needed for correct, ordered per-ad aggregation) — but this concentrates popular ads' events into fewer partitions. Pre-allocate extra partitions for anticipated growth (repartitioning Kafka later is disruptive). Topics can also be physically sharded by geography or business type to keep individual topics manageable.

**Scaling the aggregation service.** Two options: multi-threading within a single process (JVM-style thread pools reading partitions in parallel), vs. deploying across a cluster manager like **YARN** ("multi-processing" at cluster scale). The chapter recommends YARN-style multi-process deployment in practice, since it scales beyond a single machine's thread/CPU ceiling and integrates with the rest of a typical big-data stack (same cluster manager that might run Hadoop/Spark jobs elsewhere).

**Scaling the database.** Cassandra's **virtual nodes** (each physical node owns many small, non-contiguous token ranges rather than one contiguous range) give it near-automatic rebalancing when nodes are added or removed — directly reusing the consistent-hashing idea introduced for collector assignment in [[Chapter 5 - Metrics Monitoring and Alerting System|Chapter 5]], but applied at the storage layer instead of the ingestion layer.

**The hotspot problem.** A small number of unusually popular ads can overload the specific aggregation node(s) handling their partition, since load is keyed by `ad_id`. The pragmatic fix proposed is to **dynamically allocate more aggregation nodes** to absorb the spike. The chapter name-drops two more advanced published techniques without fully deriving them — **Global-Local Aggregation** (pre-aggregate locally per node before a final global merge, reducing the volume that must flow to any single hot path) and **Split Distinct Aggregation** (split a hot key's work across multiple parallel sub-aggregators and recombine) — both aimed at the same root cause: a single logical key shouldn't force all its traffic through one physical worker.

**Fault tolerance.** Aggregation nodes keep counts **in memory** for speed, which means a crashed node loses its in-flight state. Recovery: periodically **snapshot** in-memory state to persistent storage; on failure, a replacement node restores the latest snapshot and then **replays Kafka events** from the snapshot's offset forward to catch up — this is only possible because Kafka retains the raw event log (same Kappa-architecture property used for reprocessing bugs).

**Data monitoring and reconciliation.** Monitor latency, Kafka consumer lag (records-lag), and system resource usage as the main health signals for a streaming pipeline. For correctness, run an **end-of-day batch reconciliation job** that recomputes counts from raw data and compares them against what the real-time pipeline produced — because, unlike banking (which has an external ledger/bank statement to reconcile against), ad click counting has **no independent external source of truth**, so the batch recomputation from the same raw log is the only reconciliation anchor available.

**Alternative design: OLAP-engine-based pipeline.** Instead of hand-building the MapReduce aggregation service, route raw click events into **Hive** for large-scale batch SQL analytics and/or a real-time OLAP engine (**ElasticSearch**, **ClickHouse**, or **Druid**) that natively supports fast group-by/aggregation queries. This trades "build and own a custom streaming aggregation pipeline" for "operate an off-the-shelf analytical datastore" — less custom code and correctness logic to get right, at the cost of depending on that engine's own scaling/consistency model and losing some control over exactly-once semantics (most OLAP engines target "good enough" freshness, not billing-grade exactness, without extra work).

### Core concepts

| Concept | What it is | Why it's here |
|---|---|---|
| Real-time bidding (RTB) | ~100ms ad-slot auction on page load | Source of the click events being aggregated |
| Raw + aggregated storage | Keep both, never raw-only-then-discard | Enables bug-fix reprocessing; ties to Kappa |
| Map / Aggregate / Reduce nodes | Three-stage DAG: transform → count → merge | The aggregation service's internal architecture |
| Star schema | Fact table + small dimension tables | Cheap filtering by ip/user/country |
| Lambda architecture | Parallel batch + speed layers | Rejected: duplicate business logic |
| Kappa architecture | Single stream pipeline, replay for reprocessing | Adopted: one codebase, Kafka replay |
| Event time vs. processing time | When it happened vs. when it was seen | Processing time alone miscounts late events |
| Watermark | Threshold past which a window closes | Resolves "how long do we wait for late data" |
| Tumbling window | Fixed, non-overlapping | Natural fit for "per minute" aggregates |
| Sliding window | Fixed size, continuously advancing | Fits "last M minutes, updated often" |
| Exactly-once via distributed transaction | Atomic read-offset + write + write-offset | The only semantics billing can tolerate |
| Second Kafka queue | Routes aggregator output back through Kafka | Makes the exactly-once transaction possible |
| Cassandra virtual nodes | Many small token ranges per physical node | Near-automatic storage rebalancing |
| Hotspot mitigation | Dynamic node allocation; Global-Local/Split Distinct Aggregation | Popular ads overload one partition's worker |
| Reconciliation | End-of-day batch recompute vs. real-time output | No external ledger exists for click counts |

## Explain it simply (Feynman)
Imagine a scoreboard operator at a stadium counting how many times each team scored. Fans shout "goal!" from all over the stadium (the click events), and shouts can arrive late, get shouted twice by mistake, or get lost in the noise. The operator's job: keep one true, exact tally per team, update the big board every minute, and never double-count or miss a goal, because the league pays prize money based on this board (billing). To do that honestly, the operator can't just trust "whatever I've heard so far at the moment someone asks" (processing time) — they need to know *when the goal actually happened* (event time) and wait a reasonable grace period before locking in each minute's tally (the watermark), while writing every shout down on a permanent notepad (raw data in Kafka) so if they ever realize their math was wrong, they can re-read the notepad and recount instead of the score being lost forever (Kappa replay).

## First-principles breakdown
**Why can't "count as you go" alone guarantee exactly-once?** Because "receive an event," "update a counter," and "mark this event as handled" are three separate physical operations happening on different machines (Kafka broker, aggregation node, database). Any individual operation can fail independently, and a crash between any two of them creates either a gap (event never counted) or a duplicate (event counted again on retry). The only way to make three independent operations behave as if they were one is to **wrap them in a single atomic transaction** — which is exactly why the "offset problem" walkthrough escalates through four iterations before landing on a distributed transaction: each earlier fix narrows the crash window but can't close it, because it's still treating "process" and "commit" as two separate steps rather than one atomic unit.

**Why does exactly-once require a *second* Kafka topic, not just careful code in one service?** Because a transaction needs a single coordinator that can see both ends of the operation. If the aggregation service wrote straight to Cassandra, the transaction would have to span two completely different systems with different consistency models (Kafka's offset log and Cassandra's write path) — there's no single technology underneath both that can make that atomic. By routing the aggregated result back through Kafka first, both the "commit the input offset" and "commit the output write" become operations *within Kafka's own transactional machinery*, which is designed to make exactly that kind of multi-step commit atomic. The database write becomes a separate, idempotent, retry-safe step downstream of a point that is already guaranteed exactly-once.

## Visual representation

### High-level design
![[Ch6-Fig3-HighLevelDesign.png]]

```mermaid
flowchart LR
    A[Ad Click Events] --> K1[(Kafka: raw events)]
    K1 --> LW[Log Watcher]
    LW --> AS[Aggregation Service]
    AS --> K2[(Kafka: aggregated results)]
    K2 --> DW[Database Writer]
    DW --> C[(Cassandra)]
    C --> API[Aggregation API]
```

### Aggregation service DAG (Map → Aggregate → Reduce)
![[Ch6-Fig5-AggregationService.png]]

```mermaid
flowchart LR
    subgraph Map Nodes
        M1[Map]
        M2[Map]
    end
    subgraph Aggregate Nodes
        A1[Aggregate: counters per key]
        A2[Aggregate: counters per key]
    end
    subgraph Reduce Nodes
        R1[Reduce: merge partials]
    end
    M1 --> A1 --> R1
    M2 --> A2 --> R1
```

### Lambda vs. Kappa architecture
![[Ch6-Fig10-LambdaKappa.png]]

```mermaid
flowchart TB
    subgraph Lambda
        direction LR
        RawL[Raw Data] --> Batch[Batch Layer]
        RawL --> Speed[Speed Layer]
        Batch --> MergeL[Merged View]
        Speed --> MergeL
    end
    subgraph Kappa
        direction LR
        RawK[Raw Data / Kafka log] --> Stream[Single Stream Pipeline]
        Stream --> View[Result View]
        Stream -. replay on bug fix .-> Stream
    end
```

### Watermark mechanics for late events
![[Ch6-Fig14-Watermark.png]]

```mermaid
flowchart LR
    E1[Event, t=10:01] --> W[Window 10:00-10:01]
    E2[Event, t=10:00:59, arrives late] -.->|"within watermark delay"| W
    E3[Event, t=10:00:10, arrives very late] -.->|"past watermark, dropped/side-output"| X[Late-data path]
```

### Exactly-once: save offset after the write is acknowledged
![[Ch6-Fig19-SaveOffsetAfterAck.png]]

```mermaid
sequenceDiagram
    participant K as Kafka (input)
    participant AS as Aggregation Service
    participant DB as Database
    AS->>K: read batch
    AS->>AS: process / aggregate
    AS->>DB: write aggregated result
    DB-->>AS: ack
    AS->>K: commit offset (only after ack)
    Note over AS,K: Still has a crash gap between ack and offset commit -- fixed by wrapping all steps in one distributed transaction
```

### Final design
![[Ch6-Fig28-FinalDesign.png]]

## Worked example
Trace one ad click end to end under the final, exactly-once design:
1. A user clicks ad `A123` at `event_time = 10:04:58`. The click producer publishes `{ad_id: A123, click_timestamp: 10:04:58, user_id, ip, country}` to the raw Kafka topic.
2. The log watcher picks it up and republishes it for the aggregation service.
3. A Map node keys it as `(A123, bucket=10:04)` (tumbling 1-minute bucket, by event time).
4. The Aggregate node holding that key's partition increments its in-memory counter for `(A123, 10:04)`.
5. The window for bucket `10:04` doesn't close yet — the watermark hasn't passed `10:05` plus the configured grace period, so a second, duplicate-delivery retry of the same event (if Kafka redelivers it) would still land in the same, still-open window.
6. Once the watermark passes, the Reduce node merges all Aggregate nodes' partial counts for `(A123, 10:04)` into one final count and emits it.
7. That emission, the input offset commit, and the output Kafka write happen as one distributed transaction — so even if the aggregation node crashes right after emitting, on restart it either sees the whole transaction committed (safe to move on) or not committed at all (safe to redo), never a half-done state that would double-count.
8. The database writer consumes the finalized count from the second Kafka topic and upserts it into Cassandra, keyed by `(ad_id, time_bucket)`.
9. An advertiser's dashboard calls `GET /ad/A123/aggregated_count?from=10:00&to=10:05` and gets the exact, billing-accurate count.

## Real-world implementation guide
- **Kafka Streams / Apache Flink** are the production-grade equivalents of this chapter's hand-drawn Map/Aggregate/Reduce service — both ship built-in support for event-time windows, watermarks, and exactly-once semantics (Flink's checkpointing, Kafka Streams' transactional `exactly_once_v2` processing guarantee), so a real build would very likely use one of these instead of writing the DAG from scratch.
- For the star-schema filtering use case, a real implementation would likely materialize the dimension tables (ip/user/country) into a fast lookup store (Redis, or a small embedded cache per worker) rather than joining against a general-purpose database on every event.
- For reconciliation, store the daily batch-recomputed counts alongside the real-time counts in the same Cassandra schema (e.g., a `source` column: `realtime` vs `batch`) so discrepancies are queryable, not just logged.

## What the source doesn't tell you (community research)
- **Apache Flink's watermark model** is the de facto industry reference implementation of this chapter's watermark concept, including "idle source" handling and per-key watermarks — worth reading if implementing this for real, since the book's treatment is conceptual rather than an API-level spec.
- **Kafka's exactly-once semantics (EOS)**, introduced via idempotent producers and transactional APIs (KIP-98), is the concrete mechanism underlying the chapter's "full distributed transaction" fix — in practice this is `enable.idempotence=true` plus a transactional producer wrapping the consume-process-produce loop, not a bespoke two-phase-commit protocol built by hand.
- **ClickHouse and Druid**, named as the chapter's OLAP alternative, have both become extremely common in real ad-tech and analytics stacks specifically because they support fast time-bucketed aggregation queries directly over raw-ish event data, reducing the need for a hand-rolled aggregation service at all for many use cases that don't need billing-grade exactness.

## Deeper commentary
The chapter's real lesson generalizes well beyond ad clicks: **any time money changes hands based on a count, "approximately right" streaming systems that are fine for dashboards (Chapter 5's metrics system) stop being fine, and the cost of correctness shows up as architecture, not just code**. Compare directly with [[Chapter 5 - Metrics Monitoring and Alerting System|Chapter 5]]: that system was explicitly fine losing a data point here and there (monitoring doesn't need to be exact to be useful), and used push/pull with no watermark/exactly-once machinery at all. This chapter is the same conceptual pipeline shape with the correctness dial turned all the way up, and the entire extra complexity (second Kafka topic, distributed transactions, watermarks, Kappa over Lambda) is the direct, traceable cost of that one requirement change.

## In your own words
*(Use this space to restate the exactly-once offset problem, and the role of the second Kafka topic, in your own words before moving on.)*

## Practical takeaways
- [ ] Any "count things exactly" system over a stream needs an explicit answer to: what delivery semantics, what counts as late, and where does the raw data live for recomputation.
- [ ] Prefer Kappa over Lambda unless you have a hard reason to maintain two separate processing codebases.
- [ ] Exactly-once is not a single flag — it requires the write and the offset commit to be one atomic operation, usually via a messaging system's own transactional API.
- [ ] Always ask "is there an external source of truth to reconcile against?" — if not (as with ad clicks), build your own batch reconciliation job.

## Questions / things to decide for your own vault
- Would a runnable `Examples/` artifact simulating the four-iteration offset/exactly-once problem (naive → external offset → ack-then-commit → transactional) be worth building as a hands-on demo? (Raised in prior chapters too, still open — consider deciding this once, for the whole book, rather than per chapter.)
- Worth a dedicated note comparing this chapter's Kappa pipeline against Chapter 5's push/pull metrics pipeline side by side?

## Practice
- [[Chapter 6 - Exercises]] / [[Chapter 6 - Exercises - Answers]]
- [[Chapter 6 - Quiz]] / [[Chapter 6 - Quiz - Answers]]
- [[Chapter 6 - First-Principles Assignments]] / [[Chapter 6 - First-Principles Assignments - Answers]]

## Video
- (Search: "ad click event aggregation system design" / "exactly-once streaming Kafka" for supplementary walkthroughs — none embedded here.)

## Sources
See [[System Design Interview Volume 2 - Links]] for all external links collected across chapters.

## Footnotes
Book's own numbered references for this chapter (as printed in the chapter's endnotes), mapped where identifiable:
1. Real-time bidding (RTB) overview
2. Apache Kafka documentation
3. Lambda architecture
4. Kappa architecture — Jay Kreps, "Questioning the Lambda Architecture"
5. Apache Flink watermarks documentation
6. Kafka exactly-once semantics (KIP-98 / idempotent producer)
7. Apache Hadoop YARN
8. Apache Cassandra virtual nodes
9. Apache Hive
10. Elasticsearch
11. ClickHouse
12. Apache Druid

*(Exact citation text/URLs preserved in [[System Design Interview Volume 2 - Links]] rather than duplicated here.)*

## Claude's pick
The offset/exactly-once four-iteration walkthrough is the chapter's standout teaching moment — it's rare for a system design text to show *why* the naive fix and two plausible-looking intermediate fixes all still fail, rather than jumping straight to the correct answer. That failure progression is more valuable to internalize than the final answer itself.

## Related
- [[Chapter 4 - Distributed Message Queue]] — the Kafka internals (WAL, ISR, ACK levels, delivery semantics) this chapter builds directly on top of.
- [[Chapter 5 - Metrics Monitoring and Alerting System]] — the "approximate is fine" counterpart pipeline to contrast against.
- [[System Design Interview Volume 2 - Cheat Sheet]]
