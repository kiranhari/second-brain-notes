---
title: "Chapter 10 - Quiz - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 10
tags: [book-notes, quiz, answers, ddia]
status: done
---

# Chapter 10 - Quiz - Answers

Answers to [[Chapter 10 - Quiz]].

## Medium

**M1. B.** Linearizability is defined as a recency guarantee. Once a write completes, every later read must see that value or a newer one.

**M2. B.** A register is the abstract single object, one key, one row, one document, that linearizability is defined over.

**M3. A.** Linearizability demands recency on a single object. Serializability guarantees some valid serial transaction order but allows stale reads and spans multiple objects.

**M4. B.** A Lamport timestamp is a pair of a local counter value and a node ID, used together to produce a total order.

**M5. B.** Figure 10-6 shows a concrete execution where the quorum condition holds, yet a later-starting read returns an older value than an earlier-completing one, a direct linearizability violation.

**M6. B.** Termination is the chapter's named liveness property: every node that does not crash must eventually decide a value. The other three properties (agreement, integrity, validity) are safety properties.

## Hard

**H1. B.** Partition tolerance is not something a team gets to opt out of, a network either experiences a partition or it doesn't. The real design choice only exists once a partition has already happened: serve stale data, or refuse to serve.

**H2. B.** Attiya and Welch prove a mathematical lower bound: linearizable response time is tied to the network's own delay uncertainty. This rules out ever finding a faster linearizable algorithm, not just today's algorithms being imperfect.

**H3. B.** Because the photos database never directly observed the accounts database's writes, its local counter can lag behind, letting the photo upload receive a lower timestamp than the later privacy change, even though the user performed the actions in the opposite, intended order.

**H4. B.** With two nodes, whichever one reads the incremented value can safely conclude the other node won, with no further communication needed. With three or more, the winner must actively notify everyone else, and a crash before that notification leaves the rest stuck.

**H5. B.** One unreliable link can cause repeated, needless leader elections or forced resignations, starving the system of real progress, this is why later Raft implementations added a pre-vote phase to address it.

## Very Hard

**V1. B.** Service discovery mainly needs to be fast and highly available, not strictly linearizable. The chapter recommends a simpler cached approach with TTL-based refresh over paying consensus's cost for this particular use case.

**V2. A.** Knowing your own timestamp is the lowest requires hearing from every other node that might have generated a competing one. An unreachable node makes that certainty impossible, stalling the decision indefinitely, exactly the fault-intolerance consensus exists to avoid.

**V3. B.** Full strict serializability requires extra, expensive cross-transaction coordination. Many applications' actual correctness requirements are already satisfied by serializability alone, so skipping that extra cost is a legitimate, deliberate trade-off, not a missing feature.
