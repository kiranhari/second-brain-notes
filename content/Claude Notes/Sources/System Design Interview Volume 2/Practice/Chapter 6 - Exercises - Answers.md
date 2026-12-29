---
title: "Chapter 6 - Exercises - Answers"
chapter: 6
tags: [practice, exercises, answers, sources/system-design-interview-vol2, chapter/6]
---

Questions: [[Chapter 6 - Exercises]].

**1.** Click → ad click producer publishes to the raw Kafka topic → log watcher reads and republishes → aggregation service (Map node keys by `ad_id`/time bucket → Aggregate node increments in-memory counter → Reduce node merges partials across nodes) → result published to the second Kafka topic → database writer consumes and upserts into Cassandra, keyed by `(ad_id, time_bucket)` → aggregation API reads from Cassandra to answer `GET /ad/{ad_id}/aggregated_count`.

**2.** If a bug in the aggregation logic is found later, aggregated-only data cannot be corrected — the original events are gone, so the wrong counts are permanent. Keeping raw data lets the whole history be recomputed by replaying it through fixed logic (this is also exactly what makes the Kappa architecture's "reprocess via replay" approach possible).

**3.** It breaks exactly-once delivery. A transaction needs one coordinator that can see both the Kafka offset commit and the data write. Kafka's input offset and Cassandra's write path are two different systems with different consistency models — there's no single technology spanning both that can commit them atomically. Routing the result back through Kafka first keeps both the "commit input offset" and "commit output write" inside Kafka's own transactional machinery, where atomicity across multi-step commits is actually supported.

**4.** A tumbling window is fixed-size and non-overlapping (e.g., exactly one distinct minute bucket); a sliding window is fixed-size but advances continuously and can overlap (e.g., "last 5 minutes," recomputed every 10 seconds). "Top 100 ads per minute" wants a tumbling window because each minute is a distinct, non-overlapping reporting period with no need to blend data across minute boundaries — a sliding window would recompute overlapping data unnecessarily and complicate "which minute does this belong to."

**5.** (a) Naive — offset committed after Kafka's own default behavior, independent of whether the batch was actually durably processed: crash after processing but before the offset commit → batch reprocessed on restart → duplicate. (b) External offset storage (HDFS/S3) — processing and the offset write are still two separate non-atomic steps: crash between finishing processing and writing the external offset → same duplicate. (c) Save offset after ack — crash between receiving the database's write-ack and persisting the offset → the write already happened once, but the offset wasn't saved, so restart reprocesses and writes again → duplicate. (d) Full distributed transaction — process, write, and offset-commit are one atomic unit; any crash mid-transaction means the whole transaction is rolled back and the entire step is safely redone exactly once, so no partial/duplicate state is possible.

**6.** Lambda requires the same business logic to be implemented twice (once per batch framework, once per streaming framework) and runs two parallel systems — real engineering and maintenance overhead. Kappa needs only one codebase; reprocessing is just replaying the Kafka log through the same pipeline. Lambda would be the better choice only if raw-event replay were impractical (e.g., retention too expensive to keep long enough) or if the batch layer's correctness guarantees genuinely needed a different, more powerful processing model than the streaming layer could provide.

**7.** Fact table: `ad_click_events(click_id, ad_id, click_timestamp, user_id, ip, country_id)`. Dimension tables: `users(user_id, ...)`, `ip_addresses(ip, ...)`, `countries(country_id, name, ...)`. Filtering by ip/user_id/country becomes a join against these small, low-cardinality dimension tables rather than a full scan of the raw fact stream.

**8.** Kafka partition for that `ad_id` becomes a hotspot (mitigation: pre-allocated extra partitions, or techniques like Global-Local Aggregation/Split Distinct Aggregation to split the hot key's work). The Aggregate node handling that partition's key becomes CPU/memory-bound (mitigation: dynamically allocate more aggregation nodes). The Cassandra partition storing that `ad_id`'s rows could become a write hotspot too, though virtual nodes and per-time-bucket keys reduce this since writes are spread across `(ad_id, time_bucket)` keys rather than one single row.

**9.** Aggregate nodes periodically snapshot their in-memory counters to persistent storage along with the Kafka offset at snapshot time. On crash, the replacement node loads the latest snapshot (restoring counts up to that offset) and then replays Kafka events from that offset forward, re-applying only the events not yet reflected in the snapshot — no double counting (snapshot already has them) and no loss (replay catches the rest).

**10.** The reconciliation job reads the full day's raw click events from storage (Kafka retention or S3/Cassandra raw table), recomputes aggregated counts from scratch using the same aggregation logic (a batch run, not the streaming path), and compares its output against what the real-time pipeline actually produced and stored, flagging any `(ad_id, time_bucket)` where the two disagree for investigation.
