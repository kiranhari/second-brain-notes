---
title: "Lecture 2 - Quiz"
tags: [practice, quiz, mit-6824, lecture2]
---

# Lecture 2 — Quiz

No answers here — see [[Lecture 2 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what does Go call a thread, and how does Morris describe the relationship between the two terms?
A. "Fiber" — a lighter-weight variant that doesn't have its own stack
B. "Goroutine" — Morris treats it as the same thing everyone else calls a thread
C. "Coroutine" — a cooperative construct that never runs in true parallel
D. "Task" — a scheduler-managed unit with no independent program counter

**M2.** Which of the following is explicitly named in the lecture as one of the three main reasons to use threads?
A. To avoid needing a garbage collector
B. To allow background/periodic work without manually checking for it in the main program loop
C. To reduce the total memory footprint of a program
D. To make the compiler produce faster machine code

**M3.** In the lecture's classic shared-variable example (`n++` executed by two threads), what three machine-level steps does the compiler produce for that single line of source code?
A. Lock, increment, unlock
B. Load into a register, increment the register, store the register back to memory
C. Read from disk, modify in memory, write back to disk
D. Allocate a new variable, copy the old value, deallocate the old variable

**M4.** What does the lecture say is the actual, literal association Go maintains between a `sync.Mutex` and the variable(s) it's meant to protect?
A. Go automatically infers the association from variable names
B. None — the association exists only in the programmer's head
C. The association is declared explicitly using a special `protects` keyword
D. Go uses static analysis at compile time to detect and enforce the association

**M5.** What is a `sync.WaitGroup` specifically designed to help with, per the lecture?
A. Waiting for a specific number of goroutines to finish before proceeding
B. Preventing any two goroutines from running at the same time
C. Automatically restarting a goroutine if it crashes
D. Limiting the total number of goroutines a program can create

## Hard

**H1.** A server needs to track a small amount of state for each of roughly 2 million simultaneously connected clients. Based on the lecture's comparison of threads vs. event-driven programming, which tradeoff does Morris highlight as the main reason a team might choose a stripped-down event loop over one-thread-per-client here?
A. Event loops are always faster at computation-heavy tasks
B. At very high thread counts, per-thread stack memory and scheduling bookkeeping become a real cost, whereas a single event loop avoids that overhead, at the cost of harder-to-write code
C. Threads cannot share memory, so they're unsuitable for stateful servers
D. Event-driven programs automatically get multi-core parallelism that threads cannot achieve

**H2.** In the mutex-based crawler, why does `fetchState` bundle `mu` (the mutex) and `fetched` (the map) together into one struct, according to the lecture?
A. Because Go requires a mutex to be declared in the same struct as the data it protects
B. Purely for the programmer's own organizational convenience — Go attaches no special meaning to the grouping
C. Because the garbage collector needs them to be adjacent in memory to free them together
D. Because `sync.Mutex` can only be used as a struct field, never as a standalone variable

**H3.** A function declares `var wg sync.WaitGroup`, calls `wg.Add(1)` once per goroutine it launches, and has each launched goroutine call `wg.Done()` as a *plain* (non-deferred) statement at the very end of its own function body. One of those goroutines hits an early `return` triggered by an error, before reaching the `wg.Done()` line. Based on the lecture's discussion of this exact scenario, what happens?
A. Go automatically calls `wg.Done()` anyway when any goroutine exits, deferred or not
B. `wg.Wait()` in the caller will block forever, since that goroutine's `Done()` was never called — this is exactly why the lecture's code uses `defer wg.Done()` instead
C. The WaitGroup's internal mutex detects the problem and raises a runtime panic
D. Nothing goes wrong, because `wg.Add(1)` already guarantees the count will reach zero eventually

**H4.** Why does the lecture say that passing a `map[string]bool` into a recursive function doesn't require the explicit `*`/`&` pointer syntax that passing a `*fetchState` struct does, even though both need to refer to the exact same shared object across calls?
A. Maps in Go cannot be shared across function calls at all, so the comparison is moot
B. A Go `map` is, under the hood, already a pointer to heap data, and the language special-cases it so you don't need to write the pointer syntax yourself; a plain struct has no such built-in special-casing
C. Structs are always passed by reference in Go, so the `*` is purely stylistic
D. Maps are copied by value on every function call, so no sharing actually occurs in the serial crawler

## Very Hard

**V1.** The lecture shows the unlocked crawler (`ConcurrentMutexBroken`-style code) running correctly multiple times in a row on a 5-URL test graph, with no visible duplicate fetch. Based on the lecture's own first-principles explanation of *why* this happens, which statement best explains why the absence of an observed failure is not evidence the code is correct?
A. The race detector was silently fixing the bug behind the scenes during those runs
B. The racy window is only a couple of instructions out of the hundreds each goroutine executes, so the odds of two goroutines' racy instructions actually interleaving badly on a small test case are low but non-zero — a passing test run is not proof of race-freedom
C. Go automatically serializes map accesses at a 5-URL scale, only introducing concurrency above a certain input size threshold
D. The bug only manifests on multi-socket hardware, so the lecture's test machine was immune to it

**V2.** The lecture's race detector is described as flagging "a read with no intervening lock against a previous write," even in a case where the actual bad interleaving never happened on that specific run. Based on the lecture's explanation of how the race detector works internally (shadow memory, tracking reads/writes and lock operations), why can it report a race on an execution where the two accesses weren't literally simultaneous?
A. It isn't actually detecting anything real — the report is always a false positive unless two threads execute the same instruction in the exact same CPU cycle
B. It performs full static analysis of the source code independent of runtime behavior, so timing doesn't matter to it
C. It tracks, per memory location, which threads read/wrote it and when relative to synchronization events; finding a write-then-later-read pair with no intervening lock/unlock is sufficient to flag a race, regardless of whether that specific run's timing happened to produce a visibly wrong answer
D. It re-runs the entire program internally thousands of times with randomized thread scheduling before reporting any single result

**V3.** Consider the channel-based crawler's termination-detection counter `n`. Suppose a bug caused the master to *forget* to decrement `n` on exactly one channel read, but to correctly increment it for every worker it launches. Based on how `n` is used to detect completion, what would be the observable symptom of this specific bug, and why?
A. The crawl would terminate one step early, with one page unfetched
B. The crawl would never terminate (the for loop would keep blocking on `ch`, waiting for one more result that will never bring `n` down to zero), even after every real worker has already reported in and exited
C. The program would crash with a "channel closed" panic
D. The bug would have no effect, since `n` is only used for logging, not for the break condition
