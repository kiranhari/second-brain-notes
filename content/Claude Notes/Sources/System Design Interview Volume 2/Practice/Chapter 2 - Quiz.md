---
title: "Chapter 2 — Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 2 — Quiz

Multiple choice, 4 options each. No answers in this file. Answers: [[Chapter 2 - Quiz - Answers]]

## Medium

**M1.** Why is peer-to-peer connectivity rejected as the design for Nearby Friends?
A. Peer-to-peer connections are illegal under GDPR
B. Mobile devices have flaky connections and tight power budgets, making many persistent direct connections impractical
C. Peer-to-peer requires a relational database
D. Peer-to-peer cannot support more than 2 users

**M2.** What is the role of the TTL on each entry in the Redis location cache?
A. It encrypts the location data after a fixed time
B. It auto-purges a user's cached location once they've been inactive long enough, refreshed on every update
C. It limits how many friends a user can have
D. It determines how often the WebSocket server restarts

**M3.** Why can the location cache not durably store data?
A. Redis does not support persistence under any configuration
B. The feature only needs the user's current location; losing it briefly on a crash just means a short refill gap, which is an acceptable tradeoff
C. Durable storage is illegal for location data
D. The location history database already makes durability redundant for all purposes

**M4.** What does "draining" mean when removing a WebSocket server node?
A. Deleting all data in the location cache
B. Marking the node so no new connections route to it, while allowing existing connections to close naturally before removal
C. Reducing the TTL on all cache entries
D. Forcibly disconnecting all clients immediately

## Hard

**H1.** Why does adding 2 new servers to the pub/sub hash ring cause more disruption than replacing one dead server?
A. Adding servers requires a full database migration
B. A ring resize reassigns many existing channels to different servers, triggering a wave of resubscriptions, while replacing one server only moves that server's own channels
C. New servers cannot join an existing ring without downtime
D. Replacing a dead server requires the same ring-wide redistribution as adding new servers

**H2.** The chapter calculates the pub/sub cluster's bottleneck resource. What is it, and why?
A. Memory, because 200GB exceeds any single server's capacity by a huge margin
B. CPU/network throughput, because pushing ~13 million messages/sec exceeds a conservative per-server estimate far more than the ~200GB memory requirement exceeds a single server's RAM
C. Disk I/O, because all messages are persisted to disk
D. There is no real bottleneck; a single server suffices for both memory and CPU

**H3.** Why does the client subscribe to every friend's pub/sub channel on initialization, including inactive friends?
A. Redis requires all channels to be created at startup
B. It simplifies the design — creating a channel is cheap, and inactive friends cost only a small amount of memory, avoiding the complexity of dynamically subscribing/unsubscribing as friends go on/offline
C. Inactive friends' channels are required for billing purposes
D. It is mandated by the WebSocket protocol specification

## Very Hard

**V1.** Why does the book argue that a pub/sub cluster should be operated more like a stateful storage cluster than a stateless API tier, even though pub/sub messages themselves are never persisted?
A. Because Redis pub/sub always persists messages to disk internally
B. Because the per-channel subscriber list is real state tied to a specific server, and moving it (via resize) requires coordinated resubscription across all affected clients
C. Because stateless servers cannot use consistent hashing
D. Because pub/sub servers require manual IP address assignment

**V2.** The chapter claims a hard friend cap (e.g., 5,000) prevents "whale user" hotspots. Why would this reasoning fail for a follower-model platform (e.g., a celebrity with millions of followers) even using the same sharding/pub/sub design?
A. Follower models cannot use WebSockets at all
B. A celebrity's single channel would need to be read by millions of subscribers, concentrating load on whichever single pub/sub server hosts that one channel, unlike the bounded, bidirectional friend case
C. Followers do not require location updates, so the problem does not apply
D. Follower models always use peer-to-peer connections instead of pub/sub

**V3.** Combining the Erlang/BEAM discussion with the rest of the chapter: why would replacing Redis pub/sub with a per-user Erlang process mesh plausibly reduce, rather than just relocate, the "stateful resize is risky" problem described earlier?
A. Erlang processes cannot be distributed across multiple servers, avoiding the need for resizing altogether
B. BEAM's native process distribution and supervision primitives are designed for exactly this kind of large-scale, dynamic membership coordination, potentially making rebalancing a built-in, well-tested capability rather than a bespoke consistent-hashing-plus-service-discovery system the team must build and operate itself
C. Erlang eliminates the need for any subscriber tracking whatsoever
D. Erlang processes do not require a load balancer
