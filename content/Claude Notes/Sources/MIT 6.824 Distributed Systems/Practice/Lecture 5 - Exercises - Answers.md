---
title: "Lecture 5 - Exercises - Answers"
tags: [practice, exercises, answers, mit-6824, lecture5]
---

# Lecture 5 — Exercises — Answers

See questions in [[Lecture 5 - Exercises]].

## 1. Fixing the closure-capture bug
The broken version:
```go
for i := 0; i < 5; i++ {
    go func() {
        sendRPC(i) // captures the shared variable i, not its value at spawn time
    }()
}
```
The fix — pass `i` as an explicit argument, giving each goroutine its own independent copy:
```go
for i := 0; i < 5; i++ {
    go func(x int) {
        sendRPC(x) // x is a fresh, per-goroutine copy
    }(i)
}
```
**Why the original failed**: a closure captures *variables* by reference, not values by copy. There is exactly one `i` in the enclosing scope, shared by all five closures. By the time any given goroutine actually gets scheduled and executes `sendRPC(i)`, the `for` loop may have already run to completion and left `i` at its final value (5, or whatever the loop variable holds after exiting, depending on Go version semantics) — hence the lecture's observed `4 5 5 5 5`. Passing `i` as a function argument evaluates and copies its *current value* at the moment `go func(x int)(i)` is called (during that loop iteration, before `i` changes again), so each goroutine gets its own frozen snapshot.

## 2. Bank audit example, fixed version
With the fix (lock held across the entire decrement-and-increment pair, not two separate locked regions), the audit goroutine can only ever acquire the lock at a moment when no transfer goroutine is mid-transfer — because a transfer goroutine holds the lock continuously from before the decrement until after the increment. This means every time the audit goroutine successfully locks and reads `Alice + Bob`, it is guaranteed to see a state where the invariant ("total is always the constant starting sum") holds, because no other thread can be "caught in the middle" of only having done half the transfer. In terms of invariant: the fix doesn't make the invariant "never temporarily false" in some abstract sense — it makes it never *observably* false to any other thread, because the only moments the invariant is false are strictly inside a single, uninterrupted critical section that no other thread can enter. The invariant is restored before the lock is ever released, so nobody else can ever witness the broken intermediate state.

## 3. Locking the entire attemptElection function
This would likely produce a **different, in some ways worse** deadlock, or at minimum defeat the whole point of sending RPCs in parallel. If `attemptElection` holds its own server's lock for its entire duration — including the loop that spawns the per-peer goroutines — then any incoming RPC handler on this same server (e.g., another server's `RequestVote` arriving while we're mid-election) would block trying to acquire that same lock, for as long as the *entire* election-attempt function runs (including, if the per-peer goroutines' own locking/RPC behavior is unchanged from Bug 1's fix, however long it takes for all per-peer RPCs to complete or the function to otherwise finish). Note this is actually a subtly different bug from Bug 1: Bug 1's deadlock was specifically a *symmetric, circular* wait between two machines each blocked inside their own outgoing call waiting on the other's handler. Locking all of `attemptElection` doesn't necessarily reproduce that exact circular structure (it depends on whether the per-peer goroutines inherit/reuse the same lock or try to acquire it again, which would itself immediately self-deadlock on a non-reentrant mutex, same as the "practical debugging" Example A bug) — but either way, it's a strictly worse design than Bug 1's already-buggy version, and does not avoid the underlying lesson: don't hold a server's lock across anything that blocks waiting on another machine or another goroutine.

## 4. Signal vs. Broadcast with a single waiter, and with two waiters
With exactly **one** waiting goroutine and ten vote-granting goroutines each calling `cond.Signal()` after updating shared state, this specific configuration would likely still work correctly in practice, *because* there's only one possible thread to wake up — `Signal` waking "one" waiter when there's only one waiter to wake is functionally identical to `Broadcast` in that specific case. The risk `Signal` introduces is when there are **multiple** waiters associated with the same condition variable but waiting for *different* conditions (or different instances of the same logical wait) — if a `Signal()` happens to wake the "wrong" waiter (one whose own condition check still evaluates false), that waiter just loops back to `cond.Wait()`, and the waiter who actually needed that particular change might never get woken at all, because `Signal` only wakes one and that one was the wrong one. So: with **two separate goroutines both waiting on variations of the combined condition** (e.g., one goroutine waiting for "I've won" and a separate goroutine waiting for "I've definitely lost," both tied to the same condition variable), `Signal()` becomes genuinely risky — a vote-granting goroutine's `Signal()` could wake the "lost" waiter when actually the "won" condition just became true, leaving the correct waiter asleep indefinitely. This is exactly why the lecture's blanket rule is "always use Broadcast, never Signal" — it avoids having to reason case-by-case about whether a given scenario happens to be safe with `Signal`.

## 5. Does the existing fix handle a self-initiated second election?
**Yes, the existing fix already handles this case correctly**, and this is precisely the distinction the lecture's own Q&A draws out (~58:22-58:54). If the server started a *second* election on a higher term on its own initiative, its `currentTerm` would have been incremented again inside that second `attemptElection` call — meaning by the time the first election's delayed majority tally arrives and re-checks `s.currentTerm != savedTerm`, the term check fails (current term is now higher than `savedTerm`), and the first election correctly aborts without becoming leader. This is exactly why the lecture concludes "checking only the state wouldn't be sufficient... but checking the term, it is sufficient" — role alone could pass (role is still `Candidate`, just for a different, newer election), but term alone correctly catches both this case and the original "reverted to follower" case, because starting any new election necessarily increments the term past what any earlier, still-in-flight election was using.

## 6. Debugging workflow ordering for a flaky, silent timeout
A sensible order, reasoning from "cheapest/broadest signal first" to "most targeted":
1. **Start with `go test -race`** on the specific failing test, repeated a handful of times. This is the cheapest thing to try first because it requires no code changes and might immediately point at an unprotected shared variable — which, per the lecture's own caveat, is a *sufficient* but not *necessary* signal (a clean run doesn't clear you, but a race report is usually directly actionable).
2. **If `-race` doesn't trigger anything (or the problem is a hang rather than a wrong answer)**, add `DPrintf` calls at the major structural boundaries first (server startup, election start, RPC send/receive) and bisect: run the failing scenario, see how far the printed trail gets before it stops, then add finer-grained prints progressively closer to that boundary until the exact stuck function is identified — this directly mirrors the lecture's Example A workflow.
3. **If the hang reproduces live and you just need to know where everything is stuck right now, rather than re-running with more prints**, send Ctrl+\\ (SIGQUIT) to get an immediate full goroutine-stack dump — this is the fastest path specifically for "something is deadlocked right now and I don't want to re-instrument and rerun," since it shows you every goroutine's blocked call site in one shot, without needing to have already guessed where to put a print statement.
4. **Because the failure is flaky (not always reproducing)**, wrap whichever fix you converge on in the course's provided many-iteration parallel test-runner script (hundreds to ~1,000 runs) before trusting that the fix actually resolved it — a single clean run after a fix proves very little for a timing-dependent bug, exactly as the lecture's closing advice states.
