---
title: "Lecture 16 — Cache Consistency: Memcached at Facebook"
book: "[[MIT 6.824 Distributed Systems - MOC|MIT 6.824 Distributed Systems]]"
chapter: 16
tags: [book-notes, distributed-systems, caching, memcached, consistency, leases, mit-6824]
status: done
---

# Lecture 16 — Cache Consistency: Memcached at Facebook

> [!cite] Source reference
> *MIT 6.824: Distributed Systems (Spring 2020)* — Robert Morris (MIT CSAIL). Lecture 16: "Cache Consistency: Memcached at Facebook." Source: YouTube, `https://www.youtube.com/watch?v=Myp8z0ybdzM` (fetched via auto-generated transcript, full 1:18:00 lecture, fetched 2026-12-28). Course site: https://pdos.csail.mit.edu/6.824/. Assigned reading: Nishtala et al., "Scaling Memcache at Facebook," NSDI 2013.

> [!summary] One-line takeaway
> Facebook got huge capacity gains by bolting a dumb, database-agnostic lookaside cache (memcached) in front of MySQL, but that same simplicity — memcached knows nothing about the database — is exactly what forces Facebook to invent leases, gutter servers, and cold-cluster warm-up by hand to fix the races and overload problems the architecture creates.

## Why this matters
This is an **experience paper**, explicitly flagged by the lecturer as introducing no new algorithm or technique — its value is showing what a real company run into while pushing an off-the-shelf caching layer to planet-scale. It's a direct, practical sequel to the course's running theme of "replication helps performance but hurts consistency": where Lectures 3–15 studied principled systems designed from scratch for consistency (GFS, Raft, Frangipani, Spanner, FaRM), this lecture studies the opposite case — a system assembled from independently-designed pieces (MySQL + memcached) that don't know about each other, and all the consistency bugs that gap creates. It also directly sets up Lecture 17 (COPS, causal consistency), which asks what a from-scratch design would look like instead.

## Direct quotes from the source
> [!quote] On how to read this paper
> "we can argue about whether we like their design or we think it's elegant or a good solution but we can't really argue with how successful they've been so we do need to take them seriously"

> [!quote] On why memcached stays "dumb" (lookaside, not look-through)
> "memcache is like a completely separate piece of software that... doesn't know anything about databases... the front ends are often not really storing one for one database records in memcache... that knowledge is really only in the PHP code on the front end"

> [!quote] On what Facebook actually needs from consistency
> "sort of super up-to-date consistency in the sense of like linearizability is not actually important — what is important is that you don't cache stale data indefinitely... and if a user updates their own data... that user will see the changed data"

> [!quote] On why writes use delete, not update
> "it's not that you couldn't get this [update scheme] to work somehow, but it does require some careful thought to fix this problem... that was why they use invalidate instead of update"

> [!quote] On the thundering herd fix
> "what we'd really like is... for the first front end that misses to fetch the data and install it, and for the other front ends to just... take a deep breath and wait until the new data is cached — and that's just what their design does... they call it a lease"

> [!quote] On the paper's own moral
> "a lot of the complexity of the system [stems] from the fact that it was sort of put together out of pieces that didn't know about each other... caching is vital... absolutely vital... for many big operations to survive high load, and caching is not so much about reducing latency — it's much more about hiding enormous load from relatively slow storage servers"

## The chapter in full (so you never need to go back to the source)

### 1. Why read an "experience paper" at all
The lecturer frames this upfront: there's no new algorithm here. The value is in watching a real company back into a set of hard distributed-systems problems purely from trying to survive load, and in seeing their (imperfect, retrofitted) fixes. Three valid ways to read the paper, all offered by the lecturer: (a) a cautionary tale about not taking consistency seriously from the start; (b) an impressive story of extreme capacity from mostly off-the-shelf software; (c) an illustration of the fundamental tension between performance (gained via replication) and consistency (undermined by replication).

### 2. The generic evolution of a website's backend (architectures 1–4)
This is generic scaling folklore, not Facebook-specific, but it's the on-ramp to why Facebook ends up needing memcached at all:
- **Architecture 1 — single machine.** Apache + PHP + MySQL on one box. MySQL is a deliberate choice: it offers the SQL query language, full ACID transactions, and durable storage — "a very very nice setup" that "will take you a long way."
- **Architecture 2 — many front ends, one database.** As load grows, the *first* bottleneck is almost always PHP CPU time, not the database. Fix: add many stateless front-end web/PHP servers, but keep a **single** MySQL server behind them as long as possible — splitting the database across multiple servers early adds real pain (distributed transactions, routing logic) for a tool that single-server MySQL can still mostly absorb.
- **Architecture 3 — sharded database.** Eventually the single database server itself runs out of steam (a few hundred thousand reads/sec is roughly the ceiling for a full-featured MySQL server, with far fewer writes — and web workloads skew heavily read-dominated). Fix: shard the data across a rack of MySQL servers by key range (e.g. A–G, G–Q, ...). Front-end PHP code must now know how to route each query to the right shard. Costs: (a) re-sharding requires updating front-end routing logic; (b) a transaction spanning two shards needs two-phase commit or similar — "a pain and slow"; (c) a single **hot key** is still stuck on one server no matter how finely you shard — sharding only helps when load is spread roughly evenly across keys.
- **Architecture 4 — add a caching layer.** Rather than buying more (expensive) MySQL shards, put the same hardware budget into memcached servers instead, since memcached serves reads **at least 10× faster** than MySQL for a given amount of hardware. This is the architecture the rest of the lecture (and the paper) actually analyzes.

