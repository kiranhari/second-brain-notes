---
title: "Lecture 2 - Exercises - Answers"
tags: [practice, exercises, answers, mit-6824, lecture2]
---

# Lecture 2 — Exercises: Answers

See the questions in [[Lecture 2 - Exercises]].

## 1. Bounding the mutex crawler's concurrency to 10 goroutines
Replace "launch a new goroutine per discovered URL, unconditionally" with a **fixed-size worker pool**, exactly as Morris describes in prose at ~1:10:47-1:11:13:
- Create a buffered channel `work := make(chan string, N)` of URLs to crawl (or an unbuffered one, depending on desired backpressure).
- Start exactly 10 long-lived worker goroutines at program start, each running a loop: `for url := range work { fetch url; for each new link found, send it to work; }`.
- The `fetchState`'s mutex-protected `fetched` map stays exactly as it is — it's still needed to avoid double-fetching, since multiple of the 10 fixed workers can still discover the same URL concurrently.
- The original `ConcurrentMutex` function's *structure* (lock, check-and-set, fetch, recurse) is replaced by "send newly-discovered URLs into `work` instead of calling `go func(){...}()` directly" — the recursion becomes iteration driven by the channel instead of the call stack.
- Termination detection becomes slightly trickier than with the original design, since you can no longer rely on nested `WaitGroup`s matching nested recursive calls one-to-one — you'd need a shared counter (much like the channel-based crawler's `n`) tracking outstanding/in-flight URLs, decremented when a worker finishes processing one URL and increments nothing new.

The key structural change: concurrency is now bounded by the **number of workers** (a constant, 10), not by the **number of URLs discovered**, which is exactly the unbounded quantity that caused the original problem.

