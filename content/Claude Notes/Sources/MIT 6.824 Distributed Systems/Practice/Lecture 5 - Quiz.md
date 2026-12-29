---
title: "Lecture 5 - Quiz"
tags: [practice, quiz, mit-6824, lecture5]
---

# Lecture 5 — Quiz

No answers here — see [[Lecture 5 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, why is concurrency (goroutines/threads) used in the Raft labs?
A. To achieve CPU-level parallelism across multiple cores
B. To improve expressivity — some designs are naturally cleaner to write as separate concurrent threads
C. To reduce the total number of lines of code required
D. Because the Go compiler requires concurrent code for RPC calls

**M2.** In the closure/goroutine example, what caused the program to print `4 5 5 5 5` instead of `0 1 2 3 4`?
A. The goroutines ran in a random, nondeterministic order unrelated to closures
B. The closures captured the shared loop variable itself, which had already changed by the time they ran
C. The `go` keyword only allows five goroutines to run at once
D. The RPC calls were sent to the wrong peers entirely

**M3.** What does the lecture say a mutex/lock is actually meant to protect?
A. Individual variables, one at a time
B. The CPU from running out of cycles
C. Invariants — properties of shared data that must hold whenever no lock is held
D. The network connection between peers

**M4.** What is the defining behavioral property of an unbuffered Go channel, per the lecture?
A. It behaves exactly like a queue with unlimited internal storage
B. A send blocks until a receive is simultaneously ready — it is a synchronous rendezvous
C. It automatically retries failed sends after a timeout
D. It can only be used safely within a single goroutine

**M5.** What is the lecture's stated, blanket recommendation regarding `Signal()` vs. `Broadcast()` on a condition variable, for this course?
A. Always use `Signal`, since it's more efficient
B. Always use `Broadcast`, never `Signal`
C. Alternate between them depending on the number of waiters
D. Avoid condition variables altogether in favor of `Signal`

## Hard

**H1.** A student busy-waits on a shared condition using `for !conditionHolds() {}` with no sleep and no condition variable, while holding no lock at all during the check. According to the lecture's own progression of fixes, what are the TWO separate problems with this, in order of priority?
A. It's a security risk, and it uses too much memory
B. It's missing lock protection on the shared data (a correctness bug), and separately it burns 100% CPU even once fixed with a lock (an efficiency problem)
C. It will never compile in Go
D. It's only a style issue — the code is already fully correct

**H2.** In the lock-across-RPC deadlock (Bug 1), why specifically did Go's deadlock detector fire?
A. Because the RPC calls timed out after a fixed interval
B. Because all goroutines were simultaneously blocked with no possible way for any of them to make progress
C. Because the network simulator detected a cycle in the message graph
D. Because both servers tried to write to the same log file at once

**H3.** A condition-variable waiter is woken by a `Broadcast()` call but, upon re-acquiring the lock, finds that the condition it was waiting for is actually still false. What does the lecture's recommended pattern (`for !cond() { Wait() }`) do in this situation, and why is this the correct behavior rather than a bug?
A. It panics immediately, since a false wakeup is always an error
B. It loops back and calls `Wait()` again, because waking up doesn't guarantee the condition is still true — this handles spurious/irrelevant wakeups correctly
C. It permanently exits the loop regardless of the condition's actual value
D. It automatically converts the condition variable into a channel

**H4.** In the stale-term-leader bug (Bug 2), why did server 0 correctly grant a vote to server 1's higher-term election request even while server 0 was itself in the middle of attempting its own election?
A. Because Raft's spec requires updating currentTerm and reverting to follower whenever a higher term is observed in an incoming RPC, regardless of current role
B. Because server 0 had already lost its own election by that point
C. Because server 1's RPC was retried multiple times until it succeeded
D. Because lower-numbered servers are required to defer to higher-numbered servers in Raft

## Very Hard

**V1.** Suppose the stale-term-leader fix only checked `s.currentTerm == savedTerm` (term match) but NOT `s.role == Candidate`, before transitioning to leader. Based on the lecture's own Q&A about this exact distinction, is this sufficient on its own?
A. No — role must also be checked, term alone is never sufficient
B. Yes — checking term alone is sufficient, because any event that would change the role (reverting to follower, or starting a new election) necessarily also changes the term away from savedTerm
C. It depends entirely on the number of peers in the cluster
D. Sufficiency cannot be determined from the information in the lecture

**V2.** A Raft implementation passes `go test -race` cleanly on every run during a full week of development. Based on the lecture's explicit caveat about the race detector, which conclusion is best justified?
A. The implementation is proven to be free of data races under all possible goroutine interleavings
B. The race detector only reports races it actually observes occurring during a given run; a clean run means no race was triggered on the interleavings that happened to occur, not that no race exists
C. The race detector guarantees correctness of locking around RPC calls specifically
D. A clean `-race` run implies the implementation is also free of deadlocks

**V3.** Consider a hybrid design: a Raft candidate's `attemptElection` releases its lock before each per-peer RPC call (correctly following Bug 1's fix), but the per-peer goroutines write directly into a shared `votes` counter without re-acquiring any lock at all (reasoning that "the RPC itself already finished, so there's no more concurrency to worry about"). What is the flaw in this reasoning, based on the lecture's mutex section?
A. There is no flaw — once an RPC completes, no further synchronization is ever needed
B. The flaw is that multiple per-peer goroutines running concurrently can still race on updating the shared `votes` counter with each other, independent of whether any one of them is mid-RPC — the "no lock needed after RPC" reasoning ignores concurrent access from OTHER goroutines at the same time
C. The flaw only matters if there are more than 10 peers
D. The flaw is that RPCs in Go are not allowed to return values to the caller
