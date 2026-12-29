---
title: "Lecture 7 - Exercises"
tags: [practice, exercises, mit-6824, lecture7]
---

# Lecture 7 — Exercises

No answers here — see [[Lecture 7 - Exercises - Answers]].

1. **Trace the backup.** A leader's log has entries with terms `[1,1,2,2,3,3,3]` (slots 1-7). A follower's log is `[1,1,2,2,4]` (slots 1-5, where slot 5 is a stray term-4 entry that should never have been there). Using the basic one-slot-at-a-time `nextIndex` backtracking scheme from section 0, trace exactly which `prevLogIndex`/`prevLogTerm` pairs the leader sends, in order, until the follower accepts, and state how many round trips that takes.

2. **Design a test for the Figure 8 danger.** Explain, step by step, how you would construct a scenario (servers, terms, crash timing) where an entry from an older term becomes replicated on a majority of servers without any single leader ever having directly confirmed it committed via a majority of current-term acknowledgments. You don't need five servers like the paper's own Figure 8 — three or four is fine — but your scenario must make clear *why* no leader could have legitimately called it committed at any point.

3. **What would happen if Raft dropped the Section 5.4.1 election restriction entirely** (i.e., any server could become leader regardless of how outdated its log is) but kept everything else (majority voting, `nextIndex` backup-and-overwrite, persistence) unchanged? Walk through a concrete scenario showing what breaks, and identify exactly which Figure 2 safety property (Election Safety, Leader Append-Only, Log Matching, Leader Completeness, or State Machine Safety) is the first to fail.

4. **Explain, in your own words, why volatile state (`commitIndex`, `lastApplied`, `nextIndex[]`, `matchIndex[]`) is always safe to lose on a crash**, while persistent state (`log[]`, `currentTerm`, `votedFor`) is not. Your explanation should cover what mechanism specifically allows the volatile fields to be reconstructed after a restart.

5. **Design a snapshot-interaction test.** Suppose a leader has taken a snapshot covering log indices 1 through 50, and a follower's log currently ends at index 30 (it has been offline). Walk through, step by step, exactly what RPCs the leader must send to bring this follower fully up to date, and explain why `AppendEntries` alone cannot do the job.

6. **Classify this history as linearizable or not**, and justify your answer by either producing a valid total order or explaining precisely where the cycle is: `write(X,5)` finishes before `write(X,9)` starts; `write(X,9)` finishes before `read(X)→9` starts; a second `read(X)→5` overlaps in time with `write(X,9)` (starts before `write(X,9)` finishes, finishes after `write(X,9)` finishes).

## Practice
- Unit note: [[Lecture 7 - Fault Tolerance Raft (2)]]
- Quiz: [[Lecture 7 - Quiz]] · Answers: [[Lecture 7 - Quiz - Answers]]
- First-principles assignments: [[Lecture 7 - First-Principles Assignments]] · Answers: [[Lecture 7 - First-Principles Assignments - Answers]]
