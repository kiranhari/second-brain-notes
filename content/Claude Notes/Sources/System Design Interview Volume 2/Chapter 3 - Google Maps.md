---
title: "Chapter 3 — Google Maps"
book: "[[System Design Interview Volume 2 - MOC|System Design Interview, Volume 2]]"
chapter: 3
tags: [book-notes, system-design, geospatial, distributed-systems, navigation]
status: done
---

# Chapter 3 — Google Maps

> [!cite] Source reference
> *System Design Interview: An Insider's Guide, Volume 2* — Alex Xu & Sahn Lam. Chapter 3: "Google Maps," pages 91–133. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Google Maps is three loosely-coupled problems wearing one UI — ingesting a firehose of user location updates, rendering a petabyte-scale world map as static cacheable tiles, and pathfinding over a road graph too large to fit in memory — and the chapter's central trick for all three is the same one from Chapter 1: subdivide the world into geohash-addressable tiles so each piece of work only touches a small, local slice of a huge dataset.

## Why this matters
This chapter is the synthesis point for the book's first three chapters: it reuses Chapter 1's geohash directly (for map tiling, routing tiles, and tile URLs) and echoes Chapter 2's "stream location updates, fan them into other services via Kafka" pattern, while introducing genuinely new ideas — map projection, hierarchical routing tiles for pathfinding at different zoom scales, CDN-backed static tile serving, and the operational tradeoff between client-side vs. server-side tile-URL computation. The hierarchical-tile idea (small detailed tiles for local roads, huge coarse tiles for highways) is a reusable pattern anywhere a graph or dataset is too large for one algorithm pass at uniform resolution.

## Direct quotes from the source
> [!quote] On why road data needs to be tiled at all
> "Representing the entire world of road networks as a single graph would consume too much memory and is likely too large for any of these algorithms to run efficiently. The graph needs to be broken up into manageable units for these algorithms to work at our design scale."

> [!quote] On why pre-generated tiles beat on-the-fly rendering
> "Considering that there is an infinite number of location and zoom level combinations, generating map tiles dynamically has a few severe disadvantages: It puts a huge load on the server cluster to generate every map tile dynamically. Since the map tiles are dynamically generated, it is hard to take advantage of caching."

> [!quote] On the client-side-geohash-algorithm risk
> "Keep in mind that this algorithm is hardcoded in all the clients on all different platforms. Shipping changes to mobile apps is a time-consuming and somewhat risky process. We have to be sure that geohashing is the method we plan to use long-term to encode the collection of map tiles... If we need to switch to another encoding method for some reason, it will take a lot of effort and the risk is not low."

> [!quote] On prioritizing availability over consistency for location data
> "A user's location is continuously changing and becomes stale as soon as a new update arrives. Therefore, we can prioritize availability over consistency."

## The chapter in full (so you never need to go back to the source)

