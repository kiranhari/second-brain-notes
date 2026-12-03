---
title: "Chapter 7: Sharding"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 7
tags: [book-notes, sharding, partitioning, consistent-hashing, hot-spots, beginner-friendly]
status: done
---

# Chapter 7: Sharding

> [!cite] Source reference
> *Designing Data-Intensive Applications*, 2nd Edition, Martin Kleppmann & Chris Riccomini. O'Reilly Media. Chapter 7: "Sharding." Source: the user's uploaded PDF.

> [!summary] One-line takeaway
> Sharding splits a dataset too big for one machine across many machines, and every design choice in this chapter, key range vs. hash, local vs. global secondary indexes, automatic vs. manual rebalancing, is really the same trade-off in different clothes: evenly spreading load versus keeping related data, and related queries, cheap.

## Prerequisite concepts (read this first if you are new to this topic)

- **Replication vs. sharding.** Replication (Chapter 6) keeps copies of the *same* data on multiple nodes. Sharding splits *different* data across multiple nodes. They're independent and commonly combined: each shard can itself be replicated.
- **Horizontal scaling (scale-out).** Growing capacity by adding more, smaller machines rather than moving to one bigger machine (from Chapter 2's shared-nothing architecture discussion).
- **Secondary index.** An index on a field other than the primary key, used to search by value rather than by unique identifier (from Chapter 4).
- **Hash function.** A function that converts an input (like a key) into a number, such that similar inputs produce very different, evenly-spread outputs.

## Why this chapter matters

Chapter 6 assumed every replica could hold the entire dataset; this chapter removes that assumption, what happens once your data (or write throughput) is too big for any single machine to hold at all? Every later chapter on transactions (8), distributed-systems failure modes (9), consensus (10), and batch/stream processing (11-12) assumes you already understand how data gets split across nodes and what that split costs you (joins, secondary indexes, rebalancing).

## Direct quotes from the source

> [!quote] On why sharding is a heavyweight choice
> "While replication is useful at both small and large scale, because it enables fault tolerance and offline operation, sharding is a heavyweight solution that is mostly relevant at large scale... it's often better to avoid sharding and stick with a single-shard database."

> [!quote] On what makes sharding hard
> "This choice matters because accessing a record is fast if you know which shard it's in, but if you don't, you have to do an inefficient search across all shards. The sharding scheme is also difficult to change."

> [!quote] On the goal of sharding
> "The goal with sharding is to spread the data and the query load evenly across nodes... If the sharding is unfair, so that some shards have more data or queries than others, we call it skewed."

> [!quote] On the real meaning of "consistent" in consistent hashing
> "Note that consistent here has nothing to do with replica consistency (see Chapter 6) or ACID consistency (see Chapter 8), but rather describes the tendency of a key to stay in the same shard if possible."

> [!quote] On the danger of automated rebalancing combined with automated failure detection
> "Such automation can be dangerous in combination with automatic failure detection... There is a risk of causing a cascading failure where other nodes become overloaded and are also falsely suspected of being down."

> [!quote] On the trade-off between local and global secondary indexes
> "Local secondary indexes: Only a single shard needs to be updated on write, but a lookup of the secondary index requires reading from all shards. Global secondary indexes: ...a read of the postings list can be served from a single shard (fetching the actual records still requires reading from multiple shards)."

## The chapter in full (so you never need to go back to the source)

### What sharding is, and how it combines with replication

A distributed database spreads data two independent ways: **replication** (copies of the *same* data on multiple nodes, Chapter 6) and **sharding** (splitting data into smaller **shards**/**partitions**, each stored on different nodes, this chapter). Each record normally belongs to exactly one shard (some systems support cross-shard operations too), and each shard is, in effect, its own small database. Sharding and replication are normally combined: each shard's copies are spread across multiple nodes for fault tolerance. With single-leader replication, this looks like Figure 7-1, every shard has one leader, but which node is "the leader" varies per shard, so one physical node can simultaneously be the leader for some shards and a follower for others.

**Terminology varies wildly by product**: "shard" is this book's chosen term, but the same concept is called a partition (Kafka), a range (CockroachDB), a region (HBase, TiDB), a vBucket (Couchbase), a vnode (Riak), a token-range (Cassandra), or a tablet (Bigtable, YugabyteDB, ScyllaDB). Some systems (notably PostgreSQL) distinguish "partitioning" (splitting one big table into several files on the *same* machine, useful for fast whole-partition deletion) from "sharding" (splitting across *machines*); many other systems use the two words interchangeably. (Two amusing etymological theories for "shard": the online game Ultima Online's shattered magic crystal, each shard refracting a copy of the game world; or an old, now-undocumented acronym, "System for Highly Available Replicated Data.") Note also: database partitioning has nothing to do with *network partitions* (a network fault discussed in Chapter 9), a pure terminology collision. Since the choice of sharding scheme is largely independent of replication scheme, this chapter deliberately sets replication aside and focuses purely on sharding.

### Pros, cons, and when to shard at all

The primary reason to shard is **scalability**: when data volume or write throughput exceeds what one machine can handle, sharding spreads both across multiple machines (read-throughput problems alone don't require sharding, read scaling via more replicas, Chapter 6, often suffices instead). Sharding is one of the chapter's named tools for horizontal scaling (growing by adding smaller machines rather than buying one bigger one). But it is explicitly framed as a **heavyweight** solution, worth reaching for only at genuine scale; if a single machine can comfortably handle your actual data volume and throughput (and the chapter notes a single modern machine can handle a lot), staying single-shard is simpler and recommended.

The core added complexity: you must choose a **partition key** (all records sharing a partition key land in the same shard); knowing a record's partition key makes access fast, not knowing it forces an inefficient scan across every shard, and changing the sharding scheme later is genuinely difficult. Sharding fits key-value data naturally (shard directly by key) but is harder for relational data with secondary indexes or cross-shard joins (covered later in this chapter). A further real cost: a single logical write touching records in multiple shards can no longer rely on a simple, fast single-node transaction, it needs a **distributed transaction** (Chapter 8), which tends to be considerably slower and can become its own system-wide bottleneck. Interestingly, some systems (Redis, VoltDB, FoundationDB) use sharding even within a *single machine*, running one single-threaded process per CPU core, specifically to exploit per-core parallelism or NUMA memory locality, the same underlying technique applied at a totally different scale.

### Sharding for multitenancy

Multitenant SaaS/cloud products (each customer is a "tenant," with a self-contained dataset separate from other tenants) often use sharding as the *organizing principle* itself, one shard per tenant, or several small tenants grouped into one larger shard (either as physically separate databases, Chapter 4's embedded storage engines, or logically separate portions of one larger database). Real advantages this buys: **resource isolation** (one tenant's expensive operation doesn't degrade others on different shards); **permission isolation** (an access-control bug is less likely to leak data across tenants if their data is physically separate); **cell-based architecture** (sharding extended beyond just storage to the application services themselves, grouping a tenant set's full stack into a self-contained, independently-failing "cell," containing fault blast radius); **per-tenant backup/restore** (a tenant's accidental data loss can be fixed from that tenant's own backup without touching anyone else); **regulatory compliance** (GDPR/CCPA-style access/deletion requests become simple per-shard export/deletion operations if each person's data lives in one shard); **data residence** (assigning a tenant's shard to a specific geographic region to satisfy residency law); and **gradual schema rollout** (migrating one tenant's shard at a time lowers risk, catching problems before they hit every tenant, though doing this transactionally is genuinely hard). Real challenges: this assumes each individual tenant's data fits on one node (a too-big tenant needs sharding *within* itself too, back to the scalability case); many small tenants risk per-shard overhead if given one shard each (grouping them raises its own "how do we move a growing tenant to its own shard" problem); and any feature needing to join data *across* tenants becomes genuinely harder once that data is sharded apart.

### Sharding of key-value data

The core goal: spread both data *and* query load evenly, so N nodes together can, roughly, hold N times the data and serve N times the throughput of one node. Unevenness is called **skew**; a shard carrying disproportionate load is a **hot shard**/**hot spot**, and a single disproportionately busy key is a **hot key** (e.g., a celebrity's account on a social network). You need an algorithm mapping a record's partition key (in key-value stores, the key or its first component; in relational data, potentially any chosen column, not necessarily the primary key) to a shard, one that stays workable under rebalancing.

**Sharding by key range** assigns each shard a contiguous range of keys (like the volumes of a print encyclopedia, Figure 7-2, where an uneven number of letters per volume keeps each volume roughly similarly sized). Shard boundaries can be set manually (Vitess, a MySQL sharding layer) or automatically (Bigtable/HBase, MongoDB's range option, CockroachDB, RethinkDB, FoundationDB; YugabyteDB offers both). Within a shard, keys stay sorted (B-tree or SSTables, Chapter 4), so range scans stay cheap, genuinely useful, e.g., a sensor dataset keyed by timestamp lets you fetch "everything from this month" efficiently. The real downside: naive key-range sharding by timestamp concentrates *all* writes for "the current period" onto one shard (all of today's sensor readings hit today's shard), starving every other shard while that one overheats. The fix: prefix the key with something that spreads writes (e.g., sensor ID before timestamp), at the cost that fetching a time range across *multiple* sensors now needs a separate range query per sensor instead of one combined query.

**Rebalancing key-range shards.** New, empty databases can be manually **pre-split** into an initial set of shards if you already have a rough idea of key distribution (HBase, MongoDB support this). As volume grows, a shard **splits** into two or more smaller shards (each a contiguous subrange of the original), analogous to a B-tree's own page-splitting (Chapter 4); heavy deletion can symmetrically require **merging** adjacent shrunk shards back together. Automated systems typically trigger a split once a shard crosses a configured size (HBase defaults to 10GB) or sustains high write throughput, meaning even a lightly-loaded-by-volume-but-heavily-written shard can still get split purely to spread that write load. Splitting itself is expensive (comparable to an LSM-tree compaction, rewriting all affected data into new files), and the unlucky irony is that the shard most in need of splitting is often also the one already under the highest load, so the split itself can briefly make things worse before it helps.

**Sharding by hash of key** is the alternative when you *don't* need nearby keys grouped together (e.g., tenant IDs with no natural ordering relationship worth preserving). A good hash function turns skewed, similar-looking input keys into uniformly-spread output numbers (doesn't need to be cryptographically strong, MongoDB uses MD5, Cassandra/ScyllaDB use Murmur3; beware some languages' *built-in* object-hash functions, like Java's or Ruby's, which can return different hashes for the same value in different processes, making them unsuitable here).

**Hash modulo number of nodes** (`hash(key) % N`) is the obvious-seeming first approach, but it fails badly under rebalancing: changing `N` (adding/removing a node) reshuffles the hash-to-node mapping for *most* keys at once (Figure 7-3: adding a 4th node to a 3-node cluster moves roughly three-quarters of all keys), forcing massive, unnecessary data movement.

**Fixed number of shards** fixes this: create far more shards than nodes up front (e.g., 1,000 shards across 10 nodes, 100 per node initially), map keys to a *shard* via `hash(key) % 1000` (a number that never changes), and separately track which node currently owns which shard. Adding a node now just means reassigning some *existing, already-built* shards to it (Figure 7-4), moving whole shards rather than individual keys or re-splitting anything, much cheaper, and not instantaneous (old assignments keep serving reads/writes mid-transfer). Choosing a shard count with many small factors (not necessarily a power of 2) keeps the dataset evenly divisible across varying node counts, and assigning more shards to more powerful machines lets you handle heterogeneous hardware gracefully. This approach (Citus for Postgres, Riak, Elasticsearch, Couchbase) works well if you estimate the shard count reasonably at creation time; getting it wrong later (needing more nodes than you provisioned shards for) forces an expensive **resharding** operation, and some systems don't even allow resharding concurrently with live writes, forcing downtime. A genuinely hard sub-problem: picking shard count up front is awkward if total dataset size is itself highly variable over time (starts small, may grow enormously), since each shard's size scales with total data divided by fixed shard count, too-large shards make rebalancing/recovery expensive, too-small shards waste overhead, and there's no single "just right" fixed count across a wide range of total sizes.

**Sharding by hash range** solves the "can't predict needed shard count in advance" problem differently: combine key-range-style sharding with a hash function, so each shard owns a contiguous *range of hash values* rather than a range of raw keys (Figure 7-5). Even very similar raw keys (consecutive timestamps) hash to uniformly spread values, so writes no longer pile onto one "current" shard the way naive key-range sharding did, while still supporting splits (and merges) *as needed*, letting shard count genuinely adapt to actual data volume over time, unlike the fixed-shard-count approach. The real cost: range queries over the *raw* partition key stop being efficient (keys that were adjacent are now scattered across all shards by their hash), though if your key has multiple columns and the partition key is only the first, you can still range-query efficiently over the remaining columns, since all records sharing that same partition key land in the same shard regardless. (Data warehouses implement a conceptually similar idea under different names: BigQuery's partition key plus "cluster columns"; Snowflake's auto-assigned "micro-partitions" plus optional cluster keys; Delta Lake's manual/automatic partitioning plus cluster keys, all improving range-scan, compression, and filtering performance together.) Cassandra/ScyllaDB implement their own variant (Figure 7-6): splitting the hash-value space into many more ranges than nodes (16 per node by default in Cassandra, 256 in ScyllaDB), with *randomized* range boundaries, so even though individual ranges vary in size, having many ranges per node averages that imbalance out; adding a node means transferring parts of a few existing ranges to it, giving the new node a fair share without moving more data than necessary.

**Consistent hashing, precisely defined.** A consistent hashing algorithm satisfies two properties: keys map roughly evenly across shards, *and* changing the shard count moves as few keys as possible. (The word "consistent" here is a pure terminology collision, it has nothing to do with replica consistency, Chapter 6, or ACID consistency, Chapter 8, it specifically describes a key's tendency to stay put when possible.) Beyond Cassandra/ScyllaDB's own variant, other named algorithms include **rendezvous hashing** (highest random weight) and **jump consistent hashing**; rather than splitting a small number of existing shards into subranges for a new node, these instead directly assign the new node individually-scattered keys previously held by other nodes, which approach is preferable depends on the application's specific needs.

### Skewed workloads and relieving hot spots

Even perfect key-to-shard uniformity (what consistent hashing guarantees) doesn't guarantee *load* uniformity, if the actual read/write rate per key is itself skewed (a viral celebrity post triggering a storm of reads/writes concentrated on one key), some shards still overload while others idle. A range/hash-range-based system can mitigate this by giving one specific hot key its own dedicated shard (even a dedicated machine). An application-level workaround: append a random suffix (e.g., 2 random digits) to a known-hot key, splitting its writes evenly across (in that example) 100 effective keys/shards. The real cost: reads for that logical key must now fan out across *all* those split keys and recombine results (write load shrinks, read volume for that key does not), and this technique needs deliberate bookkeeping, applying it to every key by default would waste overhead on the vast majority of keys that are never actually hot, so you need a mechanism to track specifically which keys are hot and manage their special-cased splitting. This is further complicated by load changing over time (a viral post is hot for days, then cools) and by some keys being hot for reads while others are hot for writes, needing different mitigation strategies. Some large cloud systems automate this entirely (Amazon calls it "heat management"/"adaptive capacity"), details the book considers out of scope.

### Operations: automatic vs. manual rebalancing

Rebalancing can be fully automatic, fully manual (administrator-driven), or a middle ground (Couchbase/Riak auto-generate a suggested reassignment, but require explicit administrator sign-off before it takes effect). Full automation is operationally convenient (less routine maintenance burden, and can autoscale to real workload changes, e.g., DynamoDB adding/removing shards within minutes of a load spike), but genuinely risky: rebalancing itself is expensive (rerouting requests, moving large data volumes), and done carelessly can overload the very network/nodes it's trying to relieve, especially if the system is already near its write-throughput ceiling, where the rebalancing process might not even keep pace with incoming writes. A specifically dangerous interaction the chapter flags: automatic rebalancing combined with automatic failure detection, an overloaded (but not actually dead) node gets misdiagnosed as failed, triggering an automatic rebalance that moves its load elsewhere, adding fresh load to already-busy nodes, which can in turn get misdiagnosed too, a genuine cascading-failure risk. This is a real argument for keeping a human in the loop for rebalancing, slower, but safer, and manual rebalancing is also useful for *preemptively* redistributing load ahead of a known traffic surge (Cyber Monday, a major ticket sale).

### Request routing

Given sharded data, how does a client find the right node (IP/port) to read or write a given key? This **request routing** problem closely resembles service discovery (Chapter 5), with one key difference: ordinary stateless service instances can each handle any request, but a shard-owning node can only handle requests for the shard(s) it actually holds. Three general approaches (Figure 7-7): (1) let clients hit *any* node (e.g., via round-robin), and have that node either handle the request directly (if it happens to own the relevant shard) or forward it on to the correct node and relay the reply back; (2) route every request through a dedicated **routing tier** first, itself shard-aware but never directly handling requests, purely a forwarding layer; (3) make clients themselves fully shard-aware, connecting directly to the correct node with no intermediary at all.

Each approach shares the same three hard sub-problems: *who decides* the shard-to-node assignment (a single coordinator is simplest, but then needs its own fault tolerance, and failing that coordinator over safely without risking split-brain, two coordinators making contradictory assignments, Chapter 6); *how does the routing component* (whichever node, routing tier, or client is doing the routing) learn about assignment changes as they happen; and *how are in-flight requests handled* during the cutover window while a shard is actively being moved. Many systems solve the first two problems by delegating to a dedicated **coordination service** (ZooKeeper, etcd), which uses a consensus algorithm (Chapter 10) for fault tolerance and split-brain protection: nodes register themselves, the service holds the authoritative shard-to-node mapping, and routing tiers/clients subscribe to live updates (Figure 7-8; HBase and SolrCloud use ZooKeeper this way; Kubernetes uses etcd similarly for service instances; MongoDB uses its own analogous config-server-plus-`mongos` architecture; Kafka, YugabyteDB, TiDB, ScyllaDB instead build Raft consensus directly in). Riak takes a notably different, weaker-consistency path: a **gossip protocol** among nodes to spread cluster-state changes, which can genuinely produce split-brain (different parts of the cluster briefly disagreeing on shard ownership), tolerable specifically because Riak, as a leaderless system (Chapter 6), already makes only weak consistency guarantees to begin with. Finally, whichever routing approach is used, clients still need actual IP addresses to connect to, these change far less often than shard assignments, so plain DNS is usually sufficient for that narrower lookup. (This whole discussion targets per-key OLTP routing; analytical/sharded data-warehouse queries work completely differently, typically aggregating/joining across many shards in parallel rather than routing to exactly one, covered in Chapter 11.)

### Sharding and secondary indexes

Everything so far assumes the client already knows a record's partition key, trivial for key-value access, much harder once **secondary indexes** enter the picture (indexes that find *many* matching records by value, not a unique key, e.g., "all actions by user 123," core to relational databases, common in document databases, and the entire purpose of full-text search engines like Solr/Elasticsearch). Secondary indexes don't map neatly onto a key-based sharding scheme at all, and there are exactly two structural approaches:

**Local secondary indexes** (also called **document-partitioned**): each shard independently maintains its own secondary index, covering *only* the records physically stored in that shard (Figure 7-9: a used-car marketplace sharded by listing ID, each shard separately indexing `color` and `make` for just its own listings, so "red" appears in both shard 0's and shard 1's local indexes, each pointing only to that shard's own red-car IDs). Writing a record only ever touches its one home shard's local index, cheap and simple. Reading, though, if you already know the record's partition key, you can query just that one shard; if you want *some* matching results and don't care which shard they come from, you can query any single shard; but if you want *all* matching results across the whole dataset, you must fan the query out to *every* shard and merge the results, since matches could be scattered anywhere. This makes broad secondary-index reads genuinely expensive (parallel fan-out is still prone to tail latency amplification, Chapter 2) and structurally caps query *throughput* scalability: adding shards grows storage capacity, but every shard still has to process every such query, so read throughput for this access pattern doesn't scale with shard count the way writes do. Despite this cost, local secondary indexes are widely used (MongoDB, Riak, Cassandra, Elasticsearch, SolrCloud, VoltDB) precisely because they keep writes cheap and simple. (A real warning the chapter flags: if your database only supports key-value access and you're tempted to hand-roll a secondary index yourself in application code, race conditions and partial write failures can silently desynchronize your index from the underlying data, exactly the kind of problem multi-object transactions, Chapter 8, exist to prevent.)

**Global secondary indexes** (also called **term-partitioned**): instead of each shard indexing only its own data, build one logical index covering *every* shard's data, but shard that index itself, separately from the primary data, by the indexed term/value rather than by record ID (Figure 7-10: the `color` index itself splits so values a-r live in shard 0 and s-z in shard 1, red cars from *every* primary-data shard all land under `color:red` in whichever index-shard owns "red"). This flips the cost trade-off: a single-condition query (`color = red`) now needs to read from only *one* index shard to get the full postings list across the whole dataset (though fetching the actual full records behind those IDs can still mean reading from multiple primary-data shards). But writes get genuinely harder: one written record can touch *several different index shards simultaneously* (one per indexed field/term it has), making it structurally harder to keep the index consistently in sync with the underlying data, one real mitigation is wrapping the primary write and every affected index-shard update in a single distributed transaction (Chapter 8). Multi-condition queries (color AND make, or multiple search terms) add a further cost: since each condition likely lives on a different index shard, computing their logical AND means intersecting two potentially-large postings lists, cheap if they're short, genuinely slow to transmit and intersect over the network if they're long. Global secondary indexes are used by CockroachDB, TiDB, YugabyteDB (DynamoDB supports *both* local and global); DynamoDB's own global indexes are updated asynchronously, so reads from them can be stale, directly analogous to Chapter 6's replication-lag problem, acceptable specifically when read throughput meaningfully exceeds write throughput and postings lists stay reasonably short.

### Chapter summary

Sharding exists purely to spread data and query load across machines once a single node genuinely can't handle the volume or throughput; its central, recurring challenge is avoiding hot spots while keeping rebalancing cheap as nodes are added or removed. Two structural sharding schemes: **key-range sharding** (sorted keys, efficient range queries, but a hot-spot risk if access clusters around nearby keys, rebalanced by splitting ranges); and **hash sharding** (destroys key ordering, so range queries stop being efficient, but tends to spread load more evenly; typically paired with a fixed shard count up front, or with hash-range sharding/consistent hashing if that count can't be predicted). A common hybrid, use the first part of a composite key purely as the partition key, and sort by the remainder *within* that shard, still allows efficient range queries among records sharing one partition key. Request routing (often delegated to a coordination service like ZooKeeper) tracks the live mapping of shards to nodes. Secondary indexes force a further structural choice: **local** (indexed per-shard, cheap writes, expensive broad reads needing a full fan-out) versus **global** (indexed by term across all shards, cheap single-condition reads, more complex, multi-shard writes). The chapter's closing, forward-pointing observation: sharding's whole value proposition rests on shards operating mostly independently, but any write that must touch *several* shards at once (a multi-shard transaction, or keeping a global secondary index in sync) immediately raises the hard question the next chapters tackle directly: what happens if that write succeeds on one shard but fails on another?

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Shard / partition | A subset of the dataset, stored on one node (terminology varies by product) |
| Partition key | The field determining which shard a record belongs to |
| Skew / hot shard / hot key | Uneven load across shards / an overloaded shard / an overloaded single key |
| Key-range sharding | Each shard owns a contiguous range of sorted partition keys |
| Hash sharding | Each key is hashed first, then mapped to a shard by the hash value |
| Hash modulo N | Naive `hash(key) % N` sharding; rebalances very poorly when N changes |
| Fixed number of shards | Many more shards than nodes created up front; only whole shards move on rebalance |
| Hash-range sharding | Each shard owns a contiguous range of hash values, not raw keys |
| Consistent hashing | A hash scheme giving roughly even load and minimal key movement on rebalance |
| Rebalancing | Redistributing shards across nodes as they're added or removed |
| Request routing | Determining which node to contact for a given key's read/write |
| Coordination service | A service (ZooKeeper, etcd) tracking the authoritative shard-to-node mapping |
| Local secondary index | A secondary index built per-shard, covering only that shard's own records |
| Global secondary index | A secondary index covering all shards' data, itself sharded by the indexed value |
| Postings list | The list of record IDs matching a given indexed term/value |
| Term-partitioned index | Another name for a global secondary index |
| Document-partitioned index | Another name for a local secondary index |

## Explain it simply (the Feynman test)

Imagine a library with far too many books for one building, so you split it across several branch buildings. **Key-range sharding** is: branch 1 holds books A-F, branch 2 holds G-M, and so on, like a print encyclopedia's volumes, great if you want "all the C books," but if everyone suddenly wants books whose titles start with "Harry" tonight, branch 2 alone gets swamped while the rest sit empty. **Hash sharding** is: instead of sorting by title, you run every title through a randomizing machine first and send it to whichever branch the random number points to, now the load spreads evenly across branches regardless of title, but you've lost the ability to easily browse "all books starting with H" in one place, since alphabetically-close books are now scattered randomly everywhere.

**Local vs. global secondary indexes**, simply: imagine each library branch also keeps its own card catalog of just its own books, organized by color of the cover. That's a **local index**, fast to update (new book arrives, add one card to your own branch's catalog), but if you want "every red book in the whole library system," you have to call every single branch and ask them to check their own catalog, then combine all the answers. A **global index** instead means one shared, cross-branch card catalog organized by color (itself split across branches alphabetically by color name, so "red" cards all live in one specific branch's catalog, regardless of which branch actually holds the book), fast to answer "all red books" (check one catalog location), but now adding a new book means updating cards in potentially several different catalog locations at once, one for its color, one for its author, and so on.

## First-principles breakdown

**Claim: "Consistent hashing guarantees even load, but not even actual load."** Decompose to fundamentals: consistent hashing's actual mechanism guarantees only that the *mapping from keys to shards* is statistically uniform, given a large, varied population of keys, roughly the same count of keys lands on each shard. It says nothing whatsoever about the *request rate* each individual key receives, a hash function has no way to know, and no mechanism to account for, the fact that one particular key (a viral post, a celebrity account) will be read or written far more often than typical keys. The two properties, even key-count distribution and even request-load distribution, are simply orthogonal facts about the data, uniform key placement is a necessary condition for even load only if request rate per key is *also* roughly uniform, an assumption the chapter explicitly flags as false for real, skewed workloads. This is why the chapter's hot-spot mitigations (dedicating a shard to one key, splitting a hot key's writes via random suffixes) are entirely separate mechanisms layered *on top of* consistent hashing, not something consistent hashing itself can ever solve, no hash function design can fix a problem that is fundamentally about request frequency, not key placement.

**Claim: "Local secondary indexes make writes cheap and broad reads expensive; global secondary indexes invert this trade-off."** The underlying mechanism: a local index's physical location is tied to where its *source record* already lives, so writing a record only ever touches storage you were already going to write to anyway, essentially free, by construction. A global index's physical location is tied instead to the *indexed value itself*, which has no necessary relationship to where the source record lives, so writing a record now means touching storage determined by a completely independent sharding scheme (the index's own partitioning by term), a genuinely separate write, to a genuinely different location, for every distinct indexed field. Reads invert this exact logic: a local index's physical layout has no relationship to the *value* you're searching for (you don't know which shard holds "all the red cars" without checking every shard), while a global index's physical layout is organized precisely around the value you're searching for, so finding it is a single, direct lookup. This is a clean, structural instance of a very general trade-off: organizing storage around "where the write naturally falls" versus organizing it around "what future reads will search by" are two different, mutually exclusive choices for the *same* piece of derived data, and you cannot have the read-cheapness of one layout with the write-cheapness of the other simultaneously, for the same index.

## Visual representation

![Figure 7-2 from the book: A print encyclopedia sharded by key range](Images/Ch7-Figure-7-2-encyclopedia-key-range-sharding.png)
*Figure 7-2 (the book's own diagram): 12 volumes, each covering an uneven range of starting letters so each volume stays roughly the same physical size.*

```mermaid
flowchart LR
    A["Shard A: keys A-F"] 
    B["Shard B: keys G-M"]
    C["Shard C: keys N-S"]
    D["Shard D: keys T-Z"]
    Q["Lookup key: 'Harry'"] -.->|falls in G-M| B
```

![Figure 7-3 from the book: hash(key) mod N rebalancing, before and after adding a node](Images/Ch7-Figure-7-3-hash-mod-n-rebalancing.png)
*Figure 7-3 (the book's own diagram): adding a 4th node to a 3-node `hash(key) % N` cluster reshuffles most keys to new nodes.*

```mermaid
flowchart TD
    Start([Choosing a sharding scheme]) --> Q1{Do you need\nefficient range queries\non the partition key?}
    Q1 -->|Yes| KeyRange[Key-range sharding\nwatch for hot spots on nearby keys]
    Q1 -->|No| Q2{Can you predict\nthe needed shard count\nup front?}
    Q2 -->|Yes| Fixed[Fixed number of shards\nhash(key) mod fixed_count]
    Q2 -->|No| HashRange[Hash-range / consistent hashing\nshards split or merge as needed]
```

![Figure 7-9 from the book: Local secondary indexes, each shard indexes only its own records](Images/Ch7-Figure-7-9-local-secondary-index.png)
*Figure 7-9 (the book's own diagram): a used-car marketplace sharded by listing ID; each shard's own color/make index only covers its own listings.*

![Figure 7-10 from the book: A global secondary index, sharded by the indexed value itself](Images/Ch7-Figure-7-10-global-secondary-index.png)
*Figure 7-10 (the book's own diagram): the same marketplace's color/make index, now unified across shards but itself split alphabetically by the indexed value.*

```mermaid
flowchart LR
    W[Write a record] --> Local[Local index:\nupdate only this record's\nown shard]
    W --> Global[Global index:\nupdate every index shard\nfor each of this record's\nindexed fields]
    R[Read: find all matches] --> LocalR[Local index:\nquery every shard,\nmerge results]
    R --> GlobalR[Global index:\nquery one index shard\nper search term]
```

## Worked example - built directly in your vault

See [[Examples/Chapter 7 - Hash Mod N vs Fixed Shard Count|Chapter 7 - Hash Mod N vs Fixed Shard Count]] for a small, verified Python snippet comparing how many keys move when a node is added, under naive `hash(key) % N` versus a fixed-shard-count scheme, directly demonstrating Figure 7-3's problem and its fix.

## Real-world implementation guide

Next time you're designing or choosing a sharding scheme for a real project:

1. **Confirm you actually need sharding first.** Per the chapter's own recommendation, if a single, well-resourced machine genuinely handles your current and near-future data volume and throughput, stay single-shard, sharding is a heavyweight, hard-to-reverse decision.
2. **Choose your partition key based on your real access pattern, not convenience.** If you need range queries (time-series, sorted browsing), lean key-range. If you don't, and want even load distribution, lean hash-based.
3. **If you need secondary indexes, decide local vs. global deliberately**, based on whether your workload is write-heavy (favor local) or dominated by a few, cheap, single-condition reads across the whole dataset (favor global, if your database even supports it).
4. **Plan for hot keys explicitly**, even if you don't expect them yet, know which field in your schema is most likely to produce one (a popular user, a trending item) and have a plan (dedicated shard, randomized key-splitting) ready before it happens in production.

This week's checklist:
- [ ] Write down whether your current project's data volume genuinely requires sharding, or whether a single node would still comfortably handle it.
- [ ] If you do shard (or plan to), name your partition key and explain why it fits your actual query patterns.
- [ ] If you have any secondary indexes on sharded data, name whether they're local or global, and whether that matches your read/write ratio.

## What the book doesn't tell you - community perspective (2024-2025)

- Independent practitioner write-ups on sharding (e.g. Notion's own public account of sharding Postgres, cited directly in the book's own references) consistently stress a point the chapter raises but doesn't dwell on: choosing a partition key is usually the single hardest, least-reversible decision in the whole sharding project, far more than the choice between key-range and hash sharding itself, because changing it later typically means re-sharding the entire dataset from scratch.
- Community discussion around consistent hashing implementations (rendezvous hashing, jump consistent hashing, and Cassandra/ScyllaDB's own randomized-range variant) continues to debate trade-offs between implementation simplicity, rebalancing cost, and load-balance quality, with no single algorithm treated as a universal "best," reinforcing the chapter's own "which is preferable depends on the application" stance.
- Practitioner commentary on hot-key mitigation (e.g. Meta's Shard Manager paper, cited directly in the book's references) describes production systems going considerably further than the chapter's simple "random suffix" technique, including continuously-adaptive, automated shard splitting and placement specifically to chase moving hot spots in real time, underscoring that hot-spot handling at real scale is an active, ongoing operational problem, not a one-time design decision.

## Deeper commentary - how this applies to your setup specifically

For a personal or small project, you're almost certainly in "don't shard yet" territory, a single Postgres/MySQL instance handles far more data and throughput than most side projects will ever produce. The one part of this chapter most likely to matter to you even now is choosing fields thoughtfully if you ever *do* need to shard later: naming a sensible future partition key today (even informally, in your schema's design notes) costs nothing now and saves a painful re-architecture later, exactly the "sharding scheme is difficult to change" warning the chapter opens with.

## In your own words (fill this in yourself)

Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique across every source on learning from technical books, stronger than re-reading or highlighting.

> *(leave this blank until you've tried recalling the chapter yourself)*

## Practical / actionable takeaways

- [ ] Write down whether your current project's data volume and throughput genuinely require sharding, or whether staying single-node remains the simpler, correct choice.
- [ ] If you ever shard, name your partition key explicitly and verify it matches your actual, real query patterns (not just convenience).
- [ ] Identify which field in your schema is most likely to produce a hot key, and write down, even informally, what you'd do about it if it happened.
- [ ] If you use any secondary indexes on sharded data, name whether they're local or global, and whether that choice actually matches your read/write ratio.

## Questions / things to decide for your own vault

- Once Chapter 8 (Transactions) is done, should this chapter's "distributed transaction" and "multi-shard write" mentions get a forward cross-link, since Chapter 8 directly answers the question this chapter's summary ends on?
- Should the "Where Does This Go" quick-reference note now be built, given sharding scheme choice (key-range vs. hash vs. hash-range, local vs. global index) is exactly the kind of repeated judgment call that note format is designed for?

## Glossary (chapter-specific, beginner-oriented)

- **Pre-splitting** - manually configuring an initial set of shard boundaries on an empty database, before any data exists.
- **NUMA (non-uniform memory access)** - a hardware architecture where some memory banks are physically closer (faster to access) to a given CPU than others.
- **Cell-based architecture** - grouping both services and storage for a set of tenants into a self-contained, independently-failing unit.
- **Cutover period** - the window during a shard move when the new node has taken over but requests to the old node may still be in flight.
- **Gossip protocol** - a way for nodes to spread cluster-state changes to each other without a central coordinator, at the cost of weaker consistency guarantees.

## Practice

- Exercises: [[Chapter 7 - Exercises]] - Answers: [[Chapter 7 - Exercises - Answers]]
- Quiz: [[Chapter 7 - Quiz]] - Answers: [[Chapter 7 - Quiz - Answers]]
- First-principles assignments: [[Chapter 7 - First-Principles Assignments]] - Answers: [[Chapter 7 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/ddia/ch7`, see [[Designing Data-Intensive Applications - Flashcards]]

## Video

"Master Consistent Hashing for System Design Interviews", a video covering consistent hashing directly, the chapter's core algorithmic concept for sharding rebalancing. [Watch on YouTube](https://www.youtube.com/watch?v=sBkk01q3FCM)

## Sources (external, beyond the book)

- [From Hot Keys to Rebalancing: A Deep Dive into Sharding (Medium)](https://medium.com/startlovingyourself/from-hot-keys-to-rebalancing-a-deep-dive-into-sharding-dcb48c69bab7)
- [Master Consistent Hashing for System Design Interviews (YouTube)](https://www.youtube.com/watch?v=sBkk01q3FCM)

## Footnotes

[^1]: Claire Giordano. "Understanding Partitioning and Sharding in Postgres and Citus." citusdata.com, August 2023. Archived at perma.cc/8BTK-8959
[^4]: Garrett Fidalgo. "Herding Elephants: Lessons Learned from Sharding Postgres at Notion." notion.com, October 2021. Archived at perma.cc/5J5V-W2VX
[^16]: Martin Kleppmann. "Java's hashCode Is Not Safe for Distributed Systems." martin.kleppmann.com, June 2012. Archived at perma.cc/LK5U-VZSN
[^18]: David Karger, Eric Lehman, Tom Leighton, Rina Panigrahy, Matthew Levine, and Daniel Lewin. "Consistent Hashing and Random Trees: Distributed Caching Protocols for Relieving Hot Spots on the World Wide Web." At 29th Annual ACM Symposium on Theory of Computing (STOC), May 1997. doi:10.1145/258533.258660
[^24]: Sangmin Lee, Zhenhua Guo, Omer Sunercan, et al. "Shard Manager: A Generic Shard Management Framework for Geo-Distributed Applications." At 28th ACM SIGOPS Symposium on Operating Systems Principles (SOSP), October 2021. doi:10.1145/3477132.3483546
[^27]: Rich Houlihan. "DynamoDB Adaptive Capacity: Smooth Performance for Chaotic Workloads (DAT327)." At AWS re:Invent, November 2017.

*(The book's Chapter 7 contains 33 numbered references in full; the ones above are the most load-bearing for quotes and claims used in this note. The complete reference list is preserved in the chapter's raw extracted text for this vault's own archival purposes.)*

## Claude's pick - what I'd flag as most important

- "Consistent hashing guarantees even key distribution, not even load" is the single most practically important nuance in this chapter, teams that stop at "we use consistent hashing, so we're balanced" get blindsided by hot keys that no hashing scheme could ever have prevented.
- The local-vs-global secondary index trade-off is a clean, reusable instance of a much more general pattern (organize storage around the write, or around the read, never costlessly both), worth recognizing the next time it shows up in an unrelated context.
- The chapter's closing line, that sharding's whole value depends on shards acting independently, and that any write touching multiple shards breaks that independence, is the single best bridge into Chapter 8's transactions material, worth re-reading once that chapter is done.

## Related

- Previous: [[Chapter 6 - Replication]]
- Next: [[Chapter 8 - Transactions]]
- MOC: [[Designing Data-Intensive Applications - MOC]]
- Cheat Sheet: [[Designing Data-Intensive Applications - Cheat Sheet]]
