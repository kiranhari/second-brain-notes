---
title: "Lecture 14 — Quiz"
tags: [practice, quiz, mit-6824, lecture14]
---

# Lecture 14 — Quiz

Multiple choice, no answers here (spoiler-free). Answers + explanations: [[Lecture 14 - Quiz - Answers]]. Full note: [[Lecture 14 - Optimistic Concurrency Control]].

## Medium

**M1.** What is FaRM's main performance bottleneck, as the lecture frames it (contrasted with Spanner)?
A. Disk I/O latency for persisting the transaction log
B. CPU time and network overhead on the servers themselves
C. The speed of light between geographically distant data centers
D. Contention on the ZooKeeper-based configuration manager

**M2.** In FaRM's NVRAM scheme, what specifically triggers a server to start copying its RAM to a solid-state drive?
A. The server's own watchdog timer detecting a software hang
B. A periodic checkpoint timer, independent of power state
C. The battery system detecting main power has failed and alerting the server
D. The transaction coordinator issuing an explicit checkpoint command

**M3.** Why does FaRM's NVRAM scheme NOT protect against an ordinary software crash?
A. Software crashes are rarer than power failures, so the designers chose not to handle them
B. The battery-alert sequence (which triggers the RAM-to-SSD copy) is only triggered by a detected power failure, not by other causes of a reboot
C. Software crashes corrupt the NVRAM hardware itself
D. The SSD used for NVRAM backup cannot be written to during normal operation

**M4.** What does "one-sided" mean in "one-sided RDMA"?
A. Only reads are supported, not writes
B. Only one NIC in the whole cluster can issue RDMA operations
C. The initiating side's NIC does the work; the target side's software is not involved at all
D. Data only flows in one direction on the network cable

**M5.** Under FaRM's optimistic concurrency control, what happens when a transaction reads data?
A. It must first acquire a read lock from the relevant primary's software
B. It reads whatever is currently there, with no locking or permission check at all
C. It blocks until no writers are active on that object
D. It queries the configuration manager for the latest committed version first

**M6.** What two things are packed together into a single header word on each FaRM object, enabling a single atomic compare-and-swap?
A. The object's size and its checksum
B. The primary's address and the backup's address
C. The lock bit and the version number
D. The transaction ID and the commit timestamp

## Hard

**H1.** A transaction's `TX_COMMIT()` sends a LOCK message for object `K`, and the primary finds `K` is currently unlocked but at version 12, while the message carries version 11 (the version the client originally read). What does the primary do?
A. Blocks the LOCK message until `K`'s version changes back to 11
B. Sets the lock bit anyway, since the object is unlocked, and proceeds
C. Replies NO, since the version number no longer matches what the client read
D. Silently updates the client's cached version to 12 and retries automatically

**H2.** Why can FaRM's transaction coordinator report a commit as successful to the client as soon as it receives the RDMA hardware acknowledgment from just one primary's COMMIT-PRIMARY append, rather than waiting for every primary to actually process it?
A. FaRM doesn't actually guarantee all primaries will eventually apply the commit
B. The hardware-level RDMA acknowledgment only confirms the message was durably appended, not that it decides overall success — but once the decision to commit has been made (all primaries already said YES in the lock phase), every primary is guaranteed to eventually apply it
C. The client doesn't care whether all primaries eventually apply the write
D. Only the first primary's state matters for correctness; the rest are purely for backup

**H3.** For a transaction that only reads objects and writes nothing, which of the following is true about its commit?
A. It still must go through the full lock phase for every object read, since reads require verification too
B. There is no lock phase and no commit-primary phase at all; validation (a one-sided RDMA re-read) is sufficient
C. It is not allowed to call TX_COMMIT at all, since nothing was written
D. It must contact the configuration manager to confirm no writes occurred

