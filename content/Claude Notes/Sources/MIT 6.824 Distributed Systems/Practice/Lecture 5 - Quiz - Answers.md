---
title: "Lecture 5 - Quiz - Answers"
tags: [practice, quiz, answers, mit-6824, lecture5]
---

# Lecture 5 — Quiz — Answers

See questions in [[Lecture 5 - Quiz]].

## Medium

**M1. Answer: B.**
The lecture states directly that concurrency in the labs is for expressivity, not CPU parallelism: "concurrency gets us something else besides performance through parallelism... writing down code that uses threads is a clean way of expressing those ideas." (A) is explicitly denied. (C) and (D) are not reasons given.

**M2. Answer: B.**
The closure captures the variable `i` by reference, and by the time the goroutines actually run, the loop has already advanced `i` to its final value(s) — this is exactly the bug demonstrated at ~5:11-5:49. (A) mischaracterizes it as pure randomness rather than a specific, explainable capture bug; (C) and (D) are fabricated constraints not in Go or the lecture.

**M3. Answer: C.**
The lecture's central mutex lesson: "locks are meant to protect invariants... not just like locks are to protect access to shared data." (A) is the naive, insufficient view the lecture explicitly corrects using the bank-account example. (B) and (D) are not discussed as what locks protect.

**M4. Answer: B.**
Stated directly and demonstrated with the 1-second-blocking-send demo: "channels have no queuing capacity, they have no internal storage... basically channels are synchronous." (A) is the exact misconception the lecture corrects. (C) is not a real Go channel behavior. (D) is addressed directly — channels require another goroutine on the other end; using one within a single goroutine just blocks forever.

**M5. Answer: B.**
"I think for the purpose of this class always use broadcast, never use signal... if you follow this pattern and just like don't use signal and always use broadcast your code will work." (A) inverts the stated rule. (C) and (D) are not positions taken in the lecture.

## Hard

**H1. Answer: B.**
The lecture's own progression establishes both issues separately: the first (unprotected shared data) is flagged immediately as a correctness bug requiring locks; the second (100% CPU busy-waiting even with locks correctly added) is flagged afterward as a distinct efficiency problem, addressed first by a `time.Sleep` band-aid and then properly by condition variables. (A), (C), and (D) are not accurate characterizations of either problem.

**H2. Answer: B.**
Go's deadlock detector specifically detects when every goroutine is blocked with no path to progress — exactly what happened when server 0 and server 1 each held their own lock while waiting for the other's RPC reply, while each one's handler needed the other's (held) lock to even start. (A), (C), and (D) describe mechanisms not used by Go's actual deadlock detection, which is based on runtime scheduler state, not timeouts, network graphs, or file I/O.

**H3. Answer: B.**
This is precisely why the lecture insists on a `for` loop around `Wait()` rather than a single `if`: a wakeup (via `Broadcast` or `Signal`) does not guarantee the condition is still true by the time the lock is reacquired, because some other thread may have changed things again, or the broadcast may have been intended for a different predicate sharing the same condition variable. Looping back to `Wait()` is the correct, expected behavior, not an error. (A), (C), and (D) misdescribe both the mechanism and Go's actual `sync.Cond` API.

**H4. Answer: A.**
The lecture states this as the correct Raft behavior server 0 exhibits: "what server 0 should do... is if you remember from the spec it should set its current term to that term in the request vote RPC message... and also revert itself to a follower." This applies regardless of whatever server 0 was doing before (mid-election or not). (B), (C), and (D) are not accurate — nothing in the lecture ties vote-granting to having "already lost," RPC retries, or a server-numbering hierarchy.

## Very Hard

**V1. Answer: B.**
This is answered directly in the lecture's own Q&A: a student asks essentially this question, and the TA confirms checking term alone IS sufficient, because starting any new election (the only way role would legitimately change back to Candidate after being Follower) necessarily increments the term — so any scenario that would make the role check fail also makes the term check fail, but not vice versa in a way that matters (the term check alone already catches every case the role check would have caught, plus more). (A) overstates the requirement beyond what the lecture itself concludes; (C) and (D) aren't meaningful distinctions here.

**V2. Answer: B.**
The lecture explicitly states this limitation: `-race` is not a proof of absence, only a report of races actually observed during execution. A week of clean runs under whatever interleavings happened to occur says nothing about interleavings that never occurred. (A) overstates what any dynamic race detector can prove, (C) and (D) attribute unrelated guarantees (RPC-locking correctness, deadlock-freedom) to a tool that only checks for data races specifically.

**V3. Answer: B.**
The flaw mirrors the lecture's own core mutex lesson from the counter/bank examples: the relevant question is never "has this specific RPC call finished" but "can multiple threads touch this shared variable concurrently, at all, from any source" — and here, multiple per-peer goroutines (each handling a different peer's reply) can complete their RPCs and attempt to update `votes` at overlapping times, completely independent of whether any single one of them is still mid-RPC. The "no more concurrency after the RPC" reasoning conflates "my own RPC is done" with "no other goroutine could possibly be touching this right now," which is the same class of mistake the lecture's very first counter example (947 instead of 1000) demonstrates. (A) is the flawed reasoning restated as fact; (C) and (D) introduce irrelevant constraints.
