---
title: "Chapter 6 Quiz"
tags: [book-notes, quiz, system-design]
---

# Chapter 6 quiz

Multiple choice, no answers here — see [[Claude Notes/Books/System Design Interview/Practice/Chapter 6 - Quiz - Answers]].

## Medium

1. What does CAP theorem state?
   - A. A distributed system can always provide consistency, availability, and partition tolerance simultaneously
   - B. A distributed system cannot simultaneously guarantee all three of consistency, availability, and partition tolerance
   - C. Partition tolerance is optional in any real distributed system
   - D. Consistency and availability are the same property

2. In the quorum model, what does W=1 actually mean?
   - A. Data is written to only one of the N replicas
   - B. The write is sent to all N replicas, but the coordinator only waits for one acknowledgment
   - C. Only one client can write at a time
   - D. The system has only one write-capable server

3. What consistency model does the book recommend for this chapter's key-value store?
   - A. Strong consistency
   - B. Weak consistency
   - C. Eventual consistency
   - D. No consistency guarantee at all

4. What is a vector clock used for?
   - A. Synchronizing physical clocks across servers
   - B. Detecting and resolving conflicts between concurrently written versions of data
   - C. Measuring network latency between replicas
   - D. Scheduling when backups run

5. What does a Bloom filter help with in the read path?
   - A. Encrypting data before it is stored
   - B. Narrowing down which SSTables might contain a key, without scanning all of them
   - C. Compressing data on disk
   - D. Replacing the need for a commit log

## Hard

6. Why can a CA (consistency + availability, no partition tolerance) system not exist in real-world distributed applications, per the book?
   - A. Because consistency and availability are mathematically identical
   - B. Because network partitions are unavoidable in real distributed systems, so partition tolerance cannot be optional
   - C. Because CA systems are too expensive to build
   - D. Because CA requires more than 3 replicas

7. What is "sloppy quorum"?
   - A. A quorum where any number of replicas can respond, with no minimum
   - B. Using the first W/R healthy servers encountered on the ring, skipping offline ones, instead of enforcing the exact original N-server set
   - C. A quorum that only applies to reads, never writes
   - D. A deprecated technique no longer used by any real system

8. In the vector clock ancestor rule, when is version Y considered a true descendant of version X with no conflict?
   - A. When Y's timestamp is later than X's
   - B. When every one of Y's per-server counters is greater than or equal to X's corresponding counter
   - C. When Y and X were written by the same server
   - D. When Y has more total servers listed than X

9. What is the real cost of truncating a vector clock's oldest entries once it grows too large?
   - A. It makes the clock faster to compute but has no other effect
   - B. It can make descendant relationships inaccurate after truncation
   - C. It permanently prevents any further writes to that key
   - D. It converts the vector clock into a physical timestamp

10. What is the purpose of hinted handoff?
    - A. Permanently reassigning a failed node's data to a new owner
    - B. Letting a healthy neighboring server temporarily absorb a down node's reads/writes, then hand the data back once the original node recovers
    - C. Encrypting handoff data between data centers
    - D. Detecting which node is the current master

## Very Hard

11. A system has N=3, W=2, R=2. A client's read happens to query exactly the two replicas that did NOT receive the most recent acknowledged write (impossible under this configuration, but suppose W were 1 instead). What does this illustrate about W=1 configurations?
    - A. W=1 always guarantees strong consistency regardless of R
    - B. With W=1, a read quorum might not overlap with the one replica that received the write, so strong consistency is not guaranteed unless W+R>N holds
    - C. W=1 means the write never actually completes
    - D. This scenario is impossible under any N, W, R configuration

12. Two versions of a data item have vector clocks `D([s0,2],[s1,3])` and `D([s0,3],[s1,2])`. What is their relationship?
    - A. The first is an ancestor of the second
    - B. The second is an ancestor of the first
    - C. They are siblings (a genuine conflict), since neither dominates the other across every server
    - D. They are identical versions

13. Why does this chapter's first-principles breakdown describe W + R > N as guaranteeing overlap, rather than just being an arbitrary threshold?
    - A. Because W + R > N is simply the largest possible value, and larger is always better
    - B. Because once W + R exceeds N, any write quorum and any read quorum, both drawn from the same N replicas, are mathematically forced to share at least one common replica
    - C. Because N must always be an odd number for quorums to work
    - D. Because W and R must always be equal for this formula to apply

14. A Merkle tree comparison between two large replicas (1 billion keys, 1 million buckets) finds the root hashes match. What can be concluded, and what does NOT need to happen next?
    - A. The replicas are definitely identical; no further comparison of any bucket is needed
    - B. The replicas might still differ; every bucket must be checked anyway
    - C. Only the first bucket needs checking
    - D. The root hash match means a resync should still happen as a precaution

15. A key-value store deployed only within a single data center experiences that data center's complete power outage. Per the book's own content, what specific design choice would have prevented a total outage?
    - A. Using a larger N within the single data center
    - B. Replicating data across multiple distinct data centers, not just across servers within one
    - C. Increasing the virtual node count
    - D. Switching from eventual to strong consistency
