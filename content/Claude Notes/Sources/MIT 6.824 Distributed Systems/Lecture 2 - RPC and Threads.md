---
title: "Lecture 2 — RPC and Threads"
book: "[[MIT 6.824 Distributed Systems - MOC|MIT 6.824 Distributed Systems]]"
chapter: 2
tags: [book-notes, distributed-systems, go, concurrency, threads, course-notes]
status: done
---

# Lecture 2 — RPC and Threads

> [!cite] Source reference
> *MIT 6.824: Distributed Systems (Spring 2020)*, Lecture 2: "RPC and Threads." Instructor: Robert Morris, MIT CSAIL. Video: [Lecture 2: RPC and Threads](https://www.youtube.com/watch?v=gA4YXUJX7t8), published 8 Feb 2020, 290k+ views. Course site: https://pdos.csail.mit.edu/6.824/. Fetched (full transcript extracted) 2026-12-28. This note is built from the lecture's complete auto-generated transcript, not a secondhand summary.
>
> **Title vs. actual content — an important editorial note.** Despite the title "RPC and Threads," this lecture's real transcript content is almost entirely about **Go's concurrency model** — goroutines, I/O concurrency vs. parallelism, event-driven alternatives, races, mutexes, deadlocks, WaitGroups, closures, the race detector — illustrated end-to-end through a web-crawler case study (three implementations: serial, shared-memory-with-locks, and channel-based). RPC mechanics proper (the wire protocol, request/reply semantics, retries, exactly-once) are only gestured at here ("it's a convenient remote procedure call package... we use it all the time") and are evidently covered in the hands-on Go tutorial session that runs alongside this lecture, not in the lecture video itself. This note documents what the lecture *actually says*, which is a deep dive into Go threading.

> [!summary] One-line takeaway
> Go gives you threads (goroutines) cheaply enough to use them liberally for I/O concurrency, parallelism, and background work, but the moment two goroutines touch the same memory without a lock, you have a race — a bug class that often won't show up in testing and has to be hunted with Go's built-in `-race` detector, not just careful reading.

## Why this matters
Lecture 1 named "threads" as one of the two core *implementation tools* (alongside RPC) that recur across almost every system studied in this course, warning that concurrency control becomes "a necessary companion topic" the moment threads are used heavily. This lecture is where that warning gets cashed out: it's the course's only dedicated treatment of Go's threading model, and every subsequent lab (MapReduce workers, Raft, the key/value servers) is built out of exactly the primitives taught here — goroutines, `sync.Mutex`, `sync.WaitGroup`, channels, and the race detector. Skipping this lecture is the single most common reason students get stuck debugging "impossible" intermittent failures in Labs 1-4.

## Direct quotes from the source
> [!quote] On why Go, specifically
> "unlike C++ go is type safe and memory safe... it's pretty hard to write a program that due to a bug scribbles over some random piece of memory... similarly it's garbage collected... one thing... the combination of threads and garbage collection is particularly important."

> [!quote] On what a race actually is, mechanically
> "you're not actually running this code you're running machine code the compiler produced... it loads [n] into a register... adds one to the register... then stores that register into [n]... both of the threads... they both load [n] at 0... they both increment that register so they get one and they both store one back to memory and now two threads [have] incremented n and the resulting value is 1."

> [!quote] On the locking contract being purely social, not enforced by Go
> "go has no idea... there's no association at all anywhere between this lock [and any variable]... the associations [are] in the programmer's head."

> [!quote] On why races are so dangerous in practice
> "it's a real bummer about buggy code with races is that it usually works just fine but it probably won't work when the customer runs it on their computer."

> [!quote] On the limits of the race detector itself
> "if you don't execute some code the race detector doesn't know anything about it... it's not doing static analysis... it's sort of watching what happened on this particular run of the program."

## The chapter in full (so you never need to go back to the source)

### 1. Why Go, and what it buys you over C++ (0:00–3:29)
Morris opens by noting Go isn't uniquely necessary — Java, C#, Python, or (historically) C++ could all provide the needed facilities, and the course used to run in C++. Go is chosen for four concrete reasons:
1. **Good thread/locking/synchronization support**, used heavily throughout the course.
2. **A convenient built-in RPC package** — "doesn't sound like much," but Morris flags this as a genuine differentiator: equivalent packages in C++ are notably harder to find and use.
3. **Type and memory safety** — eliminates an entire bug class (stray writes corrupting unrelated memory and causing "mysterious" failures), unlike C++.
4. **Garbage collection**, which matters *especially* in combination with threads: in a non-garbage-collected language like C++, figuring out when the *last* thread sharing an object has finished with it (so the object can be freed) requires significant manual bookkeeping (reference counting, etc.); GC eliminates this problem outright.
5. **Simplicity** — Go's compiler error messages are comprehensible, unlike C++'s (Morris: with C++ "it's usually not worth trying to figure out what the error message meant... far too complicated").

Pointer for further self-study: the "Effective Go" document, found by web search.

### 2. Threads/goroutines and I/O concurrency (3:29–7:57)
Threads ("goroutines" in Go's own terminology — Morris treats the terms as synonymous) are the course's primary concurrency tool because distributed programs routinely need to manage many simultaneous conversations: a client may talk to many servers, or a server may serve many clients concurrently.

**Mental model**: one program = one address space (drawn as a box). A serial (non-threaded) program has exactly one thread of execution inside that box: one program counter, one set of registers, one stack. A threaded program has *multiple* threads (drawn as separate squiggly lines), each with its **own** program counter, registers, and stack — but all stacks still live inside the *same* address space, so in principle any thread could reach another thread's stack if it had the right address (not something you'd normally do). Even a program's `main` function is itself just a goroutine, with no special status beyond being the first one.

**Reason 1 — I/O concurrency.** Historically named for the case of one thread waiting on disk I/O while another computes or issues its own I/O. For this course, the concrete recurring pattern is: one program launches RPC requests to several servers and waits for several replies concurrently. Mechanically: spawn one thread per outstanding RPC; that thread sends the request, blocks waiting for the reply, and resumes when the reply arrives — letting many such requests be in flight (and many replies be awaited) at once, each thread free to proceed whenever its own event happens, independent of the others' timing.

### 3. Parallelism and background jobs (7:57–10:36)
**Reason 2 — multi-core parallelism.** On a multi-core machine, a compute-heavy job split across multiple goroutines can run truly in parallel, up to the number of physical cores — launch 2 CPU-bound goroutines instead of 1 and (up to the core limit) get roughly 2× the CPU-seconds per wall-clock second. Morris notes this specific kind of parallelism is "rare" to think about explicitly in this course, but can be "extremely important" for real servers under heavy client load that need to harness many cores.

**Reason 3 — convenience for background/periodic work.** Rather than littering the main program logic with manual "should I check this now?" polling, you fire off a goroutine that loops: do the periodic thing, sleep, repeat. Concrete example the labs will use: a master server (as in MapReduce) periodically pinging workers to check liveness, so a dead worker's work can be reassigned — implemented as a goroutine that sleeps a fixed interval, sends an "are you alive?" check, and loops.

### 4. Thread overhead, and when it matters (10:35–12:16)
A student asks directly whether the overhead of threads is "worth it." Morris's answer: for realistic lab-scale usage (e.g., ten goroutines sleeping a second and doing modest work), overhead is negligible, and the *programmer* time saved by not manually interleaving multiple activities into one line of control easily justifies the small CPU cost. The overhead becomes real only at extremes — e.g., millions of threads each waking every millisecond to send a network message would be a genuinely heavy load. A realistic lab failure mode: accidentally creating goroutines that are never made to exit, so they silently accumulate over time.

### 5. The alternative: event-driven programming (12:10–17:05)
In response to "what if we didn't use threads at all," Morris introduces **event-driven (asynchronous) programming** as the other major style for handling many concurrent activities:
- **Structure**: a single thread, single loop, that sits waiting for *any* event (a client request's packet arriving, a timer firing, in the GUI case a keyclick/mouse-move) and, on each event, looks up a table of per-client/per-activity state to decide what to do next (e.g., "I was in the middle of reading such-and-such a file; now the next block was requested; go fetch it and return").
- **Downside #1 — harder to write.** Straight-line sequential code ("compute, send, wait for reply") is far easier to write and read than code that must be chopped into small pieces, each resumable by the event loop from wherever it last left off.
- **Downside #2 — no CPU parallelism.** A single event loop can't by itself use more than one core; a busy multi-core server wanting 32 cores busy isn't naturally served by a single loop (though you *can* combine styles — see below).
- **Upside — much lower overhead.** Threads are cheap individually, but each sits on its own stack (order of kilobytes) and participates in scheduling bookkeeping; fine for 20 threads, a real cost at "a million of these threads" (large memory footprint, and scheduling lists with a thousand+ entries get expensive to manage). A server that must track a sliver of state for each of a *million* concurrent clients may be cheaper to write (at some programmer-time cost) as a stripped-down event loop than as a million-thread program.
- **Hybrid approach** (raised in response to a student's JavaScript-concurrency question, whose actual multi-core behavior Morris says depends on the implementation and he doesn't know for certain): on an 8-core machine, you could fire up exactly 8 threads, each running its own stripped-down event loop, to get *both* I/O concurrency (via the event loop within each thread) and multi-core parallelism (via having 8 threads) at once.

### 6. Processes vs. threads (17:05–19:08)
A student asks the difference. Morris's answer, framed as historical/OS convention rather than deep theory: a Unix **process** is a single running program with its own single address space/memory region, managed by the OS, which doesn't care what's inside it (which language, etc.). **Threads live inside one process** and can freely share that process's memory, synchronizing via channels/mutexes/etc. **Different processes** (e.g., your editor and your compiler) have **completely separate memory** — no interaction, no shared state, by OS design. Running the `go` compiler on a Go program creates one Unix process with one memory area; the goroutines your Go program creates all live inside that single process.

### 7. Context switching and two-level scheduling (19:08–21:15)
In response to a question about what happens to "all threads" during a context switch, Morris clarifies the real two-stage structure: the operating system schedules at the level of OS-provided threads — when the hardware timer ticks, the OS picks (by its own scheduling algorithm) some OS thread to run next, possibly from a different process entirely. **On top of that**, Go itself multiplexes many goroutines onto a smaller number of underlying OS threads (to reduce per-goroutine overhead), so there's a second, inner layer of scheduling: once the OS has picked which OS thread runs, Go's own runtime may have a choice of several goroutines to run within that OS thread.

### 8. The core danger of shared memory: races (21:15–24:02)
Threads sharing an address space is "really cool" — you can have a cache, a tree, any complex structure read and written by multiple threads — but it is "very very easy to get bugs" if you're not careful.

**The classic example**: a global variable `n`, shared across threads, each wanting to `n++`. This single line of source isn't atomic at the machine-code level — the compiler lowers it to (1) load `n` into a register, (2) increment the register, (3) store the register back to `n`'s memory address. If thread 1 and thread 2 both execute this sequence starting from `n=0` with their steps interleaved — both load 0, both compute 1, both store 1 — the final value is **1**, not the intended 2. Whether that's "wrong" depends on what the programmer wanted, but Morris notes it's very unlikely to be the intended behavior.

### 9. Atomic instructions, and why this bug is called a "race" (24:02–26:15)
A student asks whether individual instructions are atomic. The answer is genuinely mixed:
- A 32-bit **store** is "extremely likely" atomic — two processors storing simultaneously to the same 32-bit address will end up with one processor's full 32 bits or the other's, never a mixture.
- Smaller stores (e.g., 1 byte) are murkier and CPU-dependent, since a 1-byte store is often implemented as a 32-bit load + partial modification + 32-bit store under the hood.
- More complex single instructions, like a hardware "increment memory location" instruction some CPUs provide, are "pretty unlikely" to be atomic by default — though atomic *variants* of some instructions exist on many architectures.

**Terminology**: this class of bug is called a **race** — the name (per Morris, tracing to old electronic-circuit bug terminology) captures that correctness here literally depends on which of two concurrently-running threads reaches a shared memory location *first*: if thread 1 finishes its store before thread 2's load, thread 2 sees the updated value and the result is correct (2); if not, thread 2's load "wins the race" against thread 1's store and the result is wrong (1).

### 10. Locks (mutexes) as the fix, and the social contract they rest on (26:15–32:11)
The fix: wrap any sequence of code that touches shared data in a **lock** (`Mutex` in Go). Whichever thread acquires the lock first runs the whole protected sequence to completion before any other thread contending for the same lock is allowed to proceed — effectively making a multi-step code sequence atomic *with respect to other threads that also try to acquire that same lock*.

**Critical clarification, raised by student questions and emphasized repeatedly**: Go's `Mutex` has **zero built-in association with any variable**. `mu.Lock()` does exactly one thing — acquires that lock object — and nothing in the language ties it to `n`, to a struct, or to any other piece of data. The entire discipline of "this data may only be touched while holding this lock" exists **purely in the programmer's head**; Go enforces nothing here. For a complex structure (e.g., a tree), the programmer must design a locking strategy (one lock per node? one lock for the whole tree?) and consistently apply it everywhere the structure is touched — there's no language-level safety net.

**Encapsulation tradeoff** (from a student question about hiding the lock inside a data structure's own methods, e.g. a thread-safe map): generally reasonable — let each method of the data structure acquire/release the lock internally so callers never need to know locking is happening — but with two caveats: (a) if a caller *knows* a particular instance is never actually shared, they pay needless lock overhead; (b) if two such self-locking data structures end up calling into each other, you risk lock-ordering cycles and deadlock, whose usual fix requires "lifting" locks out of the implementation and up into the calling code (flagged as a topic Morris will return to later in the course).

### 11. Coordination and deadlock (32:11–35:53)
Beyond mutual exclusion (locks, for threads that don't know about each other and just want uncontended access), there's a second class of problem: **coordination**, where threads *intentionally* need to interact — one waits for another to produce data, or a parent waits for a set of worker threads it launched to all finish (e.g., "crawl the web" and wait for every fetch to complete). Go's toolkit for this includes:
- **Channels** — send typed data from one thread to another, with the receiver blocking until data is sent.
- **Condition variables** — "kick" a potentially-waiting thread so it knows to proceed, without needing to know whether anything is actually listening.
- **WaitGroup** — purpose-built for "launch N goroutines, then wait for all N to finish."

**Deadlock**: the general hazard where thread 1 is waiting on thread 2 (for a lock release, a channel send, a WaitGroup decrement, etc.) while thread 2 is *simultaneously* waiting on thread 1 — most commonly via lock ordering: thread 1 holds lock A and wants lock B; thread 2 holds lock B and wants lock A. Neither can proceed, neither can release what it holds, and the program silently hangs forever rather than crashing — "it's one thing to check" when a program appears to do nothing.

### 12. The web crawler problem, and its three real challenges (35:53–38:40)
Morris introduces a case study used for the rest of the lecture, available as `crawler.go` in the course materials. **The problem**: given a starting URL, extract every link on that page, fetch every page they point to, extract *their* links, and so on until every reachable page has been fetched — then stop.

**Three genuine engineering challenges**, not incidental details:
1. **Cycles**: the web's link graph is cyclic, so the crawler must remember every URL it has already started fetching, and must refuse to start a second fetch for it — effectively computing a tree-shaped subset of the cyclic graph.
2. **Throughput**: fetching one page at a time is unacceptably slow (servers are slow, and speed-of-light network latency adds up) — a real crawler should fetch many pages in parallel, increasing concurrency "until the throughput you're getting in pages per second stops increasing," i.e., until network capacity is saturated.
3. **Termination detection**: knowing *when* the crawl is complete — Morris flags this explicitly as sometimes "the hardest part" of some solutions he's tried.

### 13. The serial crawler (38:40–41:26)
The baseline (`Examples/Lecture2-webcrawler-serial.go` in this vault, reproducing the real logic): a depth-first search using one shared `fetched` map (a Go `map[string]bool`) as a visited-set. For URL `u`: if already in `fetched`, return immediately; otherwise mark it fetched, call the `Fetcher` to get its body and outgoing URLs, and recursively call itself on every outgoing URL. Because a Go `map` variable is, under the hood, a pointer to heap-allocated data, passing the *same* map value into every recursive call means every call shares the literal same table in memory — no explicit pointer syntax (`*`/`&`) is needed because Go's map type is special-cased by the language to behave this way.

Live demo result: exactly 5 "found:" lines for the lecture's 5-URL test graph, each appearing once — confirming correct (if non-parallel) behavior. Morris explicitly notes this code does *not* solve the stated problem: it never launches concurrent fetches.

### 14. First (failed) attempt: naive `go` in front of the recursive call (41:26–42:45)
Morris tries the "most lazy thing": just prefix the recursive call with `go`. Live result: only **one** web page is found — because the outer `crawl` function immediately returns after firing off the goroutines (it doesn't wait for them), and if called from `main`, the whole program can exit before any spawned goroutine does meaningful work. (In the lecture's actual demo, since this particular test harness doesn't exit immediately after the serial crawler runs, the orphaned goroutines are still alive and print interleaved output during the *next* demo — a vivid illustration of "unmanaged" goroutines silently continuing to run.) Conclusion: adding `go` alone, with no waiting mechanism, is simply broken.

### 15. The shared-memory + mutex crawler (41:26–1:04:05)
This is the lecture's main worked concurrent solution (`Examples/Lecture2-webcrawler-concurrent-mutex.go` in this vault). Key structural pieces:

- **`fetchState` struct**: bundles a `sync.Mutex` (`mu`) and the shared `fetched` map into one struct purely for the programmer's own organizational convenience — Morris is emphatic that Go attaches **no significance whatsoever** to the fact that they're grouped together; it's just syntactic convenience for passing both around as one unit.
- **The protected check-and-set**: the sequence "is this URL already fetched? if not, mark it fetched" must happen as one atomic unit with respect to other goroutines — otherwise two goroutines that both see "not yet fetched" will both proceed to fetch the same URL. This is wrapped in `f.mu.Lock()` / `f.mu.Unlock()`.
- **Launching children**: for every URL found on the current page, fire off a new goroutine (via a `func(u string) {...}(u)` closure literal, immediately invoked with `go` in front) that recursively calls the same crawl function.
- **Pointer syntax oddity**: passing the shared `fetchState` requires an explicit `*fetchState` / `&fetchState{}` pointer, unlike the map case — because unlike `map`, a user-defined `struct` type is *not* automatically a reference type in Go; you must explicitly ask for a pointer if you want shared, not copied, state.
- **The closure-over-loop-variable bug, and its fix**: this is flagged as "a horrible detail... but one you'll run into while doing the labs." A `for _, u := range urls { go func() { ...uses u... }() }` loop has exactly **one** variable `u`, reused and overwritten on every iteration. A goroutine launched inside the loop that closes over `u` directly (rather than taking it as a function **parameter**) will, when it actually runs (possibly well after the loop has moved on), see whatever value `u` happens to hold *at that later time* — typically the last URL in the list, not the one that was "current" when that particular goroutine was launched. The fix used in the lecture's code: pass `u` as an **explicit argument** to the inner function (`func(u string) {...}(u)`), which forces Go to copy the current value into a fresh variable private to that goroutine invocation, at the moment the goroutine is created. (By contrast, the shared `fetchState`/`fetched` map genuinely *should* be a shared reference across all the closures — the bug applies specifically to the loop variable, not to every captured variable.)
- **Why strings being immutable doesn't save you here**: a student suggests immutability should prevent this bug. Morris's correction: the *string* isn't mutated — the *variable* `u` is reassigned to point to a different string on each loop iteration, and it's the variable's changing binding (not any string being edited in place) that a careless closure would observe.
- **Closures and heap allocation**: when the Go compiler detects that an inner function (closure) refers to a variable from its enclosing function, it allocates that variable on the **heap** instead of the stack, specifically so the variable can keep existing (and be shared between the inner and outer functions) even after the outer function returns. The garbage collector frees that heap memory only once no function anywhere still references it.
- **WaitGroup mechanics**: `sync.WaitGroup` is a counter-based coordination primitive. `wg.Add(1)` increments the counter (called once per goroutine launched); `wg.Done()` decrements it (called by each goroutine when it finishes); `wg.Wait()` blocks until the counter reaches zero. Each recursive call creates its *own* local WaitGroup, waiting only for its own direct children to finish before returning — the "wait for everything" behavior emerges recursively.
- **`defer wg.Done()`**: using `defer` guarantees `Done()` runs when the surrounding function returns, **for any reason** (including unexpected early returns or errors), which matters because a goroutine that fails to call `Done()` (e.g., crashes before reaching it) would leave its parent's `wg.Wait()` blocked forever — a silent deadlock. A student's "what if a goroutine fails before calling Done?" question is exactly what motivates this pattern.
- **Why concurrent `Done()` calls from different goroutines aren't themselves a race**: Morris's answer (acknowledging he's inferring the implementation) is that `WaitGroup`'s own internal implementation must use a mutex (or equivalent) internally, so simultaneous calls to `Done()` from different goroutines are already safe by construction — you don't need to add your own lock around calling `wg.Done()`.

### 16. Deliberately breaking it: removing the lock, and the race detector (1:04:05–1:11:21)
Morris removes the mutex from the crawler and reruns it live. **Nothing visibly goes wrong** — same 5 pages found, no duplicate fetch, repeatable across multiple runs. This is the central lesson of the section: "the code is nevertheless wrong and someday it will fail." The reason it doesn't fail here: the racy window (just a couple of machine instructions) is tiny relative to the hundreds of instructions each goroutine executes around it, so the odds of two goroutines' racy instructions actually interleaving badly, on this small 5-URL test case, are low — but non-zero, and "it probably won't work when the customer runs it on their computer."

**The real lesson**: races in otherwise-reasonable-looking code are, in practice, essentially impossible to find by reading code or by ordinary testing — you need **automated tooling**. Go ships a built-in **race detector**, invoked with the `-race` flag (e.g., `go run -race ...` / `go test -race ...`). Run against the unlocked crawler, it immediately flags the exact problem: a *read* at one line with no intervening lock/unlock against a prior *write* at another line — giving the exact line numbers of both the read (the "already fetched?" check) and the write (the "mark fetched" line), exactly matching the two lines the lock was protecting.

**How the race detector actually works** (mechanically, per Morris): it allocates "shadow memory" tracking, for every real memory location your program touches, which thread(s) recently read or wrote it, plus bookkeeping on every lock acquire/release and other synchronization event. When it observes a location written by one thread and later read by another with no synchronization operation in between, it raises an error. This costs substantial extra memory and CPU, which is why it's a development/testing tool, not something you'd ship enabled in production.

**Two explicit limitations**, both drawn out by student questions:
1. **It's dynamic, not static.** The race detector only observes what actually executed during *this particular run*. Code paths that weren't exercised are invisible to it — it is not analyzing your source code for *possible* races, only watching the *actual* memory accesses of the run that happened. This means thorough test coverage matters for getting real value from `-race`.
2. **It can flag a "race" that never caused an actual bug.** The detector saw a write, then (much later) a read with no synchronization in between — it did **not** observe the two actually executing at the literal same instant, the way the earlier hand-traced example (two threads both loading `n=0`) did. In that sense the tool is conservative: it reports suspicious absence-of-synchronization patterns, which is a reasonable proxy for "could race" even when a specific run happened not to.

### 17. How many threads does this crawler actually create? (1:09:49–1:11:21)
A final question on the mutex-based crawler: how many concurrent threads can it spawn? Answer: **unboundedly many** — for the lecture's 5-URL toy example this is fine, but a real web crawl (potentially many URLs) could in principle spawn an enormous, unbounded number of goroutines, each consuming some memory; "thousands of threads [is] just fine [but] billions of threads [is] not okay." This crawler design has no built-in concurrency cap. The suggested fix (described, not implemented in the demo code): pre-create a **fixed-size pool** of worker goroutines that iteratively pull the next URL to crawl from a shared work queue, rather than spawning one new goroutine per discovered URL.

### 18. The channel-based crawler: no shared memory at all (1:11:21–1:20:21)
The third style (`Examples/Lecture2-webcrawler-concurrent-channels.go` in this vault): **no shared table, no locks whatsoever**. Structure:
- A single **master** goroutine owns the only `fetched` map — entirely private to the master; no other goroutine ever touches it, so it needs no lock.
- The master creates exactly **one channel**, shared by every worker it launches.
- Each **worker** goroutine does one job: fetch its assigned URL, then send the list of URLs found on that page back to the master over the channel — and nothing else; workers never talk to each other, and never touch the `fetched` map.
- The master runs a loop reading from the channel. For each URL list received, it checks (in its own private map) which of those URLs are genuinely new, marks each new one fetched, and launches exactly one new worker goroutine per new URL — only the master ever creates workers.
- **Termination counting**: the master tracks `n`, the number of workers launched but not yet reported back. Every new worker launched increments `n`; every channel read (meaning one worker just finished) decrements it. When `n` reaches zero, every outstanding worker has reported in, and the master breaks out of its loop — the crawl is complete.
- **Bootstrapping problem**: since the master's loop immediately tries to *read* from the channel, something must already be in the channel, or that very first read would block forever. The fix: a tiny separate goroutine seeds the channel with the starting URL (wrapped as a one-element slice) before the master's loop begins reading.
- **Is reading/writing the same channel from different goroutines itself a race?** A student raises exactly this. Morris's answer: no — Go's authors want you to think of a channel not as "shared memory that workers happen to write and the master happens to read," but as its own first-class object with dedicated `send`/`receive` operations; under the hood, the channel implementation itself holds an internal mutex that its send/receive operations acquire automatically, so concurrent sends/receives on one channel are safe by construction, the same way `WaitGroup`'s internal operations are.
- **Why channels rarely need explicit `Close()` here**: once `n` reaches zero, nothing else holds a reference to the channel (neither the master, who has exited its loop, nor any worker, since none remain outstanding) — so the garbage collector will eventually reclaim the channel on its own. Morris notes he "rarely" has to explicitly close channels in practice, this being one example of why.
- **Scaling note, raised in the final minutes**: the very first fetch cannot itself run in parallel with anything (there's nothing else in flight yet, since the crawl hasn't discovered any other URLs), but every URL discovered after that point can be fetched concurrently via its own worker — real parallelism only kicks in from the second "wave" of fetches onward.
- **`select`, mentioned but not demonstrated**: in the closing minutes, in response to a question about checking a channel without blocking if nothing is waiting, Morris mentions Go's `select` statement exists for exactly this ("much more complicated than this") but doesn't go further — lecture runs out of time at 1:20:18, promising to continue in a subsequent session (with a TA-led Go presentation immediately following).

## Core concepts (quick-scan version)

| Concept | One-line definition | Where it recurs later in the course |
|---|---|---|
| Goroutine | Go's term for a thread: own PC/registers/stack, shared address space with other goroutines in the same process | Every lab (MapReduce workers, Raft, KV servers) |
| I/O concurrency | Overlapping multiple in-flight waits (e.g. several outstanding RPCs) so progress on one doesn't block the others | RPC-heavy labs throughout the course |
| Parallelism (multi-core) | Using >1 physical core at once to get true simultaneous execution | Server-side performance work, less central to this course's own grading |
| Event-driven/async programming | Single thread + single loop dispatching on incoming events via per-client state table | Contrasted with threads; relevant to very-high-connection-count servers |
| Race | Two threads access the same memory location without synchronization, and at least one access is a write | Root cause category for most Lab debugging pain |
| Mutex (`sync.Mutex`) | Lock object; first `Lock()` caller proceeds, others block until `Unlock()` — association with "which data" is purely in the programmer's head | Protects shared state in every lab server/worker |
| Deadlock | Two (or more) threads each waiting on a resource the other holds; neither can proceed | Lock-ordering bugs across Labs 2-4 |
| WaitGroup | Counter-based "wait for N goroutines to finish" primitive (`Add`/`Done`/`Wait`) | Any fan-out/fan-in pattern (MapReduce master waiting on workers, etc.) |
| Closure-over-loop-variable bug | A goroutine closing over a `for` loop's iteration variable sees its *final* value, not the value at launch time, unless passed as an argument | Extremely common Lab 1-4 bug; explicitly flagged by Morris as something students will hit |
| Race detector (`-race`) | Go's built-in dynamic tool: flags a write-then-read (or write-then-write) pair on one memory location with no intervening synchronization | Required practice for every lab; "you should use it" |
| Channel | Typed, synchronized send/receive primitive; internally mutex-protected, safe for concurrent use without extra locking | The "share memory by communicating" alternative to locks |
| Serial crawler | Baseline DFS crawl with one shared visited-map, no concurrency | Example only — never actually used in labs |
| Shared-memory/mutex crawler | Concurrent crawl; shared visited-map protected by a lock; WaitGroup for fan-in | Direct ancestor of Lab 1 MapReduce coordinator/worker patterns |
| Channel-based crawler | Concurrent crawl; one private master map, workers report via channel, no locks | Direct ancestor of coordinator-style designs in later labs |

## Explain it simply (the Feynman test)
Imagine a kitchen with one shared whiteboard listing "orders already started." Several cooks (threads) are working at once, and before any cook starts a new order, they're supposed to check the whiteboard to make sure nobody else already started it, then write their name next to it.

**The race**: two cooks glance at the whiteboard at almost the same instant, both see "order #7 — not started," and both start cooking it — because neither one's "look, then write" happened as one uninterruptible action. By the time either one writes their name down, it's too late; the duplicate work already started. That's exactly what happens to two CPU cores both loading the same old value of a shared counter before either one writes the new value back.

**The fix (a lock/mutex)**: put a single marker pen on a string next to the whiteboard. The rule is: you may only look at *or* write to the whiteboard while holding the pen, and only one cook can hold it at a time. Now "look, then write" really is one uninterruptible step from every other cook's point of view — whoever has the pen finishes their look-and-write before handing the pen to the next cook. Crucially, the pen itself doesn't know anything about the whiteboard — nothing physically connects them. If a sloppy cook writes on the whiteboard *without* first grabbing the pen, nothing stops them; the whole system only works because every cook has privately agreed to never touch the whiteboard without the pen. That agreement living only "in everyone's head," with nothing enforcing it, is exactly Morris's point about Go's mutexes having zero built-in association with any variable.

**The race detector, simply**: imagine a strict kitchen inspector who doesn't watch cooks' hands in real time, but afterward checks a logbook of exactly who touched the whiteboard and when. If the inspector ever finds "cook A wrote something" immediately followed by "cook B read it" with no note in the log saying cook B properly asked for the pen first, the inspector writes you up — even if, that one time, nothing actually went wrong because the timing happened to work out. The inspector only catches what happened on the day they were watching, though — if a particular order was never actually cooked during the inspection, the inspector has nothing to say about it.

## First-principles breakdown

**Claim examined**: "Go routines are cheap, so use lots of them freely."

1. **Plain restatement**: because a goroutine's baseline overhead (stack memory + scheduling bookkeeping) is small, programmers are encouraged to default to spawning one per logical concurrent activity rather than hand-rolling more complex concurrency structures.
2. **Decomposition into ground truths**: "cheap" is not an absolute property of goroutines — it's cheap *relative to* (a) the amount of real work each one does, and (b) the total count you create. The lecture itself supplies both boundary conditions: ten goroutines doing modest periodic work is "not a big deal at all," but millions of goroutines waking every millisecond would be "a huge load," and an uncapped crawler could in principle spawn an unbounded, unsafe number of them. "Cheap" is therefore a *ratio* claim (overhead-per-unit-of-real-work), not a flat truth about the primitive itself.
3. **Empirical vs. narrative**: Morris's own live demonstrations are directly evidence for *and against* different parts of this claim in the same lecture — the unbounded-thread-count question at the end is explicitly raised as an unaddressed defect of the very crawler held up as the lecture's main worked example. The "just spawn a goroutine" advice is correct advice for *this course's lab scale*, but the lecture itself flags, in the same breath, that it stops being free advice once the fan-out is not bounded by the programmer.
4. **Rebuilt plainly**: goroutines externalize a decision that other languages force you to make explicitly (thread pool sizing, task queues) — Go just makes the *easy* case (bounded, modest concurrency) nearly free to write, while leaving the *hard* case (unbounded or very-high-cardinality concurrency) exactly as hard as it always was, just less visibly so, since the code that creates the problem (`go f()` inside an unbounded loop) looks identical to the code that doesn't.
5. **Boundary this reveals**: any time a `go` statement sits inside a loop whose iteration count is not bounded by a constant known at design time (as in the crawler, bounded only by "however many URLs the internet happens to contain"), the "goroutines are cheap" heuristic silently stops applying, and a worker-pool-with-fixed-size pattern (which Morris names explicitly as the fix) becomes necessary — this is precisely the boundary condition the lecture's own final Q&A surfaces, rather than resolves.

**Claim examined #2**: "The Go race detector will catch your races."

- **Ground truth**: the detector is a *dynamic* analysis tool — it can only observe memory accesses and synchronization events that actually occur during one concrete execution of the program; it has no model of your program's *possible* behaviors independent of what it happened to do this run.
- **Chain**: if a race only manifests under a code path, input, or goroutine-interleaving that a given test run didn't happen to exercise, the detector has literally no information about it and will report nothing — silence from `-race` is evidence of "no race observed this run," not proof of "no race exists." Conversely, because the detector flags *any* write followed by an unsynchronized read regardless of whether that specific run's timing would have produced a wrong answer, it can report a "race" on code whose particular execution never actually computed an incorrect result — it is deliberately conservative in the direction of over-reporting suspicious patterns rather than under-reporting them.
- **Boundary**: this cuts in both directions for test design. You cannot treat a clean `-race` run as a correctness proof (you need test coverage broad enough to actually exercise every racy code path, which the lecture explicitly calls out as something "you need to set up... testing apparatus" for) — but you also shouldn't assume every flagged race is one that would have visibly corrupted output on that run; it's still worth fixing (undefined behavior is undefined), but the detector's "it found something" is a stronger statement about *synchronization discipline* than about *this run's actual correctness*.

## Visual representation

### Three crawler architectures, side by side
```mermaid
flowchart TB
    subgraph Serial["1. Serial crawler — no concurrency"]
        S1[crawl url] --> S2{already fetched?}
        S2 -- no --> S3[fetch + mark] --> S4[recurse on each link, one at a time]
        S2 -- yes --> S5[return]
    end

    subgraph Mutex["2. Shared-memory + mutex crawler"]
        M1[goroutine per URL] --> M2["Lock(); check+mark fetched; Unlock()"]
        M2 -- new --> M3[fetch page]
        M3 --> M4["go func(u){ recurse }(u) — per link,\nu passed as ARGUMENT to avoid the\nclosure-over-loop-variable bug"]
        M4 --> M5["wg.Add(1) per child, wg.Wait() for all"]
        M2 -- already fetched --> M6[return]
    end

    subgraph Channel["3. Channel-based crawler — no shared memory"]
        C1["master: private fetched map,\nreads results from ch"] -->|"launches"| C2[worker: fetch one URL]
        C2 -->|"ch <- urls found"| C1
        C1 -->|"n -= 1 per result;\nn += 1 per new worker launched"| C3{n == 0?}
        C3 -- yes --> C4[done]
        C3 -- no --> C1
    end
```

### The race, step by step
```mermaid
sequenceDiagram
    participant T1 as Thread 1
    participant Mem as Shared n (starts at 0)
    participant T2 as Thread 2
    T1->>Mem: load n -> 0
    T2->>Mem: load n -> 0
    T1->>T1: register = 0 + 1
    T2->>T2: register = 0 + 1
    T1->>Mem: store n = 1
    T2->>Mem: store n = 1
    Note over Mem: Final value: 1 (expected 2 if<br/>both increments had been honored)
```

### Mutex vs. no mutex, on the crawler's check-and-set
```mermaid
flowchart LR
    A["Goroutine reads\nfetched[url]"] --> B["Goroutine writes\nfetched[url] = true"]
    B --> C["Goroutine decides:\nfetch or skip?"]
    subgraph locked["WITH mutex: A+B are one atomic unit"]
    end
    subgraph unlocked["WITHOUT mutex: another goroutine can\ninterleave between A and B — both may\nsee 'not fetched' and both fetch"]
    end
```

## Worked example — built directly in your vault
Built three small, hand-traced Go files illustrating the lecture's own progression, each with the sanity-check trace written inline as comments (no Go toolchain was available in this session, so each was verified by manual step-through rather than by running `go run`/`go test -race`):
- `Examples/Lecture2-webcrawler-serial.go` — the baseline depth-first serial crawler (§13 above), with a hand-traced run confirming it finds the lecture's 5 test pages exactly once each.
- `Examples/Lecture2-webcrawler-concurrent-mutex.go` — the shared-memory, mutex-protected concurrent crawler (§15), including both the correct `ConcurrentMutex` and a deliberately-broken `ConcurrentMutexBroken` (lock removed) with a hand-traced interleaving showing exactly how the duplicate-fetch bug occurs — mirroring the live demo Morris runs at ~1:04:05.
- `Examples/Lecture2-webcrawler-concurrent-channels.go` — the no-shared-memory, channel-based crawler (§18), with a hand-traced run showing the master's `n` counter rising and falling to exactly zero when the crawl completes.

If you do have Go installed elsewhere, the natural next step is to wire these up with a `main()` and a fake `Fetcher` (the course's own `crawler.go` tutorial file provides one), then actually run `go run -race` against `ConcurrentMutexBroken` to see the real race-detector output Morris shows on screen at ~1:06:19, and compare it against the hand-traced interleaving in this file's comments.

## Real-world implementation guide
This lecture's content is directly, immediately actionable for anyone writing concurrent Go (or reasoning about concurrency in any language) — tying it to your Java/Spring background specifically:
1. **Map your Java mental model onto Go's, explicitly.** A goroutine is a cheap `Thread`; `sync.Mutex` is `synchronized`/`ReentrantLock`; `sync.WaitGroup` is roughly `CountDownLatch` run in reverse (`Add` instead of a fixed initial count, `Done` instead of `countDown`, `Wait` the same idea); a Go channel is closest to a `BlockingQueue` with built-in type safety. The one thing Go does *not* give you that the JVM partially does: the JVM's own tooling (and `volatile`/`java.util.concurrent` primitives) still leaves data races possible, but Go's situation is structurally identical — no enforcement, only convention — so don't assume Go's "safety" marketing (memory-safe, type-safe) extends to concurrency safety. It explicitly does not.
2. **Treat `-race` as a mandatory CI step, not an optional debugging tool**, the same way you'd treat a linter — this lecture's single strongest practical takeaway is that races pass ordinary testing silently and routinely. If you're building anything concurrent in Go for real, `go test -race ./...` (or the equivalent flag on `go run`/`go build`) belongs in your CI pipeline from day one, not added reactively after a production incident.
3. **Audit every closure you pass to `go` for loop-variable capture.** This is the single most mechanical, checklist-able bug from this lecture: grep your own Go code for `for ... { go func() {...}() }` patterns where the closure body references the loop variable directly rather than receiving it as a parameter — this exact bug class was finally fixed at the *language* level in Go 1.22 (each loop iteration now gets its own variable), but any codebase targeting Go versions before 1.22, or any engineer reading pre-1.22 code (which is most existing Go code and most tutorials, including this lecture's own 2020 example), needs to know the old, unsafe default by heart.
4. **When you reach for shared state, ask whether a channel would remove the need for a lock entirely** — not because locks are wrong, but because (per this lecture's third crawler) a design where exactly one goroutine privately owns a piece of state and every other goroutine only ever *asks* that owner for things via a channel eliminates an entire category of lock-ordering/deadlock risk by construction, at the cost of some indirection.

Checklist for this week:
- [ ] Find one existing piece of concurrent code you've written (Java, Go, or otherwise) and explicitly write out, for each shared field, which lock (if any) is supposed to protect it — if you can't answer that in one sentence per field, per this lecture's own point about locking being "purely in the programmer's head," that's a latent race.
- [ ] If you have Go installed, actually build and run all three `Examples/Lecture2-webcrawler-*.go` files from this note, with `go run -race`, against `ConcurrentMutexBroken` — confirm the race detector's exact output matches the hand-traced interleaving in this note's comments.
- [ ] Before starting Lab 1 (MapReduce), reread this note's §15 closure-over-loop-variable section once more — Morris names it explicitly as a bug students will hit, and it is the single most common first-week Lab 1 bug in this course historically.

## What the source doesn't tell you — community perspective (Wikipedia, Hacker News, Uber Engineering; 2022–2025)
- **Go's lack of language-level data-race safety is a well-documented, deliberate design tradeoff, not an oversight.** Per Wikipedia's "Go (programming language)" article, Go's philosophy is explicitly "don't communicate by sharing memory; share memory by communicating" — but the language itself places *no restrictions* on how goroutines access shared data, so writes from one goroutine may be partly, entirely, or not-at-all visible to another absent explicit synchronization, with no ordering guarantees. This is the exact same gap the lecture spends most of its runtime on, confirmed as an intentional, documented language property rather than an implementation accident.
- **The closure-over-loop-variable bug is one of the most notorious footguns in Go's history, and Go eventually changed the *language* to fix it.** A Hacker News discussion of Uber's own internal "Data Race Patterns in Go" engineering post explicitly names "closures and concurrency really don't mix well — the loop variable capture in particular is very pernicious," linking to the long-standing language issue tracker thread (golang/go#20733) that this exact problem generated. As of **Go 1.22 (released February 2024)**, the language specification changed so that `for` loops create a *new* variable per iteration instead of reusing one variable across all iterations — meaning the exact bug Morris walks through at ~56:01-1:00:24 of this 2020 lecture, and the `func(u string){...}(u)` workaround used in the lecture's own crawler code, is **no longer necessary** in Go 1.22+. Anyone applying this lecture's code to a modern Go toolchain should know the workaround is now optional (though still harmless and still necessary if targeting pre-1.22 code).
- **Practitioners confirm the race detector's real-world strengths and the exact limitations the lecture names.** The same Uber post (and multiple HN threads discussing it) independently confirm: (a) the race detector reliably catches unsynchronized map access patterns in practice ("this issue is caught fairly easily by the race detector"), matching Morris's live demo; (b) it requires `cgo` and carries a real performance cost, which is why teams run it in CI/testing but disable it in production; and (c) detection fundamentally requires the racy code path to actually execute during a test run — confirming Morris's "if you don't execute some code, the race detector doesn't know anything about it" is not a minor caveat but a widely-felt practical limitation that motivates deliberately randomized/fuzzed concurrency testing in production Go codebases.
- **The "goroutines are cheap, Erlang-style" comparison is a live, ongoing debate, not settled consensus.** HN discussion threads comparing Go to Erlang note genuine upsides (goroutines are indeed cheap to create, and the race detector plus "clear documentation on what is and isn't thread safe" are real strengths) but also push back that Go's model still permits torn/corrupted internal data structures (interface values, slice headers, map internals) under concurrent misuse in ways some other runtimes' memory models prevent by construction — a nuance this lecture, focused on application-level shared variables, doesn't surface.
- **Open question the lecture doesn't resolve**: Morris explicitly declines to say whether `select`'s non-blocking-channel-check behavior (mentioned only in the final seconds) could be used to build a cleaner termination-detection or bounded-concurrency scheme than the `n`-counter approach shown — this is left as a loose thread for the course's later Go/concurrency content (Lecture 5, "Go, Threads, and Raft," per this course's syllabus, revisits Go concurrency).

## Deeper commentary — how this applies to your setup specifically
Your 12 years of Java/Spring/Oracle/Mongo background gives you a strong existing intuition for *locking disciplines* (you've used `synchronized`, connection pools, and probably debugged at least one deadlock in production) — but Spring's ecosystem has trained most working Java engineers to reach for managed concurrency (thread pools via `@Async`, `ExecutorService`, reactive frameworks) rather than hand-rolling raw thread coordination the way this lecture does. That's actually a gap worth closing deliberately as you build toward a systems-architect role: this lecture's level of detail — tracing a bug down to "load register, increment, store register" machine code, and treating the race detector's shadow-memory implementation as a thing worth understanding, not just invoking — is exactly the first-principles depth your stated learning goal calls for, and it's a different (lower) level of abstraction than Spring-managed Java concurrency usually asks you to operate at. Treat Labs 1-4 (built directly on this lecture's primitives) as the place to practice reasoning at that lower level before layering frameworks like Spring's abstractions back on top in your own future architecture decisions.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Install Go locally (if not already) and actually run `go run -race` against this note's `Examples/Lecture2-webcrawler-concurrent-mutex.go` (both the correct and `Broken` variants) to see the real race-detector output.
- [ ] Before Lab 1, specifically re-read §15's closure-over-loop-variable explanation — it is this course's most commonly hit first-week bug.
- [ ] Check which Go version your own tooling targets; if it's 1.22+, note that the `func(u string){...}(u)` pattern in this lecture's code is now a legacy workaround, not a strict necessity (per the community-research section above) — but still worth knowing, since most existing Go code predates 1.22.
- [ ] Read the "Effective Go" document (referenced at 3:19 in the lecture) if you haven't already, as background before the labs.

## Questions / things to decide for your own vault
- Whether to build a fourth `Examples/` file implementing the "fixed-size worker pool" fix Morris describes (but doesn't code live) for the crawler's unbounded-goroutine-count defect (§17) — left undone here since the lecture itself only describes it in prose.
- Whether future lecture notes in this series should start explicitly cross-referencing Go version changes (like the Go 1.22 loop-variable fix) whenever a 2020-era lecture's code pattern has since become unnecessary — this note does it once as a trial; your call whether that becomes a standing convention.

## Practice
- Exercises: [[Lecture 2 - Exercises]] · Answers: [[Lecture 2 - Exercises - Answers]]
- Quiz: [[Lecture 2 - Quiz]] · Answers: [[Lecture 2 - Quiz - Answers]]
- First-principles assignments: [[Lecture 2 - First-Principles Assignments]] · Answers: [[Lecture 2 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/mit-6824/lecture2` — see [[MIT 6.824 Distributed Systems - Flashcards]]

## Sources (external, beyond the original material)
- [Go (programming language) — Wikipedia](https://en.wikipedia.org/wiki/Go_(programming_language)) — "Concurrency: goroutines and channels" and "Lack of data race safety" sections, used for the community-perspective section
- [Some thoughts on Go and Erlang — Hacker News discussion](https://news.ycombinator.com/item?id=7657394) — practitioner commentary on goroutine cost and the race detector
- [Data Race Patterns in Go — Hacker News discussion](https://news.ycombinator.com/item?id=31698503) (of Uber Engineering's "Data Race Patterns in Go") — closure-over-loop-variable bug confirmed as a widespread real-world footgun, with a link to the golang/go#20733 language-tracker issue
- [NSA urges orgs to use memory-safe programming languages — Hacker News discussion](https://news.ycombinator.com/item?id=33560227) — practitioner detail on how Go's race detector works and its cgo/performance tradeoffs

## Footnotes
[^1]: The course's own `crawler.go` tutorial file (referenced by Morris at ~38:48 as "available on the website... under crawler.go on the schedule") is the real source for all three crawler implementations discussed in this lecture; this note's `Examples/Lecture2-webcrawler-*.go` files reconstruct the same logic and structure from the transcript's own line-number references (e.g. "line 43," "line 58") rather than copying the original file verbatim, since the original file's exact text was not fetched in this session.
[^2]: Go issue tracker, golang/go#20733, "spec: automatically detect range clause variable capture by reference in closure" — cited via the Hacker News discussion of Uber Engineering's "Data Race Patterns in Go," confirming the loop-variable-capture bug's status as a long-standing, eventually-fixed (Go 1.22) language issue.

## Claude's pick — what I'd flag as most important
- The single most load-bearing sentence in this whole lecture is "it's a real bummer about buggy code with races is that it usually works just fine" — internalizing that a clean test run proves nothing about race-freedom is worth more than memorizing any of the specific Go syntax here.
- The closure-over-loop-variable bug (§15) deserves outsized attention relative to its lecture screen-time, specifically because it's the bug most likely to actually bite you in Lab 1 this week, not just an interesting historical footgun.
- The three-crawler structure (serial → shared-memory+locks → channels) is a genuinely reusable design pattern beyond this course: "start with the simplest correct version, then choose *either* locks *or* message-passing to add concurrency, never both at once on the same piece of state" is good general advice for any concurrent system design, not just this toy crawler.

## Related
- Previous: [[Lecture 1 - Introduction]]
- Next: [[Lecture 3 - GFS]]
- MOC: [[MIT 6.824 Distributed Systems - MOC]] *(not yet built — pending remaining lectures)*
