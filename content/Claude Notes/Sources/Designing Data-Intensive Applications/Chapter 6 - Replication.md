---
title: "Chapter 6: Replication"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 6
tags: [book-notes, replication, distributed-systems, crdt, consistency, beginner-friendly]
status: done
---

# Chapter 6: Replication

> [!cite] Source reference
> *Designing Data-Intensive Applications*, 2nd Edition, Martin Kleppmann & Chris Riccomini. O'Reilly Media. Chapter 6: "Replication." Source: the user's uploaded PDF.

> [!summary] One-line takeaway
> Replication (single-leader, multi-leader, or leaderless) is simple in concept but hard in practice, because every design decision trades consistency against availability and latency, and the "eventual" in eventual consistency hides real, user-visible anomalies you have to deliberately design around.

## Prerequisite concepts (read this first if you are new to this topic)

- **Replica.** One copy of the data, stored on one node, connected to the others over a network.
- **Node.** One machine (physical or virtual) participating in a distributed system (from Chapter 1).
- **Write-ahead log (WAL).** An append-only log of pending changes, written before the real data structure is modified, used to recover after a crash (from Chapter 4).
- **Idempotence.** A request that can be safely repeated without changing the end result beyond the first application (from Chapter 5).

## Why this chapter matters

Chapter 1 named "distributed vs. single-node" as a core trade-off; this chapter is the first deep technical payoff of that trade-off, how do you actually keep multiple copies of the same data correctly updated? Every later chapter on sharding (7), transactions (8), distributed-systems failure modes (9), and consensus (10) assumes you already understand single-leader, multi-leader, and leaderless replication, and the specific consistency anomalies (read-your-writes, monotonic reads, consistent prefix reads) this chapter names precisely.

## Direct quotes from the source

> [!quote] On why replication is hard
> "If the data that you're replicating does not change over time, replication is easy; you just need to copy the data to every node once, and you're done. All the difficulty in replication lies in handling changes to replicated data."

> [!quote] On why backups still matter with replication
> "Replicas quickly reflect writes from one node on other nodes, but backups store old snapshots of the data so that you can go back in time. If you accidentally delete some data, replication doesn't help since the deletion will also have been propagated to the replicas."

> [!quote] On eventual consistency
> "The term 'eventually' is deliberately vague; in general, there is no limit to how far a replica can fall behind."

> [!quote] On what makes writes concurrent
> "It doesn't matter whether the writes literally happened at the same time... What matters is whether one write occurred in a state where the other write had already taken effect."

> [!quote] On the real meaning of last-write-wins
> "The real meaning of LWW is this: when the same record is concurrently written on different leaders, one of those writes is randomly chosen to be the winner and the other writes are silently discarded, even though they were successfully processed by their respective leaders."

> [!quote] On the resilience of leaderless systems
> "At its core, the resilience of a leaderless system comes from the fact that it doesn't distinguish between the normal case and the failure case."

## The chapter in full (so you never need to go back to the source)

### Why replicate, and backups vs. replication

Replication keeps the same data on multiple networked machines, for geographic proximity (lower latency), fault tolerance (availability/durability), and read scaling (spreading read load). This chapter assumes the whole dataset fits on one machine (Chapter 7 relaxes that with sharding). Replication and backups are complementary, not substitutes: replication propagates changes (including accidental deletions) nearly instantly to every replica, while backups preserve old snapshots specifically so you can recover from exactly that kind of mistake. Backups are sometimes a literal step in setting up new replicas; archived replication logs can double as a backup mechanism.

### Single-leader replication

One replica is the **leader** (primary/source); clients must send writes there, and the leader applies them locally before sending a stream of changes (a replication log) to its **followers** (read replicas/secondaries/hot standbys), which apply writes in the same order the leader did. Reads can go to the leader or any follower, but only the leader accepts writes (Figure 6-1). This is extremely widely used (built into PostgreSQL, MySQL, Oracle Data Guard, SQL Server Always On; also MongoDB, DynamoDB, Kafka, DRBD; and the basis of consensus algorithms like Raft used in CockroachDB, TiDB, etcd). The older term "master-slave" means the same thing but should be avoided, it's widely considered offensive.

**Synchronous vs. asynchronous replication.** Synchronous: the leader waits for a follower's acknowledgment before confirming success to the client, guaranteeing that follower has an up-to-date copy, at the cost that an unresponsive synchronous follower blocks all writes entirely. Because of this, it's impractical to make *every* follower synchronous (any single outage would halt the whole system); the realistic middle ground is **semisynchronous** (one synchronous follower, others asynchronous, promoting a different follower to synchronous if the current one goes down, guaranteeing an up-to-date copy exists on at least the leader plus one follower) or a **quorum** (a configurable majority of replicas updated synchronously). Fully asynchronous replication means a leader failure can lose any writes not yet propagated (not fully durable despite being "confirmed"), but lets the leader keep processing writes even if every follower has fallen behind, a trade-off widely accepted in practice, especially with many or geographically distributed followers.

**Setting up new followers** can't just be a raw file copy (the database keeps changing underneath you mid-copy). The real process: take a consistent snapshot of the leader at a known point (most databases support this, sometimes via third-party tools like Percona XtraBackup); copy that snapshot to the new follower; have the follower request every change since that snapshot's exact log position (PostgreSQL's log sequence number, MySQL's binlog coordinates/GTIDs); once it's processed that backlog, it's "caught up" and can continue following live changes. Tools like WAL-G (Postgres/MySQL/SQL Server) and Litestream (SQLite) archive the replication log plus periodic snapshots to object storage, letting this same snapshot-plus-catch-up process double as disaster recovery.

