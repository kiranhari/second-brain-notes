---
tags: [book-notes, course-notes, cmu-db, practice, quiz]
---

# Lecture 23 - Quiz - Answers

See [[Lecture 23 - Distributed Databases Part 1]] for the full note.

## Medium

**M1.** B — A parallel database assumes inter-worker communication is fast and reliable (same machine); a distributed database cannot, because the network can be slow and can silently drop/delay messages.

**M2.** B — In shared-nothing, a node cannot directly reach another node's local disk or memory; it must send a message that the remote node's CPU processes and replies to.

**M3.** C — Shared-disk's defining property is that the primary, resting location of the data is a single logical shared storage device (e.g., S3/Azure Blob/GCS) that every node can read and write.

**M4.** B — Adding a node in shared-disk requires only a logical catalog update (assign the new node a range/partition); no physical data movement is required, unlike shared-nothing.

**M5.** B — Hashing scrambles ordering, so a contiguous range of key values ends up scattered across many partitions instead of staying together, forcing a broadcast to satisfy a range query.

## Hard

**H1.** B — Only the data in the arc between the new node's position and its immediate clockwise neighbor's prior boundary moves to the new node; every other node's data is untouched.

**H2.** C — Rendezvous hashing computes one hash per (key, node) pair and assigns the key to whichever node scored highest for that key.

**H3.** B — Synchronous replication requires the primary to wait for durability acknowledgment from the required replica(s) before telling the client the transaction committed.

**H4.** B — The risk is that a client can be told "committed" before the change has actually propagated anywhere else; if the primary crashes before propagation completes, that "committed" data can be lost.

**H5.** B — A centralized coordinator holds a complete, global, continuously updated view of all running transactions (and often all lock state); a decentralized architecture has no single node with that global view, though it can still elect a leader per transaction.

## Very Hard

**VH1.** A — With K-safety = 1, only one live copy is required to keep accepting writes; since one of the three copies is still live, the system continues operating normally. (It would stop accepting writes only if the number of live copies fell *below* the K-safety threshold — e.g., K-safety = 2 with only 1 copy remaining.)

**VH2.** B — Supporting many heterogeneous backends forces the federated middleware to the lowest common denominator those backends all share, which in practice often means it can't push down real computation and instead pulls everything with something close to `SELECT *`.

**VH3.** C — The taxonomy's categories can blur: Spanner is shared-nothing in terms of node-to-node communication, but its storage layer's reliance on Borg's shared file system gives it shared-disk-like characteristics underneath — a real system doesn't have to be a textbook-pure instance of either category.

**VH4.** C — Full replication of a table onto every node makes sense when the table is small and rarely updated (the lecture's ZIP-code-table example, updated only a few times a year), because the sync cost stays low while every node gets the benefit of a local copy for joins with no network hop.
