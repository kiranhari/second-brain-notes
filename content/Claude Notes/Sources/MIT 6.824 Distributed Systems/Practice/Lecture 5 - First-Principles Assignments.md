---
title: "Lecture 5 - First-Principles Assignments"
tags: [practice, first-principles, mit-6824, lecture5]
---

# Lecture 5 — First-Principles Assignments

These mirror the note's own "First-principles breakdown" section — now it's your turn to do the derivation. No answers here — see [[Lecture 5 - First-Principles Assignments - Answers]].

## Assignment 1 — "Locking every access is enough"
Claim to interrogate: **"If I protect every individual read and write of shared data with a lock, my concurrent program is correct."**
1. Restate this claim in one sentence, using no jargon from the lecture.
2. Name one assumption this claim depends on, and argue what would happen if that assumption were false.
3. Identify the ground truths — the more basic facts about invariants, critical-section boundaries, or atomicity that would have to hold for this claim to be true.
4. Rebuild the argument from those ground truths, in your own words, without using the lecture's own terminology ("invariant," "critical section," etc.).
5. Find the boundary — describe a realistic piece of code (not necessarily the bank-account example) where every access is individually locked and the code is still wrong.

## Assignment 2 — "Don't hold a lock across an RPC call"
Claim to interrogate: **"A server should never hold its own lock while waiting for a reply to an RPC it sent to another server."**
1. Restate this claim in one sentence, with no jargon.
2. Name one assumption this claim depends on, and argue what happens if it's false (i.e., describe a situation where holding a lock across an RPC would actually be safe).
3. Identify the ground truths about what has to be true of two (or more) communicating processes for this rule to matter at all.
4. Rebuild the argument in plain language, independent of the lecture's own terms ("deadlock," "circular wait," etc.).
5. Find the boundary — name a realistic scenario in distributed systems where this exact rule would need to be relaxed or reinterpreted (hint: think about systems with only one machine ever calling out, never receiving calls back).

## Assignment 3 — "Re-validate your assumptions after reacquiring a lock"
Claim to interrogate: **"After releasing a lock to do something slow (like an RPC), you must re-check your original assumptions before acting on old information once you reacquire the lock."**
1. Restate the claim plainly.
2. Name one assumption it depends on (hint: think about what has to be true about *how many other things* could have changed during the unlocked window).
3. Identify the ground truths about concurrent state mutation that this claim quietly relies on.
4. Rebuild the argument in your own words.
5. Find the boundary — describe a situation where this re-validation step would be unnecessary (i.e., where the unlocked window genuinely cannot have changed anything relevant).

## Assignment 4 — "Broadcast is always safe, Signal is risky"
Claim to interrogate: **"It's always safe to use `Broadcast` instead of `Signal` on a condition variable, so there's no reason to ever use `Signal`."**
1. Restate the claim plainly.
2. Name one assumption it depends on.
3. Identify the ground truth about what `Broadcast` actually guarantees (and does not guarantee) about which waiter proceeds.
4. Rebuild the argument from that ground truth.
5. Find the boundary — describe a realistic scenario (hint: think about scale — hundreds or thousands of waiters) where `Broadcast`'s safety comes at a real, measurable cost that `Signal` would have avoided, even though `Broadcast` is still technically correct.
