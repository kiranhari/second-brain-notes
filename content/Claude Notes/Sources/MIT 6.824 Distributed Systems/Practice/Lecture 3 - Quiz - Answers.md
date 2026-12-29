---
title: "Lecture 3 - Quiz - Answers"
tags: [practice, quiz, answers, mit-6824, lecture3]
---

# Lecture 3 — Quiz — Answers

See questions in [[Lecture 3 - Quiz]].

## Medium

**M1. Answer: B.**
The lecture states each chunk is 64 megabytes. (A), (C), and (D) are not the figure given.

**M2. Answer: B.**
The master holds the chunk table mapping chunk handles to the list of chunkservers holding them, learned via periodic heartbeats from chunkservers. (A) describes the client's own cache of what the master already told it, not the source of truth. (C) and (D) describe mechanisms not used in this design.

**M3. Answer: B.**
The lecture explains appending to a log is efficient because it's a single sequential write, while a B-tree-style structure reflecting the real data would require seeking to a random disk location for each update. (A) and (C) are not reasons given. (D) is not a claim the lecture makes.

**M4. Answer: B.**
Record append lets a client append a buffer of bytes to a named file; the primary — not the client — picks the actual offset within the chunk. (A) describes a positioned write, which the lecture explicitly says it is not focusing on. (C) and (D) are not described.

**M5. Answer: C.**
The version number is explicitly non-volatile (written to disk), because the master must be able to tell a stale replica from a current one even after a crash. (A) the primary identity and (B) the lease expiration are both described as volatile. (D) the server list is also volatile — rebuilt from chunkserver reports after a reboot.

## Hard

**H1. Answer: B.**
The master compares a reporting chunkserver's version number against the version it knows is current for that chunk; a mismatch means the report is ignored for purposes of finding up-to-date replicas. (A) inverts this — order of response doesn't matter, version does. (C) and (D) are not behaviors described in the lecture.

**H2. Answer: B.**
The primary reports failure to the client, but does not roll back the secondary that already wrote the data successfully — this is exactly the mechanism that produces replicas with different contents. (A) describes an undo mechanism the lecture explicitly says GFS does not have. (C) misapplies a majority/quorum rule that this (non-strongly-consistent) design does not use — the rule is "success only if every" replica acked, not a majority. (D) is not a GFS behavior.

**H3. Answer: B.**
This is the split-brain scenario named explicitly on the board: the master cannot distinguish "primary crashed" from "network to primary broke while primary is still serving clients," so immediately promoting a new primary risks two primaries operating simultaneously with diverging data. (A), (C), and (D) are not the reasons given.

**H4. Answer: C.**
The lecture explicitly lists "single data center" as a non-goal — GFS was not designed to replicate across distant data centers; that's named as a valuable but much harder goal left for later systems. (A), (B), and (D) were all explicit goals (automatic sharding, automatic fault recovery, and aggregate parallel read throughput, respectively).

## Very Hard

**V1. Answer: B.**
The lease is granted at t0 for 60 seconds, so it expires at t0+60s regardless of whether the master can still reach S — the entire point of the lease mechanism is that the primary unilaterally stops serving once its own lease clock runs out, without needing to hear from the master. A write arriving at t0+65s is therefore after expiration, and S must reject it. (A) and (C) misstate the lease as being tied to master connectivity rather than a fixed, self-enforced clock. (D) invents a forwarding behavior not described in the lecture.

**V2. Answer: B.**
The replica that missed the original failed write of "C" never had a first copy to begin with — it only ever receives the retried, successful append, which lands at a new offset after "R"/whatever else was appended in between. It will see "B" (which succeeded everywhere) and exactly one "C" (the retry) — unlike replicas that got both the original partial write and the retry, which would show "C" twice. (A) is wrong because the retry does eventually succeed and reach this replica. (C) describes what a replica that *did* get the original failed attempt would see, not this one. (D) invents a corruption outcome not described in the lecture's model — mismatched replicas are not corrupted, just inconsistent with each other.