**Databases backed by object storage** is newer material: using S3/GCS/Azure Blob not just for backups but to serve live queries directly. Benefits: object storage is cheap (letting a database put rarely-queried data there while serving the hot working set from memory/SSD/NVMe); it offers very high durability and multi-zone/region replication built in; its conditional-write (compare-and-set) feature can implement transactions and leader election directly; and sharing one object store across multiple databases simplifies data integration (especially with open formats like Parquet/Iceberg). Real trade-offs: much higher read/write latency than local disk or EBS-style virtual block devices; per-API-call fees forcing batching (which itself adds latency); objects are often immutable, making random writes inside a large object expensive; and most object stores lack a standard filesystem interface (FUSE-based mounts exist but commonly lack POSIX features like non-sequential writes or symlinks). Systems handle this via tiered storage (hot data on fast local storage, cold data in the object store) or by keeping only the WAL on fast, low-latency storage (Amazon EBS, Neon's Safekeepers) while the rest lives in the object store. The most extreme form is a **zero-disk architecture (ZDA)**: nodes persist everything to object storage and use local disk/memory purely as a cache, so nodes themselves become stateless, dramatically simplifying operations (WarpStream, Confluent Freight, Bufstream, Redpanda Serverless, most modern cloud warehouses, and SlateDB all work this way).

**Handling node outages.** Follower failure is the easy case (**catch-up recovery**): a follower's own log of received changes tells it the last transaction it processed before the fault, so on reconnecting it just requests everything since that point. This can strain both nodes if the backlog is large; the leader also faces a genuine trade-off between retaining its log indefinitely for a long-offline follower (risking running out of disk) or discarding it (forcing that follower to restore from a full backup instead). Leader failure is harder (**failover**): one follower must be promoted, clients redirected, other followers repointed. Automatic failover typically: (1) detects the leader is down, usually via a timeout (imperfect by nature, since there's no foolproof way to distinguish a crash from a slow network); (2) elects a new leader (by majority vote among replicas, or appointment by a controller node, a genuine instance of the consensus problem, Chapter 10; ideally the replica with the most up-to-date data, to minimize loss); (3) reconfigures the system (clients redirected; the old leader, if it comes back, must be forced to recognize it is now a follower). Failover is genuinely fraught: async replication means the new leader may be missing recently-committed writes that get silently discarded when the old leader rejoins (a real GitHub incident is cited: an out-of-date MySQL follower, promoted to leader, reused primary keys already used by a shared Redis store, leaking private data to the wrong users); **split brain** (two nodes both believing they're leader) can corrupt or lose data if not safely resolved (the safety mechanism for this, forcibly shutting down a node, is called **fencing**, and poorly designed fencing can itself shut down both nodes); and picking the right failure-detection timeout is a genuine balancing act (too long delays recovery; too short risks unnecessary failovers during a load spike or network glitch, which tend to make an already-struggling system worse). Given these real risks, many operations teams deliberately prefer manual failover even when automatic failover is available.

### Implementation of replication logs

**Statement-based replication** forwards the literal write statement (INSERT/UPDATE/DELETE) to followers, which re-execute it. Breaks down with nondeterministic functions (`NOW()`, `RAND()`, unless the leader substitutes a fixed value before logging), statements depending on existing data or auto-incrementing columns (which require identical execution order across replicas), and side-effecting statements (triggers, stored procedures) unless fully deterministic. This is essentially the same underlying idea as event sourcing (Chapter 3) applied to replication, "state machine replication." MySQL used this before 5.1, and VoltDB still uses it by requiring deterministic transactions, but most databases now prefer other methods given how hard determinism is to guarantee reliably in general.

**Write-ahead log (WAL) shipping** reuses the exact storage-engine WAL from Chapter 4: the leader sends it across the network as well as to disk, and the follower replays it to build byte-for-byte identical files (used by PostgreSQL, Oracle). The downside: the WAL describes changes at a very low, storage-engine-specific level (which bytes changed in which disk blocks), tightly coupling replication to the storage engine's internal format. Practically, this often means leader and followers must run the *exact same* database software version, blocking the "upgrade followers first, then fail over" pattern for zero-downtime upgrades.

**Logical (row-based) log replication** decouples the replication log format entirely from the storage engine's physical format: a sequence of row-level change records (new column values for an insert; enough to identify the row, typically its primary key, for a delete; identifying info plus new values for an update). MySQL's row-based binlog and Postgres's logical-decoding-of-WAL both implement this. Being storage-engine-independent, logical logs stay backward compatible across software versions (enabling true zero-downtime upgrades) and are easier for external systems to parse directly, enabling **change data capture** (piping database changes to a data warehouse or a system building custom indexes/caches, covered further in Chapter 12).

### Problems with replication lag

Read-scaling (adding more asynchronous followers to spread read load) only works with *asynchronous* replication, synchronously replicating to many followers would make the whole system as fragile as its least-reliable follower. But asynchronous followers can return stale data if they've fallen behind, a temporary condition called **eventual consistency** (not unique to NoSQL, any asynchronously-replicated relational database's followers behave identically). "Eventually" is deliberately unbounded: lag is normally sub-second, but can grow to minutes under load or network trouble, at which point the following three anomalies stop being theoretical:

