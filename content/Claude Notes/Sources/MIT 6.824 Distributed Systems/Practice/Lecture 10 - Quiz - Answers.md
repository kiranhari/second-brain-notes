---
title: "Lecture 10 - Quiz - Answers"
tags: [practice, quiz, answers, mit-6824, lecture10]
---

# Lecture 10 — Quiz — Answers

See the questions in [[Lecture 10 - Quiz]].

## Medium

**M1. B** — Aurora's storage servers receive only small log records describing a change; RDS's EBS-based storage servers receive full data pages (8KB or larger), because that configuration treats the remote storage as if it were an ordinary local disk. (A) is not discussed in the lecture. (C) is backwards — Aurora supports only one writer. (D) is not a distinction the lecture draws.

**M2. B** — An availability zone is Amazon's term for a particular physical data center; the lecture explains that 2-3 nearby AZs are typically connected by redundant high-speed networks. (A), (C), and (D) are fabricated distractors not matching the lecture's definition.

**M3. B** — The write-ahead log durably records a transaction's modifications (with undo+redo logging, both old and new values) before the data pages themselves are modified on disk, which is what makes crash recovery possible: after a crash, the log tells recovery software exactly what happened and didn't happen. (A) describes the page cache, a separate structure. (C) and (D) are not functions of the WAL as described.

**M4. B** — Storing the old value gives the database the freedom to write an updated page to disk even before its owning transaction commits (useful for long-running transactions and cache management), while still being able to undo the change using the old value if a crash reveals the transaction never actually committed. (A), (C), and (D) are not the reason given in the lecture.

**M5. C** — N=6, W=4, R=3 is the specific quorum configuration the lecture states Aurora uses, chosen to tolerate 1 dead AZ for writes and 1 dead AZ plus 1 more dead server for reads.

## Hard

**H1. B** — Per the lecture, quorum systems need version numbers specifically because majority voting among returned values doesn't work; the reader should always select the value with the highest version number, since that is guaranteed to be the genuinely latest write due to the overlap property. (A) is the voting approach the lecture explicitly says doesn't work. (C) and (D) are not described anywhere in the lecture.

**H2. B** — The reason majority voting fails is that the overlap guarantee only ensures the reader's quorum overlaps the *write* quorum in at least one server — it says nothing about how many of the reader's own consulted servers saw that write. In a system with more replicas, the reader could get back several stale answers and only one correct (but minority) answer. (A), (C), and (D) either misstate the lecture's reasoning or are irrelevant fabrications.

**H3. B** — The database server maintains per-storage-server bookkeeping of the highest contiguous log entry each one has acknowledged, so it always knows which servers are fully caught up and can read directly from any one of them without needing to consult multiple servers and compare version numbers. (A) contradicts the lecture's description of Aurora's correctness guarantees. (C) is false — reads do go to storage servers. (D) describes a mechanism not mentioned in the lecture (the tracking is done by the database server observing acknowledgments, not via a separate broadcast).

**H4. B** — A transaction can only be considered committed once ALL of its log records reached a write quorum (W=4 of 6); because any write quorum is guaranteed (by R+W>N) to overlap any later read quorum used during recovery to find the cutoff point, a committed transaction's entries can never fall below that cutoff and get discarded — only entries from genuinely interrupted, never-committed transactions are at risk of discard. (A), (C), and (D) are not mechanisms described in the lecture.

## Very Hard

**V1. B** — With one AZ fully down (2 servers) and one more server down elsewhere, exactly 3 live servers remain out of 6. This meets R=3 exactly, so reads can succeed. It falls short of W=4, so writes cannot proceed until re-replication restores enough live servers to re-form a 4-server write quorum. This precisely matches the lecture's stated goal: "read with one dead AZ plus one other dead server," with writes explicitly requiring further work in that scenario. (A) overstates the system's guarantees (writes are NOT guaranteed in this scenario). (C) understates them (reads ARE still possible). (D) has the R/W comparison backwards.

**V2. B** — The lecture is explicit that the dramatic difference in per-message size (a few dozen bytes for a log record vs. 8KB+ for a full data page) is the dominant factor, and that Aurora's quorum design (waiting only for 4 of 6 acknowledgments, not all 6) means the extra 2 replicas never add latency to the critical path. (A) describes a mechanism (compression) not discussed in the lecture. (C) and (D) are fabricated and contradict the lecture's description of Aurora's genuinely distributed 6-replica, 3-AZ layout.

**V3. B** — Per the lecture's description of how Aurora splits the log across Protection Groups, the database server inspects which data a log record modifies, determines which Protection Group(s) own that data, and sends the record only to the storage servers of the relevant PG(s) — in this case, all 6 storage servers of the single PG that owns the modified data, since the write is entirely contained within it. (A) would defeat the purpose of sharding. (C) contradicts the lecture's explicit description of log records going to storage servers. (D) ignores the requirement that a write quorum (4 of 6) within that PG must acknowledge the record.
