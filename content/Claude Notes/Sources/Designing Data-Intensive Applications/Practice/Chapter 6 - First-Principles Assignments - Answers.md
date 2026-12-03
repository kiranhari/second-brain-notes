---
title: "Chapter 6 - First-Principles Assignments - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 6
tags: [book-notes, first-principles, assignments, answers, ddia]
status: done
---

# Chapter 6 - First-Principles Assignments - Answers

Model answers to [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 6 - First-Principles Assignments]]. Try each assignment yourself first.

## Assignment 1 - "Last write wins achieves consistency at the cost of data loss"

1. **Restated plainly**: picking the write with the latest timestamp makes all replicas agree on one final answer, but it does so by throwing away any other writes that were racing against it, without regard for what they meant.
2. **One assumption**: this assumes more than one write genuinely raced for the same record, if conflicts structurally can't occur (unique-key inserts only), there's nothing for LWW to discard.
3. **Ground truth**: a timestamp only records *when* a write was made, it carries no information about whether the writer knew about any other write happening around the same time, so "latest timestamp" and "the write that should win on the merits" are two entirely unrelated properties that LWW conflates.
4. **Rebuilt in plain words**: if two people each independently cross out and rewrite the same line of a shared whiteboard at almost the same moment, and you decide the "real" final answer is whichever one happened to have its marker touch the board a fraction of a second later, you haven't resolved a disagreement, you've just picked a winner by coin-flip and erased the other person's contribution entirely.
5. **Situation where LWW genuinely causes no data loss**: a system that only ever inserts new records with globally unique keys and never updates existing ones (an append-only event log, for instance) has no real conflicts for LWW to adjudicate in the first place, since two writes can never target the same existing record, LWW's timestamp comparison never actually has to discard anything meaningful.

## Assignment 2 - "A leaderless system's resilience comes from not distinguishing the normal case from the failure case"

1. **Restated plainly**: a leaderless system handles a slow or failed node using the exact same logic it always uses (ask several nodes, use whichever answer fastest), so there's no separate "something broke, now what" decision to get wrong.
2. **One assumption**: this assumes requests genuinely do go to multiple replicas in parallel as standard practice, not merely as a rarely-exercised fallback.
3. **Ground truth**: a single-leader system's fast path (talk to the one leader) and its failure path (detect failure, elect new leader, reroute clients) are structurally different pieces of code, exercised under different conditions, while a leaderless system's only path (query several nodes, use the fastest acceptable responses) already handles a slow or absent node as just another input to the same logic, not a distinct scenario requiring its own code and its own decision.
4. **Rebuilt in plain words**: if you always text three friends the same question and go with whoever answers first, one friend being asleep or slow to reply doesn't require you to do anything different, you just get your answer from someone else, same as always. But if you have one designated "the decider" friend you always ask, and they go silent, you now face a brand-new, separate problem: figuring out whether they're really gone and picking a new decider.
5. **Situation where a leaderless system's performance still suffers from a gray failure**: if the gray-failure node happens to be required to meet the quorum threshold (for example, with a large `w` or `r` close to `n`, where almost every node's response is needed), a slow node directly delays the overall request even though the system never "decided" anything about its state, because the operation genuinely cannot complete until enough nodes, including possibly the slow one, have responded, exactly the trade-off the chapter names when discussing larger quorum sizes raising the odds of hitting a slow replica.

## Assignment 3 - "Multi-leader replication cannot enforce cross-record invariants like global uniqueness"

1. **Restated plainly**: when more than one node can independently accept writes without checking with the others first, nothing stops two of them from each approving something that looks fine alone but conflicts once you consider both together.
2. **One assumption**: this assumes the invariant genuinely spans records or depends on a check performed locally in isolation (uniqueness, a balance never going negative), not a per-record, self-contained constraint any single leader could enforce entirely on its own.
3. **Ground truth**: each leader only has direct, immediate knowledge of its own local state at write time, cross-leader replication is asynchronous, meaning a leader fundamentally cannot know, at the moment it accepts a write, whether a conflicting write has already been accepted somewhere else, checking an invariant against stale or absent information about other leaders' state cannot reliably enforce that invariant.
4. **Rebuilt in plain words**: if two box offices for the same single-seat theater show can each independently sell "the last seat" to a different customer because neither one can see the other's sales in real time, you will sometimes oversell that seat, no matter how carefully each box office checks its own local records before saying yes.
5. **Realistic workaround, and its limitation**: assigning each leader a disjoint range of values (the chapter's own example: one leader issues only odd IDs, another only even IDs) avoids *that specific* class of conflict (duplicate ID assignment) without needing cross-leader coordination at write time, but it only works for invariants that can be partitioned cleanly like this in advance, it does nothing for a genuinely dynamic invariant like "this username, chosen freely by any user on any leader, must be unique across the whole system," which fundamentally still requires the kind of cross-node coordination multi-leader replication is built to avoid.