### 3. The lookaside-cache mechanics, and why memcached stays dumb
**Normal flow (Figure 2 of the paper):**
- **Read:** front end's `get(key)` library call hashes the key to pick a memcached server, sends an RPC. Hit → return value. **Miss** (`nil`) → front end queries MySQL directly, then issues a separate RPC to `set` the fetched value into memcached for next time.
- **Write:** front end sends the new value to MySQL directly (not to memcached). Once MySQL confirms, the front end sends a **delete** (not a `set`/update) for that key to memcached.

**Why a *lookaside* cache (vs. a *look-through* cache)?** A look-through cache would itself forward a miss to the database, install the result, and reply — this would simplify consistency reasoning, but memcached is deliberately kept **completely ignorant of MySQL** (or of any particular backing store). Two reasons given: (1) memcached is generic, reusable infrastructure not bound to any one database; (2) more fundamentally, what's cached is frequently **not** a 1:1 copy of a database row — front ends often cache *partially processed* results (e.g. pre-rendered HTML fragments, joined/aggregated query results), and that processing logic lives only in the PHP front-end code, never in memcached or MySQL. Memcached therefore cannot be taught to "know" how to refresh a key on its own — only the front end knows how.

**Why delete, not update, on a write?** This was a direct student question in the lecture, resolved with a concrete race:
- Client 1 sends `x++` (0→1) to the database, then plans to `set(x, 1)` into memcached.
- Meanwhile client 2 also increments: reads x from the DB (sees 1), sends `x++` (1→2) to the database, then `set(x, 2)` into memcached.
- If client 1's slow `set(x, 1)` lands *after* client 2's `set(x, 2)`, memcached is left holding **1** forever, even though the database correctly holds **2** — and nothing will ever correct it, since no further write to `x` will happen.
- **Delete is safe here because it's idempotent in a way `set` isn't**: a delete can never *install* stale data — at worst it evicts something that was actually still fresh, which only costs an extra read-miss, never incorrect data. The paper leans on exactly this asymmetry: deletes are "always safe," sets of arbitrary values are not.

### 4. The two situations where Facebook *does* care about consistency
Facebook explicitly does **not** need second-by-second freshness ("linearizability... is not actually important") — users won't notice if a news feed is a few seconds stale. But two cases matter a lot:
1. **Never serve indefinitely stale data.** Data from "yesterday or last week" will be noticed, even if data from a few seconds ago won't.
2. **Read-your-own-writes.** If a user just changed their own data, seeing the old value back is "extremely confusing" — Facebook's design is careful to guarantee this specific case.

### 5. Global architecture: regions, clusters, and the regional pool
Three nested levels of partition/replication, each solving a different problem:

**Level 1 — Regions (data centers).** At the time of the paper, Facebook ran two regions: a **primary** (West Coast) holding the authoritative MySQL copy, and a **secondary** (East Coast) holding a complete, asynchronously-replicated copy via MySQL's own log-replication feature (lag of up to a few seconds). Each region has its *own* complete stack: sharded MySQL, memcached clusters, front ends. Reasons for full per-region replication rather than sharding users across regions: (a) ordinary internet latency (~50ms coast-to-coast) is tolerable once, but a web page needing dozens/hundreds of cache lookups cannot afford 50ms *per lookup* — so front ends must only ever talk to **local** memcached/MySQL; (b) reads vastly outnumber writes, so paying a replication-lag cost on writes (which must still reach the primary region) is a good trade; (c) the lecturer speculates (not stated in the paper) that full replication may also serve as a disaster-recovery failover option.

