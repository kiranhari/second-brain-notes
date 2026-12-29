---
title: "Lecture 2 - Exercises"
tags: [practice, exercises, mit-6824, lecture2]
---

# Lecture 2 — Exercises

Applied, open-ended questions. No answers here — see [[Lecture 2 - Exercises - Answers]].

1. **Explain how you would** modify `Examples/Lecture2-webcrawler-concurrent-mutex.go`'s `ConcurrentMutex` function so that it never creates more than 10 concurrent goroutines in flight at once, addressing the unbounded-thread-count defect the lecture names at ~1:09:49–1:11:21 — without switching to the channel-based design entirely. Sketch the structural change (a worker pool), not full code.

2. **Trace through** what the Go race detector would report, line by line, if you ran `go run -race` against `ConcurrentMutexBroken` in this vault's Examples folder, assuming the same two-goroutine interleaving on URL "X" described in that file's own hand-trace comment. Which two lines would be named as "previous write" and "read," and why those two specifically?

3. **Design/trace through** what would happen if the channel-based crawler's seeding goroutine (the one that writes `ch <- []string{url}` before `master` starts reading) were accidentally deleted. Walk through exactly what `master`'s first loop iteration does, and what the observable symptom would be (hang vs. crash vs. wrong output).

4. **What would happen if**, in the mutex-based crawler, a programmer "fixed" the closure-over-loop-variable bug not by passing `u` as a function argument, but by adding a `time.Sleep(1 * time.Millisecond)` right after the `go func(){...}()` call inside the loop (reasoning: "that gives enough time for the goroutine to read `u` before it changes")? Would this actually fix the bug? Explain why or why not, reasoning from how the closure variable capture actually works per the lecture.

5. **Explain how you would** decide, for a new concurrent Go service at your own work, whether to protect a piece of shared state with a `sync.Mutex` or to redesign the access pattern around a channel with a single owning goroutine (as in this lecture's two concurrent crawler designs). Give at least two concrete factors that would push you toward each choice.

6. **Design/trace through** a scenario in the mutex-based crawler where removing the `defer` from `defer wg.Done()` (but keeping `wg.Done()` as a plain, non-deferred call at the end of the function) would cause a real, hard-to-debug hang, rather than just a theoretical risk. Be specific about what code path has to be hit, and who ends up waiting forever on what.
