---
title: "Lecture 2 - First-Principles Assignments"
tags: [practice, first-principles, mit-6824, lecture2]
---

# Lecture 2 — First-Principles Assignments

These mirror the note's own "First-principles breakdown" section — now it's your turn to do the derivation. No answers here — see [[Lecture 2 - First-Principles Assignments - Answers]].

## Assignment 1 — "Goroutines are cheap, so use lots of them"
Claim to interrogate: **"Because goroutines are lightweight, it's fine to spawn one per unit of concurrent work without worrying about limits."**
1. Restate this claim in one sentence, using no jargon from the lecture.
2. Name one assumption this claim depends on, and argue what would happen if that assumption were false.
3. Identify the ground truths — the more basic facts about memory, scheduling overhead, and bounded vs. unbounded work that would have to hold for this claim to be safe advice.
4. Rebuild the argument from those ground truths, in your own words, without using the lecture's own terminology.
5. Find the boundary — describe a realistic scenario (not necessarily the web crawler) where this advice would stop being safe.

## Assignment 2 — "A clean test run proves the code is race-free"
Claim to interrogate: **"If I run my concurrent program several times and never see a wrong answer, it doesn't have a race."**
1. Restate this claim plainly, with no jargon.
2. Name one assumption this claim depends on, and argue what happens if it's false.
3. Identify the ground truths about instruction-level timing and interleaving probability that this claim quietly relies on.
4. Rebuild the argument in plain language, independent of the lecture's own terms.
5. Find the boundary — name a realistic situation (think about scale, load, or hardware differences) where this claim would most dramatically fail.

## Assignment 3 — "Locking a variable makes it safe"
Claim to interrogate: **"As long as I declare a `sync.Mutex` somewhere near my shared data, that data is now protected."**
1. Restate the claim plainly.
2. Name one assumption it depends on (hint: think about what Go actually does, or doesn't do, when you call `mu.Lock()`).
3. Identify the ground truths about what a mutex object actually is and does, versus what the programmer has to do on top of it.
4. Rebuild the argument in your own words.
5. Find the boundary — describe a specific way a programmer could have a mutex declared, call `Lock()`/`Unlock()` correctly in most places, and still have a real race.

## Assignment 4 — "Channels eliminate the need to think about concurrency safety"
Claim to interrogate: **"Since Go channels are internally synchronized, switching from shared-memory+locks to a channel-based design removes the need to reason about concurrency correctness."**
1. Restate the claim plainly.
2. Name one assumption it depends on.
3. Identify the ground truth about *what specifically* a channel's internal synchronization guarantees, versus what it does not guarantee about the rest of your program's logic.
4. Rebuild the argument from that ground truth.
5. Find the boundary — describe a bug that the channel-based crawler design (or a similar channel-based program) could still have, despite channels being internally race-free.