**Level 2 — Clusters within a region.** A region further subdivides into multiple **clusters**, each with its own front ends and memcached pool; clusters are "almost completely independent" (a front end in cluster 1 only talks to memcached servers in cluster 1; MySQL, however, is sharded but **not** replicated within a region). Three stated reasons for multiple smaller clusters rather than one giant one:
   - **Parallel serving of hot keys.** A single giant memcached pool still has each key on exactly one server — no win for popular keys. Multiple clusters each get their own replica of the hot key, so hot-key reads can be served in parallel across clusters.
   - **Limiting N² connection overhead ("incast").** Any one front end eventually needs data from nearly every memcached server in its cluster — a TCP connection/state cost that grows roughly with (front ends × memcached servers). Capping cluster size caps this growth. A related failure mode, **incast congestion**, is also flagged: if a front end fans out a request to many memcached servers simultaneously, the near-simultaneous flood of replies back can itself cause packet loss — another reason not to let clusters (and thus fan-out) grow unbounded.
   - **Network cost.** A data-center network that is both very fast *and* can address every machine in one enormous flat cluster is expensive to build; splitting into clusters means each cluster only needs a modest, cheaper network, and most traffic stays local to a cluster.

**Level 3 — The regional pool.** Not every key benefits from replication across clusters — unpopular keys gain nothing from multiple copies and just waste RAM (a real cost at "hundreds or thousands of servers" scale). Facebook's front-end software is modified to recognize low-popularity keys and route them to a **regional pool** of memcached servers — a single shared pool, used by all clusters in the region, holding exactly one copy per key rather than one copy per cluster. This is explicitly an admission that replication-for-everything is wasteful; the regional pool trades away hot-key parallelism for memory efficiency on cold keys.

**Partition vs. replication — the underlying tradeoff.** The lecture frames this as the fundamental choice behind all three levels above: with a fixed amount of hardware (e.g. 10 machines × 1GB RAM), **partitioning** stores 10GB of *distinct* data (max memory efficiency, but a hot key is stuck on one server no matter what); **replication** stores only ~1GB of distinct data but can serve that same 1GB in parallel across all 10 machines (great for hot keys, wasteful for cold ones, and adds N² connection overhead at the cluster level). Facebook mixes both, at both the cluster level (replication for popular keys) and the regional-pool level (pure partition for everything else), and the paper itself does not claim a universal "right" ratio.

### 6. Cold-cluster warm-up
Spinning up a brand-new cluster (new front ends + fresh, empty memcached servers) and immediately routing live traffic to it is dangerous: with (hypothetically) a 99% hit rate under normal operation, the database sees only ~1% of reads. A fresh cluster given to half the traffic would see a **100%** miss rate on that half, pushing the overall database load from 1% to roughly 50% of all reads — a ~50× spike that would overwhelm a database sized for ~1% load. **Fix — cold-start mode:** a new cluster is explicitly flagged as "cold." On a local miss, instead of going straight to the database, the front end first asks the memcached servers of an already-**warm** cluster for the data; only if *both* the local (cold) and the warm cluster's memcached miss does the request finally reach the database. Data fetched from the warm cluster is also installed into the new cluster's own memcached. This runs for roughly a couple of hours (per the paper, as relayed in lecture) until the new cluster's memcached is sufficiently populated, after which cold mode is turned off.

### 7. The thundering herd problem, and the lease fix
**The problem.** A single very popular key is cached and serving millions of reads/sec with the database untouched. Some front end updates it: writes to MySQL, then deletes the key from memcached. Every front end that was constantly polling that key now misses **simultaneously**, and all of them hit the database **simultaneously** with the identical query — the database redoes the same work dozens or hundreds of times over, for a key that's about to be fully cached again the moment any one of those requests finishes.

**The fix — leases.** On a miss, instead of simply returning `nil`, memcached also hands back a unique **lease token** and internally records "a lease is outstanding for this key." Any *other* front end that misses on the same key during this window is told to simply **wait** (e.g. ~250ms) rather than being given its own lease — memcached recognizes a lease is already out and withholds further leases for that key. Only the one front end holding the lease actually queries the database; when it writes the fetched value back with `set(key, value, lease)`, memcached checks the lease token matches before accepting the install. Other front ends that were told to wait simply retry their read afterward and get the now-cached value. Net effect: **one** database query instead of dozens/hundreds. **Failure handling:** if the lease-holding front end crashes or stalls before completing its database read and install, the lease simply **times out** on the memcached server, and the next front end to ask is granted a fresh lease and gets to try again.

### 8. Gutter servers — failover for a dead memcached server
**The problem.** If a memcached server fails outright with no special handling, every front end that would have hit it now gets a connection timeout and falls back to the database directly — exposing the database to the *entire* load that server was absorbing (potentially a million reads/sec against a server with nowhere near that capacity). Facebook does have automated infrastructure (not detailed in the paper) to detect and replace a failed memcached server, but that process takes real time — long enough to need a stopgap.