1. **Read-your-writes (read-after-write) consistency**: a user who just wrote data should always see their own write on reload, even if other users' writes may lag arbitrarily (Figure 6-3 shows the failure case: writing to the leader, then reading a stale follower that hasn't caught up yet, makes the user think their submission was lost). Techniques: read definitely-user-editable content (e.g., your own profile) from the leader/a synchronous follower, everything else from followers; track recent-write timestamps and route reads to the leader for a window after any write; or have the client remember its own last-write timestamp/log-position and require the serving replica to be at least that current (waiting or rerouting otherwise). Cross-device read-your-writes (desktop then mobile) is genuinely harder, since the device making a later read has no local memory of the other device's write timestamp, that metadata has to be centralized, and multi-region deployments add the extra wrinkle that different devices' network paths may route to entirely different regions.
2. **Monotonic reads**: guarantees a single user never sees time "go backward," i.e., never reads older data after having already read newer data, even across multiple sequential reads hitting different-lag followers (Figure 6-4's example: refreshing a page lands on a fresher replica, then a staler one, making a comment appear then vanish). Weaker than strong consistency but stronger than plain eventual consistency. Fix: route a given user's reads consistently to the same replica (e.g., chosen by a hash of their user ID), accepting the need to reroute if that replica fails.
3. **Consistent prefix reads**: guarantees that if writes happen in a causally-dependent order, readers see them in that same order. Figure 6-5's example (phrased as a vivid dialogue, "Mrs. Cake" answering before "Mr. Poons" has even asked, because her replica lags less) makes this concrete: an observer reading from differently-lagged shards can see an effect before its cause. Especially a sharded-database problem (Chapter 7), since independent shards have no single global write ordering by default. Mitigations: route causally-related writes to the same shard, or explicitly track causal dependencies (the "happens-before" concept this chapter returns to for leaderless replication).

**Solutions for replication lag, generally.** If "eventually consistent, even lagging minutes/hours" is genuinely fine for your application, great, don't over-engineer. If not, application-level workarounds (reading from the leader selectively, as above) are real options but genuinely easy to get subtly wrong. The simplest reliable path is choosing a database that itself guarantees strong consistency (linearizability, Chapter 10) and full ACID transactions (Chapter 8), treating the distributed system as if it were effectively single-node from the application's point of view, this is exactly the premise **NewSQL** systems are built on (contrasted with the early-2010s NoSQL movement's view that strong consistency was an acceptable casualty of scale). Even so, weaker-consistency replication remains genuinely useful in many cases: it's more resilient to network interruptions and has lower overhead than fully transactional systems, which is why the rest of the chapter explores it further.

### Multi-leader replication

Single-leader's core weakness: if you can't reach the leader, you can't write, at all. Multi-leader (active/active, bidirectional) replication lets more than one node accept writes, with each leader also acting as a follower of every other leader. Synchronous multi-leader degenerates into effectively single-leader behavior (a write blocked on cross-leader confirmation is no better off than routing straight to one leader), so the chapter (and most real systems) focuses on **asynchronous** multi-leader, where each leader keeps working independently even if its link to other leaders is down.

**Geographically distributed (geo-replicated) operation** is the main legitimate use case, rarely worth the complexity within a single region. With a leader per region (Figure 6-6), compared against single-leader across regions: *performance* improves (writes complete locally, with cross-region replication hidden from the user, instead of every write crossing the internet to one region's leader); *regional-outage tolerance* improves (each region keeps working independently when disconnected, syncing once reconnected, versus needing a cross-region failover); *network-fault tolerance* improves (a flaky inter-region link only delays replication, not live writes, versus single-leader where that same flaky link sits directly on the request's critical path); but *consistency* gets meaningfully weaker, multi-leader fundamentally cannot guarantee cross-record invariants like "this account balance never goes negative" or "this username is globally unique," since two leaders can each independently accept writes that are individually valid but jointly violate the constraint. This is a fundamental limitation of distributed systems, not an implementation gap, applications needing such invariants genuinely need single-leader (or the techniques in Chapter 8). Multi-leader is supported by MySQL, Oracle, SQL Server, YugabyteDB, sometimes as an external add-on (Redis Enterprise, EDB Postgres Distributed, pglogical), and because it's often a retrofit onto systems designed single-leader-first, it tends to interact awkwardly with auto-incrementing keys, triggers, and integrity constraints, earning a reputation as genuinely risky territory best avoided unless you need it.

**Replication topologies** describe which nodes send writes to which others. Two leaders only ever have one plausible topology (mutual). With more, options include **all-to-all** (every leader to every other, Figure 6-7c, most fault-tolerant since messages have alternate paths around a failed node), **circular** (Figure 6-7a, each node forwards to the next), and **star** (Figure 6-7b, generalizable to a tree, one root fans out to everyone). Circular/star topologies are fragile, one failed node interrupts the whole chain until manually reconfigured, while all-to-all tolerates a node failure gracefully, but introduces its own real problem: differing network speeds mean replication messages can **overtake** each other (Figure 6-8: an insert and a later update to that same row can arrive at a third node in the wrong order, as an "update to a nonexistent row" followed by the insert that should have come first). Plain timestamps can't reliably fix this (clocks aren't trustworthy enough, Chapter 9); the real fix is **version vectors** (covered later in this chapter for leaderless replication), though the book cautions many real multi-leader systems don't actually implement this well, so testing your specific database's real guarantees matters.

**Sync engines and local-first software** (new, deeper 2nd-edition material). A calendar app syncing across your phone, laptop, and other devices, each able to read/write offline, is architecturally multi-leader taken to its logical extreme: every device is its own "leader"/region, with replication lag potentially measured in hours or days (however long until the next internet connection). Real-time collaborative apps (Google Docs/Sheets, Figma, Linear) are the same pattern at much lower latency: every open browser tab is a replica, and the UI's responsiveness (no waiting for a round trip before showing your own edit) already makes this multi-leader, even without full offline support. A **sync engine** is the software library that captures local edits, sends them when online (or queues them offline), receives and merges remote collaborators' edits, and updates the UI, handling conflict resolution when needed. An app supporting continued offline editing (often sync-engine-powered) is **offline-first**; **local-first software** goes further, designed to keep working even if the original developer's own servers vanish entirely (achievable with an open sync protocol multiple providers can serve, Git being the chapter's own named example of a local-first, if non-real-time, system, syncable via GitHub, GitLab, or any other host).

**Sync engine trade-offs.** Advantages: near-instant UI responsiveness (some apps target rendering within a single 16ms frame at 60Hz, impossible if every interaction waits on a network round trip); offline support comes "for free," since from the sync engine's point of view, offline is just an unusually large network delay, not a separate mode; a simpler, more declarative programming model (local reads/writes essentially never fail, unlike the explicit error handling every server call needs per Chapter 5's RPC critique); and natural support for real-time collaborative UI updates when paired with reactive UI frameworks. The real limitation: sync engines work best when the user's *entire* relevant dataset can be downloaded and persisted locally in advance, fine for "all files one user created," not remotely feasible for "the entire catalog of an ecommerce site." The idea traces back to Lotus Notes in the 1980s (without the modern name); current implementations include proprietary-backend options (Google Firestore, Realm, Ditto) and open-source/local-first-friendly ones (PouchDB/CouchDB, Automerge, Yjs). Multiplayer video games solve a near-identical problem under the different name **netcode**, with its own, game-specific techniques the book doesn't pursue further.

