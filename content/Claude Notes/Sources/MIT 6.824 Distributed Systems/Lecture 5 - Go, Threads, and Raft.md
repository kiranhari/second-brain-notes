---
title: "Lecture 5 — Go, Threads, and Raft"
book: "[[MIT 6.824 Distributed Systems - MOC|MIT 6.824 Distributed Systems]]"
chapter: 5
tags: [book-notes, distributed-systems, go, concurrency, raft, debugging, course-notes]
status: done
---

# Lecture 5 — Go, Threads, and Raft

> [!cite] Source reference
> *MIT 6.824: Distributed Systems (Spring 2020)*, Lecture 5: Go, Threads, and Raft. Taught by three course TAs (not Robert Morris) — the transcript identifies one by name, "Fabian," for the deadlock/stale-term-leader walkthrough; the other two TAs (covering Go concurrency primitives, and the live practical-debugging demo) are not reliably named in the auto-generated transcript, so this note refers to them as "the first TA" and "the third TA." Video: [MIT 6.824 Distributed Systems (Spring 2020) — YouTube playlist](https://www.youtube.com/playlist?list=PLrw6a1wE39_tb2fErI4-WkMbsvGQk9_UB), video 5/20, published 24 Feb 2020, https://www.youtube.com/watch?v=UzzcUS2OHqo. Course site: https://pdos.csail.mit.edu/6.824/. Fetched (full auto-generated transcript, 0:00–1:22:17) 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.

> [!summary] One-line takeaway
> Go's concurrency primitives (mutexes, condition variables, channels, WaitGroups) are simple tools with a small number of sharp edges, and nearly every student bug in Raft labs comes from one of two violations: holding a lock across a blocking RPC call (which can deadlock or serialize unrelated work), or forgetting to re-validate your assumptions (term, role) after re-acquiring a lock that was briefly released around that RPC call.

## Why this matters
This lecture is the hinge between "Lecture 2: RPC and Threads" (which introduced Go's concurrency tools abstractly) and the Raft labs that dominate the rest of the course (Lecture 6 onward). It exists purely to pre-empt the single most common category of lab bugs — concurrency bugs in Raft's election logic — by walking through two real, previously-submitted student implementations live, bug and all. Everything here is pattern-matching fuel for Lab 2 (Raft) and Lab 3 (the fault-tolerant KV server built on top of it): if you internalize "don't hold a lock across an RPC call" and "always double-check state after reacquiring a lock" before you start coding, you skip days of the exact debugging session this lecture performs for you on video.

## Direct quotes from the source
> [!quote] On why concurrency is used in the labs at all
> "concurrency gets us something else besides performance through parallelism it can get us better expressivity... writing down code that uses threads is a clean way of expressing those ideas... when you use threads in lab 2 and beyond don't try to do fancy things you might do if you're going for performance"

> [!quote] On what locks actually protect
> "locks are meant to protect invariants... you grab a lock then you do some work that might temporarily break the invariant but then you restore the invariant before you release the lock so nobody can observe these in-progress updates"

> [!quote] On condition variables vs. busy-waiting
> "whenever you have an arbitrary number in your code it's a sign that you're doing something that's not quite right... there's a concurrency primitive designed to solve exactly this problem... that's a tool called a condition variable"

> [!quote] On channels' real nature
> "channels have no queuing capacity, they have no internal storage — basically channels are synchronous... don't think of channels as queues, think of them as this synchronous communication mechanism"

> [!quote] On the root cause of the deadlock bug
> "the reason that we're deadlocking is because we're holding this lock through our RPC calls... to solve this problem basically we want you to not hold locks through RPC calls"

## The chapter in full (so you never need to go back to the source)

### 0. Framing: the Go memory model reading, and why concurrency is used here at all (0:00–2:22)
The lecture opens by briefly addressing the assigned reading (the Go memory model document) rather than teaching it in depth. The document's own advice, which the TA endorses outright, is: **"if you need to read and understand this, you're being too clever."** The goal of the reading was only to show concrete examples of correct vs. incorrect threaded Go code — not to make students reason precisely about the *happens-before* relation. The practical takeaway: focus on writing code that's obviously correct by following a small set of disciplined patterns (shown through the rest of the lecture), not on deep memory-model reasoning.

A live Q&A clarifies something from a previous lecture: **why threads are used in this course's labs at all.** It is explicitly *not* for CPU performance/parallelism — the labs don't care about using multiple cores efficiently. Threads are used purely for **expressivity**: some concurrent designs (e.g., sending RPCs to many peers at once) are naturally and cleanly expressed as separate goroutines, even though you don't need the CPU-level parallelism. Consequence: **don't use fine-grained locking or other performance-oriented concurrency tricks in the labs.** Use large locks that protect big critical sections, and never worry about CPU efficiency.

### 1. Closures and goroutines — the identifier-capture gotcha (2:22–6:22)
The first code pattern: a goroutine is spawned using an **anonymous function literal** (a closure) rather than a named function. The closure can read and mutate variables from its enclosing scope (e.g., it can call `wg.Done()` on a WaitGroup declared outside it, or mutate a variable `a` declared in the enclosing function). This pattern recurs constantly in the labs — e.g. sending RPCs to all peers in parallel (candidates requesting votes, leaders sending AppendEntries) rather than sequentially, because RPCs are blocking and sequential RPCs would be far slower and would delay winning an election.

**The gotcha — spawning goroutines in a loop:** if you write
```go
for i := 0; i < 5; i++ {
    go func() {
        sendRPC(i) // BUG: captures the loop variable `i` itself
    }()
}
```
the closure captures the *variable* `i`, not its value at the time `go` was called. By the time each goroutine actually runs, the loop may have already advanced `i` to its final value — the demo prints `4 5 5 5 5` instead of `0 1 2 3 4` in some order. **The fix**: pass `i` as an explicit argument to the closure (or rebind it to a fresh local variable inside the loop body), so each goroutine captures its own independent copy.
```go
for i := 0; i < 5; i++ {
    go func(x int) {
        sendRPC(x) // correct: x is a fresh copy per iteration
    }(i)
}
```
The TA notes this exact bug shows up "a whole bunch of times" in office hours — it's one of the most common first-week mistakes.

### 2. Periodic background work, and clean shutdown (6:22–15:19)
**Basic periodic-task pattern**: a goroutine runs an infinite loop, does something, then sleeps for a fixed duration (`time.Sleep`), repeating forever. Nothing fancier is needed for "do X every so often."

**Clean shutdown pattern**: real Raft code needs a way to stop these background goroutines when `rf.Kill()` is called, rather than leaving zombie goroutines running forever. The general pattern (outside the labs' own convenience wrapper) uses a shared boolean `done`, mutated under a lock by whichever thread decides to shut things down, and checked under the same lock inside the periodic loop before each iteration. For the labs specifically, you can use the provided `rf.killed()` method and write `for !rf.killed() { ... do periodic work ... }` instead of hand-rolling the shared-boolean pattern.

**Extensive Q&A in this section, worth preserving in full because it covers near-universal beginner confusions:**
- *"Do you need to send `done` across a channel, or is checking it under a lock enough?"* — **Lock is enough.** As long as both the writer and reader of a shared variable synchronize through the *same* Go synchronization primitive (lock, channel, or condition variable), the read is guaranteed to observe the write. You don't need channels specifically — locks alone are sufficient for this kind of signaling, as long as both sides use them.
- *"Why not unlock before returning, in a spot where it doesn't matter?"* — Technically unnecessary in that specific case (the program was about to exit anyway), but it's cleaner practice to always unlock before returning, even when it happens not to matter.
- *"Does it matter exactly how much wall-clock time passes before the periodic goroutine notices `done` and exits?"* — No. For the purposes of the labs, you don't care about exact timing of shutdown — only that it eventually, promptly-enough, stops.
- *"Why do you need locks at all here — can't you just delete them?"* This is the single most important Q&A exchange in this section. Intuitively, the code looks like it should "just work" even without locks: one thread writes `done = true`, another thread repeatedly reads it. But **without any synchronization primitive** (no mutex, no channel, no atomic operation) guarding the shared variable, the Go compiler is legally allowed to optimize the reading goroutine's code in ways that break the intended behavior — for example, by **hoisting the read of `done` outside the loop entirely**, turning what looks like a loop that eventually exits into a genuine infinite loop, because the compiler has no reason to believe the variable will ever change (no synchronization operation tells it otherwise). The TA mentions having posted a real Go program on the course's Piazza forum that demonstrates exactly this miscompilation. **The rule to follow, without needing to understand the full memory model**: hold a lock before reading or writing any variable that's shared across goroutines, every time, with no exceptions "because it's probably fine."

### 3. Mutexes and invariants (15:19–23:34)
**Baseline mutex example**: a shared `counter` variable, incremented by 1,000 concurrently-spawned goroutines with no locking at all. Expected final value: 1000. Actual observed value in the lecture's run: **947** — some updates were silently lost because the read-modify-write of `counter++` is not atomic, and concurrent goroutines clobbered each other's updates.

**The fix**: wrap each update in `mu.Lock()` / `defer mu.Unlock()`. The `defer` keyword schedules the unlock to run automatically at the end of the enclosing function — a common, idiomatic pattern specifically because it removes the risk of a programmer forgetting to call `Unlock()` on every exit path (including early returns). With the lock in place, the counter reliably reaches 1000. The region between `Lock()` and `Unlock()` is called a **critical section**; a mutex's core guarantee is that critical sections protected by the same lock are *mutually exclusive* — never executed concurrently, always serialized one after another.

**The deeper lesson — locks protect invariants, not just "shared data" in the abstract.** A second, richer example: a toy bank with two accounts (Alice, Bob) and a fixed total balance. Two goroutines transfer money back and forth (`Alice -= 1; Bob += 1` in one direction, the reverse in the other), each wrapped individually in `mu.Lock()`/`mu.Unlock()` pairs — i.e., the decrement and the increment are each individually atomic, but not atomic *together*. A third "audit" goroutine periodically locks, computes `Alice + Bob`, and compares it to the expected constant total. **Result: the audit goroutine repeatedly observes a violation** — `Alice + Bob` briefly doesn't equal the expected total — even though every individual read/write was correctly protected by the lock.

**Why this happens**: the programmer's real intent was for the *decrement-then-increment pair* to be atomic as a unit (an invariant: "the sum across all accounts never changes"), but the code as written only makes each half atomic individually — there's a window between the two locked regions where the invariant is temporarily broken and *observable* by another thread. In the long run (after all transfers finish) the total is correct again, but a concurrently-running reader can catch the system mid-violation. **The fix**: widen the critical section to cover the entire logical operation — lock once, do the decrement *and* the increment, then unlock — so the invariant is never visible in a broken state to any other thread.

**The generalized mental model** the lecture wants you to leave with:
1. Any time multiple threads access shared data, protect that access with a lock — necessary but not sufficient.
2. Locks protect **invariants** — properties the programmer has decided must always hold when no lock is held. It's fine to temporarily break an invariant *while holding the lock*, as long as it's restored before unlocking.
3. Equivalently: locks make *regions of code* atomic, not just individual variable updates — size the critical section to match the logical operation that must appear atomic to other threads, which is frequently larger than a single line.

### 4. Condition variables (23:34–35:06)
Introduced explicitly to clear up confusion left over from Lab 1 ("it seems like there's been a source of confusion... we mentioned condition variables but didn't quite explain them").

**Motivating example — Raft vote counting (Lab 2A's actual pattern)**: a candidate must send `RequestVote` RPCs to all peers *in parallel* (not sequentially — sequential would be far slower), and must stop waiting as soon as it has enough information to know the outcome (a majority of yes votes → won; enough no's/non-votes that a majority is impossible → lost) — without necessarily waiting to hear back from *every* peer.

**First (broken) version**: a main goroutine initializes `count = 0` (yes votes) and `finished = 0` (total responses), spawns one goroutine per peer (each one calls `RequestVote`, and on success increments `count` and `finished`), then **busy-waits** in an infinite loop checking `count >= majority || finished == numPeers`. Problem flagged immediately by a student: `count` and `finished` are shared variables **with no mutex protecting them at all** — a direct violation of the rule just established in the mutexes section.

**Second version — add mutexes, but still busy-wait**: wraps all reads/writes of `count`/`finished` in lock/unlock, and the request-vote goroutines explicitly **release the lock before performing the RPC call itself** (first discussed here — the full payoff for this comes later in the Raft debugging sections). This version is *correct*, but inefficient: the waiting loop spins in a **tight busy-wait**, repeatedly locking, checking, unlocking, as fast as the CPU can go — burning 100% of one core the whole time it's waiting. For this course specifically, CPU efficiency doesn't matter for grading, but burning a full core can slow the rest of your program down enough to cause test failures or timeouts.

**Third version — "fix" with `time.Sleep`**: add a single line, sleep for 50ms between each check. This reduces CPU usage dramatically (wake up only every 50ms instead of constantly), and is a *correct* transformation. But the TA flags this as a **"magic constant" code smell**: "why 50 milliseconds? Whenever you have an arbitrary number in your code, it's a sign you're doing something that's not quite right."

**The actual tool for this exact problem: condition variables.** A condition variable is always associated with a specific mutex (passed in at construction). The pattern has two sides:
- **The "might change the condition" side** (e.g., a vote-counting goroutine): lock the mutex → mutate the shared data → call `cond.Broadcast()` (while still holding the lock) → unlock.
- **The "waiting for the condition" side** (e.g., the main election-tallying goroutine): lock the mutex → **loop** `for !conditionHolds() { cond.Wait() }` → once the loop exits, the condition is true *and* the lock is held → do whatever work depends on the now-true condition → unlock.
- `cond.Wait()`'s exact semantics: atomically releases the mutex and adds the calling goroutine to the condition variable's internal wait-list, then blocks; when later woken by a broadcast/signal, it **re-acquires the mutex before returning**, so the surrounding `for` loop's re-check of the condition is always performed while holding the lock.

**Why the `for` loop (not `if`) around `cond.Wait()` matters**: when a waiter wakes up, nothing guarantees the condition is *still* true by the time it reacquires the lock (another thread could have changed things again, or the woken thread could just be one of many spurious wakeups from a broadcast meant for someone else) — so the condition must always be re-checked in a loop, never assumed true after a single wake-up.

**Signal vs. Broadcast**: `Signal()` wakes exactly one waiting goroutine; `Broadcast()` wakes *every* waiting goroutine (they all then race to reacquire the lock, re-check the condition, and only one proceeds at a time per the mutex's exclusivity). **The lecture's explicit, blanket recommendation for this course: always use `Broadcast`, never `Signal`.** `Signal` is purely a (minor) efficiency optimization the course doesn't care about, and using `Broadcast` everywhere avoids an entire class of subtle correctness bugs (e.g., the "lost wakeup problem," mentioned but explicitly not covered in lecture depth — a classic OS topic where a signal arrives between a waiter's condition-check and its call to `Wait()`, so the wakeup is "lost" and the waiter sleeps forever; following the lock→check-in-a-loop→wait pattern shown here is what avoids it).

Rewriting the vote-counting example with a condition variable removes the magic 50ms constant entirely: the tallying goroutine sleeps efficiently until a vote-counting goroutine actually changes something and calls `Broadcast`, with no polling interval to tune at all.

### 5. Channels and WaitGroups (35:06–46:13)
**The single biggest misconception about Go channels, stated directly**: people intuitively think of a channel as a queue-like data structure you can "stick things into" with internal storage. **This is wrong.** An **unbuffered** channel has *zero* internal storage capacity and is purely **synchronous**: a `send` blocks until some other goroutine is simultaneously ready to `receive` (and vice versa) — the data transfer happens atomically, in a rendezvous, at the moment both sides are ready, not before.

**Demo 1 — timing proof**: a goroutine sleeps 1 second, then sends on a channel; the main goroutine times how long its own `send` on that channel takes. If channels buffered data, this would return instantly. In fact it blocks for the full second, proving there's no hidden buffer absorbing the send early.

**Demo 2 — deadlock**: a goroutine creates a channel, sends on it, then tries to receive from it *itself*, with nobody else ever sending or receiving. Go's runtime deadlock detector notices **all goroutines are asleep with no possibility of progress** and crashes the program outright with a deadlock report.

**Demo 3 — the subtler, undetected version**: same broken channel usage, but now there's a second goroutine doing unrelated busy work (e.g., an empty `for` loop). Now the deadlock detector **does not fire** — one goroutine is still "running" (uselessly), so Go can't prove *all* goroutines are stuck. The buggy channel goroutine still hangs forever, silently, with the program just appearing to never finish rather than crashing with a clear diagnostic. **Lesson**: a channel send/receive genuinely cannot be used meaningfully *within a single goroutine* — sending and receiving are fundamentally two different goroutines' jobs, and the absence of a crash doesn't mean the absence of a bug.

**Buffered channels**: created with a capacity (e.g., `make(chan int, 1)`). Sends are non-blocking *until* the internal buffer fills up; once full, further sends block exactly like an unbuffered channel until a receive frees up space. **The lecture's explicit recommendation: avoid buffered channels in your lab code.** They solve very few problems that unbuffered channels or other primitives don't already solve, and — like the earlier `time.Sleep(50ms)` — picking an arbitrary buffer-capacity number is itself a code smell suggesting you haven't found the right tool.

**Where channels genuinely are the right tool**:
1. **Producer–consumer patterns** — several goroutines producing results concurrently, with a single consuming goroutine looping on `<-channel` to collect and process each result as it arrives.
2. **A WaitGroup-equivalent** — spawn N goroutines that each `send` on a shared channel when done; the main goroutine `receive`s N times. This has the identical effect to a `sync.WaitGroup`.

**`sync.WaitGroup` explained directly**: `wg.Add(n)` increments an internal counter by `n`; `wg.Done()` decrements it by one; `wg.Wait()` blocks until the counter reaches zero. The example shown is functionally identical to the channel-based "wait for N goroutines" pattern above — **use whichever primitive is clearer for your situation; they're interchangeable for this purpose.** A Q&A clarifies a potential race: `wg.Add()` must be called *before* spawning the goroutines that will eventually call `wg.Done()` (not from inside the goroutine itself), otherwise `wg.Wait()` could observe a counter of zero before all the `Add()` calls have actually happened.

**Closing editorial opinion from the TA, stated plainly and worth internalizing**: "I personally avoid using channels for the most part and just use shared memory and mutexes and condition variables... I personally find those much easier to reason about. Feel free to use channels when they make sense, but if anything looks especially awkward to do with channels, just use mutexes and condition variables — they're probably a better tool." Channels are good for a narrow set of patterns (producer–consumer, WaitGroup-equivalents); trying to do fancier things with them (e.g., conditionally waking one of several possible goroutines) gets awkward fast, and the TA deliberately skips showing more complex, broken channel examples because "it's not useful to see."

### 6. Two live Raft election bug walkthroughs, presented by Fabian (46:13–59:09)

**Shared setup for both bugs**: a partial, representative (not the real lab's actual code, but structurally equivalent) Raft implementation tracking `state` (follower/candidate/leader) and two state variables, `currentTerm` and `votedFor`. Two functions matter: `attemptElection()` (set state to candidate, increment `currentTerm`, vote for self, then spawn one goroutine per peer calling `callRequestVote`) and `callRequestVote(peer)` (prepare RPC arguments, perform the actual RPC call, process the reply).

#### Bug 1 — deadlock from holding a lock across an RPC call
**The buggy code**: `callRequestVote` acquires the Raft instance's lock **at the very start of the function** and only releases it (via `defer`) **at the very end** — meaning the lock is held for the *entire duration of the blocking network RPC call*, not just while touching shared state.

**What happened when run**: Go's deadlock detector fired. Tracing the logs server-by-server: Server 0 starts an election (term 1), acquires its lock, sends `RequestVote` to server 2 (which replies successfully, since server 2 isn't busy), then sends `RequestVote` to server 1 — and **never returns** from that call. Server 1, independently and at roughly the same time, also started its own election: it got a successful reply from server 2, then sent its own `RequestVote` back to server 0 — and **it, too, never returns**.

**The actual deadlock, explained mechanically**: Server 0 is holding its own mutex while blocked waiting for server 1's RPC *reply*. Meanwhile, server 1's incoming `RequestVote` *handler* (on server 0's machine) needs to acquire that exact same mutex before it can even begin processing the incoming request — but it can't, because server 0's own outgoing call is still holding it. Symmetrically, server 1 is in the identical situation with respect to server 0's incoming request. Neither server can make progress: each is waiting on a reply that can only be produced once the *other* server's handler acquires a lock that is permanently held by the very RPC call waiting for that reply. This is a genuine circular-wait deadlock across two machines, caused entirely by one design mistake: holding a lock across a blocking network call.

**The fix, and why it's correct**: don't hold the lock across the RPC call at all. Concretely: read `currentTerm` *once*, under the lock, inside `attemptElection` (before spawning the per-peer goroutines), and **pass it as a plain function argument** into `callRequestVote` — removing the need for `callRequestVote` to touch the lock at all just to read the term. (An equivalent alternative pattern, useful when you *do* need to read/write shared state inside the RPC-wrapping function: lock only while preparing the RPC arguments, **unlock before performing the call**, perform the call unlocked, then **re-lock afterward** if you need to process the reply against shared state.) After this fix, both servers' request-vote exchanges complete cleanly with no deadlock.

**A second, independent reason to avoid this pattern (not just deadlock)**: the test harness used to grade the labs deliberately injects **unreliable network delays** (e.g., up to ~50ms) into RPCs. If a lock is held across an RPC call, *any other operation* that needs that lock — even something completely unrelated to the RPC in flight — is forced to wait out that entire injected delay before it can proceed. Holding locks across RPCs is therefore a double liability: a genuine deadlock risk, and an efficiency/responsiveness problem even in the (common) case where it doesn't deadlock outright.

```mermaid
sequenceDiagram
    participant S0 as Server 0 (goroutine)
    participant S1 as Server 1 (goroutine)
    Note over S0,S1: Both start elections at ~the same time, each acquiring its own mutex

    S0->>S0: Lock(mu0)
    S1->>S1: Lock(mu1)
    S0->>S1: RequestVote RPC (blocking, mu0 still held)
    S1->>S0: RequestVote RPC (blocking, mu1 still held)

    Note over S0: S0's RequestVote HANDLER (for S1's incoming call)<br/>needs Lock(mu0) to even start — BLOCKED, mu0 held by outgoing call
    Note over S1: S1's RequestVote HANDLER (for S0's incoming call)<br/>needs Lock(mu1) to even start — BLOCKED, mu1 held by outgoing call

    Note over S0,S1: DEADLOCK: neither handler can run,<br/>so neither RPC call can ever get a reply,<br/>so neither lock is ever released
```

#### Bug 2 — the stale-term leader bug (two leaders elected on the same term)
**Starting point**: the previous fix is already applied (term is saved locally and passed as an argument, so no lock is held across the RPC). Additional logic has been added: a local `votes` counter, incremented under the lock whenever a goroutine's vote comes back granted; if a reply comes back *not* granted, that goroutine returns immediately; once `votes` crosses a majority threshold, the code sets the server's state to leader.

**The observed failure**: running this code produced a log showing **two servers becoming leader on the exact same term** — server 0 and server 1 both declared themselves leader for term 2. This directly violates Raft's core safety guarantee (Election Safety: at most one leader per term) and would be caught by the test suite / later break the whole replication protocol.

**Tracing the actual sequence of events that produced it**:
1. Server 0 starts an election at **term 1**. It sends `RequestVote` to peers 1 and 2 and eventually receives **yes votes from both** — a genuine majority. But processing of those replies (the goroutines that increment the local `votes` counter under the lock) is delayed (e.g., scheduling delay, or the replies themselves arrive late).
2. While server 0's term-1 votes are still "in flight" (sent, granted, but not yet tallied), **server 1's own election timer fires** (it hasn't heard from any leader in a while) and it starts its own, independent election. It cannot use term 1 (it already voted for server 0 in term 1), so it starts at **term 2**.
3. Server 1 sends `RequestVote` at term 2 to servers 0 and 2. Server 2 grants it. **Server 0 also grants it** — correctly, per the Raft spec, because term 2 is higher than server 0's own current term; on seeing a higher term in an incoming RPC, a server must update its own `currentTerm` to match and revert to follower, regardless of what it was doing before (even mid-election).
4. **The actual bug fires here**: server 0's delayed goroutine from step 1 *finally* finishes tallying — it observes that it has a majority of votes for its original term-1 election — and, without re-checking anything, unconditionally sets itself to leader. But by now, server 0's `currentTerm` has already been bumped to 2 by the vote-granting code in step 3. So server 0 becomes **leader of term 2** (not term 1, which is what it actually won) — at the exact same time server 1 is *also* leader of term 2. Two leaders, one term.

**Root cause, generalized**: this bug exists *because* the first bug's fix was applied correctly — not holding the lock across the RPC call means that, between starting an election and finishing tallying its votes, a server's state (`currentTerm`, candidate/follower status) can legitimately change out from under the code that started the election, due to other, unrelated events (here: granting a vote to a different, higher-term candidate). Code that assumes "the world hasn't changed since I started this election" is therefore unsafe the moment the lock isn't held continuously — which, per Bug 1's fix, it correctly no longer is.

**The fix**: before actually transitioning to leader, **re-check, under the lock, that you are still a candidate *and* still on the same term you started this particular election for.** If either check fails (you reverted to follower, or your term has moved on), abort — do not become leader. A live Q&A nails down an important subtlety: checking *only* the role (still a candidate) is **not sufficient** on its own, because a server could have reverted to follower and then started an entirely new election (becoming a candidate again) at a higher term in the interim — it would pass a "still a candidate" check while still being the wrong election. Checking the **term** specifically is sufficient by itself, because it precisely pins down "this is still the exact election I started."

```mermaid
flowchart TD
    A["Server 0: attemptElection at term 1<br/>sends RequestVote to peers 1, 2"] --> B["Replies arrive: peers 1 & 2 both grant<br/>(majority) — but tallying goroutine is delayed"]
    B -.->|concurrently| C["Server 1's election timer fires<br/>starts its OWN election at term 2"]
    C --> D["Server 1 sends RequestVote(term=2)<br/>to servers 0 and 2"]
    D --> E["Server 0's RPC HANDLER grants the vote:<br/>sees higher term 2 → sets currentTerm=2,<br/>reverts to follower (correct per spec)"]
    B --> F["Server 0's delayed tally goroutine FINALLY runs:<br/>sees majority for its term-1 election"]
    E --> G{"BUG: no re-check —<br/>unconditionally sets state = leader"}
    F --> G
    G --> H["Server 0 becomes leader of<br/>CURRENT term (2), not the term (1) it actually won"]
    D --> I["Server 1 ALSO becomes leader of term 2<br/>(server 2 granted it too)"]
    H -.->|violates Election Safety| J["TWO LEADERS, SAME TERM"]
    I -.->|violates Election Safety| J

    style G fill:#633,color:#fff
    style J fill:#833,color:#fff
```

### 7. Practical, hands-on debugging tools (demonstrated live by the third TA, 59:34–1:22:17)
This section is a live screen-recorded debugging session across three progressively harder, real buggy Raft implementations — a direct demonstration of workflow, not new concepts.

**Example A — a hang with no output at all.** Debugging approach, step by step:
1. Enable the course's provided `DPrintf` — a thin wrapper around `fmt.Printf` that can be globally turned on/off via a debug flag, so you get free, toggle-able instrumentation without hand-editing print statements in and out.
2. First check: did the Raft servers even finish initializing? (Confirmed yes — prints show all peers started.)
3. Narrow down by bisection: add `DPrintf` statements progressively deeper into the call path the code *should* be taking (confirming election attempts begin; confirming request-vote RPCs are being sent) — each step confirming "did we get at least this far?"
4. Keep moving the print statement earlier/later/deeper until you find the exact boundary where output stops appearing — that's where the bug lives.
5. **Root cause found**: the code was trying to **acquire a lock it already held** (a self-deadlock from double-locking a non-reentrant `sync.Mutex` — Go's mutexes are not reentrant, so a goroutine locking the same mutex twice blocks on itself forever).
6. **A second, independent technique for the exact same bug class**: press **Ctrl+\\** (SIGQUIT) while the hung program is running. Go's default handler for this signal dumps **every goroutine's current stack trace** before quitting — immediately revealing which function every stuck goroutine is blocked inside (here, pointing directly at the "convert to candidate" function performing the self-deadlocking lock). This is often faster than bisecting with print statements for a pure deadlock, since the stack dump tells you exactly where everything is stuck without you having to guess where to instrument.

**Example B — the `-race` flag.** Adding `-race` to the `go test` invocation enables Go's built-in data-race detector. Run without `-race` on this implementation: no output, no indication anything is wrong. Run *with* `-race`: it reports a genuine data race at a specific source line — a read and a write to the same variable from different goroutines with no synchronization between them. Navigating to the flagged line shows the access isn't protected by the surrounding lock the way a similar, correct access elsewhere in the file is. **Fix**: wrap the flagged access in the same `Lock()`/`Unlock()` pair already used elsewhere for that variable. **Explicit caveat stated in the lecture**: passing with `-race` is not proof your code has no races — the detector can only report races it actually observes happening during that specific run; it cannot prove their absence. Always run with `-race` before submitting, but never treat a clean `-race` run as a correctness guarantee on its own.

**Example C — a subtler, test-phase-dependent bug.** This implementation already has baseline debug logging (state transitions) but that alone isn't enough: the bug only appears in a *specific* phase of a specific test. Technique: open the actual Go test source (`test_test.go`-style file) to see exactly what actions the test harness performs at each point (e.g., "kill the leader," "wait," "let leader 2 rejoin") — and **add your own `DPrintf` calls that announce which test phase is about to run**, so your Raft-level debug output can be correlated directly against what the test is doing to your cluster at that exact moment. Walking the resulting log: a newly-elected leader sends its first heartbeat; a stale former-leader (still lingering with the old term) tries sending its own heartbeat to the new leader and correctly reverts to follower on seeing the higher term — that part's fine. Deeper digging (adding even more fine-grained `DPrintf` calls inside the heartbeat-sending and heartbeat-receiving code specifically) reveals: a server that just became leader sends out its first round of heartbeats, but **no other server ever receives them**. Tracing into the heartbeat-sending code: **it's the exact same bug as Bug 1 above** (a lock held across the RPC call), independently present in this third implementation. **Fix**: identical in spirit to Bug 1 — unlock before making the RPC call, re-lock afterward if needed to process the reply.

**Closing practical recommendation — fuzz for flaky concurrency bugs.** Because concurrency bugs are often non-deterministic (they depend on exact goroutine scheduling, which varies run to run), a single passing `go test` run proves very little. The course provides (and the TA demonstrates) a script that runs a given test **many times in parallel across multiple CPU cores** — the TA's own personal habit is around **1,000 iterations**, adjustable based on preference and available time/cores — specifically to surface rare, timing-dependent failures that a handful of manual runs would almost certainly miss.

## Core concepts (quick-scan version)

| Concept | One-line definition | Where it recurs later in the course |
|---|---|---|
| Closure identifier capture | A goroutine closure captures the *variable*, not its value at `go` time — pass loop variables as explicit arguments | Any parallel-RPC-fanout code (Lab 2 vote requests, AppendEntries) |
| Mutex / critical section | A lock makes a region of code mutually exclusive across goroutines | Every shared-state access in Labs 2–4 |
| Invariant | A property of shared data that must hold whenever no lock is held; locks may break it temporarily *while held* | The core mental model for sizing Raft's critical sections correctly |
| Condition variable | A `wait`/`broadcast` primitive, tied to a mutex, letting a thread sleep until some shared-data condition becomes true, with no busy-waiting or magic sleep intervals | Vote tallying (Lab 2A), waiting for log entries to be committed (Lab 2B+) |
| `for cond.Wait()` loop (not `if`) | Always re-check the condition in a loop after waking, since a wakeup doesn't guarantee the condition still holds | Any condition-variable usage anywhere in the labs |
| Broadcast vs. Signal | `Broadcast` wakes every waiter; `Signal` wakes one. Course-wide rule: always use `Broadcast` | All condition-variable code in the labs |
| Unbuffered channel | Zero internal storage; send blocks until a receive is simultaneously ready — a synchronous rendezvous, not a queue | Rarely used directly in Raft itself; more common in test harnesses |
| Buffered channel | Has a fixed capacity; sends are non-blocking until full, then behave like unbuffered | Explicitly discouraged by the lecture for lab code |
| `sync.WaitGroup` | `Add`/`Done`/`Wait` counter for "block until N goroutines finish" | Fan-out/fan-in patterns across all labs |
| Lock-across-RPC bug | Holding a mutex for the duration of a blocking RPC call — causes deadlock risk and serializes unrelated work during injected network delays | The single most common Lab 2 bug class |
| Stale-term leader bug | Becoming leader based on a vote tally without re-checking that your term/role are still the ones you started the election with | The second most common Lab 2 bug class; directly violates Raft's Election Safety |
| `DPrintf` | Toggle-able debug-print wrapper used to bisect where buggy code stops progressing | Debugging workflow for every lab |
| Ctrl+\\ (SIGQUIT) | Dumps every goroutine's stack trace — instantly shows where a hang is stuck | Fast deadlock diagnosis |
| `go test -race` | Go's built-in data-race detector; reports *observed* races, never proves their absence | Required before submitting every lab |
| Parallel multi-iteration test script | Re-running a flaky concurrency test hundreds/thousands of times to surface rare scheduling-dependent bugs | Standard pre-submission practice for every lab |

## Explain it simply (the Feynman test)
**Locks and invariants, simply**: imagine a shared whiteboard with a rule written at the top: "the numbers in box A and box B must always add up to 10." If you want to change a number, you have to be holding the room's one key before you touch the whiteboard. While you hold the key, you're allowed to briefly make the rule false — say, erase box A's number to change it — as long as you fix box B too and the rule is true again *before you hand the key back*. The lock (key) doesn't protect "the whiteboard" in some vague sense — it protects the *rule* from ever being seen broken by anyone who doesn't currently hold the key.

**Condition variables, simply**: imagine you're waiting for a pizza delivery, but instead of getting up and checking the door every few seconds (busy-waiting — burns your own energy for nothing), or setting a random kitchen timer to check every 50 minutes (the magic-constant fix — arbitrary and still wasteful), you just tell your roommate "wake me up the moment the doorbell actually rings" and go to sleep. You use zero effort until something genuinely worth checking happens, and when woken, you still look out the window once more before opening the door — because maybe it was a different delivery, not yours (this is why you re-check the condition in a loop, not just trust the wake-up blindly).

**Channels, simply**: a channel is not a mailbox where you can drop off a letter and walk away — it's more like a handshake. You can't "hand off" anything unless the other person's hand is out at the exact same moment. If nobody's hand is out, you just stand there holding your letter, frozen, until someone shows up.

**The deadlock bug, simply**: imagine two people on the phone with each other, and the rule is "you can't hang up until the other person says goodbye." If both people, at the exact same moment, call each other *again* on a second line while still holding the first line open — and each refuses to even pick up the second line until they've hung up the first — neither will ever hang up the first line, because picking up the second line is exactly what the other person is waiting for. Holding the first call open (the lock) while placing the second call (the RPC) is the whole problem.

**The stale-term bug, simply**: imagine you enter a raffle, and after you've already handed in your ticket, you briefly step away and join a *different* raffle while waiting to hear back from the first one. When someone finally runs up to you shouting "you won!", you need to ask "won *which* raffle, the one I actually have a winning ticket for, or the new one I just joined?" before celebrating — otherwise you might wrongly claim a prize you don't actually have.

## First-principles breakdown

**Claim examined**: "If I protect every individual read and write of shared data with a lock, my concurrent program is correct."

1. **Plain restatement**: wrapping each access to shared variables in `Lock()`/`Unlock()` is enough to make concurrent code behave correctly.
2. **Decomposition into ground truths**: for this to be true, the *unit of atomicity a program actually needs* must coincide with *a single variable access*. This is frequently false — most real invariants span multiple variables or multiple steps (e.g., "Alice + Bob = constant" spans two variables; "I am still the candidate for the term I started an election for" spans a role check and a term check, evaluated at two different points in time separated by an unlocked RPC call). Mutual exclusion of individual accesses says nothing about the atomicity of a *sequence* of accesses.
3. **Empirical vs. narrative**: the bank-account demo is the lecture's own direct evidence against the naive claim — every single read/write in that buggy version genuinely was lock-protected, and it still produced observable invariant violations, because the *invariant* (not the individual accesses) was the thing that needed to stay inside one critical section.
4. **Rebuilt plainly**: correctness under locking is a property of matching your critical-section boundaries to your actual invariants, not a property of "did I remember to lock." The right question before writing any lock/unlock pair is never "is this variable shared?" (almost always yes, in this codebase) but "what is the largest unit of work that must appear atomic to any other thread, given the invariant I actually care about?"
5. **Boundary this reveals**: this generalizes directly to the stale-term-leader bug — the "unit of atomicity" that actually mattered (start-election → tally-votes → become-leader) was never fully lockable in the first place, because it necessarily spans a blocking RPC call that *cannot* happen while holding the lock (per Bug 1's fix). The correct fix isn't "hold the lock longer" (impossible without reintroducing Bug 1) — it's "re-validate the assumptions you made at the start of the unlocked window, immediately after you reacquire the lock at the end of it." Any design where a critical operation must span an unavoidable unlock point (RPC, I/O, sleep) needs this explicit re-validation step; locking alone cannot save you once the operation legitimately cannot stay inside one critical section.

**Claim examined #2**: "Using a condition variable instead of busy-waiting is purely a performance optimization, not a correctness concern."

- **Ground truth**: the busy-waiting *and* the sleep-then-poll versions of the vote-counting example were both explicitly stated by the lecture to be *correct* — they produce the right answer, eventually. The only thing condition variables changed functionally was CPU usage and the removal of an arbitrary tuning constant.
- **Chain**: this means condition variables, as used in this lecture, are solving an **efficiency** problem (don't burn 100% CPU; don't guess at a polling interval), not a **correctness** problem — correctness here was already achieved purely by correct lock placement in the second version. This is a meaningfully different kind of fix than Bug 1/Bug 2's lock-related fixes, which were correctness bugs, not efficiency ones.
- **Boundary**: this distinction matters because it tells you when condition variables are *optional* vs. *load-bearing*. If your code already busy-waits correctly (checks a lock-protected condition in a loop) and you're not concerned about burning a core, a condition variable is a nice-to-have, not a must-have — unlike the RPC-locking fixes in Bug 1 and Bug 2, which are not optional under any circumstance, because skipping them produces wrong answers (deadlock, or two leaders), not just a slower program.

## Visual representation

See Sections 6's two Mermaid diagrams above (the RPC-across-lock deadlock sequence diagram, and the stale-term-leader flowchart) — both are reproduced directly above in "The chapter in full," placed next to the specific bug they illustrate rather than collected separately here, since each is only meaningful alongside its own detailed trace.

### The lock/condition-variable/channel decision at a glance
```mermaid
flowchart TD
    A["Need to coordinate goroutines?"] --> B{"Just need mutual exclusion<br/>on shared data?"}
    B -- Yes --> C["sync.Mutex — Lock/Unlock<br/>around the critical section"]
    B -- No --> D{"Need to wait for a condition<br/>on shared data to become true?"}
    D -- Yes --> E["sync.Cond — Lock, loop on<br/>cond.Wait(), Broadcast on change"]
    D -- No --> F{"Producer/consumer handoff,<br/>or 'wait for N goroutines'?"}
    F -- Yes --> G["channel (unbuffered) or<br/>sync.WaitGroup — either works"]
    F -- No --> H["Probably still just Mutex +<br/>plain shared variables — the lecture's<br/>own stated preference over channels"]
```

## Worked example — built directly in your vault
Built two small, clearly-labeled Go files in `Examples/`, illustrating the two Raft bugs walked through in Section 6 — deliberately minimal and NOT the real lab code, just enough structure to compile and demonstrate the failure mode and its fix:

- `Examples/Lecture5-bug1-lock-across-rpc.go` — a self-contained, simulated (no real network) demonstration of the lock-across-RPC deadlock: a `BuggyRequestVote` that holds a mutex across a simulated blocking RPC call (reproducing the circular-wait deadlock when two "servers" call each other), and a `FixedRequestVote` that releases the lock before the simulated call and only re-acquires it to process the reply — runnable and directly comparable side by side.
- `Examples/Lecture5-bug2-stale-term-leader.go` — a minimal simulation of the stale-term-leader race: a `BuggyAttemptElection` that becomes leader purely based on a vote tally with no re-check, next to a `FixedAttemptElection` that re-validates `state == Candidate && currentTerm == savedTerm` immediately before transitioning to leader, with a simulated interleaving (a concurrent higher-term vote grant) that deterministically reproduces the bug in the "buggy" version and reliably avoids it in the "fixed" version.

Both files include comments pointing back to the exact timestamp ranges in the lecture (46:13–53:37 for Bug 1, 53:37–59:09 for Bug 2) where the real walkthrough happens.

## Real-world implementation guide
This lecture's content is close to 1:1 transferable to any Go backend work you do outside the labs — and several of its patterns map directly onto concurrency bugs you'd otherwise only learn to spot by getting paged, given your Java/Spring background where the equivalent bug class (holding a lock while making a blocking remote call, e.g. inside a `synchronized` block that calls another service) is a classic, well-known production incident category (often discovered via thread-dump analysis — the direct analog of this lecture's Ctrl+\\/SIGQUIT technique):

1. **Audit any code where you hold a lock (or `synchronized` block) around a network call, in any language** — this lecture's Bug 1 is language-agnostic; the Go-specific detail is only the deadlock detector's crash behavior. In Java, the equivalent mistake produces thread-dump deadlocks you'd diagnose with `jstack` exactly the way this lecture uses Ctrl+\\.
2. **Before transitioning any "role" or "leader" state in a system with transient unlocked windows** (any CAS-based or optimistic-concurrency state machine, not just Raft), explicitly re-validate the precondition you started with, immediately after re-acquiring whatever lock/version-check you use — don't assume "if I got here, nothing changed."
3. **Adopt the toggle-able debug-print + stack-dump + race-detector + repeated-parallel-run workflow wholesale** for any concurrent system you build professionally — it's not lab-specific, it's the standard concurrency debugging loop (equivalents: structured/leveled logging you can toggle in prod, thread-dump tooling, a race/thread-sanitizer, and a flaky-test-hunting CI job that reruns suspect tests N times).

Checklist for this week:
- [ ] Grep your own Go (or Java/Spring) code for any lock/`synchronized` block that wraps a network call, RPC, or HTTP client call, and fix any you find using this lecture's unlock-before-call pattern.
- [ ] Run (or build, if you don't have one) a script that reruns one of your own flaky/concurrent tests 100+ times in a loop before trusting a single green run.
- [ ] Before starting Lab 2 (Raft), write down, in your own words, the one invariant each of your Raft struct's locked critical sections is supposed to protect — per this lecture's own framing, "is this variable shared" is the wrong question; "what invariant does this lock protect" is the right one.

## What the source doesn't tell you — community perspective (Wikipedia, HN; 2024–2026)
- **Go's channel/CSP design has deep theoretical roots the lecture doesn't mention.** Go's channels are a direct, acknowledged descendant of Tony Hoare's 1978 **Communicating Sequential Processes (CSP)** formalism — specifically the "rendezvous" style of synchronous message-passing the lecture demonstrates experimentally (the 1-second-blocking-send demo). Per Wikipedia's CSP article, this rendezvous property is one of CSP's two defining differences from the Actor model (the other being named destinations vs. anonymous channels) — Go deliberately chose the synchronous-rendezvous side of that design space, which is *why* "channels are not queues" is true by design, not an implementation accident. *(Source: Wikipedia, "Communicating sequential processes," History/Comparison-with-actor-model sections.)*
- **Condition variables have a formal name and known failure mode the lecture only gestures at.** What this lecture calls a "condition variable" tied to a mutex is the textbook **monitor** construct (Per Brinch Hansen and C. A. R. Hoare, first implemented in Concurrent Pascal). Wikipedia's "Monitor (synchronization)" article spells out *exactly* why the lecture insists on the `for cond.Wait() { }` loop pattern rather than a single `if`: in "Mesa-style" monitors (which is what Go's `sync.Cond` implements), a woken thread does **not** get the lock handed to it atomically along with the guarantee that the condition is still true — "context switches may occur" between being woken and re-acquiring the lock, so another thread can slip in and falsify the condition again before the original waiter resumes. This is precisely the "spurious wakeup" risk the lecture's Q&A references obliquely ("the lost wakeup problem... follow this pattern and you can avoid funny race conditions") without naming the Hoare-vs-Mesa monitor distinction explicitly.
- **The `-race` detector's real-world track record backs up the lecture's caveat.** Go's official documentation (linked widely on Hacker News since its 2013 release) and ongoing community discussion confirm the lecture's explicit warning that a clean `-race` run is not a correctness proof — it's a *dynamic* detector that can only report races on code paths actually exercised during that run; untriggered interleavings produce no warning at all. This is exactly why the lecture's closing advice (rerun tests hundreds/thousands of times) matters: more runs exercise more interleavings, which gives `-race` more chances to actually observe a race that exists but didn't fire on any single run.
- **Open question the lecture doesn't resolve**: the lecture asserts "always use `Broadcast`, never `Signal`" as a blanket course-wide rule without discussing the real efficiency cost of that choice at scale (every waiter wakes up, re-contends for the lock, and all but one go back to sleep — a real, if usually small, "thundering herd" cost well documented in general monitor/condition-variable literature). For the lab's small cluster sizes (3–5 Raft peers) this is clearly the right trade, but it's worth knowing the rule is a simplicity-over-efficiency choice specific to this course's scale, not a universal law of condition variables.

## Deeper commentary — how this applies to your setup specifically
Given your 12 years in Java/Spring/Oracle/Mongo, the most valuable reframing from this lecture is that **you already know this bug class — you just know it under different names.** "Holding a lock across an RPC call" is the exact same mistake as holding a `synchronized` block (or a `ReentrantLock`) across a blocking `RestTemplate`/`WebClient` call or a JDBC round-trip to another service in a Spring app — something you've almost certainly either done, seen, or debugged via thread dump at some point, even if nobody called it "Raft's Bug 1." The "invariant, not variable" framing of mutexes is also a direct generalization of something ACID transactions give you for free in Oracle/Mongo (a transaction *is* a programmer-defined invariant boundary, enforced by the database rather than by you) — this lecture is effectively teaching you to hand-roll, at the application level with a plain mutex, the same discipline a DB transaction boundary gives you automatically. That's a useful bridge concept for your [[project_dsa_architect_roadmap|DSA + System Design architect roadmap]]: the skill this lecture is really teaching is "where do my transaction/invariant boundaries actually need to be," independent of whether the enforcement mechanism is a database engine or a hand-written mutex.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Before starting Lab 2, write out (on paper or in a scratch note) every place your Raft code will call `rf.peers[i].Call(...)`, and confirm none of them happen while `rf.mu` is held.
- [ ] Adopt the `for !ok { cond.Wait() }` pattern (loop, never `if`) for every condition-variable usage you write in the labs.
- [ ] Decide now, per the lecture's own stated preference, to default to mutexes + condition variables over channels for Raft state, reserving channels only for genuine producer–consumer or WaitGroup-style fan-in patterns.
- [ ] Run `Examples/Lecture5-bug1-lock-across-rpc.go` and `Examples/Lecture5-bug2-stale-term-leader.go` yourself (by hand-tracing if Go isn't installed) to confirm you can predict the buggy output *before* reading the fixed version.
- [ ] Add `-race` to your personal `go test` invocation habit now, before Lab 2 code even exists, so it's reflexive by the time you need it.

## Questions / things to decide for your own vault
- Whether to keep a running "bug pattern" log across labs (deadlock-across-RPC, stale-term, and whatever Lab 2B/2C/3 turn up) as its own note, given how reusable this lecture's two bug patterns are likely to be across the rest of the course's labs.
- Whether to build out a small "Go concurrency primitives cheat sheet" entry now (mutex/cond/channel/WaitGroup decision tree) versus waiting for the course's dedicated Cheat Sheet artifact once more lectures exist.

## Practice
- Exercises: [[Lecture 5 - Exercises]] · Answers: [[Lecture 5 - Exercises - Answers]]
- Quiz: [[Lecture 5 - Quiz]] · Answers: [[Lecture 5 - Quiz - Answers]]
- First-principles assignments: [[Lecture 5 - First-Principles Assignments]] · Answers: [[Lecture 5 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/mit-6824/lecture5` — see [[MIT 6.824 Distributed Systems - Flashcards]]

## Sources (external, beyond the original material)
- [Monitor (synchronization) — Wikipedia](https://en.wikipedia.org/wiki/Monitor_(synchronization)) — Hoare/Brinch Hansen monitor history, Mesa-style wakeup semantics, and why the `for cond.Wait()` loop pattern is required
- [Communicating sequential processes — Wikipedia](https://en.wikipedia.org/wiki/Communicating_sequential_processes) — CSP's influence on Go's channel design and the rendezvous (synchronous send/receive) property
- [Go's Data Race Detector — golang.org (via Hacker News)](http://golang.org/doc/articles/race_detector.html) — official documentation on what `-race` does and does not guarantee

## Footnotes
[^1]: MIT 6.824 (Spring 2020) course staff. "Go memory model" reading, assigned alongside this lecture — referenced throughout Section 0 as "the reading," including its own stated advice ("if you need to read and understand this, you're being too clever"). See https://pdos.csail.mit.edu/6.824/ for the current reading list.
[^2]: Hoare, C.A.R. "Monitors: An Operating System Structuring Concept." *Communications of the ACM*, 1974 — the original formalization of the monitor/condition-variable pattern this lecture teaches operationally without naming; cited via Wikipedia's "Monitor (synchronization)" article.

## Claude's pick — what I'd flag as most important
- The single most reusable idea in this lecture is "locks protect invariants, not variables" — it reframes every subsequent debugging question from "is this access locked?" to "what property am I actually trying to keep true?", and it's the idea that makes both Raft bugs (and their fixes) make sense in retrospect.
- The two live bugs (lock-across-RPC deadlock; stale-term leader from an unvalidated post-unlock assumption) are not just Raft trivia — they're the two most common failure modes of *any* concurrent system that must release a lock around a slow external call and later resume based on an assumption made before releasing it. Expect to personally rediscover a variant of one of these in Lab 2 if you don't internalize the fix pattern now.
- The practical debugging toolchain (`DPrintf` + Ctrl+\\ stack dump + `-race` + many-iteration parallel test runs) is worth adopting as a fixed personal workflow before Lab 2 starts, not something to assemble ad hoc the first time something hangs.

## Related
- Previous: [[Lecture 4 - Primary-Backup Replication]]
- Next: [[Lecture 6 - Fault Tolerance Raft (1)]]
- MOC: [[MIT 6.824 Distributed Systems - MOC]] *(not yet built — pending remaining lectures)*
