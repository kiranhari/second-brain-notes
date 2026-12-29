---
title: "Lecture 7 - First-Principles Assignments"
tags: [practice, first-principles, mit-6824, lecture7]
---

# Lecture 7 — First-Principles Assignments

No answers here — see [[Lecture 7 - First-Principles Assignments - Answers]].

Each assignment follows the same shape: restate the claim plainly, name an assumption it depends on, identify the ground truths, rebuild the argument in your own words, and find a boundary where it breaks.

## Assignment 1 — The backup-and-overwrite mechanism
**Claim:** "A newly elected leader can always safely force every follower's log to become identical to its own, by backing up `nextIndex` until agreement is found and overwriting everything after it."

1. Restate this claim in one sentence, with no Raft-specific jargon (no "nextIndex," no "AppendEntries").
2. Name one assumption this claim depends on. Argue concretely what would go wrong if that assumption were false.
3. Identify the ground truths — the more basic facts about majorities, commits, and client behavior — that would have to hold for this claim to be safe.
4. Rebuild the argument for why overwriting is safe, from those ground truths, in your own words.
5. Find a realistic boundary condition where this safety argument would need to be revisited (hint: think about what happens if the definition of "the servers" itself is changing).

## Assignment 2 — The Section 5.4.1 election restriction
**Claim:** "Comparing last-log-entry term, then log length, is sufficient to guarantee a winning candidate holds every previously committed entry."

1. Restate the claim in one sentence, without using the words "term" or "index."
2. Name an assumption the claim depends on, and argue what would happen if it were false (consider: what if a server could cast more than one vote per term?).
3. Identify the ground truths this rests on, tying back to Lecture 6's majority-overlap property.
4. Rebuild the argument for why "at least as up to date" guarantees "holds every committed entry," in your own words, without appealing to the specific worked example from the lecture.
5. Find a boundary: is there any circumstance — even a contrived one — where a server with a *shorter* log, but a higher last-entry term, could legitimately be less informed about committed entries than this rule assumes? Explain your reasoning either way.

## Assignment 3 — The Figure 8 "own current term only" commit rule
**Claim:** "A leader may only directly count majority replication toward 'committed' for entries from its own current term."

1. Restate this claim in one sentence a non-specialist could understand.
2. Name the assumption this claim is protecting against (what could go wrong if a leader counted majority-replication of an OLD-term entry as sufficient proof of commitment?).
3. Identify the ground truths: what does "committed" actually need to guarantee, and why is a bare replication count across time not equivalent to that guarantee?
4. Rebuild, in your own words, why confirming one current-term entry via majority retroactively confirms all earlier entries in the same log too.
5. Find the boundary: what is the earliest point in a leader's term at which it can first trust that any of its own log entries (current or inherited) are truly committed? Is there a window early in a new leader's term where it must remain uncertain, even about entries it believes are safe?

## Assignment 4 — Log compaction and the `InstallSnapshot` escape hatch
**Claim:** "Raft can let a leader discard arbitrary amounts of its own log via snapshotting, without ever permanently losing any follower's ability to catch up."

1. Restate the claim plainly, without the words "snapshot" or "log."
2. Name the assumption this claim depends on (consider: what has to be true about how `InstallSnapshot` and the application's "absorb a snapshot" function behave together?).
3. Identify the ground truths — what makes a snapshot a *safe* substitute for the log entries it replaces, rather than a lossy shortcut?
4. Rebuild the argument for why a follower that is arbitrarily far behind can always, eventually, be brought fully up to date, combining `InstallSnapshot` and `AppendEntries`.
5. Find a boundary: the lecturer admits he doesn't fully understand Figure 13's "Rule 6" about a follower receiving a redundant/stale `InstallSnapshot`. Propose your own boundary condition or edge case in this area that you think needs careful handling, and explain why.

## Practice
- Unit note: [[Lecture 7 - Fault Tolerance Raft (2)]]
- Exercises: [[Lecture 7 - Exercises]] · Answers: [[Lecture 7 - Exercises - Answers]]
- Quiz: [[Lecture 7 - Quiz]] · Answers: [[Lecture 7 - Quiz - Answers]]