### Dealing with conflicting writes

The core multi-leader/sync-engine problem: concurrent writes on different leaders can genuinely conflict (Figure 6-9: two users independently retitle the same wiki page to "B" and "C"; this simply can't happen in single-leader, since all writes are serialized through one node). Two writes are **concurrent** precisely when neither was "aware" of the other at the moment it was made, regardless of literal wall-clock timing (offline edits made hours apart can still be concurrent if neither device knew about the other's edit yet); what matters is purely whether one write happened in a state where the other had already taken effect.

Resolution strategies, in roughly increasing sophistication:

- **Conflict avoidance**: prevent conflicts structurally, e.g., always route a given record's writes through the same leader (not possible for an offline sync-engine client, but workable for geo-replicated server systems, e.g., routing each user's writes to their "home" region based on proximity). This breaks down the moment you ever need to reassign a record's designated leader (region failover, a user relocating), since a write mid-reassignment can still race and conflict.
- **Last write wins (LWW)**: tag every write with a timestamp, keep the highest. Simple, but the name is misleading, for genuinely concurrent writes, "most recent" is essentially arbitrary (it's really "random winner, other writes silently and permanently discarded," real data loss, not a neutral tiebreak). Fine if conflicts genuinely can't occur (insert-only, unique keys), risky otherwise; also dangerously sensitive to clock synchronization if real-world timestamps are used (a node with a fast clock can make its earlier-in-wall-time write incorrectly "win" over a later write from a correctly-clocked node), mitigated by using a logical clock instead (Chapter 10).
- **Manual conflict resolution**: store all concurrently-written values (**siblings**, e.g., both B and C) and surface them on the next read, resolved either in application code or by asking the user (as with a Git merge conflict). Used by CouchDB. Real downsides: it changes the database's API shape (a field becomes "usually one value, sometimes several"), it's genuinely burdensome to ask users to manually merge, and automatic merging done carelessly can itself misbehave badly, the book's concrete cited example: Amazon's old shopping cart merged sibling carts via set union, so removing an item on one device while another sibling still listed it caused the "deleted" item to reappear (Figure 6-10). Worse, if multiple nodes resolve the *same* conflict independently and inconsistently (B merged into "B/C" on one node, "C/B" on another), merging those two resolutions can itself conflict, producing genuinely absurd results like "B/C/C/B."
- **Automatic conflict resolution**: algorithms that merge concurrent writes into one consistent state automatically, guaranteeing all replicas that have seen the same set of writes converge to the identical state regardless of arrival order, called **strong eventual consistency** when paired with eventual consistency's base guarantee. Concrete type-specific merge strategies: text, track character-level insertions/deletions so all of them survive the merge (deterministic ordering for same-position concurrent inserts); collections (to-do lists, shopping carts), track insertions/deletions the same way, specifically fixing the Amazon-cart problem by correctly remembering that an item *was* deleted, rather than naively unioning; counters (e.g., like counts), track increments/decrements separately per sibling and sum them correctly, avoiding both double-counting and silently dropped updates; key-value maps, merge conflicting updates to the same key using one of the above strategies, with different keys merging independently. There are hard limits, though, some invariants (e.g., "this list never exceeds 5 items") simply cannot be preserved through concurrent merges without dropping something; but for most apps, especially anything inherently offline-first/local-first, automatic resolution is close to mandatory, and is usually the better default over bothering users.

**Two concrete families implement automatic merging**: **CRDTs (conflict-free replicated datatypes)** and **operational transformation (OT)**, different philosophies, comparable end results. The chapter's worked example (Figure 6-11): two replicas both start at "ice"; one prepends "n" -> "nice", the other appends "!" -> "ice!"; both must converge to "nice!". OT tracks plain numeric insertion *indexes* (n at index 0, ! at index 3) and must **transform** later-arriving operations' indexes to account for already-applied concurrent ones (applying "! at index 3" naively to "nice" would wrongly produce "nic!e"; it must be transformed to index 4 first). CRDTs instead give every character a unique, immutable ID and anchor insertions to "insert after ID X" rather than a numeric index, so concurrent insertions at the same logical position are simply ordered deterministically by ID, with no transformation step needed at all. The same two underlying techniques extend naturally to lists/arrays (treating elements like characters) and key-value maps. OT dominates real-time text collaboration (Google Docs); CRDTs appear in distributed databases (Redis Enterprise, Riak, Azure Cosmos DB) and in JSON sync engines on both sides (Automerge/Yjs use CRDTs; ShareDB uses OT).

**Types of conflict aren't always this obvious.** Figure 6-9's same-field overwrite is unambiguous. Subtler cases exist: a meeting-room booking system inserting a new record per booking (rather than updating a shared field) can still produce a genuine conflict (two overlapping bookings for the same room), even if each client checked availability before submitting, if the two submissions race closely enough. There's no single quick fix here; the book defers deeper treatment to Chapters 8 and 13.

### Leaderless replication

A third family: abandon the leader concept entirely, any replica directly accepts writes from clients. Historically one of the earliest replication approaches, it fell out of fashion during relational databases' dominance, then was revived by Amazon's internal **Dynamo** system (2007, the paper was published but the system itself never released publicly), giving rise to the term **Dynamo-style** for its open-source descendants (Riak, Cassandra, ScyllaDB). (Note: Amazon's *public* DynamoDB product is architecturally unrelated, it's actually single-leader, built on Multi-Paxos consensus.) Some leaderless systems have clients write directly to multiple replicas; others route through a **coordinator node** on the client's behalf, but crucially, that coordinator never enforces a fixed write order the way a leader would.

**Writing when a node is down.** No failover concept exists at all, since every replica is equal. A write goes to all replicas in parallel; if (say) 2 of 3 acknowledge, that's considered a success, the unavailable third replica simply misses it (Figure 6-12). When that replica recovers and starts serving reads again, it can return stale data, so reads *also* go to multiple replicas in parallel, with every written value tagged by version number/timestamp so the client can pick the most recent response across replicas, even if only one replica happened to have it. Catch-up mechanisms for the recovered node: **read repair** (a client noticing a stale response during a parallel read writes the newer value back to the stale replica, good for frequently-read values); **hinted handoff** (another replica temporarily stores writes meant for the unavailable node as "hints," delivered once it's back, covering values that are rarely read and so wouldn't otherwise get repaired); and **anti-entropy** (a background process that periodically diffs and reconciles data between replicas directly, with no particular ordering guarantee and potentially significant lag before it runs).

**Quorums, precisely.** With `n` total replicas, a write must be confirmed by `w` nodes and a read must query at least `r` nodes; as long as `w + r > n`, any read is guaranteed to overlap with at least one node from the write's confirming set, so it will see the latest value among the nodes it actually reads from (Figure 6-13). A common convention: `n` odd (often 3 or 5), `w = r = ceil((n+1)/2)` (a majority), though any `w`/`r` split satisfying the overlap condition works, majorities just happen to be the most common choice because they also tolerate up to `floor(n/2)` node failures. You can intentionally choose `w + r <= n` instead, trading a higher risk of stale reads for lower latency and better availability (e.g., `w = n, r = 1` suits read-heavy, rarely-written workloads, but then even one failed node blocks all writes).

**Quorums are not as absolute a guarantee as they sound.** Even with `w + r > n` properly configured, real edge cases weaken the guarantee: a failed node restored from an older replica's backup can drop the number of nodes actually holding the newest value below `w`; mid-rebalancing (Chapter 7), nodes can disagree about which `n` replicas even hold a given value, breaking the read/write set overlap; a read concurrent with an in-flight write may or may not observe it (two sequential reads could even see new-then-old, out of order); a write that only partially succeeds (below `w` acknowledgments) isn't rolled back on the replicas where it *did* land, so a "failed" write might still be partially visible later; real-time-clock-based LWW (as in Cassandra/ScyllaDB) can silently drop a write if another node's clock runs fast; and two genuinely concurrent writes landing in different orders on different replicas is itself a real conflict requiring resolution (covered next). The honest summary: quorums adjust the *probability* of stale reads, they are not an absolute guarantee, exactly as the multi-leader section already established for distributed consistency in general.

**Monitoring staleness** is comparatively easy in leader-based systems (subtract a follower's applied-write position from the leader's, directly measuring lag), but genuinely harder in leaderless systems, there's no fixed write order to measure a position against. The count of pending hinted-handoff writes is one rough health proxy, though not a clean, easily-interpreted metric.

**Single-leader vs. leaderless performance.** Reading from the leader guarantees freshness but concentrates read load there (unlike distributing reads across async followers, which trades freshness for throughput), suffers visible, user-noticed delay during any failover, and is directly exposed to the leader's own slowdowns. Leaderless systems' real advantage: because requests always go to multiple replicas in parallel and the system never has to decide "is this bad enough to trigger failover," one slow or unavailable replica barely affects response times at all (the client just uses whichever faster replicas respond, a technique called **request hedging**, directly reducing tail latency). This resilience specifically shines against **gray failures** (a node that isn't fully down, just degraded and unusually slow), which a leader-based system has to explicitly, riskily decide whether to treat as a failover trigger, a leaderless system simply never has to ask that question. Leaderless systems have their own real costs, though: hinted handoff itself adds load exactly when the system is already strained; bigger quorums (more replicas) mean waiting on more responses, raising the odds of hitting a slow one (quorums rarely exceed roughly 4-of-7 or 5-of-9 in practice for this reason); and a large-scale network partition can make forming any quorum at all impossible (mitigated by an explicit, riskier **sloppy quorum** option, accepting writes from any reachable node regardless of whether it's a "real" replica for that key, Riak/Dynamo's term; Cassandra/ScyllaDB call the equivalent setting consistency level `ANY`). Multi-leader replication can actually out-resilience leaderless against network partitions specifically (a write only ever needs its own local, possibly co-located leader), at the cost of potentially arbitrarily stale reads elsewhere; quorum reads/writes are explicitly framed as the practical middle ground between the two.

**Multi-region leaderless operation.** Cassandra/ScyllaDB route a multi-region write through a local **coordinator node**, which fans it out to all local-region replicas plus one replica per other region (which then fans out locally there), avoiding redundant cross-region traffic. Configurable **consistency levels** let you choose a quorum across all regions, a separate quorum per region, or just a local-region quorum (fastest, but most likely stale). Riak instead keeps `n` scoped to one region entirely, treating cross-region sync as its own, separately asynchronous, multi-leader-style background process.

**Detecting concurrent writes, precisely.** As in multi-leader replication, leaderless systems need to tell genuinely concurrent writes apart from simple overwrites, detectable immediately or only later, during read repair/hinted handoff/anti-entropy. The core concept is the **happens-before relation**: operation A happens-before B if B is causally aware of, or builds on, A in some way; two operations are **concurrent** precisely when *neither* happens-before the other. Crucially, this has nothing to do with literal physical simultaneity (the book draws an explicit, careful analogy to special relativity's light-speed causality limit, but clarifies that in real distributed systems, two operations can be "concurrent" even when the speed of light would technically have allowed one to influence the other, if the network itself was too slow or broken at the time for that awareness to actually propagate).

**Capturing happens-before, concretely, single-replica first:** the server keeps a version number per key, incremented on every write; a read returns every not-yet-overwritten sibling plus the latest version number; a write must include the version number from the client's *prior read* and must merge together every value it received in that read; on receiving a write, the server can safely discard every value at or below the included version number (already incorporated into the merge) but must keep anything with a *higher* version number (meaning it's concurrent with, not superseded by, the incoming write). The worked shopping-cart example (Figure 6-15/6-16, two clients alternately adding milk/eggs/flour/ham/bacon without full mutual awareness) walks through exactly this: the server correctly tracks which sibling values have been superseded versus genuinely concurrent at each step, so no item is ever silently lost, even though neither client is ever fully "caught up" with the other's latest state.

**Version vectors** generalize this same idea from one replica to many: instead of one version number per key, keep one version number *per replica, per key* (each replica increments its own counter on write, and tracks the latest counters it's seen from every other replica), collectively called a **version vector**. These are returned to clients on read and must be sent back on write (Riak encodes this as an opaque "causal context" string), letting the database correctly distinguish genuine overwrites from true concurrent siblings across multiple replicas, and making it safe to read from one replica and write back to a *different* one, siblings might be created in the process, but as long as they're merged correctly later, no data is ever silently lost. (A closely related but technically distinct concept is the **vector clock**; the book notes the difference is subtle and that version vectors specifically are the right structure for comparing replica state.)

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Leader / follower | The one replica accepting writes / the replicas that apply the leader's change stream |
| Synchronous / asynchronous replication | Leader waits for follower ack before confirming / doesn't wait |
| Semisynchronous | One synchronous follower, the rest asynchronous |
| Failover | Promoting a follower to leader after the old leader fails |
| Split brain | Two nodes both believing they are the leader at once |
| Fencing | Safety mechanism limiting/shutting down an old leader to prevent split brain |
| Statement-based / WAL / logical replication | Three ways to encode and ship the replication log |
| Change data capture | Piping a database's logical replication log to an external system |
| Eventual consistency | Replicas converge given enough time, with no fixed bound on "enough" |
| Read-your-writes consistency | A user always sees their own just-made write |
| Monotonic reads | A user never sees data go "backward in time" across sequential reads |
| Consistent prefix reads | Causally related writes are seen in the same order they happened |
| Multi-leader replication | More than one node accepts writes, each replicating to the others |
| Replication topology | The pattern of which nodes send writes to which others (all-to-all, circular, star) |
| Sync engine | A library that captures local edits, syncs them, and merges remote changes |
| Offline-first / local-first | Apps that keep working offline / that also outlive their own backend service |
| Concurrent writes | Neither write was aware of the other at the time it was made |
| Last write wins (LWW) | Highest-timestamp write kept; other concurrent writes silently discarded |
| Siblings | Multiple concurrently-written values for the same record, kept for later resolution |
| Strong eventual consistency | Eventual consistency plus a guarantee that replicas converge to the same state |
| CRDT / OT | Two families of algorithms for automatic, lossless conflict merging |
| Leaderless replication | Any replica can directly accept writes; no leader, no failover concept |
| Quorum (n, w, r) | Read/write success thresholds; w + r > n guarantees overlap with the latest write |
| Read repair / hinted handoff / anti-entropy | Three mechanisms for catching a replica back up after it missed writes |
| Request hedging | Using whichever replica responds fastest, reducing tail latency |
| Gray failure | A node that's degraded and slow, not fully down |
| Happens-before relation | A is causally aware of / builds on B; defines what "concurrent" means |
| Version vector | Per-replica, per-key version numbers used to detect concurrent writes across replicas |

## Explain it simply (the Feynman test)

Imagine three friends keeping a shared shopping list on separate notepads. **Single-leader** is: only one friend (say, Alex) is allowed to actually write on the "official" list; the other two copy whatever Alex writes down, in the same order. If you want to add milk, you have to tell Alex, who writes it first. **Multi-leader** is: all three friends can write on their own notepad whenever they want, and they periodically swap notes to catch each other up, which is great when Alex is out of town and unreachable, but creates a real problem if two friends both cross out "milk" and write something different in that same spot before comparing notes. **Leaderless** is: whenever you add something, you quickly tell two of the three friends directly (not routing through any one "official" keeper), and whenever you want to check the list, you ask two friends and trust whichever answer looks most recently updated.

**Eventual consistency**, simply: if you text three friends the same question at slightly different times (because your phone signal is spotty), for a little while they might have different answers if you ask them right now, but given enough time, they'll all eventually hear the full conversation and agree, "eventually" just means "we can't promise exactly when."

**CRDTs**, simply: imagine two people editing the same shared note by sticky notes, where each sticky note has its own unique, permanent serial number glued to its back. If you want to insert a new sticky note, you say "put this new one right after serial number 47," not "put this at position 3," because if someone else also just inserted a note near position 3, counting positions would get confused, but referring to an actual permanent ID never does, so both people's insertions can always be combined correctly without anyone needing to "fix" the other's numbering afterward.

## First-principles breakdown

**Claim: "Last write wins achieves consistency at the cost of data loss."** Decompose to fundamentals: LWW's actual mechanism is picking one timestamp-ordering as the canonical history and discarding every write that doesn't fit it, this is a storage-level decision made with zero knowledge of what either write actually *meant* to the application or user. "Consistency" here only ever means "all replicas agree on one final value," it says nothing about whether that final value reflects anyone's actual intent, two users' genuinely valid, non-conflicting edits (one writes a book's rating, one edits its description, if LWW is naively applied per-record rather than per-field) could still see one silently vanish purely because of unlucky clock timing. The hidden assumption worth flagging: LWW is a reasonable choice precisely when you've already independently established that conflicts genuinely can't carry meaningful, distinct intent worth preserving (insert-once, unique-key data is the chapter's own clean example), the moment real users can make two independently meaningful edits to the same record, LWW's "consistency" is actually just a tidy, forgettable way of describing silent, unrecoverable data loss.

**Claim: "A leaderless system's resilience comes from not distinguishing the normal case from the failure case."** The underlying mechanism: a leader-based system's fast path (read/write the one leader) and its failure path (detect leader is down, elect/promote a new one, reroute clients) are structurally *different code paths*, with the failure path only exercised rarely, under real production load, exactly when things are already going wrong, and exactly when a design flaw is most costly to discover. A leaderless system's "normal" operation already is "query multiple nodes in parallel and use whichever respond successfully," so a slow or dead node isn't a special case requiring a decision (fail over or not?), it's just one of the n nodes queried in parallel responding slower or not at all, which the exact same code path already handles by construction. This is a genuinely different engineering strategy than "build a robust failure-detection-and-recovery path," it's "design the normal path so failure literally looks the same as normal, slightly-slow operation," which is why gray failures (neither clearly up nor clearly down) are specifically where this design pays off most, a leader-based system must explicitly, riskily *decide* whether a gray failure counts as "failed enough" to fail over, a decision a leaderless system never has to make at all.

## Visual representation

![Figure 6-1 from the book: Single-leader replication](Images/Ch6-Figure-6-1-single-leader-replication.png)
*Figure 6-1 (the book's own diagram): all writes go to the leader, which streams changes to its followers; reads can go anywhere.*

```mermaid
flowchart LR
    Client1[Client: write] --> Leader[(Leader)]
    Leader -->|replication stream| F1[(Follower 1)]
    Leader -->|replication stream| F2[(Follower 2)]
    Client2[Client: read] -.-> Leader
    Client2 -.-> F1
    Client2 -.-> F2
```

![Figure 6-9 from the book: A write conflict caused by two leaders concurrently updating the same record](Images/Ch6-Figure-6-9-write-conflict.png)
*Figure 6-9 (the book's own diagram): User 1 and User 2 each retitle the same wiki page differently, on different leaders, neither aware of the other.*

```mermaid
flowchart TD
    Start([Choosing a replication model]) --> Q1{Need strong invariants\nlike unique usernames\nor non-negative balances?}
    Q1 -->|Yes| Single[Single-leader replication]
    Q1 -->|No| Q2{Need to keep writing\nwhile offline or disconnected?}
    Q2 -->|Yes| Multi[Multi-leader replication\nor a sync engine]
    Q2 -->|No| Q3{Need maximum resilience\nto gray failures and\nnetwork partitions?}
    Q3 -->|Yes| Leaderless[Leaderless replication\nwith quorum reads/writes]
    Q3 -->|No| Single
```

![Figure 6-12 from the book: Writing to a majority of replicas, reading from a majority](Images/Ch6-Figure-6-12-leaderless-quorum.png)
*Figure 6-12 (the book's own diagram): a write succeeds with 2-of-3 acknowledgments; the unavailable replica catches up later via hinted handoff and read repair.*

```mermaid
flowchart LR
    W[Write request] --> R1[Replica 1: OK]
    W --> R2[Replica 2: OK]
    W --> R3[Replica 3: offline, missed]
    R3 -.->|hinted handoff\nwhen it recovers| Catchup[Replica 3 catches up]
```

## Worked example - built directly in your vault

See [[Examples/Chapter 6 - Quorum Overlap Checker|Chapter 6 - Quorum Overlap Checker]] for a small, verified Python snippet that checks whether a given n/w/r combination satisfies the w + r > n quorum-overlap guarantee the chapter describes.

## Real-world implementation guide

Next time you're choosing or configuring replication for a real project:

1. **Name your actual requirement first**: do you need a cross-record invariant (unique usernames, non-negative balances)? That alone rules out multi-leader and leaderless for that specific data, per the chapter's own reasoning.
2. **If you pick single-leader, decide your failover policy explicitly**, automatic or manual, and write down your chosen leader-detection timeout and why, don't leave it at a database default without understanding the trade-off.
3. **If your app needs offline editing or real-time collaboration**, recognize this as the sync-engine/local-first use case directly, and decide up front whether CRDTs or OT (or an existing library implementing either) fits your data better.
4. **If you use a leaderless/Dynamo-style store**, write down your actual n/w/r values and verify w + r > n holds, don't assume a default configuration satisfies your consistency needs.

This week's checklist:
- [ ] Name one invariant in your current project (if any) that truly requires single-leader replication.
- [ ] Write down your database's actual replication mode (sync, async, semisync) and what that implies if the leader fails right now.
- [ ] If you've ever built an app with any offline functionality, check whether it had a real conflict-resolution strategy, or was silently relying on "last write wins by accident."

## What the book doesn't tell you - community perspective (2024-2025)

- Independent chapter write-ups and the book's own newly-added "Sync Engines and Local-First Software" section reflect a genuinely fast-moving area since the 1st edition; community discussion (e.g. around Automerge, Yjs, and newer entrants) continues to debate CRDT performance at scale versus OT's more mature real-time-editing track record, with no settled consensus as of 2024-2025 on which approach wins for which workload.
- Practitioner commentary on quorum systems (echoing footnoted sources like Peter Bailis's work on quantifying eventual consistency) stresses that real-world quorum configurations rarely hit the theoretical "majority" ideal in practice, operators often tune w/r away from strict majorities specifically to balance latency against staleness risk, and the chapter's own caution (quorums bound probability, not certainty) is widely echoed as the single most-missed nuance by teams new to Dynamo-style databases.
- The GitHub primary-key-reuse incident the chapter cites directly (stale follower promoted to leader, reusing already-used auto-increment IDs) remains a frequently-referenced cautionary tale in failover-design discussions, specifically because it shows how a replication bug can silently corrupt *other, nominally unrelated* systems (Redis, in that case) that share identifiers with the replicated database.

## Deeper commentary - how this applies to your setup specifically

For a personal or small project, you're almost certainly on single-leader replication by default (Postgres/MySQL/SQLite's standard mode), and that's the right choice unless you have a specific, named reason to need multi-leader or leaderless (offline support, extreme geographic distribution, or a need for every write to survive a regional outage). The one part of this chapter most likely to matter to you directly, even for a small project, is read-your-writes consistency: if you ever add a read replica for scaling, test explicitly whether a user can see their own just-made change immediately, this is the single most common way replication lag becomes a visible, confusing bug for real users.

## In your own words (fill this in yourself)

Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique across every source on learning from technical books, stronger than re-reading or highlighting.

> *(leave this blank until you've tried recalling the chapter yourself)*

## Practical / actionable takeaways

- [ ] Name your project's replication mode (single-leader/multi-leader/leaderless) and whether that was a deliberate choice or just a database default.
- [ ] If you have any read replicas, explicitly test read-your-writes consistency for at least one real user flow.
- [ ] If you ever build offline-capable or real-time collaborative features, name this as a sync-engine problem and research CRDT/OT libraries before hand-rolling conflict resolution.
- [ ] If you use a Dynamo-style store, write down your n/w/r values and verify they satisfy w + r > n.

## Questions / things to decide for your own vault

- Once Chapter 7 (Sharding) is done, should this chapter's "quorum" and "version vector" discussion get a forward cross-link, since sharding directly interacts with how many replicas (`n`) a given value actually has?
- Should a dedicated flashcard sub-deck distinguish CRDT vs. OT explicitly, given this chapter introduces both as genuinely different but easily-confused approaches to the same problem?

## Glossary (chapter-specific, beginner-oriented)

- **Zero-disk architecture (ZDA)** - a design where nodes persist all data to object storage and use local disk/memory purely as a cache, making nodes themselves stateless.
- **Netcode** - the game-development term for the equivalent of a sync engine, handling local responsiveness and reconciling other players' actions.
- **Causal context** - Riak's term for the encoded version vector a client must send back when writing, after a prior read.
- **Gray failure** - a node that is not fully down but is running in a degraded, unusually slow state.
- **Sloppy quorum** - accepting a write from any reachable node, even one that isn't normally a replica for that key, to preserve availability during a partition.

## Practice

- Exercises: [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 6 - Exercises]] - Answers: [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 6 - Exercises - Answers]]
- Quiz: [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 6 - Quiz]] - Answers: [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 6 - Quiz - Answers]]
- First-principles assignments: [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 6 - First-Principles Assignments]] - Answers: [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 6 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/ddia/ch6`, see [[Designing Data-Intensive Applications - Flashcards]]

## Video

"CRDTs: The Hard Parts", a talk by the book's own co-author, Martin Kleppmann, directly covering the CRDT material this chapter introduces. [Watch on YouTube](https://www.youtube.com/watch?v=x7drE24geUw)

## Sources (external, beyond the book)

- [Designing Data-Intensive Applications — 2. Distributed Data (Medium)](https://luuu-xu.medium.com/designing-data-intensive-applications-2-distributed-data-e9f715fd39c4)
- ["CRDTs: The Hard Parts" - Martin Kleppmann (YouTube)](https://www.youtube.com/watch?v=x7drE24geUw)

## Footnotes

[^8]: Mallory Knodel and Niels ten Oever. "Terminology, Power, and Inclusive Language in Internet-Drafts and RFCs." IETF Internet-Draft, August 2023. Archived at perma.cc/5ZY9-725E
[^14]: Jesse Newland. "GitHub Availability This Week." github.blog, September 2012. Archived at perma.cc/3YRF-FTFJ
[^39]: Martin Kleppmann, Adam Wiggins, Peter van Hardenberg, and Mark McGranaghan. "Local-First Software: You Own Your Data, in Spite of the Cloud." At ACM SIGPLAN Onward!, October 2019. doi:10.1145/3359591.3359737
[^45]: Giuseppe DeCandia, Deniz Hastorun, Madan Jampani, Gunavardhan Kakulapati, Avinash Lakshman, Alex Pilchin, Swaminathan Sivasubramanian, Peter Vosshall, and Werner Vogels. "Dynamo: Amazon's Highly Available Key-Value Store." At 21st ACM Symposium on Operating Systems Principles (SOSP), October 2007. doi:10.1145/1323293.1294281
[^46]: Marc Shapiro, Nuno Preguiça, Carlos Baquero, and Marek Zawirski. "Conflict-Free Replicated Data Types." At 13th International Symposium on Stabilization, Safety, and Security of Distributed Systems (SSS), October 2011. doi:10.1007/978-3-642-24550-3_29
[^56]: Jeffrey Dean and Luiz André Barroso. "The Tail at Scale." Communications of the ACM, volume 56, issue 2, pages 74-80, February 2013. doi:10.1145/2408776.2408794
[^58]: Leslie Lamport. "Time, Clocks, and the Ordering of Events in a Distributed System." Communications of the ACM, volume 21, issue 7, pages 558-565, July 1978. doi:10.1145/359545.359563

*(The book's Chapter 6 contains 65 numbered references in full; the ones above are the most load-bearing for quotes and claims used in this note. The complete reference list is preserved in the chapter's raw extracted text for this vault's own archival purposes.)*

## Claude's pick - what I'd flag as most important

- The "happens-before" definition of concurrency is the single most reusable concept in this chapter, it recurs, barely changed, in Chapter 8 (transaction isolation) and Chapter 10 (consistency and consensus), so it's worth internalizing precisely here rather than re-deriving it later.
- "Last write wins" is a genuinely dangerous phrase precisely because it sounds safe, internalizing that it actually means "random winner, silent data loss for the other write" is one of this chapter's most practically important reframings.
- The "Sync Engines and Local-First Software" section is new, fast-moving material (directly from the book's own co-author's ongoing research), worth treating as a living area to revisit, not a settled, textbook-stable topic the way single-leader replication now is.

## Related

- Previous: [[Chapter 5 - Encoding and Evolution]]
- Next: [[Chapter 7 - Sharding]]
- MOC: [[Designing Data-Intensive Applications - MOC]]
- Cheat Sheet: [[Designing Data-Intensive Applications - Cheat Sheet]]
