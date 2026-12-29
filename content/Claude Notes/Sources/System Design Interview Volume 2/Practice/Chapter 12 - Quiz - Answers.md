---
title: "Chapter 12 - Quiz - Answers"
chapter: 12
tags: [practice, quiz, answers, sources/system-design-interview-vol2, chapter/12]
---

Quiz: [[Chapter 12 - Quiz]].

## Medium
- **M1: B.** Each transfer requires two database operations: a debit and a credit.
- **M2: B.** The two account updates are not atomic, so a crash between them leaves the transfer half-done.
- **M3: B.** Resources are reserved via a committed local transaction (e.g., deducting from the sending account), without yet applying the corresponding effect on the other side.
- **M4: B.** A Command is an unvalidated intention; an Event is the validated, deterministic, past-tense fact that results from a valid command.

## Hard
- **H1: B.** Crediting the receiving side first risks funds being drained before a subsequent Cancel could claw them back; doing both concurrently creates unresolvable ambiguity on partial failure.
- **H2: B.** State and Snapshots are regenerable by replaying events; Commands can't guarantee reproducing the same Events since event generation isn't guaranteed deterministic — only the Event list is both irreplaceable and sufficient to regenerate everything else.
- **H3: B.** Different consumers need different derived views, and only the raw event stream lets each build exactly the view it needs.

## Very Hard
- **VH1: B.** The accounting invariant only needs to hold once a logically single transaction is fully complete; TC/C's design guarantees the Confirm or Cancel step will eventually run and restore the invariant, making the intermediate state bounded and recoverable rather than a permanent violation.
- **VH2: B.** Choreography requires each service to maintain its own internal state machine to react to others' events, which becomes unmanageable as the number of services grows; a central orchestrator handles this complexity more predictably.
