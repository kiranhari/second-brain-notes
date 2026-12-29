---
title: "Lecture 3 - Quiz"
tags: [practice, quiz, mit-6824, lecture3]
---

# Lecture 3 — Quiz

No answers here — see [[Lecture 3 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what size is a single GFS chunk?
A. 4 kilobytes
B. 64 megabytes
C. 1 gigabyte
D. 640 kilobytes

**M2.** Which component in GFS's architecture is responsible for knowing which chunkservers hold a given chunk?
A. The client library, from a local cache only
B. The master
C. Any chunkserver, by asking its peers directly
D. A dedicated DNS-like naming service separate from the master

**M3.** Per the lecture, why does the GFS master use an append-only log plus periodic checkpoints, rather than a B-tree-style on-disk structure, to persist its metadata?
A. B-trees cannot represent file-to-chunk mappings at all
B. Appending to a log is a fast, sequential disk operation, while a B-tree update would require a random-access seek
C. The paper's authors had not yet heard of B-trees in 2003
D. Logs use less disk space than any other data structure

**M4.** What does GFS's "record append" operation let a client do?
A. Overwrite an arbitrary byte range in an existing file
B. Append a buffer of data to a named file, with the offset chosen by the primary
C. Create a brand-new file with a specified fixed size
D. Delete the last record written to a file

**M5.** Per the lecture, which of the following fields in the master's chunk table is described as non-volatile (also written to disk)?
A. The identity of the current primary
B. The lease expiration time
C. The chunk's version number
D. The list of chunkservers currently holding the chunk

## Hard

**H1.** A chunkserver that was offline for several days reports back to the master after rebooting, claiming it holds a chunk at an old version number. What does the master do with this information, per the lecture?
A. Immediately treats this chunkserver's copy as authoritative, since it responded first
B. Ignores this report when choosing up-to-date replicas, because its version doesn't match the version the master knows is current
C. Deletes the chunk from the chunkserver automatically
D. Promotes this chunkserver to primary so it can catch up faster

**H2.** In the lecture's record-append walkthrough, a primary sends a write to two secondaries; one secondary acknowledges success and the other fails. What does the primary do next?
A. Instructs the successful secondary to undo its write, then reports success to the client
B. Reports failure to the client, while the secondary that succeeded keeps its already-written data
C. Reports success to the client, since a majority of replicas succeeded
D. Automatically promotes the failed secondary to primary

**H3.** Why does the lecture say that simply having the master immediately designate a new primary the moment it can't reach the old one is unsafe?
A. The master is not technically allowed to designate primaries more than once
B. The old primary might still be alive and serving other clients; the master's inability to reach it may reflect a network partition, not a crash — risking two active primaries (split brain)
C. Clients would need to be manually reconfigured to find the new primary
D. It would require incrementing the version number twice, which the protocol forbids

**H4.** Per the lecture's description of GFS's non-goals, which of the following was explicitly NOT a design goal of the original GFS?
A. Splitting files automatically across many servers
B. Automatic recovery from chunkserver failures
C. Replicating data across multiple distant data centers
D. Serving many clients reading the same file in parallel

## Very Hard

**V1.** Suppose the master grants chunkserver S a 60-second lease as primary for chunk H at time t0, then the master's connection to S breaks at t0+10s (but S remains alive and reachable by clients). A client that cached "S is primary" at t0+5s sends a write to S at t0+65s. Based on the lease mechanism described in the lecture, what should happen?
A. S should accept and execute the write normally, since its lease was only for 60 seconds starting at t0+10s
B. S should reject the write, because its lease (granted at t0, lasting 60s) expired at t0+60s, before this write arrived
C. S should accept the write only if the master is reachable at the time
D. S should forward the write to whichever chunkserver the master most recently designated, without checking its own lease
Note: assume lease duration is measured from the moment it was granted (t0), not from the moment connectivity broke.

**V2.** A client successfully appends record "B" to a chunk (primary and all secondaries acknowledge). Shortly after, due to a lost network message, a different client's append of record "C" is written by the primary and one secondary, but not the second secondary — the primary reports failure for "C" to that client, who then retries from scratch, causing "C" to be appended again later at a new offset after being resent to all replicas. Based on the lecture's model, which outcome is most accurate for a reader who reads only from the secondary that originally missed "C"?
A. That reader will never see record C under any circumstances
B. That reader will see B, and will see exactly one occurrence of C (from the successful retry) but not the original failed attempt, since that replica never wrote the first, failed copy
C. That reader will see two occurrences of C, identical to every other replica
D. That reader will see a corrupted, unreadable chunk
