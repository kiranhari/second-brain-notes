---
title: "Chapter 9 - Quiz"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 9
tags: [book-notes, quiz, ddia]
status: done
---

# Chapter 9 - Quiz

Multiple choice. No answers here, check [[Chapter 9 - Quiz - Answers]] once you've picked an answer for each. Chapter note: [[Chapter 9 - The Trouble with Distributed Systems]].

## Medium

**M1.** Per the chapter, what is a partial failure?
A. A disk that is only half full
B. Some parts of a distributed system breaking unpredictably while other parts keep working
C. A transaction that commits on some rows but not others
D. A network that has been intentionally shut down for maintenance

**M2.** Per the chapter, why can't a sender tell whether its request was delivered in an asynchronous network?
A. Because asynchronous networks do not use IP addresses
B. Because the only information available is the absence of a response, which is consistent with several different failure causes
C. Because TCP deletes all delivery records after one second
D. Because senders are not allowed to retry requests

**M3.** What is the main difference between a time-of-day clock and a monotonic clock?
A. A time-of-day clock can jump forward or backward; a monotonic clock only ever moves forward
B. A monotonic clock requires GPS hardware; a time-of-day clock does not
C. A time-of-day clock is only available in Java; a monotonic clock is only available in Linux
D. There is no real difference, only a naming convention

**M4.** Per the chapter, what does a network partition (netsplit) refer to?
A. The same concept as sharding a database
B. Part of the network being cut off from the rest because of a fault
C. A deliberate security boundary between two datacenters
D. A type of hardware RAID configuration

**M5.** What is a fencing token used for, per the chapter?
A. Encrypting messages between a lock service and its clients
B. Letting a storage service reject writes from a client whose lease has already been superseded
C. Measuring the round-trip time of a network request
D. Synchronizing clocks between datacenters

**M6.** Per the chapter, what kind of property is "eventually, something good happens"?
A. A safety property
B. A liveness property
C. A Byzantine fault
D. A quorum condition

## Hard

**H1.** Per the chapter, why does a short timeout risk declaring a healthy node dead?
A. Because short timeouts use more network bandwidth
B. Because a node under a transient load spike may simply respond slower than the timeout allows, without actually being dead
C. Because short timeouts are incompatible with TCP
D. Because the node will refuse to respond to short-timeout requests on purpose

**H2.** Per the chapter's Figure 9-3 example, why can last-write-wins silently lose a write even with tightly synchronized clocks?
A. Because last-write-wins never uses timestamps at all
B. Because a small clock skew can still cause the causally later write to receive an earlier timestamp than the write before it
C. Because last-write-wins only works with monotonic clocks
D. Because the two writes were made by the same client

**H3.** Per the chapter, why doesn't shutting down a suspected zombie node (STONITH) reliably prevent data corruption?
A. It does not protect against a write that was already sent and is merely delayed in the network, arriving after the shutdown
B. STONITH is not supported by any cloud provider
C. Shutting down a node always takes less time than a lease expiry
D. STONITH works only in single-node systems

**H4.** Per the chapter, what does Spanner's TrueTime API expose that most clock APIs do not?
A. The exact atomic time with zero possible error
B. An explicit confidence interval (earliest and latest possible time), rather than a single point value
C. A guarantee that all datacenters share one physical clock
D. The number of leap seconds applied since 1970

**H5.** Per the chapter, why is a "limping" or gray-failure node often harder to deal with than a cleanly crashed node?
A. Because it is indistinguishable from a healthy node in automated monitoring dashboards
B. Because it may still respond to health checks while being too slow to do real work, making it look alive while providing little useful throughput
C. Because limping nodes always crash within one minute
D. Because health checks are disabled for limping nodes by design

## Very Hard

**V1.** Per the chapter, why can't improving clock synchronization accuracy alone ever fully solve the timestamp-ordering problem for events across nodes?
A. Because synchronization itself depends on network round-trip time, which is the same unbounded-delay problem the clocks are trying to overcome
B. Because clocks are not allowed to be compared across datacenters by law
C. Because monotonic clocks cannot be synchronized under any circumstances
D. Because NTP servers only operate during business hours

**V2.** A fencing token scheme embeds the token in the most significant digits of a write's timestamp for a leaderless, LWW-based replicated store. Per the chapter, why does this still work correctly even if a zombie client's write reaches only one out of three replicas?
A. Because a single replica's write always overrides a quorum's write
B. Because a subsequent quorum read will prefer the write with the higher (new leaseholder's) timestamp, and anti-entropy will eventually overwrite the stale value everywhere
C. Because the zombie's token is automatically deleted once it reaches any replica
D. Because leaderless replication does not use timestamps at all

**V3.** Per the chapter's distinction between safety and liveness, why must a distributed algorithm's safety properties hold in every situation a system model allows, while its liveness properties are allowed caveats?
A. Because liveness properties are less important to users than safety properties
B. Because a safety violation is permanent and traceable to one exact moment once it happens, while a liveness property can still be satisfied later as long as conditions (e.g. a majority of nodes surviving) eventually hold
C. Because safety properties only apply to single-node systems
D. Because liveness properties are only used in Byzantine fault-tolerant systems
