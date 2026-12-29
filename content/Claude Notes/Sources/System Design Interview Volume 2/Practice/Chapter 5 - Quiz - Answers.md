---
title: "Chapter 5 — Quiz — Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 5 — Quiz — Answers

Back to quiz: [[Chapter 5 - Quiz]]

## Medium

**M1. B.** A time series is identified by its metric name plus optional labels/tags, with an array of (value, timestamp) pairs attached. (A, C, D describe unrelated or partial properties.)

**M2. B.** Metrics are written constantly at high frequency across millions of sources, while reads from dashboards/alerts arrive in bursty, usage-dependent patterns rather than a steady stream. (A, C, D misstate the actual pattern described.)

**M3. B.** Cardinality refers to how many distinct values a given label can take; low-cardinality labels keep time-series database indexes efficient. (A, C, D describe unrelated metrics.)

**M4. B.** A queue durably buffers metrics so that a temporarily unavailable time-series database doesn't cause data loss — consumers simply catch up once it recovers. (A, C, D are false claims not made by the chapter.)

## Hard

**H1. B.** A static endpoint file goes stale quickly in a dynamic environment, risking missed pulls from new servers or wasted attempts on removed ones; service discovery (etcd/ZooKeeper) keeps the endpoint list current automatically. (A, C, D are false or irrelevant.)

**H2. B.** Consistent hashing deterministically assigns each source server to exactly one collector, preventing multiple collectors from redundantly pulling (and producing duplicate data for) the same server. (A, C, D describe unrelated capabilities.)

**H3. B.** The cited finding is that at least 85% of queries target data from the past 26 hours, which justifies storage designs (recency-optimized tiering/caching) that keep that window especially fast to access. (A, C, D misstate the actual statistic and its implication.)

## Very Hard

**V1. B.** Once the ingestion pipeline aggregates data before it's written, only the aggregated result persists — the original raw values are gone and can't be recomputed into a different aggregation later, unlike query-side aggregation, which always computes over preserved raw data and can therefore be recomputed flexibly at any time. (A, C, D are false or overstated claims the chapter doesn't make.)

**V2. A.** Gorilla's design achieves high write availability even under partial network failure directly at the storage layer, which addresses the same risk (losing data when storage is unavailable) that the Kafka buffer exists to mitigate — making an intermediate queue comparatively less essential when the storage layer itself already provides that guarantee. (B, C, D are false absolutes not supported by the chapter.)

**V3. B.** The chapter lays out genuine, situation-dependent tradeoffs on both sides (Table 3) — pull's debuggability/health-check clarity versus push's support for short-lived jobs and restrictive network topologies — rather than a context-independent ranking, which is why it explicitly says understanding both sides matters more than picking a "winner." (A, C, D misstate or oversimplify the chapter's actual framing.)
