---
title: "Chapter 11 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 11 — Quiz

No answers here — see [[Chapter 11 - Quiz - Answers]].

## Medium

1. What does the CAP conjecture actually say is impossible?
   - A) Building a distributed system at all
   - B) Simultaneously guaranteeing full consistency (linearizability) and full availability during a network partition
   - C) Achieving any form of replication
   - D) Using more than three replicas

2. What is the difference between a safe, regular, and atomic register?
   - A) They are synonyms
   - B) Safe allows arbitrary values during concurrent writes; regular returns the last completed or overlapping write's value; atomic (linearizable) guarantees a single well-defined visibility point
   - C) Atomic registers cannot be read concurrently at all
   - D) Regular registers are the strongest of the three

3. What is a linearization point?
   - A) The moment a node crashes
   - B) The single instant at which a write's effects become visible to all subsequent readers
   - C) The point where two replicas diverge
   - D) A checkpoint in a write-ahead log

4. What is the key difference between sequential consistency and linearizability?
   - A) Sequential consistency does not require any ordering at all
   - B) Sequential consistency requires a total order consistent with each process's own program order, but does not require that order to match real/wall-clock time
   - C) Linearizability is weaker than sequential consistency
   - D) Sequential consistency only applies to single-threaded programs

5. What does a vector clock help a system do?
   - A) Synchronize physical clocks exactly
   - B) Reconstruct causal order between events, buffering messages until all their dependencies have arrived
   - C) Guarantee linearizability
   - D) Eliminate the need for replication

## Hard

6. Why are sequentially consistent histories not composable, while linearizable ones are?
   - A) Sequential consistency does not apply to multiple objects
   - B) Combining two independently sequentially-consistent objects' histories can produce a combined history with no single consistent total order, since sequential consistency ignores real time; linearizability's real-time ordering prevents this
   - C) Linearizability cannot be combined across objects either
   - D) Composability is only relevant for CRDTs

7. What does R+W>N guarantee in a tunable-consistency system, and what does it NOT guarantee?
   - A) It guarantees full linearizability with no exceptions
   - B) It guarantees any read quorum overlaps with any write quorum (so the latest completed write is reachable), but does NOT guarantee monotonic reads across successive queries if a write only partially completed
   - C) It guarantees the system can tolerate any number of node failures
   - D) It eliminates the need for anti-entropy repair

8. What is the purpose of a witness replica?
   - A) To serve as the primary leader
   - B) To reduce storage cost by normally storing only a marker that a write occurred, rather than the full data, while still participating in quorums
   - C) To permanently replace a failed copy replica
   - D) To eliminate the need for quorums

9. What are the three required properties of an operation for it to be used in a CmRDT (operation-based CRDT)?
   - A) Fast, cheap, and simple
   - B) Side-effect-free, commutative, and causally ordered
   - C) Linearizable, sequential, and causal
   - D) Idempotent, atomic, and durable

10. What is the key difference between causal consistency and PRAM/FIFO consistency?
    - A) They are identical
    - B) Causal consistency orders any causally-related operations (even from different processes); PRAM/FIFO only orders operations originating from the same process
    - C) PRAM is strictly stronger than causal consistency
    - D) Causal consistency does not use logical clocks

## Very Hard

11. A database claims to be "AP" under CAP. According to the chapter's cautions about CAP terminology, what should you verify before trusting this label?
    - A) Nothing; the label is always precise and sufficient
    - B) Whether the system's actual tested behavior matches CAP's strict definitions of availability (no latency bound, every nonfailing node responds) and consistency (linearizability), since real systems often use these terms more loosely than CAP's formal definitions
    - C) Whether the system uses Byzantine fault tolerance
    - D) Whether the system has more than five replicas

12. Why does the book argue that linearizability is composable (combining linearizable histories of independent objects is still linearizable) but caution that this composability has a limited scope?
    - A) Because composability does not actually hold for linearizability
    - B) Because composability holds per-object; operations that span multiple objects still require additional synchronization beyond each object's own linearizability guarantee
    - C) Because linearizability only applies to a single object in the entire system
    - D) Because composability requires CRDTs specifically

13. A grow-only counter CRDT and a PN-Counter CRDT both use vector-style state. What is the specific structural difference that lets PN-Counters support decrements safely?
    - A) PN-Counters use a single vector with negative values allowed
    - B) PN-Counters maintain two separate vectors (P for increments, N for decrements), each independently merge-safe via max, with the counter's value computed as sum(P) − sum(N)
    - C) PN-Counters require a central coordinator for decrements
    - D) PN-Counters cannot be merged commutatively

14. Why does the chapter emphasize that consistency models are "local" to the system that provides them, warning against stacking weaker-guarantee systems underneath stronger-guarantee ones?
    - A) Because consistency models never interact with system architecture
    - B) Because a stronger guarantee at one layer can be silently undermined if a layer it depends on beneath it only provides a weaker guarantee, risking unrecoverable inconsistency or data loss that the upper layer's own guarantee can't detect or prevent
    - C) Because all consistency models are equivalent in practice
    - D) Because this only matters for CRDT-based systems

15. Comparing causal consistency's vector-clock-based conflict handling (as in Riak) to Cassandra's last-write-wins approach, what is the core tradeoff between them?
    - A) They provide identical guarantees with no tradeoff
    - B) Vector clocks detect and expose genuine conflicts for explicit (often application-specific) reconciliation, preserving all conflicting writes; last-write-wins resolves conflicts automatically and simply, but silently discards one of the conflicting writes without giving the application a chance to reconcile them
    - C) Last-write-wins is strictly more consistent than vector clocks
    - D) Vector clocks eliminate the possibility of conflicts entirely
