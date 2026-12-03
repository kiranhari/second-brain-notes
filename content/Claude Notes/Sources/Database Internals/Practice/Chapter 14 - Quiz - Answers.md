---
title: "Chapter 14 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 14 — Quiz — Answers

Questions in [[Chapter 14 - Quiz]].

## Medium

1. **B.** Agreement (unanimous decision), validity (the value was actually proposed), and termination (correct processes eventually decide).
2. **B.** Without validity, an algorithm could satisfy agreement trivially by always outputting some fixed default value, regardless of what was actually proposed — technically unanimous, but completely useless.
3. **B.** Proposer, acceptor, and learner — often colocated within the same physical process.
4. **B.** The proposer must use the value of the highest-numbered already-accepted proposal reported by any responding acceptor, not its own preferred value, once any value has already been accepted somewhere.
5. **B.** Multi-Paxos introduces a distinguished leader that, once established, can skip the propose phase for subsequent values and go straight to replication.

## Hard

6. **B.** Lease correctness depends on bounded clock drift between participants; if clocks drift too far apart, one side might believe the lease is still valid while another believes it's expired, which can actually break linearizability despite the lease mechanism being in place.
7. **B.** Fast rounds let acceptors accept values from any proposer rather than only a designated coordinator, introducing a genuine risk of collisions — different acceptors accepting conflicting values from different concurrent proposers — which forces a recovery round.
8. **B.** Flexible Paxos only requires the propose-phase quorum and accept-phase quorum to overlap (Q1+Q2>N), rather than requiring both to independently be majorities of all nodes.
9. **B.** A voter denies its vote if its own log is more up-to-date than the candidate's (higher term, or same term with a longer log), ensuring only sufficiently up-to-date candidates can become leader.
10. **B.** PBFT requires n = 3f+1 nodes, since the system must tolerate up to f actively malicious nodes plus up to f more merely unresponsive-but-honest nodes simultaneously, while still retaining enough genuinely correct nodes to outvote the faulty ones.

## Very Hard

11. **B.** Raft's log matching property guarantees that if two logs share an identical entry at a given (term, index), every entry preceding it in both logs is also guaranteed to be identical — this is a structural invariant, not a coincidence.
12. **B.** Classic Paxos offers high availability (a leader is freshly established each round) at higher message cost; Multi-Paxos offers high throughput via a fixed leader but risks a bottleneck; EPaxos's dependency-based ordering sidesteps the fixed-leader bottleneck while still achieving low-overhead fast-path commits for the (typically common) case of non-interfering commands.
13. **B.** A view change is triggered when enough replicas (2f matching view-change votes) suspect the current primary has failed, letting the system establish a new primary and continue rather than stalling indefinitely on an unresponsive or compromised one.
14. **B.** The generalized formulation reconstructs the exact same safety guarantees as classic Paxos (e.g., "Maybe v" mirrors a proposer being forced to adopt an already-accepted value) using immutable write-once registers and message passing, offering a different way to reason about the same underlying mechanics rather than a new algorithm with different guarantees.
15. **B.** Crash-tolerant algorithms can trust any response they actually receive as honest, needing only quorum-sized coordination; Byzantine-tolerant algorithms cannot extend that trust to any single node and must cross-validate messages directly among nodes, which is what drives message complexity toward O(N²) per step.
