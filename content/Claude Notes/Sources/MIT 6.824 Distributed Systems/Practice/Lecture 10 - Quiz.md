---
title: "Lecture 10 - Quiz"
tags: [practice, quiz, mit-6824, lecture10]
---

# Lecture 10 — Quiz

No answers here — see [[Lecture 10 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what is the single biggest difference between what Aurora's storage servers receive on a write and what the RDS/"Figure 2" mirrored-MySQL setup's storage servers receive?
A. Aurora's storage servers receive encrypted writes; RDS's do not
B. Aurora's storage servers receive only small log records; RDS's storage servers receive full data pages
C. Aurora's storage servers receive writes from multiple database servers simultaneously; RDS's do not
D. Aurora's storage servers run a different operating system than RDS's

**M2.** In Amazon's terminology, what is an "availability zone"?
A. A logical grouping of EC2 instances owned by the same customer
B. A particular physical data center, typically one of 2-3 nearby ones connected by redundant high-speed networks
C. A region of memory reserved for database caching
D. A virtual machine monitor's scheduling priority tier

**M3.** What is the purpose of the write-ahead log (WAL) in a conventional transactional database, per the lecture's tutorial section?
A. To cache frequently read pages for faster access
B. To record a transaction's modifications (and typically old and new values) durably before the data pages themselves are modified on disk, enabling crash recovery
C. To store a backup copy of the entire database for disaster recovery
D. To track which client issued each query, for auditing purposes

**M4.** Why do serious databases record the OLD value as well as the new value in each log record, per the lecture?
A. To allow the database to compress the log more effectively
B. To give the database freedom to write an updated page to disk before its transaction commits, while still being able to undo it if the transaction never completes
C. Old values are required by SQL's ACID specification and have no other purpose
D. To let clients audit exactly what changed in every transaction

**M5.** What quorum sizes (N, W, R) does Aurora use, per the lecture?
A. N=3, W=2, R=2
B. N=5, W=3, R=3
C. N=6, W=4, R=3
D. N=6, W=6, R=1

## Hard

**H1.** A quorum system uses N=5, W=3, R=3. A reader consults its 3-server read quorum and receives two different values for the same object. What is the CORRECT way for the reader to determine the right value, per the lecture?
A. Take the value reported by a majority of the 3 servers it consulted
B. Take the value with the highest version number among the responses
C. Always prefer the value reported by the lowest-numbered server
D. Query all 5 servers and average any numeric fields

**H2.** Why does the lecture say that simple majority voting among a quorum read's responses does NOT work as a way to pick the correct value?
A. Because servers can lie about their own identity
B. Because a reader's read quorum is only guaranteed to overlap a write quorum in at least one server, which could mean only one of several returned values is actually correct, regardless of how many servers reported which value
C. Because version numbers are always more reliable than majority counts, even when majorities are possible
D. Because quorum reads never return more than one distinct value in practice

**H3.** Why does Aurora's database server normally NOT need to perform a quorum read when it wants to read a data page, even though it performs quorum WRITES for every log record?
A. Because Aurora doesn't actually guarantee read correctness in the common case
B. Because the database server separately tracks, for each storage server, the highest contiguous log entry it has acknowledged, letting it pick any single known-up-to-date server to read from
C. Because reads in Aurora are always served from the database server's own local disk, never from storage servers
D. Because storage servers broadcast their current state to the database server on a fixed schedule, making reads unnecessary

**H4.** During Aurora database-server crash recovery, why is it guaranteed that discarding all log entries from the first-missing-entry cutoff point onward can never discard a committed transaction's data?
A. Because committed transactions are stored in a completely separate log from uncommitted ones
B. Because a transaction can only commit after ALL of its log records reached a write quorum, and any write quorum is guaranteed to overlap any later read quorum used to find the cutoff
C. Because the database server asks the client to resend any transaction whose commit status is unclear
D. Because storage servers refuse to ever discard a log entry once written, making this scenario impossible

## Very Hard

**V1.** Consider Aurora's N=6, W=4, R=3 quorum, with 2 replicas in each of 3 availability zones. Exactly one entire availability zone goes down, AND one additional server in one of the two remaining availability zones also fails. Based on the lecture's own stated fault-tolerance goals, what is the correct outcome?
A. Both reads and writes continue normally, since this is exactly the system's stated worst-case tolerance
B. Reads can still succeed (3 live servers remain, meeting R=3), but writes cannot proceed (only 3 live servers remain, short of W=4) until re-replication restores more live servers
C. Neither reads nor writes can succeed under any circumstances once 3 servers are down
D. Writes can still succeed, but reads cannot, since R=3 is a stricter requirement than W=4

**V2.** The lecture argues Aurora gets a large performance win despite writing to MORE replicas (6) than the RDS/mirrored-MySQL baseline (4). Which statement best explains why more replicas did not mean more network overhead?
A. Aurora compresses all log records before sending them, cancelling out the extra replica count
B. The dramatic reduction in per-message size (small log records vs. full data pages) far outweighs the modest increase in replica count, and Aurora only waits for a quorum (4 of 6) rather than all 6, so slow replicas don't block progress either
C. Aurora's 6 replicas are actually virtual copies on the same physical machine, so there is no real network cost increase
D. The RDS baseline's 4 replicas were each contacted twice per write, making its effective replica count already higher than 6

**V3.** A database using Protection Groups has one PG whose 6 storage-server replicas are spread across 3 availability zones (2 per AZ, as usual). A log record is generated for a write that modifies data stored entirely within a single Protection Group. Per the lecture's description of log-sharding across Protection Groups, where should this log record be sent?
A. To all storage servers across all Protection Groups in the entire database, to keep every PG's log consistent
B. Only to the 6 storage servers belonging to the Protection Group that actually stores the modified data
C. Only to the database server's own local disk; Protection Groups never receive log records directly
D. To exactly one storage server, chosen at random, within the relevant Protection Group
