---
title: "Chapter 2 — Nearby Friends"
book: "[[System Design Interview Volume 2 - MOC|System Design Interview, Volume 2]]"
chapter: 2
tags: [book-notes, system-design, geospatial, distributed-systems, realtime]
status: done
---

# Chapter 2 — Nearby Friends

> [!cite] Source reference
> *System Design Interview: An Insider's Guide, Volume 2* — Alex Xu & Sahn Lam. Chapter 2: "Nearby Friends," pages 58–89. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Nearby Friends looks like Chapter 1's Proximity Service but is a fundamentally different problem because the data is dynamic (every friend's location changes every few seconds), which forces a push-based, stateful, pub/sub-routed real-time design instead of a stateless, cacheable, pull-based one.

## Why this matters
This chapter directly builds on Chapter 1's geohash vocabulary (reused in the "nearby random person" extension) while introducing an entirely new set of concerns: WebSockets, stateful server scaling, Redis pub/sub as a routing layer, consistent hashing for distributing channels, and the operational realities of resizing a stateful cluster. These ideas — especially pub/sub fan-out and stateful-server scaling — recur throughout the rest of the book wherever "push updates to many subscribers in real time" shows up (e.g., notification and chat systems in other chapters of this series).

## Direct quotes from the source
> [!quote] On why this isn't just Proximity Service again
> "In proximity services, the addresses for businesses are static as their locations do not change, while in 'nearby friends' data is more dynamic because user locations change frequently."

> [!quote] On why peer-to-peer doesn't work
> "This solution is not practical for a mobile device with sometimes flaky connections and a tight power consumption budget, but the idea sheds some light on the general design direction."

> [!quote] On treating the pub/sub cluster as stateful
> "However, there are indeed states stored in the pub/sub servers for the channels. Specifically, the subscriber list for each channel is a key piece of the states tracked by the pub/sub servers... In this sense, a pub/sub server is stateful, and coordination with all subscribers to the server must be orchestrated to minimize service interruptions."

> [!quote] On the Erlang alternative
> "The power of Erlang lies in its lightweight processes. An Erlang process is an entity running on the BEAM VM. It is several orders of magnitude cheaper to create than a Linux process. A minimal Erlang process takes about 300 bytes, and we can have millions of these processes on a single modern server."

## The chapter in full (so you never need to go back to the source)

### Step 1 — Requirements
"Nearby" means within a configurable 5-mile straight-line distance (travel distance around obstacles like rivers is explicitly out of scope). Scale assumption: 1 billion total users, 10% (100 million DAU) use the feature. Location history must be stored (useful for ML, not for the feature itself). Inactive friends (no update for 10+ minutes) disappear from the list rather than showing a stale last-known location. Privacy/GDPR is explicitly waved off "for simplicity."

**Functional requirements:** show nearby friends with distance + last-update timestamp; refresh the list every few seconds.

**Non-functional requirements:** low latency for location updates; reliability with occasional acceptable data loss; **eventual consistency** is fine — a few seconds of replication lag in the location store doesn't matter.

**Back-of-the-envelope estimation:** location refresh interval is 30 seconds (chosen because average human walking speed, ~3-4 mph, makes a sub-30-second refresh unnecessary for a 5-mile radius feature). Concurrent users = 10% of 100M DAU = 10 million. Location update QPS = 10 million / 30 ≈ 334,000 — this single number is the crux of the whole chapter's scaling problem.

### Step 2 — High-level design
Unusually, the book does high-level design *before* API design here, because the communication pattern (push, not request/response) has to be settled first before the APIs make sense.

**Why not peer-to-peer?** Conceptually simplest: each user holds a persistent connection to every nearby friend directly. Rejected because mobile devices have flaky connections and tight power budgets — maintaining many direct connections is exactly the kind of thing a mobile OS's battery management actively fights.

**Shared-backend responsibilities:** receive location updates from all active users; for each update, find which active friends should receive it and forward it to their devices; drop updates to friends beyond the distance threshold.

**Why "simple" breaks at scale.** With 10M active users updating every 30s (333K updates/sec), and assuming ~400 friends per user with ~10% online and nearby, the backend must forward 333K × 400 × 10% = **13 million location updates per second**. This single calculation is why the rest of the chapter exists — a naive request/response design cannot absorb this fan-out.

**Proposed architecture (Figure 4), built first at lower scale, then scaled in the deep dive:**
- **Load balancer** — sits in front of both the stateless RESTful API servers and the stateful WebSocket servers.
- **RESTful API servers** — stateless, handle auxiliary CRUD (add/remove friend, profile updates) — ordinary, not discussed further.
- **WebSocket servers** — stateful cluster; each client holds one persistent WebSocket connection to one server. Handles two jobs: (1) forwarding real-time location updates to subscribed friends, and (2) client initialization — seeding a newly-connected client with all currently-online nearby friends' locations.
- **Redis location cache** — most recent location per active user, with a TTL that is refreshed on every update; expiry = inactivity = the user drops out of the feature automatically.
- **User database** — user profiles + friendship graph (relational or NoSQL).
- **Location history database** — stores historical location data; not used by the live feature itself, only by downstream consumers (e.g., ML).
- **Redis pub/sub server** — the routing layer. Each user has a cheap, dedicated pub/sub channel; a location update is published to the sender's channel, and the sender's online friends' WebSocket connection handlers (each subscribed to that channel) receive it and compute distance locally before deciding whether to forward it to their own client.

**The periodic-update flow, end to end (Figure 7/8):**
1. Client sends a location update over its existing WebSocket connection.
2. Load balancer routes it to the correct WebSocket server (the one holding that client's persistent connection).
3. That server saves the update to the location history DB,
4. ...updates the location cache (refreshing the TTL) and the connection handler's own in-memory copy of the user's location (steps 3–5 can run in parallel),
5. ...and publishes the update to the sender's own Redis pub/sub channel.
6. Redis pub/sub fans the message out to every subscriber of that channel — i.e., every one of the sender's friends who is currently online (each friend's WebSocket connection handler is subscribed to the sender's channel, regardless of whether the sender's updates currently fall within range).
7. Each subscribing connection handler computes the distance between the sender (location in the message) and that friend (location cached in the handler's own memory).
8. If within radius, forward the new location + timestamp to that friend's client; otherwise, silently drop it.

With 400 friends/user and 10% assumed online+nearby, this means ~40 forwarded updates per user update — the per-event fan-out number that, multiplied across 333K updates/sec, produces the earlier 13M/sec total.

**API design**, now that the push model is settled: WebSocket APIs for (1) periodic location update (client → server, no response needed), (2) receiving a friend's location update (server → client, push), (3) WebSocket initialization (client sends initial location, receives all online nearby friends' data back), (4) subscribe to a new friend (triggered when a friendship is created), (5) unsubscribe from a friend. HTTP APIs cover ordinary CRUD (add/remove friend, profile) and aren't detailed.

**Data model.** Location cache: `user_id → {latitude, longitude, timestamp}` in Redis — chosen specifically because the feature only ever needs the *current* location, so durability doesn't matter, TTL gives free auto-purge of inactive users, and losing the cache entirely (e.g., a crash) just means a brief, acceptable gap while it refills from the next update cycle. Location history: `(user_id, latitude, longitude, timestamp)`, heavy write workload, horizontally scaled — Cassandra is the suggested fit, or a sharded (by user_id) relational database if Cassandra isn't available.

### Step 3 — Deep dive: scaling each component

**API servers.** Stateless, well-understood auto-scaling (CPU/load/I/O-based) — not elaborated further.

**WebSocket servers.** Also auto-scalable, but **stateful**, which changes how you remove a node: mark it "draining" at the load balancer (no new connections routed to it), wait for existing connections to close naturally (or force-close after a bounded wait), then remove it. The same care applies to rolling out new server software versions. The book's framing: effective auto-scaling of *stateful* servers is largely the load balancer's job, and modern cloud load balancers handle this well — it isn't something you build from scratch.

**Client initialization, in detail (on WebSocket connect):** update the location cache + the handler's in-memory copy → load the user's friend list from the user DB → batch-fetch all friends' cached locations (friends with expired/missing TTLs are simply absent, meaning inactive) → compute distances, return in-range friends' profile/location/timestamp over the WebSocket → **subscribe to every friend's pub/sub channel, active or not** (since channel creation is cheap, this avoids the complexity of subscribing/unsubscribing dynamically as friends come online/offline) → publish the user's own current location to their own channel.

**User database.** Doesn't fit on one instance at this scale; shard by user ID (a very standard technique). At true Facebook-scale, this data would likely be owned by a separate team behind an internal API rather than queried directly — functionally and performance-wise equivalent either way.

**Location cache sizing.** 10M active users × ≤100 bytes each fits easily in one modern Redis server's memory. But **334K writes/sec is too much for one server** — the fix is sharding the cache by user ID (location data per user is fully independent, so this is a clean, even split), optionally with a replica per shard for availability/failover.

**Redis pub/sub sizing — the chapter's real centerpiece calculation:**
- *Memory:* 100 million channels (10% of 1 billion users) × ~100 active friends/user × ~20 bytes of subscriber-tracking overhead per friend ≈ 200GB total. A 100GB server covers this with ~2 servers.
- *CPU:* the earlier 13M pushes/sec, conservatively assuming one server can push ~100,000 subscriber messages/sec, requires ~130 servers (130M/100K) — likely an overestimate, but the *direction* of the conclusion is what matters.
- **Conclusion: the pub/sub bottleneck is CPU/network throughput, not memory** — you need a distributed cluster sized by push-throughput headroom, not by channel count.

**Distributing channels across many pub/sub servers — consistent hashing + service discovery (Figure 9/10).** Since channels are independent, shard by publisher's user ID via a **consistent hash ring**. A lightweight service discovery component (etcd or ZooKeeper, used here for just two jobs: hold the current ring as a small key-value config, and let WebSocket servers subscribe to ring-update notifications) stores the ring; WebSocket servers cache a local copy and keep it fresh via that subscription, so hashing lookups don't hit the service discovery store on every message.

**Should the pub/sub cluster be scaled up/down daily like a normal stateless fleet?** No — even though the *messages* are stateless (never persisted, dropped immediately if there are no subscribers), the **subscriber list per channel is real state** living on specific servers. Moving a channel (because its server was resized away, added, or removed on the ring) means every subscriber to that channel must be told to unsubscribe from the old server and resubscribe on the new one. This makes the cluster operationally closer to a stateful storage cluster than a stateless API tier: **over-provision for peak with headroom**, and do deliberate resizes (not routine daily autoscaling) during low-traffic windows, because a resize triggers a wave of resubscriptions during which some updates may be missed (acceptable, but to be minimized).

**Resizing procedure:** decide the new ring size (provision new servers first if scaling up) → update the ring's value in service discovery → watch for (and expect) a CPU spike on the WebSocket cluster as resubscriptions cascade through.

**Replacing a single dead server** is comparatively low-risk — only that server's channels move, not a ring-wide redistribution — which matters because server failure is routine and needs a cheap, safe recovery path distinct from a deliberate full resize.

**Adding/removing friends live.** The client registers callbacks for friend-add/remove events; add triggers a subscribe-to-new-channel message to the WebSocket server (which also returns the new friend's current location if active); remove triggers unsubscribe. The same mechanism doubles as the subscribe/unsubscribe path for a friend opting in/out of location sharing generally.

**Users with many friends ("whale" users).** With a hard friend cap (the book cites Facebook's 5,000) and bidirectional friendship (not a celebrity-follower model with unbounded fan-in), a user's subscribers are naturally scattered across many WebSocket servers, and their own channel's extra load is absorbed by the "many tens" of pub/sub servers in the cluster — no single hotspot emerges because the cap bounds the worst case.

**Extension: "nearby random person" (not a stated requirement, framed as extra credit).** Reuses Chapter 1's geohash: create a pub/sub channel per geohash cell (Figure 12), and anyone opted into random-nearby-discovery subscribes to their current cell's channel. A user's location update publishes to their geohash's channel; all other subscribers (excluding the sender) receive it. The same boundary problem from Chapter 1 reappears here, with the same fix: subscribe to the current cell **and its 8 neighbors** (Figure 14) so border cases aren't missed.

**Alternative to Redis pub/sub: Erlang.** The book explicitly endorses Erlang (or Elixir, on the BEAM VM, with the OTP runtime libraries) as arguably *better* than the proposed Redis pub/sub design — but flags it as a niche hiring risk. The appeal: Erlang processes cost ~300 bytes and are orders of magnitude cheaper than OS threads/processes, so modeling each of the 10 million active users as its own lightweight Erlang process — with native, built-in subscription semantics forming a mesh between friends' processes — replaces the entire Redis pub/sub cluster with a distributed Erlang application. The tradeoff is explicit and non-technical: better fit for the problem, worse fit for most engineering orgs' hiring pool.

### Step 4 — Wrap-up (the book's own summary)
Core components: WebSocket (real-time client-server channel), Redis (fast current-location read/write), Redis pub/sub (routing layer for fanning updates out to online friends). The chapter built a lower-scale design first, then scaled each piece (API servers, WebSocket servers, the data layer, pub/sub servers), discussed the Erlang alternative, and extended the design to a "nearby random person" feature using geohash-keyed channels.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Push vs. pull design | Nearby Friends must push updates to subscribers; Proximity Service (Ch. 1) only needed pull/request-response |
| WebSocket server (stateful) | Holds a persistent per-client connection; scaling requires connection draining, not just adding/removing instances freely |
| Redis location cache | `user_id → {lat, lon, timestamp}` with TTL; durability not needed, used purely as current-state cache |
| Redis pub/sub | Lightweight per-user channel used as the fan-out routing layer for location updates |
| Consistent hashing + service discovery | Maps a channel (by publisher user ID) to a specific pub/sub server; service discovery (etcd/ZooKeeper) holds and broadcasts ring updates |
| Pub/sub server statefulness | Messages are stateless, but the subscriber list per channel is real state — resizing the cluster triggers mass resubscription |
| Draining | Marking a stateful node so no new connections route to it, letting existing ones finish before removal |
| Whale user | A user with many friends; bounded by a friend cap, so their load is naturally spread across many servers, not concentrated |
| Nearby random person extension | Geohash-keyed pub/sub channels (reusing Ch. 1's geohash), with the same 9-cell (self + 8 neighbors) boundary fix |
| Erlang/BEAM alternative | Lightweight (~300 byte) per-user processes with native subscription, replacing the entire pub/sub tier — better fit, harder to hire for |

## Explain it simply (the Feynman test)
Imagine a classroom where every kid wants to know, in real time, which of their friends are nearby on the playground. The dumb way is for every kid to personally run over and ask every friend "where are you?" constantly — that's peer-to-peer, exhausting, and doesn't scale as the playground gets more crowded.

A better way: the teacher (the backend) sets up one mailbox per kid. Whenever a kid's position changes, they drop a note in their own mailbox. Every one of that kid's friends has a standing instruction to check that mailbox (they're "subscribed" to it) — that's Redis pub/sub. When a note arrives, each friend looks at it, checks "is this person actually close to me right now?", and only tells their own device about it if yes.

The tricky part isn't the mailbox idea itself — it's that there are 10 million kids, and each one's mailbox has to live on *some* physical shelf (a specific pub/sub server). You use a predictable rule (consistent hashing) to know which shelf holds which mailbox, written down in a central notice board (service discovery) that everyone can check. The annoying part: if you ever need to add or remove shelves, every mailbox that moves means every friend checking that mailbox has to be told "it moved to shelf 7 now" — and if you have to move thousands of mailboxes at once (a big resize), that's thousands of "it moved" notices flying around at the same time, which is why you only do big resizes carefully, at quiet times.

## First-principles breakdown

**Claim: "A pub/sub message bus is 'stateless' in terms of the messages it carries, but the cluster hosting it is effectively stateful and must be scaled with the same care as a storage cluster."**

1. **State it plainly.** Even though no individual message is stored anywhere, *who is listening to what* is information that lives on a specific server and would be lost or disrupted if that server disappeared without a handoff.
2. **Ground truths this depends on.** (a) A subscription is a standing relationship (a pointer from a listener to a channel) that must be tracked somewhere in memory for the system to know where to deliver the next message — this tracking is unavoidable for any publish/subscribe system, regardless of implementation. (b) Any sharding scheme that maps channels to specific servers (here: consistent hashing) ties a channel's current location to a specific machine, so *that mapping itself* is state, separate from the message payloads.
3. **What's empirically grounded vs. asserted.** This isn't a property specific to Redis pub/sub — it's a necessary consequence of publish/subscribe as a pattern: any system that wants to route a message to "whoever currently cares about this topic" must maintain a live subscriber registry, and that registry is state by definition. The chapter's claim generalizes beyond its specific technology choice.
4. **Rebuild independent of the book's framing.** The real question isn't "is this message bus stateful or stateless" — it's "where does the system's state live: in the payload, or in the routing table?" Here, payloads are genuinely ephemeral (true statelessness), but the routing table (who's subscribed to what, and which server owns which channel) is real, durable-enough-to-matter state that needs the same operational discipline (planned resizes, draining, gradual rollout) as a database.
5. **Boundary condition the chapter doesn't flag explicitly.** The whole "treat it like a stateful storage cluster" argument assumes subscriptions are relatively long-lived (a friend stays subscribed for as long as the friendship exists, which is typically months/years). If an application's subscription churn were extremely high — subscribers constantly joining and leaving channels within seconds — the "avoid resizing, it's disruptive" argument would weaken, because the system would already be absorbing constant resubscription-like churn as a normal cost of operation, making a deliberate resize's incremental cost comparatively smaller.

## Visual representation

![Shared backend design](../System%20Design%20Interview%20Volume%202/Images/Fig3-SharedBackend.png)
*Figure 3 (book's original). A shared backend receives location updates and forwards them to relevant nearby friends, rejecting the impractical peer-to-peer alternative (Figure 2).*

```mermaid
flowchart LR
    U1[User's device] -->|peer-to-peer: N persistent\nconnections, one per friend| U2[Friend's device]
    U1b[User's device] -->|shared backend: 1 connection| B[Backend]
    B --> F1[Friend 1]
    B --> F2[Friend 2]
    B --> F3[Friend 3]
```

![High-level design](../System%20Design%20Interview%20Volume%202/Images/Fig4-HighLevelDesign.png)
*Figure 4 (book's original). Load balancer fronting stateless REST API servers and stateful WebSocket servers, backed by Redis location cache, Redis pub/sub, user DB, and location history DB.*

```mermaid
flowchart TD
    Client -->|HTTP: add/remove friend| LB[Load Balancer]
    Client -->|WebSocket: location updates| LB
    LB --> API[REST API servers\nstateless]
    LB --> WS[WebSocket servers\nstateful]
    API --> UserDB[(User DB:\nprofiles + friendships)]
    WS --> LocCache[(Redis: location cache\nTTL per user)]
    WS --> HistDB[(Location history DB\nCassandra)]
    WS --> PubSub[(Redis pub/sub:\none channel per user)]
    PubSub -.fan-out.-> WS
```

![Redis pub/sub fan-out](../System%20Design%20Interview%20Volume%202/Images/Fig6-RedisPubSub.png)
*Figure 6 (book's original). A location update is published to the sender's channel; each subscribing friend's WebSocket handler receives it and decides locally whether to forward it.*

```mermaid
sequenceDiagram
    participant C as Sender's client
    participant WS as WebSocket server
    participant PS as Redis pub/sub\n(sender's channel)
    participant H1 as Friend 1's handler
    participant H2 as Friend 2's handler
    C->>WS: location update
    WS->>PS: publish to own channel
    par fan-out to subscribers
        PS-->>H1: broadcast update
        PS-->>H2: broadcast update
    end
    H1->>H1: compute distance
    H2->>H2: compute distance
    H1-->>C: forward if in radius (via Friend 1's client)
    H2--xH2: drop if out of radius
```

![Consistent hashing for pub/sub channel placement](../System%20Design%20Interview%20Volume%202/Images/Fig9-ConsistentHashing.png)
*Figure 9 (book's original). A hash ring, stored in service discovery, maps each channel to one of several Redis pub/sub servers.*

```mermaid
flowchart TD
    SD[Service discovery\netcd / ZooKeeper] -->|holds + broadcasts| Ring[Hash ring:\np_1, p_2, p_3, p_4]
    Ring -->|cached locally, kept fresh\nvia subscription| WS1[WebSocket server]
    WS1 -->|hash publisher's user_id| Ring
    Ring -->|resolves to| P2[Redis pub/sub server p_2]
    WS1 -->|publish / subscribe| P2
```

![Geohash-keyed channels for nearby random person](../System%20Design%20Interview%20Volume%202/Images/Fig13-PublishNearbyRandom.png)
*Figure 13 (book's original). Reusing Chapter 1's geohash: a pub/sub channel per geohash cell, with the same 9-cell (self + 8 neighbors) boundary fix.*

## Worked example — built directly in your vault
This chapter is architectural/operational rather than algorithmic, so nothing was built as a runnable artifact. The consistent-hashing-plus-service-discovery pattern (Figure 9/10) is a strong candidate for a small `Examples/` script once the book's own dedicated consistent-hashing chapter (referenced here as "Part 1 of the System Design Interview book") is covered, so the example isn't built twice independently.

## Real-world implementation guide
1. Before building any "push update to N subscribers" feature, do this chapter's fan-out math first: (update rate) × (average subscriber count) × (fraction actually relevant/online) = total pushes/sec — this number alone tells you whether you need a dedicated pub/sub tier at all.
2. If you're choosing a message bus for per-user or per-topic channels, check whether your candidate technology treats subscriber lists as genuinely cheap to create (Redis pub/sub's design assumption) — if not, the "subscribe to everyone whether active or not" simplification from client initialization won't be affordable.
3. Explicitly classify any message-routing cluster you operate as stateless or stateful using this chapter's test: is there a subscriber registry that would need coordinated migration if a node left? If yes, treat resizing with the same operational care as a database cluster, not a stateless API tier.
4. If your team already has deep Erlang/Elixir expertise, this chapter is a credible argument for seriously evaluating it over a Redis-pub/sub-based design for exactly this class of problem (massive fan-out, many lightweight per-entity processes).

Checklist for this week:
- [ ] For one real-time "push to subscribers" feature you maintain or are designing, compute its actual fan-out number using this chapter's formula.
- [ ] Check whether that feature's message-routing layer is accidentally being scaled like a stateless tier when it's actually stateful (per this chapter's subscriber-registry test).

## What the source doesn't tell you — community perspective (2025–2026)
- **Redis pub/sub's lack of delivery guarantees is a frequently raised production concern not emphasized in this chapter.** Redis pub/sub (as opposed to Redis Streams) drops messages for any subscriber that's momentarily disconnected — there's no replay or persistence. Several production engineering blogs and Redis's own documentation explicitly recommend **Redis Streams** instead of plain pub/sub for cases needing at-least-once delivery or replay, which this "occasional data loss is acceptable" chapter doesn't need, but which is worth knowing as the standard alternative when that tradeoff *isn't* acceptable for your own system.
- **Real-world "nearby friends"-style features have increasingly moved toward purpose-built geo-messaging platforms** (e.g., PubNub, Ably, or cloud-native options like AWS IoT Core / API Gateway WebSockets with managed connection scaling) rather than hand-rolled Redis-pub/sub-plus-consistent-hashing stacks, trading some of this chapter's operational complexity for vendor cost and lock-in — a tradeoff worth naming explicitly when evaluating build-vs-buy for a similar feature today.
- **Erlang/Elixir's "hard to hire for" framing has softened somewhat with Elixir's growth via the Phoenix web framework**, which has brought a meaningfully larger pool of engineers familiar with the BEAM VM's concurrency model (even if not classic Erlang syntax) than when this reasoning was first common wisdom — worth re-litigating the hiring-risk tradeoff rather than assuming it's as severe as the chapter implies.

## Deeper commentary — how this applies to your setup specifically
For interview prep: the fan-out calculation (333K updates/sec × 400 friends × 10% online ≈ 13M pushes/sec) is the single number worth being able to reproduce from memory and explain *why* each factor is there — it's the concrete justification for every subsequent design decision in the chapter (sharding the cache, distributing pub/sub, treating pub/sub as stateful). For general learning: if you've ever built or maintained a feature with "notify all interested parties when X changes," this chapter's stateless-message-vs-stateful-registry distinction is directly transferable, independent of whether you used Redis, Kafka, or a cloud pub/sub service.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to state, from memory, why Nearby Friends needs a fundamentally different architecture than Proximity Service despite the surface-level similarity.
- [ ] Be able to reproduce the fan-out QPS calculation and explain what each factor represents.
- [ ] Be able to explain why a pub/sub cluster should be treated operationally like a stateful storage cluster, not a stateless API tier.
- [ ] Know Redis Streams as the alternative when delivery guarantees (not just best-effort) are required.

## Questions / things to decide for your own vault
- Should a consistent-hashing example be built once the book's own dedicated chapter on it is reached (referenced but not included in this volume), so the runnable example lives with the canonical treatment rather than being duplicated here?

## Practice
- Exercises: [[Chapter 2 - Exercises]] · Answers: [[Chapter 2 - Exercises - Answers]]
- Quiz: [[Chapter 2 - Quiz]] · Answers: [[Chapter 2 - Quiz - Answers]]
- First-principles assignments: [[Chapter 2 - First-Principles Assignments]] · Answers: [[Chapter 2 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/system-design-interview-vol2/ch2` — see [[System Design Interview Volume 2 - Flashcards]]

## Video
- Search "Nearby Friends system design Redis pub/sub" on the authors' own ByteByteGo YouTube channel or Gaurav Sen's channel for independent walkthroughs of this exact design — omitted as a single hardcoded link since none could be verified live in this session.

## Sources (external, beyond the original material)
- [Redis Streams documentation](https://redis.io/docs/latest/develop/data-types/streams/) — the delivery-guaranteed alternative to plain Redis pub/sub, relevant to the "what the source doesn't tell you" section above.
- [Elixir / Phoenix Framework](https://www.phoenixframework.org/) — modern on-ramp to BEAM-VM concurrency referenced in the Erlang-hiring discussion above.

## Footnotes
[^1]: Facebook. Referenced by the book as the real-world inspiration for the "Nearby Friends" feature (Figure 1).
[^2]: Redis Pub/Sub documentation. Cited by the book for channel mechanics. https://redis.io/docs/latest/develop/interact/pubsub/
[^3]: Cited by the book for the hash table + linked list subscriber-tracking data structure Redis uses per channel.
[^4]: etcd. Cited by the book as a popular service discovery option. https://etcd.io/
[^5]: Apache ZooKeeper. Cited by the book as a popular service discovery option. https://zookeeper.apache.org/
[^6]: Cited by the book for consistent hashing / hash ring mechanics, cross-referenced to "Part 1 of the System Design Interview book."
[^7]: Erlang programming language. https://www.erlang.org/
[^8]: Elixir programming language. https://elixir-lang.org/
[^9]: BEAM (Erlang virtual machine). Cited by the book for Erlang's lightweight-process model.
[^10]: OTP (Open Telecom Platform, Erlang's runtime libraries). https://www.erlang.org/doc/

## Claude's pick — what I'd flag as most important
- The fan-out math (333K × 400 × 10% ≈ 13M/sec) is the load-bearing calculation of the whole chapter — every subsequent design decision traces back to it, and being able to reconstruct it from the requirements is more valuable than memorizing the final architecture diagram.
- The "stateless messages, but stateful subscriber registry" distinction is the single most transferable idea here — it generalizes to any pub/sub, message-bus, or fan-out system you'll ever operate, well beyond Redis specifically.
- The explicit, non-defensive treatment of the Erlang alternative ("this is probably better, but hiring is the real constraint") is a good model for how to discuss tradeoffs honestly in an interview — technical merit and organizational reality are both legitimate inputs to a design decision.

## Related
- Previous: [[Chapter 1 - Proximity Service]]
- Next: [[Chapter 3 - Google Maps]]
- MOC: [[System Design Interview Volume 2 - MOC]] *(to be built after all chapters)*
- Cheat Sheet: [[System Design Interview Volume 2 - Cheat Sheet]]
