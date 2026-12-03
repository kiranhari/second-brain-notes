---
title: "Chapter 8 - Quiz"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 8
tags: [book-notes, quiz, ddia]
status: done
---

# Chapter 8 - Quiz

Multiple choice. No answers here, check [[Chapter 8 - Quiz - Answers]] once you've picked an answer for each. Chapter note: [[Chapter 8 - Transactions]].

## Medium

**M1.** Per the chapter, what does atomicity in ACID actually describe?
A. What happens when two transactions access the same data at the same time
B. Whether a partially completed transaction is fully undone when it cannot complete
C. Whether data survives a hardware crash after commit
D. Whether the database enforces application-specific invariants

**M2.** Per the chapter, why has the "C" in ACID been called not really a database property alone?
A. It only works on relational databases
B. It depends on invariants the application chooses to declare as constraints
C. It is identical to atomicity in every real implementation
D. It was removed from the ACID acronym in most modern databases

**M3.** What is a dirty read, per the chapter?
A. Reading a row that was deleted long ago
B. Reading another transaction's write before that transaction has committed
C. Reading a row that fails a check constraint
D. Reading from a replica instead of the leader

**M4.** What isolation level does the chapter say is most commonly used to prevent read skew?
A. Read uncommitted
B. Read committed
C. Snapshot isolation
D. Two-phase locking

**M5.** What technique do most databases use to implement snapshot isolation, per the chapter?
A. Multiversion concurrency control (MVCC)
B. Two-phase commit
C. Predicate locks
D. Hash-based sharding

**M6.** Which of the following does the chapter say read-committed isolation does NOT prevent?
A. Dirty reads
B. Dirty writes
C. Lost updates
D. The car-sale dirty-write anomaly

## Hard

**H1.** Per the chapter, why is write skew harder to defend against than a lost update?
A. Write skew only happens in distributed databases
B. Write skew involves two different objects, so single-object locks and automatic lost-update detection do not help
C. Write skew is actually the same thing as a dirty write
D. Write skew can only be prevented by adding more replicas

**H2.** Per the chapter, why can't `SELECT FOR UPDATE` prevent the meeting-room double-booking phantom?
A. `SELECT FOR UPDATE` only works on primary keys
B. The query that checks for overlapping bookings returns zero rows, so there is nothing yet in the database to lock
C. `SELECT FOR UPDATE` is not supported under snapshot isolation at all
D. Meeting-room bookings cannot be modeled as database rows

**H3.** Per the chapter, what is the key difference between how two-phase locking (2PL) and serializable snapshot isolation (SSI) handle a potential conflict?
A. 2PL blocks transactions before a conflict can occur; SSI lets transactions run and checks for conflicts only at commit time
B. 2PL is only used for reads; SSI is only used for writes
C. SSI always runs on a single thread; 2PL can run on multiple threads
D. They use the identical mechanism, only the name differs between databases

**H4.** Per the chapter, what must happen before a participant in two-phase commit is allowed to vote "yes" to a prepare request?
A. It must check that no other participant has voted yet
B. It must durably write all transaction data to disk and confirm it can commit under all circumstances
C. It must notify the end user directly
D. It must already have committed the transaction locally

**H5.** Per the chapter, why is three-phase commit (3PC) not a practical fix for 2PC's blocking problem?
A. 3PC requires bounded network delay and bounded node response times, assumptions that do not hold in real networks
B. 3PC does not provide atomicity at all
C. 3PC was never implemented by any database vendor
D. 3PC requires twice as many participants as 2PC

## Very Hard

**V1.** A team achieves exactly-once message processing by storing processed-message IDs in the same database as their other writes, committing both in one single-node transaction, and only then acknowledging the broker. Per the chapter, why does this avoid needing a distributed transaction across the broker and the database?
A. Because message brokers never redeliver messages
B. Because idempotency is achieved entirely within one database's transaction, so atomicity never needs to span two separate systems
C. Because the broker and the database automatically share a transaction coordinator
D. Because this pattern only works for read-only message processing

**V2.** A database claims to support "snapshot isolation" and automatically detects and aborts transactions that would cause a lost update. Per the chapter, does this same automatic detection also catch write skew, and why?
A. Yes, because lost-update detection and write-skew detection use an identical mechanism
B. No, because write skew involves different objects being updated by each transaction, which lost-update detection does not track
C. Yes, because snapshot isolation always implies full serializability
D. No, because snapshot isolation cannot detect any anomaly automatically

**V3.** Per the chapter, why does SSI's performance advantage over 2PL disappear under high contention?
A. SSI requires more disk space than 2PL under high contention
B. High contention causes a large fraction of optimistically-run transactions to conflict and abort at commit time, and if the system is already near capacity, the resulting retries make the overload worse
C. SSI stops working correctly once more than two transactions run concurrently
D. 2PL automatically switches to serial execution under high contention, which is always faster