**H4.** In the x/y serializability stress test (T1: if x==0 then y=1; T2: if y==0 then x=1), which outcome is illegal under any correct, serializable implementation?
A. x=0, y=0 (both transactions aborted)
B. x=1, y=0 (T2 committed, T1 aborted or did nothing)
C. x=1, y=1 (both transactions' writes took effect)
D. x=0, y=1 (T1 committed, T2 aborted or did nothing)

**H5.** Why does FaRM's primary never block a conflicting LOCK message, instead always immediately replying NO?
A. Blocking would require the primary to maintain a queue of waiting transactions, reintroducing the active-lock-manager bookkeeping that OCC is specifically designed to avoid relying on for reads
B. The RDMA hardware physically cannot deliver a delayed response
C. Blocking is disallowed by the ZooKeeper-based configuration manager's policy
D. FaRM's authors simply never implemented blocking, though nothing prevents it in principle

## Very Hard

**VH1.** Suppose FaRM's validate check for read-only objects compared only the raw data value (not the version number) against what was originally read. Which scenario would this weaker check fail to catch as a conflict?
A. An object is read, then immediately locked and modified by another transaction, and stays at the new value
B. An object is read at value 10, modified to 20 by another transaction, modified back to 10 by a third transaction, and then validated — the value matches but two writes occurred in between
C. An object is read, and no other transaction ever touches it before the original transaction commits
D. An object is locked by another transaction but never actually modified before the lock is released

**VH2.** A workload has very high contention (many transactions repeatedly touching the same small set of hot objects). Based on the lecture's own acknowledged tradeoff and the first-principles breakdown's analysis of OCC vs. pessimistic locking, which statement best characterizes FaRM's expected behavior?
A. FaRM's throughput is unaffected by contention, since RDMA operations are always 5 microseconds regardless of conflicts
B. FaRM would likely see a high abort rate, with transactions repeatedly redoing wasted work, potentially performing worse than a pessimistic/locking design under the same contention
C. FaRM automatically switches to pessimistic locking internally when it detects high contention
D. High contention only affects backup replicas, not primaries, so overall throughput is unaffected

**VH3.** The lecture states that pure one-sided RDMA (no server software involvement at all) cannot, by itself, support transactions with replication and sharding. Which of the following is the most precise statement of WHY, per the lecture's own argument?
A. RDMA NICs are too slow to handle the message volume required
B. RDMA cannot be used for reads, only writes, which makes transactional reads impossible
C. Protocols like two-phase commit and version-tracking (as in Spanner) require active server-side decision-making (checking locks, finding the latest version, distinguishing committed from uncommitted data) that has nowhere to execute if the "server" is just memory being read/written by remote NIC firmware
D. RDMA NICs cannot be connected to more than two machines at once, preventing sharding across more than two servers

**VH4.** Combining this lecture with Lecture 6's Raft material: Raft's leader uses randomized election timeouts specifically to reduce the probability of repeated split votes after a failure. The lecturer raises an analogous open question about FaRM. What is it, and why is the analogy apt?
A. Whether FaRM randomizes which primary becomes the configuration manager — apt because both are about leader selection
B. Whether FaRM uses exponential backoff on transaction retries after an abort — apt because both problems involve independent, uncoordinated actors who might collide again if they retry/restart at a predictable, synchronized rate
C. Whether FaRM randomizes which shard a transaction is assigned to — apt because both are about load balancing
D. Whether FaRM uses a randomized lock-bit value — apt because both are about avoiding predictable attacker behavior

**VH5.** In Worked Example 1 (two transactions racing to increment X from 0), interleaving 2 describes T2 reading X first, then T1 completing its entire commit before T2 sends its LOCK message. Why does T2's LOCK message get rejected on the VERSION check rather than the LOCK-bit check?
A. Because T1's COMMIT-PRIMARY step clears the lock bit at the same time it increments the version, so by the time T2's lock message arrives, the lock bit is already clear but the version has already moved past what T2 read
B. Because FaRM checks the version before the lock bit, regardless of which one would actually indicate a conflict
C. Because T2's original read request did not include a lock-bit check at all
D. Because the lock bit can only be checked by the backup, not the primary
