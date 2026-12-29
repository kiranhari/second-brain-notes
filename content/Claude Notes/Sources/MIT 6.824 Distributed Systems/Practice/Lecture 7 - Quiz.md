---
title: "Lecture 7 - Quiz"
tags: [practice, quiz, mit-6824, lecture7]
---

# Lecture 7 — Quiz

No answers here — see [[Lecture 7 - Quiz - Answers]].

## Medium

**M1.** What two fields does every `AppendEntries` RPC carry, beyond the new command, that let a follower check consistency with the leader?
A. `currentTerm` and `votedFor`
B. `prevLogIndex` and `prevLogTerm`
C. `commitIndex` and `lastApplied`
D. `XTerm` and `XIndex`

**M2.** When a follower's consistency check fails, what does it send back to the leader, and what does the leader do in response under the basic (non-fast) backup scheme?
A. The follower sends its entire log; the leader replaces its own log with the follower's
B. The follower sends a rejection; the leader decrements that follower's `nextIndex` by one and retries
C. The follower sends a rejection; the leader immediately elects a new leader
D. The follower sends its `commitIndex`; the leader ignores the rejection and proceeds anyway

**M3.** According to the lecture, why is it always safe to erase a log entry that exists on only a minority of servers?
A. Minority entries are always duplicates of majority entries
B. That entry could never have been committed, executed, or replied-to, since a reply requires majority acknowledgment — so the client will simply resend its request
C. Raft guarantees minority entries are never real client commands
D. The leader is required to ask the client's permission before erasing anything

**M4.** What must be true of the state a server persists to disk, per Figure 2?
A. Only `commitIndex` needs to be persisted
B. `log[]`, `currentTerm`, and `votedFor` must be persisted; `commitIndex`, `lastApplied`, `nextIndex[]`, and `matchIndex[]` do not
C. All eight pieces of Figure 2 state must be persisted equally
D. Nothing needs to be persisted if the application state itself is persisted instead

**M5.** What is the core motivation for log compaction / snapshotting, per the lecture?
A. To make the log easier to read for debugging purposes
B. To avoid having to replay a potentially huge, slow-growing log from the very beginning after every crash and restart
C. To allow multiple leaders to exist simultaneously
D. To eliminate the need for the `AppendEntries` RPC entirely

## Hard

**H1.** In the lecture's counter-example (section 1 of the note), why must the term number after server 1's two solo crashes be 8, and not 6?
A. Because 8 is simply the next integer after 7, by convention
B. Because at least one of the other two servers must have voted for server 1 in term 6 or 7, and Figure 2 requires that vote's term to be persisted — so a later election cannot reuse term 6 or 7
C. Because Raft always skips even-numbered terms after two consecutive crashes
D. Because the client specifically requested term 8 in its next request

**H2.** Why would the "longest log wins" election rule be unsafe, per the lecture's worked counter-example?
A. It would always elect the leader with the slowest network connection
B. It could let a server with a long but entirely uncommitted, un-replicated log become leader and force already-committed, majority-replicated entries on other servers to be overwritten
C. It would require every server to have exactly the same log length before any election
D. It would make elections take longer than the randomized-timeout scheme allows

**H3.** What is the correct interpretation of the Section 5.4.1 "up-to-date" check when a candidate's last log entry has a term EQUAL to the voter's last log entry term?
A. The voter always denies the vote in this case
B. The voter compares log length; it votes yes only if the candidate's log is at least as long as its own
C. The voter flips a coin
D. The voter grants the vote only if the candidate's log is strictly shorter

**H4.** Why does a leader need the `InstallSnapshot` RPC at all, given that `AppendEntries` already exists?
A. `InstallSnapshot` is faster for every situation, so it replaces `AppendEntries` entirely
B. A leader may have discarded log entries (via snapshotting) that a far-behind follower still needs; `AppendEntries` can only send entries the leader still has in its log, so a separate mechanism is needed to transfer the snapshot itself
C. `InstallSnapshot` is only used when a brand-new server joins the cluster for the first time
D. `InstallSnapshot` replaces the need for persistent storage entirely

## Very Hard

**V1.** A leader has replicated an entry from an OLDER term (not its current term) onto a majority of servers, purely as a byproduct of several previous leaders' partial replications and crashes — no leader ever directly got a majority of current-term acknowledgments specifically for that entry. According to the Figure 8 danger discussed in the lecture, what is the leader currently NOT entitled to do?
A. Execute that older-term entry and reply to the client based solely on the fact that it currently sits on a majority, without first replicating a current-term entry to a majority
B. Ever send that entry to any follower again
C. Accept any further client requests until that entry is specifically re-sent
D. Increment its own term number

**V2.** Consider the fast-backup scheme's three cases (`XTerm`, `XIndex`, `XLen`). If a follower rejects an `AppendEntries` because it has NOTHING AT ALL at `prevLogIndex` (its log is simply too short), which field does it set to signal this, and what does the leader do with it?
A. It sets `XTerm` to a very large number; the leader ignores the rejection
B. It sets `XTerm` to -1 (or similar sentinel) and reports `XLen`; the leader backs `nextIndex` up to `XLen`, the end of what the follower actually has, and sends from there
C. It sets `XIndex` to 0; the leader restarts the entire cluster
D. It sets `XLen` to the leader's own log length; the leader ignores the field entirely

**V3.** A history contains: `write(X,1)` finishes before `write(X,2)` starts. A read `R1` returns 2, and (by real time) finishes before a second read `R2` starts. `R2` returns 1. Why is this history NOT linearizable?
A. Because two reads can never return different values in any linearizable history
B. Because `R1`'s value (2) forces it after `write(X,2)` in any valid order, and `R2`'s value (1) forces it after `write(X,1)` but effectively requires it to not have "passed" `write(X,2)` — yet `R2` occurs, in real time, strictly after `R1` has already completed, creating a constraint cycle with no satisfying total order
C. Because the history has an odd number of operations
D. Because `write(X,1)` and `write(X,2)` use the same variable name