**The fix — gutter servers.** A small pool of otherwise-idle servers exists purely to absorb traffic for failed memcached servers. When a front end's request to the normal server times out, it retries the *same* request against a gutter server (the lecturer infers, since the paper doesn't spell it out, that the front end hashes the key again to pick which gutter server). On a gutter miss, the front end reads from the database and installs the value into the gutter server, so subsequent requests for that key hit the gutter cache instead of the database again. This converts "every request for this server's keys hits the database" into "one miss per key, then cached" — the same load-shedding logic as leases, applied to server failure instead of key invalidation.

**Why gutter servers never receive explicit deletes.** Because any single gutter server might be standing in for *any* of several failed ordinary memcached servers, and might therefore be caching almost any key, sending every ordinary delete to every gutter server too would **double** the system's total delete traffic — most of it wasted, since gutter servers are idle almost all the time. Instead, Facebook simply configures gutter servers to **expire entries quickly** on their own (short TTL), accepting slightly-more-frequent re-fetching in exchange for never doubling delete traffic.

### 9. Two update races that leave memcached stale *forever* — and the lease-based fix for both
Two races are presented as the paper's genuine consistency-engineering core, both independently resolved using the **same** lease mechanism, extended beyond thundering-herd protection:

**Race A — stale read-then-install vs. a concurrent write (local region).**
1. Client 1 misses on key K, begins reading K's old value from the database (slow).
2. Client 2 writes a new value of K to the database, then (per the normal write path) sends a **delete** for K to memcached. Delete is always safe — "certainly not going to cause stale data" — so this step alone is never the problem.
3. Client 1, finally catching up, now installs (`set`s) the **old** value it read in step 1 into memcached — *after* client 2's delete already fired.
4. Result: memcached now holds client 1's stale value, with **no further write pending** to ever correct it — it would stay wrong forever if nothing else intervened.

