---
title: "Lecture 9 — Quiz"
tags: [book-notes, practice, mit-6824, lecture9, quiz]
---

# Lecture 9 — Quiz

Multiple choice, no answers in this file — see [[Lecture 9 - Quiz - Answers]]. Unit note: [[Lecture 9 - More Replication, CRAQ]].

## Medium

**M1.** In ZooKeeper, what makes a `create` call useful for implementing a lock?
A. It is idempotent, so retries are always safe
B. It is exclusive — it fails if the path already exists, so a client always learns whether it was the one who created the file
C. It automatically expires after a timeout
D. It returns the full history of previous creates on that path

**M2.** What is a ZooKeeper "ephemeral" znode?
A. A znode that is automatically assigned a sequence number
B. A znode that can only be read once
C. A znode that ZooKeeper deletes when it believes the creating client's session has ended
D. A znode that is replicated to only one server instead of all of them

**M3.** In plain chain replication, which node answers client reads?
A. The head
B. Whichever node is least loaded
C. The tail
D. Any node, chosen at random for load balancing

**M4.** What is the "herd effect" in the non-scalable ZooKeeper lock example?
A. Every client crashes simultaneously when the lock holder dies
B. All waiting clients are notified and retry at once whenever the lock is released
C. ZooKeeper replicas elect a new leader every time a lock is acquired
D. Clients form a queue that never gets serviced

**M5.** In chain replication, what must happen to a write before it can be considered committed?
A. It must be written to disk on the head
B. It must reach and be applied by the tail
C. A majority of nodes must acknowledge it
D. The configuration manager must approve it individually

**M6.** What is the role of the external "configuration manager" in a chain-replication deployment?
A. It stores the actual replicated data as a backup
B. It is the single, non-disagreeing authority on current chain membership
C. It performs load balancing of client reads across the chain
D. It compresses the write log to save space

## Hard

**H1.** Why does the scalable ZooKeeper lock (sequential + ephemeral files) require re-listing the directory after a watch notification fires, rather than simply re-waiting on the same file?
A. Because ZooKeeper does not guarantee watch delivery order
B. Because the client ahead in line might have died rather than released normally, meaning the next-lowest file to wait on could be different
C. Because re-listing is required to refresh the client's session
D. Because sequential files are deleted automatically after their watch fires

**H2.** A system uses plain chain replication with 5 nodes. One middle node becomes transiently very slow (but not dead). What is the most accurate description of the effect on the system?
A. Only reads are affected, since reads go to the tail
B. Only writes originating after the slowdown began are affected; already-committed writes are unaffected in flight
C. Every write currently in the pipeline is slowed down, because each write must pass through every node in order
D. The system automatically reroutes around the slow node without any configuration change

**H3.** Why is the ZooKeeper mini-transaction pattern (`GetData` + conditional `SetData` in a retry loop) NOT equivalent to a full database transaction?
A. It cannot be made atomic under any circumstances
B. It only provides atomicity for a read-modify-write of a single piece of data, not arbitrary multi-key operations
C. It requires a two-phase commit protocol that ZooKeeper does not implement
D. It only works if there is exactly one client in the system

**H4.** In CRAQ, why does a node with a DIRTY latest version ask the tail only for a version *number* rather than for the full data?
A. Because the tail does not store the actual data, only version metadata
B. Because the node already has the data for every version it might need locally; it only needs to know which one is currently the latest committed one
C. Because ZooKeeper forbids large RPC payloads
D. Because version numbers are the only thing guaranteed to be consistent across replicas

**H5.** A chain-replication system adds a configuration manager backed by a single, unreplicated server (not Raft/Paxos/ZooKeeper). What is the most significant problem with this design?
A. It would be too slow to issue new configurations promptly
B. The configuration manager itself becomes a single point of failure, undermining the whole point of its existing to prevent chain split-brain
C. It cannot track ephemeral node liveness
D. It would require all clients to use sequential znodes

## Very Hard

**VH1.** Suppose a chain-replication deployment's configuration manager believes nodes X and Y are both alive (each can reach the configuration manager), but X and Y cannot reach each other, and they are chain-adjacent. What failure mode does this create, and why does it differ from an ordinary network partition that the configuration-manager scheme otherwise handles?
A. No failure occurs, because the configuration manager's view is authoritative regardless of what X and Y can reach
B. X and Y may each independently conclude the other is dead and attempt to take over the other's role, producing split-brain — and this differs from an ordinary partition because both nodes remain reachable from (and trusted by) the authority that's supposed to prevent exactly this
C. The system degrades gracefully to ZooKeeper-style stale reads
D. This is equivalent to a slow node and only affects write latency

**VH2.** Consider a CRAQ chain where the tail is geographically far from the head, so the ack-propagation delay (tail → head) is unusually long, and the object in question is written moderately frequently (every few seconds). What is the most likely effect on CRAQ's read-scaling benefit at nodes near the head?
A. No effect — CRAQ's fast path is unaffected by ack latency
B. Reads near the head will land on the slow path (ask the tail) much more often, since the dirty window stays open longer relative to the write frequency, eroding the read-scaling benefit back toward plain chain replication's bottleneck
C. The head will simply refuse reads until the ack arrives
D. The tail will stop accepting new writes until all acks are delivered

**VH3.** Combining ideas from this lecture and Lecture 6 (Raft): a 3-node chain-replication group is backed by a configuration manager that is itself a 3-node Raft cluster. The Raft leader of the configuration manager crashes at the exact moment it was about to publish a new chain configuration (removing a dead chain node). What happens to the chain-replication group's safety during the window before Raft elects a new leader?
A. The chain immediately suffers split-brain, since no new configuration can be issued
B. The chain-replication group is unaffected in terms of safety — it simply continues operating under its last-known-good configuration (possibly experiencing reduced liveness/availability if the dead node was load-bearing) until the Raft cluster elects a new leader and publishes an updated configuration
C. The dead chain node automatically becomes the new configuration manager
D. All chain-replication writes are lost until the configuration manager recovers

**VH4.** Why is it insufficient, in the scalable ZooKeeper lock algorithm, for a waiting client to simply check "does any file with a lower sequence number than mine currently exist" via a single `exists` call on the whole directory, instead of watching one specific next-lower-numbered file?
A. ZooKeeper's `exists` call cannot be applied to directories
B. A single `exists`-on-directory check does not register a watch tied to a *specific* file's deletion event, so the client would have no reliable way to be notified exactly when it becomes eligible to re-check — it would have to poll instead of waiting on an event
C. It would return a stale answer that cannot be trusted at all
D. Directories in ZooKeeper do not support the `exists` operation

## Related
- Answers: [[Lecture 9 - Quiz - Answers]]
- Unit note: [[Lecture 9 - More Replication, CRAQ]]
