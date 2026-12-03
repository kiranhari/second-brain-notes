---
title: "Chapter 8 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 8 — Quiz

No answers here — see [[Chapter 8 - Quiz - Answers]].

## Medium

1. What is the key structural difference between a concurrent system and a distributed system, per this chapter?
   - A) Concurrent systems always run faster
   - B) Distributed systems have no shared memory; participants have only local state and communicate by message passing
   - C) Distributed systems never have more than two participants
   - D) Concurrent systems cannot have more than one possible outcome

2. What guarantee does a fair-loss link NOT provide?
   - A) No creation of messages that were never sent
   - B) The sender always knows whether a given message was delivered
   - C) Eventual delivery if the sender retransmits infinitely and both parties are correct
   - D) Finite duplication

3. What makes an operation safe to retry without special handling?
   - A) It must be read-only
   - B) It must be idempotent — repeatable with no additional effect beyond the first application
   - C) It must complete in under one second
   - D) It must not involve the network

4. What is backpressure?
   - A) Increasing queue capacity indefinitely
   - B) Slowing producers down to match the rate consumers can actually process
   - C) A type of network partition
   - D) A failure detection algorithm

5. What does FLP Impossibility actually claim?
   - A) Consensus is impossible under any circumstances
   - B) No deterministic consensus protocol can guarantee agreement in bounded time under pure asynchrony, even with a single crash failure
   - C) Consensus requires Byzantine fault tolerance
   - D) Consensus is only possible with more than three processes

## Hard

6. Why can't acknowledgments alone turn a fair-loss link into a perfect link?
   - A) Acknowledgments are not part of any real protocol
   - B) The acknowledgment itself can also be lost, and without retransmission and deduplication, delivery still isn't guaranteed and duplicates aren't prevented
   - C) Acknowledgments require a synchronous system
   - D) Fair-loss links cannot carry acknowledgment messages

7. What is the difference between a network partition and general unreliability (packet loss, unpredictable latency)?
   - A) There is no meaningful difference
   - B) A partition involves one or more groups of participants becoming fully isolated and proceeding independently, which can produce conflicting results, unlike transient unreliability
   - C) Partitions only happen in synchronous systems
   - D) General unreliability only affects a single message, never a connection

8. Why does the book caution against assuming schema or cluster-topology metadata is always strongly consistent, even in an otherwise eventually-consistent system?
   - A) Because strong consistency is always slower
   - B) Because a real historical bug (Apache Cassandra) resulted from exactly this unexamined assumption — nodes encoding/decoding under different schema versions during propagation caused corruption
   - C) Because metadata cannot be replicated
   - D) Because eventually consistent systems cannot store metadata at all

9. What is the difference between crash-stop and crash-recovery failure models?
   - A) They are identical
   - B) Crash-stop assumes a process never resumes after failing; crash-recovery assumes it can resume and continue from where it left off, requiring durable state and a recovery protocol
   - C) Crash-recovery only applies to Byzantine faults
   - D) Crash-stop requires a synchronous system

10. Why is a synchronous timing model able to support timeouts and leader election, while an asynchronous model cannot reliably do so?
    - A) Asynchronous systems do not have clocks at all
    - B) A synchronous model bounds message delivery time and relative process speed, making a timeout a meaningful signal; an asynchronous model has no such bound, so a slow process is indistinguishable from a crashed one
    - C) Leader election is only theoretically possible, never implemented
    - D) Synchronous systems cannot fail

## Very Hard

11. A system is designed under the partially synchronous model. What does this model assume that pure synchrony does not, and why is this a more realistic basis for practical algorithms?
    - A) It assumes failures never occur
    - B) It assumes timing bounds (delivery delay, clock drift, relative speed) hold most of the time rather than always exactly, better matching real networks that are usually well-behaved but occasionally violate strict bounds
    - C) It assumes all processes are Byzantine
    - D) It assumes unbounded message delivery time at all times

12. Why does the chapter argue that giving a recovered, crashed process a new identity does not make the crash-stop model equivalent to crash-recovery?
    - A) Identities are irrelevant to any failure model
    - B) Most algorithms reason about a fixed, known process list and precise tolerable-failure counts; swapping in a "new" identity changes the membership the algorithm reasons about, rather than modeling the same process resuming
    - C) Crash-recovery does not allow process identity to be preserved
    - D) New identities are only used in Byzantine fault models

13. A client experiences repeated timeouts calling a struggling service and retries immediately in a tight loop. What two named techniques does the chapter recommend, and what specific problem does each solve?
    - A) Sharding and replication; they improve storage capacity
    - B) Backoff (waiting longer between retries, avoiding compounding an already-overloaded server) and jitter (randomizing that wait across clients, avoiding synchronized retry storms)
    - C) Checksums and compression; they reduce message size
    - D) Consensus and leader election; they establish a single source of truth

14. Why does the book distinguish "exactly-once delivery" from "exactly-once processing," arguing the latter is what's actually achievable?
    - A) Because delivery and processing are the same thing at the protocol level
    - B) Because a link may deliver a message more than once (e.g., due to retransmission), but if the processing layer deduplicates, the application only ever acts on it once — achievable without requiring the underlying transport to never duplicate
    - C) Because exactly-once processing requires Byzantine fault tolerance
    - D) Because TCP guarantees exactly-once delivery across all sessions

15. A distributed algorithm assumes the crash-fault model. A bug causes one node to occasionally send messages with corrupted, self-contradictory values to different peers, mimicking normal protocol traffic. What is the most accurate description of the resulting situation?
    - A) This is still within the crash-fault model and the algorithm should handle it correctly
    - B) This is actually a Byzantine (arbitrary) fault, which crash-fault-model algorithms are not designed to tolerate, and could cause incorrect behavior the algorithm's guarantees don't cover
    - C) This is an omission fault, fully covered by crash-fault-tolerant algorithms
    - D) This has no effect since crash-fault algorithms tolerate all failure types
