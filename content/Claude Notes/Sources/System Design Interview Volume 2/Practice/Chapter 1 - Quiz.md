---
title: "Chapter 1 — Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 1 — Quiz

Multiple choice, 4 options each. No answers in this file. Answers: [[Chapter 1 - Quiz - Answers]]

## Medium

**M1.** What is the main reason that indexing `latitude` and `longitude` as two separate B-tree columns fails to make a "nearby businesses" query fast?
A. B-tree indexes cannot store decimal numbers accurately
B. The two indexes each return a large candidate set, and intersecting them is expensive
C. MySQL does not support indexing more than one column per table
D. Latitude and longitude values change too frequently to index

**M2.** In the chapter's design, which service is described as stateless and easy to scale horizontally?
A. The database cluster
B. The business service's write path
C. The location-based service (LBS)
D. The load balancer's configuration store

**M3.** Why is raw (latitude, longitude) a poor choice of cache key?
A. Redis cannot store floating-point numbers as keys
B. GPS coordinates jitter slightly even when a user is stationary, causing cache misses
C. Latitude and longitude values are confidential under GDPR
D. Cache keys must be integers in Redis

**M4.** What does a geohash's shared prefix guarantee?
A. Two geohashes with a long shared prefix are close in real distance
B. Two close locations always share a geohash prefix
C. Geohash prefixes are unique per business
D. Shared prefixes guarantee identical business categories

## Hard

**H1.** A system has 50,000 total locations. Which statement best reflects the chapter's own reasoning about when to introduce geospatial indexing infrastructure?
A. Always use quadtree regardless of scale, since it is strictly better than geohash
B. At this scale, the "intersection of two large sets" problem barely applies, so simpler approaches may suffice
C. Sharding the geo-index table is required once any geospatial queries exist
D. Google S2 must be used because it has the best locality preservation

**H2.** Why does the chapter recommend read replicas over sharding for the geospatial index table in this specific problem?
A. Sharding is never appropriate for any geospatial data
B. Read replicas are always cheaper than sharding in every scenario
C. The index's working set (~GBs) fits comfortably on one server; the bottleneck is read throughput, which replicas solve more simply
D. MySQL does not support sharding

**H3.** A quadtree leaf node's subdivision threshold is changed from 100 to 10 businesses per leaf. What is the most direct consequence?
A. The tree becomes shallower, with fewer total nodes
B. The tree becomes deeper, with more leaf nodes and more internal nodes, increasing total memory use
C. Geohash boundary issues disappear entirely
D. The business table must now be sharded

## Very Hard

**V1.** Why is the geohash boundary issue (close points sharing no prefix) an inherent property of the encoding rather than a fixable implementation bug?
A. Because geohash uses base32 instead of base64
B. Because any fixed bit-interleaving ("Z-order"-style) traversal of 2D space cannot perfectly preserve adjacency across every split boundary, by construction
C. Because Redis does not support prefix queries
D. Because quadtree does not have this issue, proving geohash's implementation is flawed

**V2.** Combining this chapter's reasoning with Chapter 2 (Nearby Friends, not yet covered in full but referenced): why would the "use read replicas, not sharding" conclusion for this chapter's geo-index table likely NOT hold for a system geo-indexing real-time user locations instead of static businesses?
A. User locations cannot be geohashed, only businesses can
B. Real-time, far higher cardinality and update-frequency data is far more likely to exceed a single server's working set and write throughput, making the "it fits on one server" assumption invalid
C. Quadtree cannot be applied to user location data under any circumstances
D. Read replicas are only compatible with business data, not user data

**V3.** Which of the following is the most accurate reason Google S2 better supports irregular geofence shapes than geohash or quadtree?
A. S2 uses more storage per cell than geohash
B. S2's Hilbert-curve-based encoding and Region Cover algorithm allow variable cell precision tuned to an arbitrary area, rather than fixed-shape rectangular/square cells
C. Geohash and quadtree cannot represent circles
D. S2 is a database, while geohash and quadtree are not
