---
title: "Lecture 2 - Quiz - Answers"
tags: [practice, quiz, answers, mit-6824, lecture2]
---

# Lecture 2 — Quiz: Answers

Questions in [[Lecture 2 - Quiz]].

## Medium

**M1. B.** Morris explicitly says Go's "goroutines" are "really the same as what everybody else calls threads" — he uses the two terms interchangeably throughout. (A) invents a distinction the lecture never makes; (C) and (D) are not terms used in this lecture at all.

**M2. B.** The three reasons given are I/O concurrency, multi-core parallelism, and convenience for background/periodic work (e.g. a master periodically checking worker liveness) — (B) is the third of these. (A), (C), and (D) are not reasons the lecture gives; if anything, threads cost a small amount of CPU/memory overhead rather than reducing it.

**M3. B.** Morris walks through exactly this: "it loads [n] into a register... adds one to the register... then stores that register into [n]." (A) describes a *fix* (locking), not what the unprotected compiled code does. (C) and (D) describe operations unrelated to this example.

**M4. B.** Repeated emphatically in response to multiple student questions: "go has no idea... there's no association at all anywhere between this lock [and any variable]... the associations [are] in the programmer's head." (A) and (D) both describe enforcement mechanisms Go explicitly does not have; (C) invents a keyword that doesn't exist in Go.

**M5. A.** A WaitGroup's `Add`/`Done`/`Wait` methods exist specifically to let one goroutine wait for a specific, known number of other goroutines to finish. (B) describes what a mutex does, not a WaitGroup. (C) and (D) are not WaitGroup behaviors described anywhere in the lecture.

## Hard

**H1. B.** Morris's answer to the overhead/scaling tradeoff: beyond a moderate thread count, per-thread stack memory and scheduling-list bookkeeping become real costs, and a stripped-down event loop avoids that overhead — at the cost of being harder to write than thread-based code. (A) is backwards (event loops are generally *not* about raw compute speed). (C) is false — threads in the same process explicitly do share memory in this lecture's model. (D) is also backwards — a single event loop does *not* get multi-core parallelism "automatically"; that's precisely the downside Morris names for the event-driven style.

**H2. B.** Morris is explicit: the grouping of `mu` and `fetched` inside `fetchState` is "just for convenience," with "no deep significance" and no language-level meaning. (A), (C), and (D) all invent rules Go does not actually have; a `sync.Mutex` can be a standalone variable with no issue.

**H3. B.** This is exactly the scenario a student raises at ~52:39, which the lecture's actual code handles by using `defer wg.Done()` specifically to guarantee the call happens regardless of how/why the function returns. Without `defer`, an early return before the `Done()` line skips it, and the parent's `wg.Wait()` blocks forever, since the WaitGroup's internal counter is never fully decremented. (A) is false — Go does not auto-call `Done()`; that's the entire reason the `defer` pattern exists. (C) and (D) describe behaviors neither WaitGroups nor the lecture claim.

**H4. B.** This is the specific distinction raised by a student's question at ~48:02-49:07: a Go `map` variable is, under the hood, already a pointer to heap-allocated data — the language is special-cased so you don't have to write `*` yourself — whereas a plain `struct` has no such built-in reference semantics, so sharing one across goroutines requires explicitly passing a pointer (`*fetchState`). (A) is false (maps are shared across calls constantly in this lecture's own serial crawler). (C) is false in general for Go structs. (D) is also false — that's exactly the behavior the lecture contrasts the map against.

## Very Hard

**V1. B.** Morris's explanation after the no-visible-failure demo: the racy window is only a couple of instructions, tiny relative to the hundreds of instructions surrounding it in each goroutine, so the chance of two goroutines' racy instructions actually interleaving badly on a small (5-URL) test case is low but never zero — "the code is nevertheless wrong and someday it will fail," with failure likeliest exactly when conditions differ (e.g., a real customer's machine, heavier load, different scheduling). (A), (C), and (D) all invent mechanisms the lecture does not describe or that contradict it directly (the race detector doesn't "fix" anything; it only reports).

**V2. C.** Per the lecture's own description of the detector's internals: it maintains shadow memory tracking which thread(s) recently read/wrote every memory location, plus tracking of lock acquire/release events; finding a write followed later by a read (or another write) with no intervening synchronization event between them is sufficient to flag a race — regardless of whether the two accesses' actual timing that run would have produced a visibly wrong result. Morris states this explicitly: "it can sort of detect races that didn't actually happen or didn't really cause bugs." (A) mischaracterizes this as always a false positive, which is wrong — the underlying synchronization discipline really is missing, even if that particular run's timing happened not to produce bad output. (B) is false — the lecture explicitly says it is *not* doing static analysis. (D) invents a mechanism (internal re-running with randomized scheduling) the lecture doesn't describe for this specific tool.

**V3. B.** Since `n` is the only signal `master`'s loop uses to decide when to `break`, and `n` is tracked by increments-per-launch and decrements-per-channel-read, a single missed decrement means `n` never reaches zero even after every real worker has sent its result and exited — the `for urls := range ch` loop simply keeps blocking on the next channel receive forever, since no further sends will ever arrive (every worker already finished). This is a silent hang, not a crash, exactly parallel in character to the WaitGroup-without-`defer` bug in the mutex-based design (Exercise 6 above) — both are "a counter that's supposed to reach zero, but doesn't, so something waits forever." (A), (C), and (D) all describe behaviors inconsistent with how the `n`-based termination check actually works.
