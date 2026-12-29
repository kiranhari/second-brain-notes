---
title: "Lecture 12 - Quiz"
tags: [book-notes, practice, mit-6824, lecture12, quiz]
---

# Lecture 12 — Quiz

Multiple choice, 4 options each. No answers here — see [[Lecture 12 - Quiz - Answers]]. Full note: [[Lecture 12 - Distributed Transactions]].

## Medium

**M1.** What does the "I" in ACID stand for, and what does it mean in this lecture's terms?
A. Independent — transactions must run on physically separate machines
B. Isolated — transactions can't see each other's intermediate/in-progress state
C. Indexed — all records touched by a transaction must have an index
D. Incremental — transactions must commit in small, incremental steps

**M2.** Per this lecture's definition, a concurrent execution of a set of transactions is serializable if:
A. Every transaction finishes before the next one starts
B. There exists some serial (one-at-a-time) order of the same transactions producing the same result
C. No two transactions ever read the same record
D. The database uses locking rather than optimistic concurrency control

**M3.** Under two-phase locking, when is a transaction allowed to release a lock it holds?
A. As soon as it's done reading or writing that specific record
B. Only after it commits or aborts
C. Whenever another transaction requests it, to avoid blocking
D. After a fixed timeout, regardless of transaction state

**M4.** In the two-phase commit protocol, what two possible votes can a participant send in response to a "prepare" message?
A. "Ready" or "Not Ready"
B. "Commit" or "Rollback"
C. "Yes" or "No"
D. "Ack" or "Nack"

**M5.** Which of the following is explicitly NOT a concern this lecture addresses under the "C" in ACID?
A. Isolation between concurrent transactions
B. Application-declared invariants being enforced by the database
C. Atomicity of multi-step writes
D. Durability of committed writes

**M6.** What must a participant do, durably, before replying "yes" to a prepare message?
A. Nothing — the vote itself is sufficient
B. Send an acknowledgement to all other participants
C. Write its new values and held locks to persistent storage (e.g. a disk log)
D. Notify the client directly that the transaction is proceeding

## Hard

**H1.** A transaction coordinator has sent prepare messages to participants A and B, and has received neither reply after a long timeout. According to the lecture, what is the coordinator entitled to do?
A. Wait indefinitely, since it cannot know whether A or B already committed
B. Unilaterally decide to abort, since no commit message could possibly have been sent yet
C. Unilaterally decide to commit, assuming silence means success
D. Immediately tell the client the transaction succeeded, pending confirmation

**H2.** Participant B has already replied "yes" to a prepare message and is now waiting for the coordinator's final decision, which never arrives due to a network partition. What is B allowed to do after waiting a long time?
A. Abort unilaterally, since it's been waiting too long
B. Commit unilaterally, since it already voted yes
C. Neither — B must keep blocking until it hears the actual decision
D. Ask another participant what they decided and follow that

**H3.** Why does the lecture say two-phase commit does NOT provide high availability, in contrast to Raft?
A. 2PC uses more network bandwidth than Raft
B. In 2PC every participant does different work and all must complete; in Raft all replicas do the same work and only a majority is needed
C. 2PC doesn't use persistent storage at all, making it inherently fragile
D. Raft doesn't require a leader, while 2PC always requires one

**H4.** Two transactions, T1 (`a` then `b`) and T2 (`b` then `a`), run concurrently under two-phase locking. What is the most likely outcome if both proceed far enough?
A. They always complete successfully with no conflict, since 2PL prevents this by design
B. A deadlock, since each holds a lock the other needs next
C. T2 is always aborted automatically before it can request any lock
D. The database merges their effects into a single combined transaction

**H5.** Why must a transaction coordinator write its commit/abort decision to disk BEFORE sending the first commit or abort message to any participant?
A. To comply with ACID's "Consistent" requirement
B. So it can recover and correctly resend the same decision to all participants if it crashes partway through notifying them
C. To allow participants to look up the decision directly from the coordinator's disk
D. It isn't actually required — only participants need to log before voting

## Very Hard

**VH1.** Suppose a coordinator crashes after receiving yes votes from all participants but before writing its decision to disk or sending any commit/abort message. What is the safe outcome on recovery, and why?
A. Commit, because all participants already voted yes
B. Abort, because the coordinator's log shows no recorded decision, and no commit message could have been sent yet
C. The coordinator must ask each participant whether they think it committed
D. The transaction is permanently unresolvable and requires total data loss acceptance

**VH2.** Participant B crashes, reboots, and finds a log entry showing it had replied "yes" to a prepare for transaction 77, but no commit or abort record for that transaction. What must B do, and why can it not simply decide to abort on its own?
A. B may abort immediately, since it has no further information
B. B must remain able to commit if later told to, because the coordinator may have already told other participants to commit based on B's yes vote
C. B should re-run the original operation from scratch to determine the correct outcome
D. B should contact the client directly to ask what to do

**VH3.** The lecture's "combined system" (replicating the coordinator and each participant with Raft) reduces the practical frequency of 2PC's blocking window, but does it eliminate the underlying two-directions-are-unsafe argument (a participant that voted yes cannot infer commit or abort on its own)?
A. Yes — replicating the coordinator removes the single point of decision-making entirely
B. No — the logical argument that a yes-voting participant can't infer the outcome is unaffected; replication only makes the coordinator itself far less likely to be unreachable for long
C. Yes — because Raft guarantees progress as long as a majority is alive, 2PC's blocking is impossible in the combined system
D. No — the combined system actually makes blocking strictly more likely because there are more servers that could fail

**VH4.** Why is pessimistic (locking-based) concurrency control generally preferred over optimistic concurrency control when conflicts between transactions are frequent?
A. Locking is always faster regardless of conflict rate
B. Optimistic concurrency control would cause frequent aborts/retries under high conflict rates, wasting the work already done, while locking simply delays transactions instead of discarding their work
C. Optimistic concurrency control cannot detect conflicts at all
D. Pessimistic concurrency control never requires any waiting
