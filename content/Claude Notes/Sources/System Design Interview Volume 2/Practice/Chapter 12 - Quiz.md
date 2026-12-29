---
title: "Chapter 12 - Quiz"
chapter: 12
tags: [practice, quiz, sources/system-design-interview-vol2, chapter/12]
---

See [[Chapter 12 - Digital Wallet]]. Answers: [[Chapter 12 - Quiz - Answers]].

## Medium

**M1.** Why does 1 million TPS of transfers actually require provisioning for roughly 2 million TPS?
- A) Because of network latency
- B) Each transfer requires two database operations: a debit and a credit
- C) Because Redis requires double writes
- D) Because of currency conversion overhead

**M2.** What is the main flaw in the naive in-memory Redis sharding solution?
- A) Redis cannot store numbers
- B) The two account updates (debit and credit) are not atomic, so a crash between them leaves the transfer half-done
- C) ZooKeeper cannot handle sharding
- D) Redis clusters are limited to 3 nodes

**M3.** In TC/C, what happens during the Try phase?
- A) The final balance change is permanently applied to both accounts
- B) Resources are reserved via a committed local transaction (e.g., deducting from the sending account), without yet applying the corresponding effect on the other side
- C) Nothing happens until the Confirm phase
- D) A rollback is automatically triggered

**M4.** What is the key difference between a Command and an Event in Event Sourcing?
- A) They are the same thing
- B) A Command is an unvalidated intention; an Event is the validated, deterministic, past-tense fact that results from a valid command
- C) Commands are stored in a database; Events are not stored at all
- D) Events can be invalid; Commands cannot

## Hard

**H1.** Why is only "deduct first, NOP second" (Choice 1) a valid Try-phase operation order in TC/C?
- A) Because NOP operations are required by regulation
- B) Crediting the receiving side first risks funds being drained before a subsequent Cancel could claw them back; doing both concurrently creates unresolvable ambiguity on partial failure
- C) Because databases process debits faster than credits
- D) Because Try phases must always start with account A alphabetically

**H2.** Why does the chapter conclude that only the Event list needs a strong reliability (Raft-based) guarantee, not Commands, State, or Snapshots?
- A) Because Commands and State are never written to disk
- B) State and Snapshots are regenerable by replaying events; Commands can't guarantee reproducing the same Events since event generation isn't guaranteed deterministic — only the Event list is both irreplaceable and sufficient to regenerate everything else
- C) Because Raft can only replicate one type of data at a time
- D) Because Commands are encrypted and therefore already safe

**H3.** Why does CQRS publish the full event stream rather than a single current-state view?
- A) Publishing events is always faster than publishing state
- B) Different consumers need different derived views (e.g., simple balance lookup vs. hourly audit snapshot), and only the raw event stream lets each build exactly the view it needs
- C) State cannot be serialized
- D) Events take up less storage than state

## Very Hard

**VH1.** Why does TC/C's visible, temporarily "unbalanced" intermediate state (e.g., a missing dollar between Try and Confirm) not violate payment correctness?
- A) Because TC/C ignores correctness requirements
- B) The accounting invariant only needs to hold once a logically single transaction is fully complete; TC/C's design guarantees the Confirm or Cancel step will eventually run and restore the invariant, making the intermediate state bounded and recoverable rather than a permanent violation
- C) Because the missing dollar is simply written off
- D) Because 2PC also has this same problem

**VH2.** Why does the chapter recommend orchestration over choreography for Saga coordination in a digital wallet specifically?
- A) Choreography is technically impossible to implement
- B) Choreography requires each service to maintain its own internal state machine to react to others' events, which becomes unmanageable as the number of services grows; a central orchestrator handles this complexity more predictably
- C) Orchestration requires no coordination logic at all
- D) Choreography is banned by financial regulations
