---
title: "Chapter 7 - Quiz"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 7
tags: [book-notes, quiz, ddia]
status: done
---

# Chapter 7 - Quiz

Multiple choice. No answers here, check [[Chapter 7 - Quiz - Answers]] once you've picked an answer for each. Chapter note: [[Chapter 7 - Sharding]].

## Medium

**M1.** Per the chapter, what is the primary reason to shard a database?
A. To keep a backup copy of the data in case of disaster
B. To scale beyond what a single node can handle, in data volume or write throughput
C. To encrypt data at rest
D. To simplify the application's query language

**M2.** What is a partition key, per the chapter?
A. The field that determines which shard a record belongs to
B. A password required to access a shard
C. The primary key of every table in the database
D. A key used only for encryption

**M3.** What is a "hot shard," per the chapter?
A. A shard stored on faster hardware than the others
B. A shard with disproportionately high load compared to other shards
C. A shard that has just been created
D. A shard that stores only recently-written data

**M4.** Per the chapter, what is the main downside of key-range sharding?
A. It makes range queries impossible
B. It risks hot spots if writes cluster around nearby keys
C. It requires a coordination service to function at all
D. It cannot be combined with replication

**M5.** What does "consistent" mean in "consistent hashing," per the chapter?
A. The same as ACID consistency
B. The same as replica consistency
C. The tendency of a key to stay in the same shard when the number of shards changes
D. A guarantee that all nodes have identical data

**M6.** What is the difference between a local and a global secondary index, per the chapter?
A. Local indexes are faster to read; global indexes are faster to write
B. Local indexes cover only one shard's own records; global indexes cover all shards but are themselves sharded by indexed value
C. Local indexes only work with relational databases; global indexes only work with document databases
D. There is no functional difference, only a naming convention

## Hard

**H1.** A database uses naive `hash(key) % N` sharding. Why does adding one more node to the cluster move most of the existing keys, per the chapter?
A. Because hash functions become less random as N increases
B. Because changing N changes the modulo result for most keys, reassigning them to different nodes
C. Because adding a node always triggers a full database backup first
D. Because the hash function itself must be recomputed for every key when N changes

**H2.** Per the chapter, why does the fixed-number-of-shards approach avoid the rebalancing problem of hash modulo N?
A. It uses a different, unbreakable hash function
B. The key-to-shard mapping never changes; only the shard-to-node mapping changes when nodes are added or removed
C. It eliminates the need for hashing entirely
D. It requires manual administrator approval for every single write

**H3.** A team's social app experiences overload on one shard whenever a celebrity posts, despite using consistent hashing. Per the chapter, why doesn't consistent hashing prevent this?
A. Consistent hashing only distributes keys evenly, not request load per key
B. Consistent hashing was not actually applied correctly in this case
C. Celebrities' posts are always routed to a dedicated shard by design
D. Consistent hashing guarantees even load only for write-heavy workloads

**H4.** Per the chapter, what specific risk arises when automatic rebalancing is combined with automatic failure detection?
A. The system becomes immune to all node failures
B. An overloaded-but-alive node may be misdiagnosed as failed, triggering a rebalance that overloads other nodes, risking cascading failure
C. Rebalancing becomes instantaneous with no network cost
D. This combination only causes problems in single-shard databases

**H5.** Per the chapter, why can a query combining two search conditions (e.g., color AND make) be slow with a global secondary index?
A. Global indexes do not support more than one search condition at all
B. Each condition likely lives on a different index shard, requiring the system to transmit and intersect potentially long postings lists over the network
C. Global indexes require a full table scan for every query
D. This is only a problem for local secondary indexes, never global ones

## Very Hard

**V1.** A team sets a fixed shard count of 100 when launching a database on 10 nodes, expecting to scale to at most 50 nodes. Per the chapter's reasoning, what happens if the team later needs 150 nodes?
A. Nothing, the system automatically creates new shards on demand
B. An expensive resharding operation is required, since more nodes are needed than there are shards available to assign
C. The fixed-shard approach has no upper limit on node count by design
D. The team must switch entirely to key-range sharding to add any more nodes

**V2.** Per the chapter, why does appending a random suffix to a hot key's writes reduce write load but not read load for that key?
A. Random suffixes are only applied to reads, never writes
B. Splitting writes across multiple suffixed keys spreads the write volume, but a read for the full logical key must still fan out and recombine data from every suffixed variant
C. This technique eliminates the need to read that key at all
D. Random suffixes convert the key into a local secondary index automatically

**V3.** A coordination service like ZooKeeper uses a consensus algorithm to track shard-to-node assignments, while Riak uses a gossip protocol instead. Per the chapter, what trade-off does Riak accept by choosing gossip over consensus?
A. Riak gains perfectly strong consistency with no possibility of disagreement
B. Riak accepts the possibility of split-brain, different parts of the cluster disagreeing on shard ownership, tolerable because Riak already makes only weak consistency guarantees as a leaderless system
C. Gossip protocols are strictly faster than consensus algorithms in every case
D. Riak's gossip protocol requires no network communication between nodes at all