**Race B — the mirror case between regions,** via the MySQL-to-memcached invalidation path (McSqueal, referenced but not the lecture's main focus): a write replicated asynchronously to the secondary region can similarly race against a slow read-miss-install cycle in that same region.

**The fix — leases, extended.** The key change: a memcached server now remembers which lease is outstanding for a key, and **a `delete` for that key invalidates the outstanding lease too**, not just the cached value. The sequence that makes Race A safe:
- Client 1 misses, memcached grants lease L for K.
- Client 2's write lands, triggering a delete for K — which (per the extension) also invalidates lease L.
- Client 1 eventually tries `set(K, old_value, L)` — but memcached now sees L has been invalidated and **refuses the set**, leaving K simply absent from the cache.
- The *next* reader who misses on K gets a fresh lease and fetches the current, correct value from the database.
- **Ordering sanity check (explicitly walked through live in the lecture):** if the delete instead arrives *after* client 1's stale `set`, the stale value briefly enters the cache (lease was still valid when the set arrived) — but the delete, once it does arrive, evicts it immediately, so the staleness window is merely *extended slightly*, never made permanent. Either ordering terminates in a correct state; the only question is how long the window of staleness lasts, never whether it resolves at all.

This is the paper's central safety argument: **without** lease-based invalidation, this exact race leaves data wrong forever, which directly violates Facebook's own "don't be stale forever" requirement (section 4 above); **with** it, the window of staleness is bounded and self-healing.

### 10. Closing reflection — architecture, and the paper's own stated takeaways
The lecturer's own assessment: much of this system's complexity is a direct consequence of building it out of **pieces that don't know about each other** (memcached, deliberately ignorant of MySQL and vice versa) rather than co-designing cache and database together from scratch. He names **Yahoo's PNUTS** storage system as the most directly comparable system built the other way — designed from scratch for multi-site replication with built-in consistency — noting it's "possible to do better," just with a more integrated, arguably more elegant design, while still facing the same underlying issues.

**Three explicit takeaways, stated directly in the lecture's final minutes:**
1. For an operation at Facebook's scale, **caching is "absolutely vital" for survival under load** — and its primary value is not latency reduction but **hiding enormous read load from storage servers that could never handle it directly**.
2. Any large system must continually make an explicit (or at least implicit) choice between **partition and replication** for its hardware budget — there is no universally correct ratio, only a tradeoff to manage deliberately.
3. Ideally, a system would **integrate its storage layers from the start** rather than retrofitting consistency fixes (leases, gutters, cold-start handling) onto independently-designed pieces after the fact — Facebook's approach works, and works at enormous scale, but it is not held up as the *elegant* way to solve the problem.

## Core concepts (quick-scan version)

| Concept | What it means | Why it matters |
|---|---|---|
| Lookaside cache | Front end checks cache itself; on miss, front end (not the cache) fetches from DB and installs the result | Memcached stays database-agnostic; contrasts with a look-through cache |
| Invalidate-on-write (delete, not update) | A write deletes the cached key instead of pushing the new value into the cache | Delete is idempotent/always-safe; a stale `set` can silently install wrong data forever |
| Region | A full data center: sharded MySQL + memcached clusters + front ends, replicated to other regions | Keeps front ends talking to local, fast caches/DBs; one region is primary (writable), others secondary |
| Cluster | A subdivision within a region: its own front ends + memcached pool | Caps N²-connection/incast overhead; enables hot-key replication at manageable scale |
| Regional pool | A single shared memcached pool (one copy per key) across all clusters in a region | Saves RAM on unpopular keys that gain nothing from per-cluster replication |
| Cold-start mode | New cluster first checks a warm cluster's memcached before falling back to the database | Prevents a ~50× database-load spike when bringing up new capacity |
| Thundering herd | All front ends polling a hot key miss simultaneously after a delete, all hammering the DB at once | Motivates the lease mechanism |
| Lease | A unique token granted to the first front end that misses a key; other missers wait instead of also querying the DB | Collapses N simultaneous database queries into 1; also used to prevent permanently-stale installs |
| Gutter server | Small idle pool that absorbs traffic for a failed memcached server until it's replaced | Prevents a dead cache node from exposing the DB to its full former load |
| Read-your-own-writes | A user who just wrote data must never see the old value on their next read | One of only two consistency guarantees Facebook actually commits to (the other: no indefinitely-stale data) |

## Explain it simply (the Feynman test)
Imagine a popular bakery (the database) that's slow at baking bread, so they hire a corner store (memcached) to keep a pre-baked loaf on a shelf for anyone who wants one — much faster than walking all the way to the bakery. The store doesn't know how bread is made; it just holds whatever loaf it's given and hands it out.

When the bakery changes the recipe (a write), it doesn't walk the new loaf over to the store itself — it just calls the store and says "throw out whatever you've got for that bread, it's wrong now" (a delete). The next customer who shows up empty-shelved walks to the bakery themselves, buys the new loaf, and drops a copy off at the store for the next person.

Now imagine two customers showing up at almost the same moment the shelf went empty. If they *both* walk to the bakery and *both* try to restock the shelf, you get a race: whichever one restocks *last* decides what's on the shelf — and if that's the slow customer who grabbed the *old* recipe's loaf before the bakery even finished the new batch, the shelf is now wrong, forever, because nobody else has any reason to go check again. The store's fix is a "claim ticket" (a lease): the first empty-handed customer gets a ticket and permission to restock; everyone else just waits near the shelf. If the bakery changes the recipe again while that ticket is still out, the ticket gets torn up — so the slow customer's restock attempt gets rejected at the door, and the shelf just stays empty until the *next* customer, who gets a fresh ticket and the correct loaf.

## First-principles breakdown

**Claim 1 — "Delete-on-write is always safe; update-on-write is not."**
1. Strip the framing: this is a claim about which operations are *monotonic toward correctness* under concurrent, unordered delivery.
2. Ground truths: (a) a cache entry can be in exactly one of two states relative to the backing store — "absent" (always triggers a fresh fetch) or "present with some value"; (b) deleting moves toward "absent," which can never itself be wrong, only *costly* (an extra miss); (c) setting moves toward "present with value V" — correct only if V is still the current truth at the moment the set lands, which concurrent writers can never guarantee without extra coordination (a version number, a lease, a lock).
3. What's empirically grounded vs. assumed: the "delete is always safe" claim is airtight *given* that a miss always re-fetches current truth from a source of record (the database) that is itself correct — it says nothing about the database's own correctness, only about the cache's relationship to it. The claim quietly assumes deletes themselves can't be lost or reordered arbitrarily relative to each other in a way that matters — the lecture's own Race A/B walkthrough shows that even "safe" deletes still need a lease-based ordering fix to avoid a genuinely bad outcome (permanent staleness), so "always safe" is true locally (one delete, considered alone, is harmless) but insufficient globally (a system of concurrent deletes and sets can still go wrong without the lease extension).
4. Rebuilt plainly: deletion is a one-way, order-independent operation (idempotent and commutative with itself); installation of a specific value is neither — it needs some extra signal (a lease) to know whether it's still the freshest news.
5. Boundary this reveals: the entire argument depends on "a miss always goes to the real source of truth." Any design where a cache miss could be served by *another stale cache* (as very nearly happens with gutter servers, which are explicitly *not* kept perfectly fresh) reintroduces exactly the risk delete-on-write was meant to close off — which is precisely why gutter servers are given short TTLs rather than being treated as a fully trustworthy tier.

**Claim 2 — "Leases turn an unbounded race into a bounded one, not a race into no race."**
1. Plain claim: the lease mechanism does not prevent concurrent reads/writes from interleaving; it only prevents the *bad outcome* (indefinite staleness) that an unmanaged interleaving can produce.
2. Ground truths: (a) a lease is just a single mutable flag per key, held by the cache server, that a late write can check before being allowed to take effect; (b) checking that flag at `set`-time, rather than trying to order the read and the write themselves, is cheaper because it avoids any distributed locking or clock coordination — it's a local, single-server compare-and-reject.
3. Empirically grounded vs. assumed: the lecture's own live walkthrough of the two possible orderings (delete-before-set vs. delete-after-set) is a genuine proof sketch, not just an assertion — both orderings were shown to terminate correctly, just with different staleness *durations*. This is solid given a single memcached server per key; it says nothing about what happens if the same key is, at different times, served by *different* memcached servers (e.g. during a cluster reconfiguration or a gutter-server failover) that don't share lease state — a boundary condition the lecture doesn't address.
4. Rebuilt: a lease is essentially a cheap, local, single-point substitute for the kind of version-number or timestamp ordering that a from-scratch consistent design (Spanner's TrueTime, or even a simple per-key sequence number) would use instead — it buys "good enough" correctness without buying global ordering.
5. Boundary/hidden assumption surfaced: the mechanism assumes a single authoritative memcached server holds the lease state for a given key at any moment. The paper's own gutter-server design (section 8) is a case where that assumption is deliberately relaxed for availability — which is exactly why gutter servers are kept short-lived rather than integrated into the lease scheme.

## Visual representation

```mermaid
flowchart TB
    subgraph FE["Front End (PHP)"]
        direction TB
        RD[get key]
        WR[write key]
    end
    subgraph MC["Memcached (lookaside cache)"]
        HT[hash table: key to value + lease]
    end
    DB[(MySQL — source of truth)]

    RD -->|1: get key| MC
    MC -->|2a: hit - return value| RD
    MC -->|2b: miss - nil plus lease token| RD
    RD -->|3: on miss, SQL query| DB
    DB -->|4: result| RD
    RD -->|5: set key, value, lease| MC

    WR -->|A: write new value| DB
    DB -->|B: ack| WR
    WR -->|C: delete key - also invalidates any outstanding lease| MC
```

```mermaid
sequenceDiagram
    participant C1 as Front End 1 (slow reader)
    participant MC as Memcached
    participant DB as MySQL
    participant C2 as Front End 2 (writer)

    C1->>MC: get(K)
    MC-->>C1: miss, lease L granted
    C1->>DB: SELECT K (slow...)
    C2->>DB: UPDATE K = new_value
    DB-->>C2: ack
    C2->>MC: delete(K)
    Note over MC: delete also invalidates lease L
    DB-->>C1: old_value (finally arrives)
    C1->>MC: set(K, old_value, lease=L)
    Note over MC: L no longer valid - set REJECTED
    Note over MC: K stays absent, not stale
    participant C3 as Front End 3 (next reader)
    C3->>MC: get(K)
    MC-->>C3: miss, lease L2 granted
    C3->>DB: SELECT K
    DB-->>C3: new_value (correct)
    C3->>MC: set(K, new_value, lease=L2)
    Note over MC: K now correctly cached
```

```mermaid
flowchart LR
    subgraph West["Primary Region (West Coast)"]
        direction TB
        WDB[(MySQL shards - authoritative)]
        subgraph WC1["Cluster 1"]
            WFE1[Front ends]
            WMC1[Memcached pool]
        end
        subgraph WC2["Cluster 2"]
            WFE2[Front ends]
            WMC2[Memcached pool]
        end
        WPOOL[Regional pool - unpopular keys]
        WDB --- WMC1
        WDB --- WMC2
        WDB --- WPOOL
    end
    subgraph East["Secondary Region (East Coast)"]
        direction TB
        EDB[(MySQL shards - replica)]
        EC1[Clusters + regional pool]
        EDB --- EC1
    end

    WriteClient[Write from any region] -->|all writes routed here| WDB
    WDB -->|async MySQL log replication - seconds of lag| EDB
    WDB -.->|delete on local memcached key| WMC1
    WDB -.->|McSqueal: delete on replica's memcached key too| EC1
    ReadClient[Local reads] -->|reads stay local| WMC1
    ReadClientE[Local reads, East] -->|reads stay local| EC1
```

## Worked example — built directly in your vault
See `Examples/Lecture16-lease-based-cache-sim.go` — a small Go program that simulates the exact Race A from section 9: a slow reader (client 1) and a concurrent writer+deleter (client 2) racing to update a single key in an in-memory stand-in for memcached. It runs the race twice: once with a naive cache (no lease checking), where the slow reader's stale `set` wins and the bug reproduces (the cache is left permanently wrong), and once with lease-checking enabled, where the server rejects the stale `set` because the delete already invalidated its lease — reproducing the paper's fix and letting you watch both the bug and the repair happen deterministically.

## Real-world implementation guide
For an engineer with a Java/Spring/Oracle background building toward systems-architect depth:
1. **If you run Spring + Redis/Memcached/Ehcache as a lookaside cache in front of Oracle today, audit your own write path against section 3.** Does your write path `set()` the new value directly into the cache, or does it `delete()`/evict and let the next reader repopulate? If it sets directly, you are exposed to exactly the "two concurrent writers, slow one wins" race this lecture walks through — worth checking whether your cache client library enforces any ordering (e.g. a version stamp) before you assume you're safe.
2. **The next time you see a cache-stampede/dog-pile problem in production** (a popular cache key expires and many instances simultaneously hit the backing store), recognize it as this lecture's thundering herd, and look specifically for whether your caching layer (Redis has `SET NX` + a sentinel value; some client libraries implement "probabilistic early recomputation") implements something lease-like — a single-writer-wins, everyone-else-waits pattern — rather than inventing your own ad hoc fix.
3. **When designing a multi-region deployment**, use this lecture's region/cluster/regional-pool vocabulary explicitly: decide which data needs full per-region replication (hot, globally-read data) vs. a single authoritative copy with cross-region reads (cold, rarely-accessed data) — this maps directly onto Facebook's cluster-vs-regional-pool tradeoff, just applied at whatever granularity your system actually operates at (per-tenant, per-feature-flag, per-dataset).
4. **If you ever operate a cache-warming runbook for a newly provisioned node/cluster**, this lecture's cold-start mode (checking a warm peer before hitting the database) is a directly reusable pattern — worth proposing explicitly rather than accepting a cold node's initial miss storm as unavoidable.

Checklist for this week:
- [ ] Find one cache you own (Redis, Memcached, an in-process cache) and check: does its write path delete-and-repopulate, or set-in-place? If set-in-place, identify whether a race like Race A is actually possible given your write concurrency.
- [ ] Check whether your caching client/library has any lease- or stampede-protection mechanism already built in (many do, under different names) and whether it's actually enabled.
- [ ] If you operate anything across multiple regions/AZs, write down, in your own words, which data is "hot and globally replicated" vs. "cold and single-copy" in your own system — you may find you've never made this decision explicitly.

## What the source doesn't tell you — community perspective (Wikipedia, Hacker News, 2026)
- **Memcached itself has no built-in miss-tracking or lease primitive** — the Wikipedia article on Memcached confirms it is a generic, protocol-level key-value store with no awareness of misses, backing stores, or leases; everything this lecture describes as "memcached's lease mechanism" is Facebook's own custom extension to the memcached protocol/server, not a feature of vanilla open-source memcached. Anyone adopting "memcached" off the shelf today does **not** get Facebook's lease behavior for free.
- **The thundering-herd problem this lecture frames as Facebook-specific is actually a well-known general pattern** — often called "cache stampede" or "dog-piling" outside Facebook's vocabulary. A widely-referenced Stack Overflow discussion on avoiding dog-piling in memcached (surfaced via Hacker News) shows the same problem and similar mitigations (a short-lived "lock" value standing in for a lease) being independently reinvented across many non-Facebook stacks.
- **Google's internal "groupcache" library was built partly in direct reaction to memcached's thundering-herd weakness** — per Hacker News discussion of groupcache, it explicitly manages cache-fill-on-miss itself (to avoid thundering herds) and actively replicates very hot values across multiple cache nodes (addressing the same hot-key problem Facebook solves with per-cluster replication), suggesting Facebook's retrofit and Google's from-scratch design converged on structurally similar answers.
- **A 2023 retrospective ("Scaling Memcache at Facebook (2021)," widely discussed on Hacker News)** revisits the paper years later and confirms the architecture's core design (regions, clusters, leases, gutter pools) remained fundamentally unchanged in spirit even as Facebook's scale grew further, with commenters specifically noting that the paper's "common-mode failure" and partition-vs-replication tradeoffs are still cited today as foundational reasoning in reliability-engineering discussions (e.g. a 2022 Hacker News thread on a Roblox outage explicitly cites this very paper when discussing why cloud "regions" don't eliminate correlated failure).
- **Memcached's simplicity has a real security cost the lecture doesn't mention**: Wikipedia's Memcached article documents that misconfigured, internet-exposed memcached servers were weaponized in February 2018 for a massive UDP-amplification DDoS attack (amplification factor over 51,000×), peaking at 1.35 Tbit/s against GitHub — the same "flat trust, no authentication by default" design that makes memcached simple and fast (exactly why Facebook can treat it as dumb, fast, database-agnostic infrastructure) is what made it such an effective attack amplifier when exposed. Memcached 1.5.6 (2018) responded by disabling UDP by default.

## Deeper commentary — how this applies to your setup specifically
Given your Java/Spring/Oracle background, this lecture is a direct mirror of a decision you've likely made implicitly rather than explicitly: whenever you've put a Spring `@Cacheable` layer, Redis, or Ehcache in front of an Oracle-backed service, you've made exactly the lookaside-vs-look-through choice this lecture frames in section 3, and exactly the delete-vs-update choice in section 3's race example — usually without a deliberate design discussion, because most caching libraries default to one behavior silently. The open question worth deciding for yourself: for your highest-traffic cached endpoints, do you actually know today which consistency guarantee you're providing (eventual, with what staleness bound; or read-your-own-writes, guaranteed how)? This lecture's Facebook team only discovered their own answer to that question by debugging production incidents after the fact — worth getting ahead of that for your own systems rather than repeating their path.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to state, from memory, why Facebook's write path deletes rather than updates memcached, using the two-client race as the concrete justification.
- [ ] Be able to draw the lease-protected read/write flow from memory, including what happens when a delete arrives before vs. after a stale `set`.
- [ ] Be able to name all three levels of Facebook's cache topology (region, cluster, regional pool) and which problem each one solves.
- [ ] Review the cold-start and gutter-server mechanisms and be able to explain, out loud, why each exists as a *temporary* stopgap rather than a permanent architectural feature.

## Questions / things to decide for your own vault
- Do you want a short cross-reference added to this note (or to Lecture 11 — Frangipani) once Lecture 17 (COPS) is built, comparing Facebook's retrofitted lease-based consistency against a system designed from scratch for causal consistency?
- Is it worth extending the Go simulation in `Examples/` to also model the gutter-server failover path, not just the lease race? Flagged here as optional — not built in this pass.

## Practice
- Exercises: [[Lecture 16 - Exercises]] · Answers: [[Lecture 16 - Exercises - Answers]]
- Quiz: [[Lecture 16 - Quiz]] · Answers: [[Lecture 16 - Quiz - Answers]]
- First-principles assignments: [[Lecture 16 - First-Principles Assignments]] · Answers: [[Lecture 16 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/mit-6824/lecture16` — see [[MIT 6.824 Distributed Systems - Flashcards]]

## Sources (external, beyond the original material)
- [Scaling Memcache at Facebook — USENIX NSDI 2013 (PDF)](https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf) — Nishtala et al., the paper this lecture is based on
- [Memcached — Wikipedia](https://en.wikipedia.org/wiki/Memcached) — used for the community-perspective section: no built-in lease primitive, architecture/security details, the 2018 DDoS amplification incident
- [Scaling Memcache at Facebook (2021) — Hacker News discussion](https://news.ycombinator.com/item?id=36397485) — practitioner retrospective confirming the architecture's continued relevance
- [Django - Avoiding dog-piling or thundering herd in memcached — Stack Overflow, via Hacker News](http://stackoverflow.com/questions/9858557/avoiding-dog-piling-or-thundering-herd-in-a-memcached-expiration-scenario) — confirms thundering herd/dog-piling as a general, widely-encountered pattern beyond Facebook
- [Roblox October Outage Postmortem — Hacker News discussion](https://news.ycombinator.com/item?id=30013919) — a 2022 real-world incident thread that directly cites the Scaling Memcache at Facebook paper when discussing correlated-failure/common-mode-failure reasoning

## Footnotes
[^1]: Nishtala, Rajesh; Fugal, Hans; Grimm, Steven; et al. (2013). "Scaling Memcache at Facebook." Proceedings of the 10th USENIX Symposium on Networked Systems Design and Implementation (NSDI '13). https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf — the paper this lecture is based on; Figure 2 (the get/set/delete client flow referenced in section 3) and the lease, gutter-pool, and cold-cluster mechanisms (sections 6–9) are all drawn from this paper as relayed in the lecture.

## Claude's pick — what I'd flag as most important
- The **delete-vs-update asymmetry** (section 3) is the single cleanest piece of reasoning in this lecture: delete is a one-way, order-independent operation and therefore safe under concurrency in a way that installing a specific value never automatically is. This generalizes far beyond memcached.
- The **lease mechanism's double duty** — solving both thundering herd (section 7) *and* permanent staleness (section 9) with the same primitive — is a good example of a single, cheap, local piece of state (one flag per key) doing far more work than its complexity would suggest.
- The lecture's own closing judgment — that most of this system's complexity comes from assembling independently-designed pieces rather than co-designing cache and database together — is worth remembering the next time you're tempted to bolt a generic cache onto an existing data layer without first asking what consistency guarantee you actually need.

## Related
- Previous: [[Lecture 15 - Big Data Spark]]
- Next: [[Lecture 17 - COPS Causal Consistency]]
- Flashcards: [[MIT 6.824 Distributed Systems - Flashcards]]
- Links: [[MIT 6.824 Distributed Systems - Links]]