## 2. Tracing the race detector's output on `ConcurrentMutexBroken`
Using the two-goroutine interleaving from the file's own hand-trace comment (G1 and G2 both reaching `ConcurrentMutexBroken("X", ...)`):
- G1 executes `already := f.fetched[url]` (the **read**) at the line reading `f.fetched[url]`.
- G1 executes `f.fetched[url] = true` (the **write**) immediately after, on the next line.
- G2, running concurrently, executes its own read of `f.fetched[url]` at some point either before or after G1's write, with **no lock/unlock operation anywhere between G1's write and G2's read**.
- The race detector's report (matching the lecture's description at ~1:06:19-1:06:51) would name: "previous write" at the line `f.fetched[url] = true`, and "read" at the line `already := f.fetched[url]`, in whichever goroutine ran second — along with both goroutines' stack traces so you can see which call path led to each access.
- Why exactly those two lines: these are precisely the two lines the lecture's correct version wraps in `f.mu.Lock()`/`f.mu.Unlock()` — removing the lock is what exposes this specific read/write pair as unsynchronized, and the detector's shadow-memory tracking is watching exactly this memory location (`f.fetched["X"]`'s slot) for unsynchronized access pairs.

## 3. Deleting the channel-based crawler's seeding goroutine
Without the seeding goroutine (`go func(){ ch <- []string{url} }()`), `master`'s very first statement, `for urls := range ch`, tries to receive from `ch` — but nothing has ever sent anything on `ch` yet, and nothing ever will, since the only other code that could send on `ch` is inside `worker`, and no worker has been launched (workers are only launched *from inside* `master`'s loop, which hasn't executed its first iteration).
- **Observable symptom: a silent hang, not a crash.** `ch <- ...`/`<-ch` on an unbuffered channel blocks the calling goroutine indefinitely if there's no corresponding sender/receiver; Go does not consider this an error condition by default (absent deadlock detection catching an *entire-program* deadlock, which only triggers if literally every goroutine in the process is blocked — here, if `ConcurrentChannel` was called from `main` with no other goroutines running, Go's runtime actually would detect this as a whole-program deadlock and panic with "fatal error: all goroutines are asleep - deadlock!", since the only two things happening — `master`'s receive and nothing else — form exactly that condition.
- Either way (silent indefinite hang or a deadlock-detection panic, depending on what else is running), the crawl never makes any progress at all — zero pages fetched, not even the first one.

## 4. Would `time.Sleep(1 * time.Millisecond)` fix the closure bug?
**No**, and this is a good test of whether the closure-variable-capture mechanism was actually understood (per the lecture's §15 discussion), not just memorized as a rule.
- The bug is **not** a timing/race issue in the usual sense — it's that the closure, if it referenced the loop variable `u` directly, refers to the *same variable* as the outer loop, for the entire lifetime of that variable (which, because it's captured by a closure, the compiler moves to the heap and keeps alive as long as any closure might still reference it — see the lecture's §15 "heap allocation for closures" point).
- Adding a `Sleep` changes *when* the goroutine happens to run relative to the loop's next iteration, but the loop keeps running and keeps overwriting `u`'s single storage location regardless of how long you wait. If the sleep is shorter than the time until the loop advances `u` again, the goroutine still reads the new value; if the loop has *already* finished entirely by the time the goroutine wakes up, every surviving goroutine reads whatever `u`'s *final* value was (not even "mostly right, just occasionally wrong" — they'd all tend to converge on the same, usually-wrong, final value).
- This is exactly the kind of "fix" that would make the bug *harder* to notice (it would appear to work in casual testing, especially with short loops) while not actually addressing the root cause — a trap directly analogous to the lecture's broader point that races "usually work just fine" until they don't. The only real fix is forcing a fresh copy of the current value at the moment of goroutine creation — which passing `u` as a function **argument** does, deterministically, with no dependence on timing at all.

## 5. Mutex vs. channel: deciding factors for your own work
Two concrete factors pushing toward a **mutex**:
- **Multiple, independent call sites already touch the data as ordinary function calls**, and converting all of them to send messages to a single owning goroutine would require a larger, more invasive redesign than wrapping the existing access points in `Lock()`/`Unlock()`.
- **The protected operation is short and CPU-only** (no I/O, no blocking calls inside the critical section) — a short-held mutex has low contention cost and doesn't risk the "slow consumer stalls everyone" failure mode a single-owner channel design can have if that owning goroutine gets backed up.

Two concrete factors pushing toward a **channel + single owner**:
- **The shared state's access pattern is naturally a sequence of discrete requests/responses** (e.g., "fetch the next work item," "report a completed result") rather than ad-hoc reads/writes scattered through unrelated code — this maps cleanly onto "send a request, get a reply" without forcing artificial request/response framing onto code that wasn't naturally shaped that way.
- **You want to eliminate lock-ordering/deadlock risk by construction**, especially if this piece of state's protecting lock would otherwise need to be acquired together with one or more *other* locks elsewhere in the system — a single owning goroutine for this piece of state removes it from the set of locks anyone else ever needs to reason about jointly.

## 6. A real hang from removing `defer` on `wg.Done()`
Concrete scenario: in `ConcurrentMutex`, suppose `fetcher.Fetch(url)` can return an error (the real `Fetcher` interface in this lecture's code does return `err`). If the `Done()` call is **not** deferred, and instead sits as a plain statement at the very end of the goroutine's function body, then the existing early-return path —
```go
_, urls, err := fetcher.Fetch(url)
if err != nil {
    return  // <-- exits here, skipping the Done() call entirely if Done() isn't deferred
}
```
— skips `wg.Done()` entirely whenever `Fetch` returns an error for that particular goroutine.

**Who ends up waiting on what**: the *parent* call (the one that did `wg.Add(1)` for this goroutine and then called `wg.Wait()`) blocks forever at `wg.Wait()`, because the WaitGroup's internal counter never reaches zero — one increment from `Add(1)` is never matched by a `Done()` call. This produces a silent, total hang of that whole branch of the crawl (and, since each recursive level's `wg.Wait()` blocks its own return, the hang propagates all the way up to the original top-level call, so the *entire* crawl never completes) — triggered specifically by any network/fetch error on any single discovered URL, which in a real crawl (as opposed to the lecture's clean 5-URL demo) is a routine, expected occurrence (dead links, timeouts, 404s), making this a realistic, not merely theoretical, failure mode. This is exactly the scenario a student's question anticipates at ~52:39 ("what if one of the subroutines fails and doesn't reach the done line"), and exactly why the lecture's actual code uses `defer wg.Done()`.
