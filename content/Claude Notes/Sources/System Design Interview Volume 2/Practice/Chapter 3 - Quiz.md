---
title: "Chapter 3 — Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 3 — Quiz

Multiple choice, 4 options each. No answers in this file. Answers: [[Chapter 3 - Quiz - Answers]]

## Medium

**M1.** Why can't the entire world's road network be represented as a single in-memory graph for pathfinding?
A. Roads do not have a natural graph representation
B. The graph would be far too large to fit in memory or search efficiently at this scale
C. Dijkstra's and A* algorithms only work on small graphs by design
D. Road data cannot be converted to nodes and edges

**M2.** What is the main reason the design batches client-side location updates (e.g., every 15 seconds) rather than sending one update per second?
A. Batching is required by GPS hardware
B. It drastically reduces write QPS on the server, since per-second updates would be overkill given how slowly users actually move
C. Battery life is unrelated to update frequency
D. Servers cannot process more than 15 requests per second

**M3.** Why does the design reject rendering map tiles on the fly per request?
A. On-the-fly rendering is technically impossible
B. The (location, zoom level) combination space is effectively unbounded, making per-request generation a huge, largely uncacheable load
C. CDNs cannot serve dynamically generated content under any circumstances
D. On-the-fly rendering violates GDPR

**M4.** What CAP theorem tradeoff does the design make for user location data, and why?
A. Strong consistency over availability, because location accuracy is critical
B. Availability and partition tolerance over strong consistency, because a location is already stale the instant a newer update arrives
C. Partition tolerance is sacrificed to maximize consistency
D. The CAP theorem does not apply to location data

## Hard

**H1.** What problem do hierarchical routing tiles (fine/medium/coarse) solve that a single-resolution tiling scheme would not?
A. They eliminate the need for geohashing entirely
B. They let the search graph's effective size stay bounded regardless of trip length, by using coarser tiles for longer-distance segments
C. They are required for geocoding to function
D. They remove the need for an object storage layer

**H2.** Why does the chapter store routing tiles in object storage (e.g., S3) rather than a database?
A. Databases cannot store binary data
B. The tiles are essentially static binary blobs with no need for database query/transaction features, making object storage simpler and cheaper for this use case
C. Object storage is required by the A* algorithm
D. S3 provides built-in graph traversal capabilities that databases lack

**H3.** In the adaptive ETA/rerouting design, why is the ancestor-chain tile-tracking approach (Figure 20) faster than the naive full-route-scan approach for determining which users are affected by a traffic incident?
A. It eliminates the need to track any user data at all
B. It replaces an O(n × m) scan (n users, route length m) with a much cheaper, roughly constant-size containment check per user
C. It requires fewer users to use the navigation feature
D. It only works if there is exactly one active user

## Very Hard

**V1.** Why does the chapter frame the choice between client-side and server-side geohash-to-tile-URL computation as a genuine, undecided tradeoff rather than a clear answer?
A. Server-side computation is always strictly worse in every respect
B. Client-side computation is faster but hardcodes the encoding scheme into every deployed app, making future changes slow and risky; server-side adds a latency hop but preserves flexibility — neither dominates the other
C. Client-side computation is illegal on iOS
D. The tradeoff was already settled definitively by Google's own implementation

**V2.** Why would simply caching a combined "roads + live traffic coloring" tile image (at the chapter's standard CDN cache granularity) undermine the entire caching strategy described in the map-rendering deep dive?
A. Traffic data cannot be represented as color
B. It would force frequent (e.g., every 30 seconds) regeneration and re-caching of a large, otherwise-stable image, destroying the "mostly static, highly reusable" property that makes CDN caching valuable in the first place
C. CDNs cannot serve two different image types from the same URL
D. Traffic data is not collected by the location service

**V3.** The chapter's back-of-the-envelope tile storage estimate discounts ~80-90% of the total because ~90% of the world's surface is uninhabited. What implicit assumption does this discount depend on that could break down for a *different* kind of spatial dataset (not road maps)?
A. That all image data compresses at the same ratio regardless of content
B. That the "nothing interesting here" assumption for empty-looking areas on a road map also holds for the specific dataset being tiled — which may be false for datasets where sparse-looking areas (e.g., open ocean) are actually data-dense (e.g., shipping traffic, weather, or seismic data)
C. That zoom level 21 is the only zoom level that matters
D. That geohash grids are always square
