---
title: "Chapter 1 — Quiz — Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 1 — Quiz — Answers

Back to quiz: [[Chapter 1 - Quiz]]

## Medium

**M1. B.** Each separate index returns a large candidate set (everything in that latitude band, or that longitude band); the database must still intersect two large sets, which is slow. (A is false — B-trees handle decimals fine; C is false — multi-column indexes exist; D is false — the issue is dimensionality, not update frequency.)

**M2. C.** The LBS is explicitly described as stateless, read-heavy, with no write requests, making it trivial to scale horizontally. (A: the DB cluster is stateful by nature; B: the business service's write path is low-QPS, not the scaling concern; D: load balancer config isn't the scaling bottleneck discussed.)

**M3. B.** GPS readings drift even when stationary, so the "same" physical location can report slightly different coordinates on each read, causing cache misses on a raw-coordinate key. (A and D are false — Redis handles arbitrary string/numeric keys; C is not the reason given in the chapter, even though privacy is a separate real concern.)

**M4. A.** Shared prefix implies closeness, but the chapter explicitly states the reverse is not true (close points can have no shared prefix — the boundary issue). B is the converse error the chapter calls out directly; C and D are not claims the chapter makes.

## Hard

**H1. B.** The chapter's own principle — check whether a scaling solution is actually warranted before adopting it — implies that at 50,000 locations, the large-candidate-set intersection problem that motivates geospatial indexing in the first place is much less severe, so simpler approaches may well suffice. (A is a false absolute; C contradicts the chapter's explicit "don't shard reflexively" point; D misapplies S2's recommendation, which the book reserves for geofencing needs, not general scale.)

**H2. C.** The chapter calculates the geo-index's actual working set (~1.71–5GB depending on structure) and concludes it fits on one server; the real constraint is read throughput (CPU/network), which replicas address without sharding's added application-layer complexity. (A and B are false absolutes; D is factually wrong — MySQL does support sharding, it's just not needed here.)

**H3. B.** A smaller per-leaf threshold means more, smaller leaves are needed to hold the same total business count, which both deepens the tree (more subdivisions needed before any leaf drops to ≤10) and increases the total node count (more leaves plus the internal nodes connecting them), raising total memory use. (A is the opposite effect; C is unrelated — quadtree and geohash have independent properties; D doesn't follow from a quadtree parameter change.)

## Very Hard

**V1. B.** Geohash's bit-interleaving is a fixed, deterministic traversal order over 2D space; any such fixed traversal must have split boundaries somewhere (e.g., the equator/prime meridian for the top-level split), and points on opposite sides of any split boundary will diverge in their encoded prefix regardless of how physically close they are in real space — this is a structural property of the encoding, not a bug a different base or implementation could eliminate (quadtree avoids it differently, by rebuilding boundaries around actual data rather than using a universal fixed grid). (A, C, D don't address the actual mechanism.)

**V2. B.** The "fits on one server, use replicas" conclusion rests entirely on this problem's specific numbers: ~200M mostly-static businesses with next-day-effective updates. Real-time user locations are typically far higher cardinality (potentially every active user, continuously updating) with a genuinely real-time write/update requirement — both the working-set-size assumption and the "writes are rare, so replication lag doesn't matter" assumption break down, which is precisely why Nearby Friends-style problems usually need different scaling choices (e.g., sharding by user or region, or a purpose-built real-time location store). (A, C, D are false absolutes not supported by the material.)

**V3. B.** S2's Hilbert-curve encoding combined with its Region Cover algorithm (configurable min/max precision and max cell count) lets it approximate an arbitrary, irregular area with a tight set of variable-size cells — geohash and quadtree, by contrast, are built around fixed rectangular (geohash) or recursively-square (quadtree) cell shapes, which approximate irregular/curved boundaries less tightly. (A is not the mechanism and not necessarily even true; C is false — both can approximate circular areas, just less precisely; D is false — none of the three is itself a database, they're indexing schemes.)
