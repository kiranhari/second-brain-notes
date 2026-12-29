---
title: "Lecture 7 - Quiz - Answers"
tags: [practice, quiz, answers, mit-6824, lecture7]
---

# Lecture 7 — Quiz — Answers

Questions: [[Lecture 7 - Quiz]]

## Medium

**M1. B — `prevLogIndex` and `prevLogTerm`.**
These identify the slot immediately before the new entries and the term it's supposed to hold, letting the follower check consistency before accepting. (A) is persisted election state, unrelated to per-RPC consistency checking. (C) is volatile commit-tracking state, not carried on `AppendEntries` itself in this form. (D) are the *reply* fields used only by the fast-backup optimization (section 4), not sent by the leader.

**M2. B — the follower rejects; the leader decrements `nextIndex` and retries.**
This is the exact basic backup loop from section 0. (A) describes something closer to a worst-case fallback, not the normal step. (C) is wrong — a single rejection never triggers a new election; elections are driven by timeouts, not consistency-check failures. (D) contradicts the entire mechanism — the leader must act on the rejection, not ignore it.

**M3. B.**
A reply to the client only happens after majority commit + execution; an entry on only a minority could never have cleared that bar, so the client never got a reply and will resend. (A) is false — minority entries are genuinely unique stale data, not duplicates. (C) overclaims a guarantee Raft doesn't make about command content. (D) is false — Raft never asks clients before internal log repair.

**M4. B.**
This is Figure 2's exact persistent/volatile split as the lecture explains it. (A) under-states what must be persisted. (C) over-states it — explicitly not all fields are persistent. (D) misdescribes Figure 2's actual model, where the *log* is persisted but application state is explicitly assumed not to be.

**M5. B.**
Snapshotting exists specifically to avoid the "replay millions of entries, taking hours" cost after every restart. (A) is a real side benefit at best, not the motivation given. (C) is unrelated — compaction has nothing to do with leader count. (D) is false — `AppendEntries` is still used for everything after the snapshot point.

## Hard

**H1. B.**
Winning any election requires a majority, which (by majority overlap) includes at least one of the other two servers; that server's vote and the associated term are persisted per Figure 2, so neither 6 nor 7 can be reused once at least one surviving server durably remembers having voted in that term. (A), (C), (D) are all invented rules not in Raft.

**H2. B.**
This is exactly the counter-example: server 1's long log is entirely uncommitted and un-replicated, while servers 2/3's shorter log holds an already-committed entry — "longest wins" would let server 1 overwrite committed data. (A), (C), (D) are not real concerns the lecture raises about this rule.

**H3. B.**
Section 5.4.1: equal last-log term falls back to comparing log length, granting the vote only if the candidate's log is at least as long. (A) and (D) invert or overstate the rule; (C) is not how Raft is specified.

**H4. B.**
Once log entries before some index are discarded via snapshotting, the leader physically has nothing left to send for that range via `AppendEntries` — `InstallSnapshot` exists specifically to transfer the compacted state itself. (A) overstates its role — `AppendEntries` is still used for everything after the snapshot point. (C) is false — it's used whenever a follower falls behind the leader's oldest remaining log entry, not only for brand-new servers. (D) is unrelated to persistence requirements.

## Very Hard

**V1. A.**
This is precisely the Figure 8 danger: the leader must not treat an older-term entry as committed, and act on it (execute + reply), purely because it currently sits on a majority — it must first get a current-term entry to a majority, which retroactively confirms the older entry. (B), (C), (D) are not restrictions the lecture discusses in this context — the leader can still resend the entry, accept new requests, and increment its term; what it specifically cannot do is treat the old entry as safely committed on majority-replication evidence alone.

**V2. B.**
The follower signals "I have nothing here at all" with a sentinel (commonly `XTerm = -1`) plus `XLen` (its actual log length); the leader then sets `nextIndex` to `XLen` and sends from there — this is fast-backup Case 3 from section 4 of the note. (A), (C), (D) all misdescribe the signaling/response mechanism.

**V3. B.**
`R1→2` must follow `write(X,2)`; `R2→1` must follow `write(X,1)` and — since nothing should read a stale value after a later write is already visible to another observer — effectively cannot be placed after `write(X,2)` either, yet `R2` happens strictly after `R1` (which already reflects `write(X,2)`) in real time. No single total order can satisfy all these constraints simultaneously — that's the cycle. (A) is false in general (reads returning different values is normal); (C) and (D) are irrelevant to linearizability.