### Map 101 — background concepts the design depends on
- **Latitude/longitude.** Standard spherical coordinates: latitude = north/south position, longitude = east/west position.
- **Map projection.** Converting the 3D globe to a 2D plane always distorts geometry somehow; Google Maps uses **Web Mercator**, a modified Mercator projection — a concrete instance of the "every simplification costs you something" theme that recurs across the chapter.
- **Geocoding / reverse geocoding.** Address → (lat, lng) and the inverse. One common technique is **interpolation** over GIS street-network data.
- **Geohashing (recap, generalized).** Chapter 1 introduced geohash for point lookup; here the same idea (recursively quartering the flattened world into sub-grids, each represented by a short string) is reused for **map tiling** — the key new use case.
- **Map rendering & tiling.** Instead of one giant image, the world is split into tiles; the client downloads only the tiles covering its current viewport + zoom level, "stitching" them together. At the most zoomed-out level, the entire world is a single 256×256px tile — avoiding wasted detail when no detail is wanted.
- **Road data as a graph.** Pathfinding algorithms (variants of Dijkstra's or A*) operate on a graph where intersections are nodes and roads are edges. The whole world's road network as one graph is too large to hold in memory or search efficiently — the same tiling idea used for map rendering is reapplied here, producing **routing tiles**: each tile holds the local road graph for its area plus references to the tiles it connects to, so the full graph is traversed incrementally by hydrating neighboring tiles on demand rather than loading everything upfront.
- **Hierarchical routing tiles.** A single routing-tile resolution can't serve both "navigate down my street" and "drive across the country" well — street-level tiles are too fine-grained (too large a stitched graph) for long cross-country routes. The chapter therefore uses **three resolution levels**: fine tiles (local roads only), medium tiles (arterial roads connecting districts), and coarse tiles (major highways connecting cities/states) — with cross-level edges (e.g., a local street tile links to the highway tile it feeds into) so the pathfinding algorithm can "zoom out" onto coarser tiles as a route gets longer, keeping the graph it has to search bounded regardless of trip distance.

### Step 1 — Requirements
Scope, after clarifying questions: 1 billion DAU, terabytes of raw road data (assumed pre-obtained from external sources), traffic-aware routing, multiple travel modes (driving/walking/transit), but **no** multi-stop routing and **no** business/photo features (explicitly descoped). Three features to design: **user location update**, **navigation + ETA**, and **map rendering**.

**Non-functional requirements:** accuracy (wrong directions are a hard failure, unlike Chapter 1/2's tolerance for staleness), smooth client-side rendering, minimal mobile data/battery usage, general availability/scalability.

**Back-of-the-envelope — storage.** The dominant cost is the full set of pre-rendered map tiles across all zoom levels. At the highest zoom level (21), there are ~4.3 trillion tiles (doubling per axis — i.e., 4× per level — at each successive zoom level, Table 1); at ~100KB/tile (256×256 PNG), that's ~440 PB for that one level alone. Since ~90% of Earth's surface is uninhabited (ocean/desert/mountain) and compresses far better, the book discounts this by 80–90% to ~44–88 PB, rounded to **50 PB** for the top zoom level. Summing a geometric series across all 21 levels (each lower level is 4× smaller) adds roughly another 17 PB (50 + 12.5 + 3.125 + ... ≈ 67 PB total, rounded up for routing/other data to **~100 PB overall**).

**Back-of-the-envelope — throughput.** Navigation requests: 1 billion DAU × 5 sessions/week × (total 35B minutes/week ÷ time per session isn't needed directly — the QPS comes from) 1B × 5 / 7 / 10⁵ ≈ **7,200 average QPS**, peak (5×) ≈ **36,000 QPS**. Location updates: naively, one GPS ping/second across 5 billion navigation-minutes/day would be 300 billion requests/day (~3 million QPS) — far too high. **Batching client-side updates every 15 seconds** (justified by the same "slow walking/driving speed, no need for per-second precision" reasoning as Chapters 1–2) cuts this to **200,000 average QPS**, peak (5×) ≈ **1 million QPS**.

### Step 2 — High-level design
Three subsystems share the same load-balanced front door:

**Location service.** Clients send location updates on a configurable interval; the design batches updates client-side (e.g., record every second locally, upload every 15 seconds) rather than streaming every point individually, which is the single biggest lever for cutting the earlier 3M QPS down to 200K. HTTP with keep-alive is a good fit (`POST /v1/locations` with a JSON array of (lat, lng, timestamp) tuples) since it's simple request/response, not a persistent stream. The write-heavy workload needs a database built for it (Cassandra is the pick, echoing Chapter 2's location-history choice) plus a stream processor (Kafka) to fan the data out to downstream consumers (traffic detection, road-change detection, personalization).

**Navigation service.** `GET /v1/nav?origin=...&destination=...` → a route object (distance, duration, turn-by-turn instructions, an encoded polyline, geocoded waypoints, travel mode) modeled closely on Google's real Directions API response shape. The base design (described here) doesn't yet handle live rerouting as conditions change — that's deferred to the deep dive's "Adaptive ETA and rerouting" improvement.

**Map rendering.** The ~100PB tile corpus can't live on any client, so tiles are fetched on demand as the user pans/zooms or crosses into a new tile during navigation. Two options are weighed:
- **Option 1 — render tiles on the fly per request.** Rejected: infinite (location, zoom) combinations make this a huge, uncacheable load on the server cluster.
- **Option 2 — pre-generate a fixed set of static tiles per zoom level, keyed by geohash, served via CDN.** Chosen: static + geohash-addressable means tiles are both cacheable and trivially locatable (the client computes the geohash for its location/zoom level, builds a predictable tile URL like `.../tiles/9q9heb.png`, and fetches from the nearest CDN point of presence).

**Data-usage math for map rendering:** at 30 km/h with 200m×200m tiles (100KB each, 25 tiles per 1km×1km area), a moving client needs ~75MB/hour (~1.25MB/min) of tile data — and the CDN-wide traffic estimate (5 billion navigation-minutes/day × 1.25MB/min ÷ 10⁵ sec/day ≈ 62,500 MB/sec total, spread across ~200 points of presence) means each POP only serves a few hundred MB/sec — a manageable, geographically-distributed load specifically *because* tiles are static and cacheable.

**Who computes the tile URL — client or server?** Computing the geohash-to-URL mapping on the client is efficient but **hardcodes the tiling/encoding scheme into every shipped mobile app** — if the encoding ever needs to change, that's a slow, risky, fleet-wide app update. The alternative — a small **map tile service** that takes (location, zoom level) and returns the 9 relevant tile URLs (the target tile + its 8 geohash neighbors, echoing Chapter 1's neighbor-expansion pattern) — adds one hop of latency but buys long-term flexibility to change the underlying tiling scheme without touching client code. The book frames this explicitly as a tradeoff worth discussing with the interviewer, not a settled answer.

### Step 3 — Deep dive

**Data model — four data types:**
1. **Routing tiles** — produced by an **offline routing tile processing service** that periodically transforms raw (non-graph) road data plus continuously-arriving user location data into the graph-structured routing tiles described in Map 101. Stored in **object storage (e.g., S3)**, organized by geohash for fast lat/lng-based lookup, and aggressively cached by the routing service that consumes them — explicitly *not* stored in a database, since none of a database's transactional/query features are needed for what's fundamentally static binary blob storage.
2. **User location data** — written to Cassandra (write-heavy, horizontally scalable); schema keyed by `(user_id, timestamp)` with `user_id` as the partition key and `timestamp` as the clustering key, so "give me this user's recent locations" is a single efficient, sorted-within-partition read. The chapter explicitly invokes the **CAP theorem** here: since a location becomes stale the instant a newer one arrives, the design deliberately chooses **availability + partition tolerance over strong consistency**, which is exactly why Cassandra (an AP-leaning system) fits.
3. **Geocoding database** — address ↔ (lat, lng), read-heavy/write-light, a good fit for a fast key-value store like Redis.
4. **Precomputed world map tiles** — rendered once per zoom level, stored in cloud object storage, served through a CDN — reusing the same "compute once, cache aggressively" principle as routing tiles.

**Using the location data stream (Figure 15).** Beyond the direct write to the location database, every update is also logged to **Kafka**, which multiple independent downstream services consume: a live-traffic service updates the traffic database; the routing tile processing service detects new/closed roads and updates affected routing tiles. This is the same "one write, many independent stream consumers" pattern Chapter 2 used for its history database, generalized here to power several unrelated features off one event stream.

**Pre-computed tiles, zoom-level mechanics.** 21 zoom levels; level 0 is one 256×256px tile for the whole world; each level up doubles tile count per axis (4× total tiles, 4× total pixels) — more zoom = proportionally more detail, without ever forcing the client to download unnecessary resolution for its current viewport.

**Optimization: vector tiles instead of raster images.** Sending vector paths/polygons (rendered client-side via WebGL) instead of pre-rasterized PNGs compresses far better (bandwidth savings) and — a less obvious win — scales smoothly during zoom transitions instead of visibly pixelating, since vector elements can be redrawn at the new scale rather than stretched.

**Navigation service, component by component (Figure 17):**
- **Geocoding service** — resolves the origin/destination text into lat/lng pairs before anything downstream runs (mirrors Google's real Geocoding API response shape).
- **Route planner service** — orchestrates the rest of the pipeline.
- **Shortest-path service** — computes top-k shortest paths **ignoring current traffic** (purely structural, so highly cacheable since the road graph itself rarely changes). Runs an A*-family algorithm directly against routing tiles pulled from object storage: convert origin/destination to geohashes, load the corresponding tiles, and expand the search by hydrating neighboring tiles (possibly at a different resolution level, "entering" a coarser highway tile from a local one via the hierarchical cross-level edges from Map 101) as the search frontier grows.
- **ETA service** — for each candidate path, predicts travel time using ML over current + historical traffic data — explicitly flagged as needing to predict traffic 10-20 minutes *ahead*, not just reflect current conditions, which is called out as an algorithmic problem out of scope for the chapter's system-design focus.
- **Ranker service** — applies user filters (avoid tolls/freeways) and ranks candidate routes by the ETA predictions, returning the top-k.
- **Updater services** — consume the Kafka location stream asynchronously to keep the traffic database and routing tiles current, closing the loop between live user data and the services that depend on it being fresh.

**Improvement: adaptive ETA and rerouting.** The base design above is a one-shot computation; it doesn't track users *during* navigation or react to traffic changes. Two sub-problems: tracking which users are actively navigating, and efficiently finding which of millions of active routes are affected by a given traffic incident.
- **Naive approach:** store each user's route as a list of routing tile IDs; when a tile reports a traffic incident, scan every user's tile list for a match — O(n × m) for n active users and average route length m. Workable but clearly doesn't scale gracefully with user count.
- **Better approach, using the hierarchical tile structure:** for each active user, store not just their current tile but also its containing tile at the next (coarser) resolution level, and that tile's container at the level above that (Figure 20) — essentially a precomputed ancestor chain. To check whether a user is affected by an incident, you only need to check whether the incident's tile is contained within the user's stored (coarser) ancestor tile, which is a much cheaper membership check than scanning the user's entire fine-grained route list, letting the system filter out most unaffected users quickly.
- **Open gap the chapter names explicitly:** this approach doesn't address *re-routing back* onto a previously-better route once traffic clears — proposed fix is periodically recomputing ETAs for all stored candidate routes and notifying the user if a better one reappears.

**Delivery protocol for live updates (push to the client during navigation).** Four options compared: mobile push notifications (rejected — tiny payload limits, e.g. 4,096 bytes on iOS, and no web support), long polling (dispreferred vs. WebSocket), WebSocket, and Server-Sent Events (SSE). The choice comes down to WebSocket vs. SSE; **WebSocket wins** specifically because it's bidirectional, which the book flags as potentially necessary for "last-mile delivery" features — SSE is server-to-client only.

### Step 4 — Wrap-up (the book's own summary)
The chapter designed a simplified Google Maps covering location updates, ETAs, route planning, and map rendering. A named future extension: **multi-stop navigation** (computing an optimal visiting order across several destinations under live traffic), explicitly framed as valuable for delivery/rideshare use cases (DoorDash, Uber, Lyft) rather than ordinary point-to-point navigation.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Web Mercator | The modified Mercator map projection Google Maps uses to flatten the 3D globe to 2D |
| Geocoding / reverse geocoding | Address → (lat, lng), and the inverse |
| Map tiling | Breaking the world's map image into small, zoom-level-specific tiles so clients only download what their viewport needs |
| Routing tile | A geohash-addressable chunk of the road graph (nodes = intersections, edges = roads) plus references to connected neighboring tiles |
| Hierarchical routing tiles | Three resolution levels (local, arterial, highway) with cross-level edges, so pathfinding scope scales with trip length |
| CAP theorem (applied here) | Location data explicitly trades consistency for availability + partition tolerance, since a location is stale the instant a newer one arrives |
| Vector tiles | Sending paths/polygons instead of raster images — better compression, smoother zoom scaling |
| Shortest-path service | Computes traffic-agnostic top-k paths (cacheable, since road structure rarely changes) |
| ETA service | Predicts travel time via ML using current + *predicted future* traffic |
| Ancestor-chain tile tracking | Storing a user's current tile plus its coarser containing tiles, to cheaply test "is this user affected by this incident" without scanning their whole route |
| Client-side vs. server-side tile URL computation | Hardcoding geohash-to-URL logic on clients is efficient but risky to change later; a small map tile service trades a latency hop for long-term flexibility |

## Explain it simply (the Feynman test)
Think of Google Maps as three separate jobs wearing one coat. Job one: a mail carrier collecting everyone's current address every so often (location updates) — but instead of running back to the post office after every single house, they wait until they've visited 15 houses, then report the whole batch at once, to save trips.

Job two: an atlas company that, instead of hand-drawing a custom picture every time someone asks "what does this street look like," has already pre-printed every possible small postcard-sized picture of every street in the world, at several zoom levels, and just hands you the right postcard from a nearby warehouse (the CDN) when you ask. It would be absurd to draw a brand-new picture on demand for every possible location and zoom level — there are too many combinations, and nobody could ever reuse a custom drawing, so pre-printing a fixed set and reusing them over and over is the only approach that scales.

Job three: a road atlas so enormous that no single map could show "my exact street" and "the entire continent" on the same page without being useless for one or the other. So there are really three separate atlases — a detailed one for your neighborhood, a medium one for connecting one city's downtown to the next, and a coarse one just for interstate highways — and they're cross-referenced ("to get from this street to the highway, look at page 400 of the highway atlas"), so a cross-country trip plan only has to flip through the huge, coarse atlas's pages, not every single neighborhood page along the way.

## First-principles breakdown

**Claim: "Pre-generating and caching static map tiles scales better than generating them on demand, because tiles are a highly reusable, finite resource despite the dataset being enormous."**

1. **State it plainly.** Even though the underlying map data is huge (100PB), the *set of distinct things a client could ever ask for* (a specific tile at a specific zoom level) is also finite and heavily reused across users — millions of different people request the exact same tile for, say, Times Square at a common zoom level — so computing each one once and serving it many times amortizes the cost.
2. **Ground truths this depends on.** (a) Caching only pays off when the same computed result is requested many times by different consumers — the economics only work because many users' viewports overlap on the same physical area, which is true for any popular/dense region. (b) A CDN's value depends on content being **immutable or rarely-changing** — if tiles updated every few seconds (the way a user's location does), caching them at edge POPs would provide little benefit, since cached copies would constantly be stale. The chapter's design explicitly keeps tile *content* nearly static (periodically regenerated from the routing-tile-processing pipeline, not per-request), which is what makes the CDN strategy coherent in the first place.
3. **What's empirically grounded vs. asserted.** The "infinite location/zoom combinations make on-the-fly generation infeasible" argument is a genuine combinatorial fact (continuous lat/lng × discrete zoom levels × compositing choices = effectively unbounded distinct outputs if computed per-request), not merely a stylistic preference for pre-computation; fixing tiles to a discrete geohash grid is precisely what converts an unbounded request space into a finite, cacheable one.
4. **Rebuild independent of the book's framing.** The real mechanism here isn't "static beats dynamic" in general — it's that **discretizing a continuous input space (via geohash) is what makes caching possible at all**; without the tile grid, there would be no shared cache key for two users looking at "almost but not exactly" the same spot, and caching would fail to help even if the underlying data never changed.
5. **Boundary condition the chapter doesn't flag explicitly.** This reasoning assumes the map's *visual* content changes far less often than individual location data does — true for roads/buildings/terrain, but increasingly untrue for live overlays (live traffic coloring, live incident markers) that Google Maps actually renders on top of these base tiles in production. The chapter's design doesn't address how a live-traffic-colored tile would be cached differently from a static base tile — in practice this is solved by layering a separate, much more frequently refreshed overlay on top of the cached base tile, rather than caching the combined image, a distinction the chapter doesn't explicitly draw out.

## Visual representation

![Road network as a graph](../System%20Design%20Interview%20Volume%202/Images/Ch3-Fig4-Graph.png)
*Figure 4 (book's original). Intersections as nodes, roads as edges — the graph structure every pathfinding algorithm in this chapter operates on.*

```mermaid
flowchart LR
    subgraph Raw["Raw road dataset (TBs, no graph structure)"]
        RD[Names, counties,\nlat/lng per road segment]
    end
    subgraph Pipeline["Offline routing tile processing service"]
        RD --> Transform[Transform into\ngraph: nodes + edges]
    end
    Transform --> RT1[Routing tile: local roads]
    Transform --> RT2[Routing tile: arterial roads]
    Transform --> RT3[Routing tile: highways]
    RT1 -.cross-level edge.-> RT2
    RT2 -.cross-level edge.-> RT3
```

![High-level design](../System%20Design%20Interview%20Volume%202/Images/Ch3-Fig7-HighLevelDesign.png)
*Figure 7 (book's original). The three subsystems — location service, navigation service, map rendering — behind a shared load balancer.*

```mermaid
flowchart TD
    Client --> LB[Load Balancer]
    LB --> LocSvc[Location Service]
    LB --> NavSvc[Navigation Service]
    LB --> MapSvc[Map Tile Service]
    LocSvc --> LocDB[(Cassandra:\nuser_id + timestamp)]
    LocSvc --> Kafka[(Kafka: location stream)]
    Kafka --> TrafficSvc[Live traffic service]
    Kafka --> RoutingPipeline[Routing tile\nprocessing service]
    NavSvc --> Geocode[Geocoding service]
    NavSvc --> ShortestPath[Shortest-path service]
    NavSvc --> ETA[ETA service]
    NavSvc --> Ranker[Ranker service]
    ShortestPath --> RoutingTiles[(Object storage:\nrouting tiles by geohash)]
    MapSvc --> CDN[(CDN: precomputed\nmap tiles by geohash)]
```

![CDN-backed tile serving](../System%20Design%20Interview%20Volume%202/Images/Ch3-Fig10-CDN.png)
*Figure 10 (book's original). Static, pre-generated map tiles served from the nearest CDN point of presence rather than generated per-request.*

![Navigation service components](../System%20Design%20Interview%20Volume%202/Images/Ch3-Fig17-NavigationService.png)
*Figure 17 (book's original). Geocoding → route planner → shortest-path + ETA + ranker services, producing ranked route results.*

```mermaid
sequenceDiagram
    participant C as Client
    participant G as Geocoding service
    participant RP as Route planner
    participant SP as Shortest-path service
    participant E as ETA service
    participant R as Ranker service
    C->>G: origin, destination (text)
    G-->>RP: origin, destination (lat/lng)
    RP->>SP: find top-k structural paths
    SP-->>RP: candidate paths (traffic-agnostic)
    RP->>E: predict ETA per candidate
    E-->>RP: ETA per candidate (ML, current + predicted traffic)
    RP->>R: rank by ETA + user filters
    R-->>C: top-k ranked routes
```

![Graph traversal across routing tiles](../System%20Design%20Interview%20Volume%202/Images/Ch3-Fig18-GraphTraversal.png)
*Figure 18 (book's original). The shortest-path service hydrates neighboring (and higher-level) routing tiles on demand as its search frontier expands.*

![Final design](../System%20Design%20Interview%20Volume%202/Images/Ch3-Fig21-FinalDesign.png)
*Figure 21 (book's original). The complete design combining location service, navigation service, map rendering, Kafka-based fan-out, and the adaptive ETA/rerouting improvement.*

```mermaid
flowchart TD
    A[Active navigating user] --> B[Store current tile +\nancestor tiles at coarser levels]
    C[Traffic incident in tile X] --> D{Is X contained in any\nuser's stored ancestor tile?}
    D -- Yes --> E[User potentially affected —\ncheck for rerouting]
    D -- No --> F[User unaffected — skip,\nno expensive full-route scan needed]
```

## Worked example — built directly in your vault
This chapter is architectural and quantitative rather than a single algorithm to implement, so nothing was built as a runnable artifact. The hierarchical-tile ancestor-chain lookup (Figure 20) is a strong candidate for a small `Examples/` script (build a toy 3-level tile hierarchy and test "is tile X an ancestor of tile Y") once the vault has a clearer pattern for which chapters get runnable examples — flagged as an open question, consistent with Chapters 1–2.

## Real-world implementation guide
1. If you're designing any system serving a huge, mostly-static dataset to many clients (maps, large media libraries, static site assets), apply this chapter's test directly: can the request space be **discretized into a finite set of cacheable keys** (like geohash-addressed tiles)? If yes, pre-compute and cache; if the request space is genuinely unbounded and uncacheable, you're stuck with on-demand generation and need to budget for that cost directly.
2. When a graph (or any dataset) is too large to fit in memory for your algorithm, check whether a **hierarchical tiling scheme** (multiple resolution levels with cross-level references) fits your access pattern — it's a reusable pattern for "sometimes I need fine detail locally, sometimes coarse detail over a huge area," well beyond road networks (e.g., spatial databases, game world chunking, log aggregation at different time granularities).
3. Before hardcoding any address-computation or encoding scheme into a client you don't fully control the deployment cadence for (mobile apps, browser extensions, firmware), explicitly weigh the "small added latency for a server-side lookup" tradeoff against the "fleet-wide slow risky update" cost of changing a baked-in client algorithm later.
4. If you're choosing a server-to-client push mechanism, use this chapter's elimination order: rule out push notifications for payload-size-sensitive or web-only use cases, prefer WebSocket over long polling for server efficiency, and choose WebSocket over SSE specifically when you need bidirectional communication, not just server-to-client push.

Checklist for this week:
- [ ] For a dataset you serve to many clients, check whether its request space can be discretized into reusable cache keys, the way geohash discretizes location.
- [ ] Identify one client-side piece of logic in a system you maintain that's effectively "hardcoded and risky to change" the way client-side tile-URL computation is here, and consider whether a thin server-side indirection would be worth the added latency.

## What the source doesn't tell you — community perspective (2025–2026)
- **Real Google Maps has moved substantially toward vector tiles in production**, which the chapter mentions only as a forward-looking "optimization" option rather than the default. Google's own "Vector Maps" rollout (announced publicly and progressively enabled across platforms in the years since) makes vector-based rendering (with client-side styling, smoother zoom, smaller payloads) the norm rather than the exception for modern map products — worth treating the chapter's raster-tile-first framing as somewhat dated relative to current industry practice, even though the chapter does correctly anticipate the direction.
- **H3 (Uber's hexagonal grid, also referenced in Chapter 1's community notes) is increasingly used for routing/traffic-aggregation tiling instead of geohash-style rectangular tiles**, specifically because hexagonal cells have more uniform neighbor-adjacency properties — relevant here too, since this chapter's routing tiles and map tiles both use a geohash-style rectangular scheme.
- **Production-grade routing engines (OSRM, GraphHopper, Valhalla) are open-source, mature implementations of exactly the hierarchical-tile/contraction-hierarchy idea this chapter sketches conceptually.** Valhalla in particular is explicitly built around a multi-level tile hierarchy very similar to what's described here, and is a good concrete reference for readers who want to see this chapter's "routing tiles at 3 resolution levels" idea implemented in real, inspectable code rather than described only at a conceptual level.

## Deeper commentary — how this applies to your setup specifically
For interview prep: this chapter is a strong test of whether you can decompose a famously complex real product into independent, separately-scalable subsystems (location ingestion, static content serving, graph search) rather than trying to design "Google Maps" as one monolithic system — that decomposition instinct, demonstrated explicitly in Step 1's scoping conversation, is itself the skill being evaluated. For general learning: the hierarchical-tile pattern (fine detail locally, coarse detail globally, cross-referenced) is worth recognizing the next time you encounter any system facing the same "too much detail to search exhaustively, but can't afford to lose detail where it matters" tension — it shows up well outside mapping.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to explain, from memory, why the world's road network can't be represented as one graph, and what hierarchical routing tiles do about it.
- [ ] Be able to reproduce the tile-storage back-of-the-envelope estimate (trillions of tiles at the highest zoom level, discounted for uninhabited area) well enough to explain the reasoning, not just the final ~100PB number.
- [ ] Be able to state the client-vs-server tile-URL-computation tradeoff and argue both sides.
- [ ] Know Valhalla/OSRM/GraphHopper as real open-source systems implementing this chapter's hierarchical routing-tile idea.

## Questions / things to decide for your own vault
- Should a small ancestor-chain tile-hierarchy example (Figure 20's ETA/rerouting optimization) be the first runnable `Examples/` artifact for this source, given it's concrete and self-contained compared to the rest of the chapter's architecture-level content?

## Practice
- Exercises: [[Chapter 3 - Exercises]] · Answers: [[Chapter 3 - Exercises - Answers]]
- Quiz: [[Chapter 3 - Quiz]] · Answers: [[Chapter 3 - Quiz - Answers]]
- First-principles assignments: [[Chapter 3 - First-Principles Assignments]] · Answers: [[Chapter 3 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/system-design-interview-vol2/ch3` — see [[System Design Interview Volume 2 - Flashcards]]

## Video
- Search "Design Google Maps system design interview" on the authors' own ByteByteGo YouTube channel for an independent walkthrough of this exact design — omitted as a single hardcoded link since none could be verified live in this session.

## Sources (external, beyond the original material)
- [Valhalla open-source routing engine](https://valhalla.github.io/valhalla/) — real-world implementation of hierarchical routing tiles similar to this chapter's design.
- [Google Maps Platform — Vector Maps overview](https://developers.google.com/maps/vector-maps) — the production evolution toward vector tiles referenced above.
- [Uber H3 geospatial indexing](https://www.uber.com/blog/h3/) — alternative hexagonal tiling scheme, cross-referenced from Chapter 1's community notes.

## Footnotes
[^1]: Wikipedia. "Google Maps." Cited by the book for background on Google Maps' history and scale. 
[^2]: Statistics on Google Maps' 1 billion DAU and daily update volume (as of March 2021), cited by the book.
[^3]: Cited by the book for further detail on positioning systems and map projections, and later for Google Design's map-rendering inspiration.
[^4]–[^7]: Wikipedia. Cited by the book for examples of different map projection types (Figure 2).
[^8]: Cited by the book for geocoding via interpolation over GIS street-network data.
[^9]: Cited by the book for further detail on geohashing and its benefits, beyond Chapter 1's treatment.
[^10]: Cited by the book for HTTP keep-alive as the chosen client-server protocol for location updates.
[^11]: Google Maps Platform Directions API documentation. Cited by the book as the real-world API the navigation response format is modeled on.
[^12]: Wikipedia. "Adjacency list." Cited by the book for the in-memory graph representation discussion.
[^13]: Wikipedia. "CAP theorem." Cited by the book for the consistency/availability/partition-tolerance tradeoff behind the Cassandra choice.
[^14]: Cited by the book as the conceptual basis for Figure 18's graph-traversal-across-tiles diagram.
[^15]–[^16]: Cited by the book for further reading on ETA prediction and adaptive rerouting algorithms, outside the chapter's system-design scope.

## Claude's pick — what I'd flag as most important
- The single biggest idea in this chapter is that **discretizing continuous space into a finite, geohash-addressable grid is what makes caching possible at all** — it's the same trick underlying map tiles, routing tiles, and (from Chapter 1) geospatial search, and recognizing it as one reusable idea rather than three separate ones is the highest-leverage takeaway.
- The hierarchical routing-tile structure (fine/medium/coarse, cross-referenced) is a genuinely transferable systems-design pattern for "the right level of detail depends on the scope of the query," worth remembering well outside mapping.
- The chapter's honest, undecided framing of the client-vs-server tile-URL tradeoff is a good model of mature system design reasoning: not every decision has a clean "right answer," and naming the real cost on each side (latency vs. deployment risk) is often more valuable in an interview than picking a side confidently.

## Related
- Previous: [[Chapter 2 - Nearby Friends]]
- Next: [[Chapter 4 - Distributed Message Queue]]
- MOC: [[System Design Interview Volume 2 - MOC]] *(to be built after all chapters)*
- Cheat Sheet: [[System Design Interview Volume 2 - Cheat Sheet]]
