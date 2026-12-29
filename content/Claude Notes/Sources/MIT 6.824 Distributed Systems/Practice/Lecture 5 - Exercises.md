---
title: "Lecture 5 - Exercises"
tags: [practice, exercises, mit-6824, lecture5]
---

# Lecture 5 — Exercises

Applied, open-ended questions. No answers here — see [[Lecture 5 - Exercises - Answers]].

1. **Explain how you would** modify the lecture's broken closure-capture example (spawning 5 goroutines in a loop, each meant to send an RPC to peer `i`) so that it reliably prints `0 1 2 3 4` in some order instead of `4 5 5 5 5`. Show the corrected code and explain exactly why the original failed.

2. **Trace through** the bank-account audit example (Alice/Bob, two transfer goroutines, one audit goroutine) assuming the *fix* is applied (lock held across the entire decrement-and-increment pair). Walk through what the audit goroutine can and cannot observe now, and explain in terms of "invariant" why the fix works.

3. **Design/trace through** what would happen if a Raft candidate's `attemptElection` function held the lock across the *entire* function, including the loop that spawns per-peer goroutines (as opposed to Bug 1's version, which only held the lock inside each spawned per-peer goroutine, across its own RPC call). Would this produce the same deadlock, a different deadlock, or no deadlock at all? Justify your answer using the lecture's own explanation of the circular wait.

4. **What would happen if** the lecture's vote-counting example used `cond.Signal()` instead of `cond.Broadcast()` whenever a vote came back, in a scenario with 10 peers and a main goroutine waiting on the combined condition `count >= 5 || finished == 10`? Consider: could this configuration ever miss a wakeup it needed, given that `Signal` only wakes one waiter but there's only one waiter here. Would your answer change if there were instead *two* separate goroutines both waiting on variations of this condition?

5. **Explain how you would** modify the stale-term-leader fix (re-checking `role == Candidate && currentTerm == savedTerm` before becoming leader) to also correctly handle the case where the server was never reverted to follower, but instead started a *second* election on a *higher* term on its own initiative (e.g., its own election timer fired again) while the first election's votes were still being tallied. Would the existing fix already handle this case? Why or why not?

6. **Design/trace through** how you would use `go test -race`, `DPrintf`, and Ctrl+\\ (SIGQUIT) together, in that order or a different order of your choosing, to debug a Raft implementation that occasionally (not always) fails a test with no crash, no error message, and no indication of what went wrong — just a timeout. Explain what each tool would tell you and in what order you'd reach for them.
