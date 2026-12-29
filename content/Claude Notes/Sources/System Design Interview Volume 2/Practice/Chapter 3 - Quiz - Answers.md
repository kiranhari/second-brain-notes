---
title: "Chapter 3 — Quiz — Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 3 — Quiz — Answers

Back to quiz: [[Chapter 3 - Quiz]]

## Medium

**M1. B.** The full world road graph is too large to fit in memory or search efficiently with Dijkstra/A*-family algorithms at this scale, which is exactly why routing tiles exist. (A and D are false — roads do map naturally to a graph; C is false — the algorithms work fine on appropriately-sized graphs, the issue is graph size, not the algorithm.)

**M2. B.** Because users move slowly relative to a 15-second window, per-second precision is unnecessary, and batching drastically cuts write QPS (from ~3M to ~200K in the chapter's math) without a meaningful accuracy loss. (A, C, D are not the reasons given.)

**M3. B.** An unbounded combination of (continuous location, discrete zoom level) means on-the-fly generation per request would rarely be reused, making caching ineffective and placing enormous load on the server cluster. (A and C are false — it's a practical/scalability objection, not an impossibility claim; D is unrelated.)

**M4. B.** Because a location is stale as soon as a newer one arrives, the design explicitly prioritizes availability and partition tolerance (fitting Cassandra) over strong consistency, since strong consistency would cost something without providing a meaningful benefit here. (A is the opposite choice; C misstates the tradeoff; D is false — CAP applies to any distributed data store.)

## Hard

**H1. B.** Coarser tiles let long-distance route segments be represented by a much smaller graph (fewer, bigger nodes covering highways) instead of forcing every route, regardless of length, to be computed against street-level detail the whole way. (A, C, D are unrelated to the actual benefit.)

**H2. B.** Routing tiles are static-ish binary blobs (serialized adjacency lists); none of a database's transactional or query capabilities are needed, so object storage is simpler and cheaper, with aggressive caching on the consuming service handling performance. (A is false; C and D are not real constraints/claims from the chapter.)

**H3. B.** The ancestor-chain approach turns an O(n × m) full-route scan into a cheap, roughly constant-size containment check per user (is the incident tile inside this short list of coarser ancestor tiles), which scales far better as both user count and route length grow. (A, C, D misstate or invert the actual mechanism.)

## Very Hard

**V1. B.** Neither option strictly dominates: client-side avoids a network hop but bakes a risky-to-change encoding scheme into every deployed client; server-side adds latency but keeps the tiling scheme flexible to change without a slow, risky app rollout. The book explicitly frames this as "a very interesting tradeoff discussion," not a settled recommendation. (A, C, D are false or unsupported claims.)

**V2. B.** Caching the combined image at the chapter's standard tile-caching granularity would force the system to regenerate and redistribute that cached artifact every time traffic coloring changes (e.g., every 30 seconds), which eliminates the long-lived reuse that makes CDN caching worthwhile for a resource that's supposed to be mostly static. (A, C, D are not the actual mechanism at play.)

**V3. B.** The "90% of the world is uninhabited, so compress/discount heavily" argument works for road-map imagery because uninhabited areas genuinely have little visual content to encode. For a dataset where "visually sparse" areas are actually data-rich along a different dimension (e.g., open ocean shipping lanes, weather patterns, or seismic activity), the same discount logic would wrongly assume low storage need where the data is in fact dense — the assumption is dataset-specific, not a universal property of "big empty-looking areas." (A, C, D are not the assumption actually being made.)
