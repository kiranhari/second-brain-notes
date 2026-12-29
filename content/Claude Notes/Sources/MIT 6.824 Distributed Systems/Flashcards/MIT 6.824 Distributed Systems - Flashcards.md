---
title: "MIT 6.824 Distributed Systems - Flashcards"
tags: [flashcards, mit-6824]
---

# MIT 6.824 Distributed Systems — Flashcards

Formatted for the community plugin **Obsidian Spaced Repetition** (`st3v3nmw/obsidian-spaced-repetition`). Install it yourself via Settings → Community plugins → Browse → "Spaced Repetition" to get automated daily scheduling (FSRS or SM-2, your choice in plugin settings); these cards work as plain Markdown either way. Cards are tagged per-lecture so the plugin reads them as sub-decks.

## Lecture 1 — Introduction
#flashcards/mit-6824/lecture1

What is a distributed system, per the lecture's core definition?::A set of cooperating computers communicating over a network to accomplish one coherent task.

What are the four reasons the lecture gives for building a distributed system?::Performance (parallelism), fault tolerance, physical necessity (inherently spread-out problems), and security isolation.

What is the lecture's first piece of advice before designing any distributed system?::If the problem can possibly be solved on a single computer, do it that way — distributed systems are not simpler.

What makes distributed systems hard, beyond ordinary concurrent programming?::Partial failures — some components can fail while others keep working, unlike a single computer which basically either works or doesn't.

Define "scalable speedup."::Increasing the number of computers by some factor increases throughput/performance by roughly that same factor, with no extra programmer effort.

Why is scalability rarely infinite, per the lecture's web-server/database example?::Eventually some shared, non-multiplied resource (e.g. a single database) becomes the bottleneck, and adding more of the easily-scaled resource (web servers) stops helping.

Define "availability" (fault tolerance sense).:::Under certain failures, the system keeps providing full, undamaged service with no interruption.

Define "recoverability" (fault tolerance sense).:::The system may stop responding when something breaks, but resumes correctly with no loss of correctness once repaired.

What are the two biggest tools for fault tolerance named in the lecture?::Non-volatile storage and replication.

What is the core risk with any replicated system, per the lecture?::The replicas can accidentally drift out of sync and stop being true replicas of each other.

Define "strong consistency."::A `get` is guaranteed to return the value written by the most recently completed `put`.

Define "weak consistency."::A `get` may return a stale value that doesn't reflect a recent `put`, for an unbounded amount of time.

Why does strong consistency get expensive specifically when replicas are geographically far apart?::Confirming or consulting a distant replica takes real time bounded by network propagation (speed-of-light-limited) distance — tens of milliseconds across a continent.

Why would you want replicas geographically far apart in the first place?::To make replica failures independent — e.g. so an earthquake or regional power outage destroying one copy is unlikely to also destroy the other.

What problem was Google's original MapReduce (2004) designed to solve?::Letting non-distributed-systems-expert engineers write giant computations (e.g. a web index) that run correctly across thousands of machines, without hand-building distribution logic each time.

What does a MapReduce `Map` function take as input and produce as output?::Takes a (key, value) pair as input; produces a list of (key, value) pairs as output.

What does a MapReduce `Reduce` function receive as input?::A key, and the complete list of every value any Map call emitted for that key.

In the lecture's word-count example, what does `Map` emit for each word it sees?::The word as the key, and the string "1" as the value.

What is the "shuffle" step in MapReduce?::The step that regroups all map-emitted key/value pairs by key — e.g. collecting every instance of key "A" from wherever it was produced — so each key's full value-list can be handed to one Reduce call.

Why must a MapReduce `Map` function be a pure function with no side effects?::So the framework can safely run, retry, or reorder Map invocations anywhere without changing the final result — a side effect could be applied inconsistently across retries.

What is GFS, and what relationship did it have to MapReduce workers in the original 2004 system?::Google File System — a distributed, replicated, 64MB-chunked cluster file system; it ran on the exact same physical machines as MapReduce workers, so input reads could often be local disk reads instead of network transfers.

Why was the shuffle step the most expensive part of the original MapReduce system?::It required genuine, unavoidable network data movement — transforming map output stored "by row" (by the machine that produced it) into "by column" (grouped by key, for the reducer that needs it) — unlike map input/output, which the system could often keep as local-disk-only operations.

What specific network constraint did Robert Morris calculate from the 2004 MapReduce paper's own evaluation numbers?::Roughly 50 megabits/second of network capacity per machine, shared across ~2,000 machines through one root switch — a tight bottleneck relative to disk/CPU speed.

What is the main structural limitation of MapReduce that a student raises in the lecture (and Morris confirms)?::It doesn't natively support iterative/multi-stage pipelines (e.g. PageRank) — these have to be manually built from multiple chained MapReduce jobs, each formatted for the next job's input.

Why did Google reportedly stop using MapReduce a few years before this 2020 lecture?::Modern datacenter networks (with many root switches instead of one) made MapReduce's network-avoidance-obsessed design no longer worth its complexity; Google moved to newer systems (e.g. Percolator, FlumeJava, MillWheel) supporting incremental/streaming processing instead.

## Lecture 3 — GFS
#flashcards/mit-6824/lecture3

How big is a single GFS chunk?::64 megabytes.

What two kinds of servers make up a GFS cluster, besides clients?::One master (naming/metadata) and many chunkservers (actual chunk data storage).

What does the GFS master's file table map?::A file name to an array of chunk handles (the identifiers of the chunks that make up that file, in order).

What does the GFS master's chunk table map, and what does each entry contain?::A chunk handle to: the list of chunkservers holding replicas, the chunk's version number, the current primary (if any), and the primary's lease expiration time.

Which master metadata fields are non-volatile (written to disk), per the lecture?::The array of chunk handles per file, and each chunk's version number.

Which master metadata fields are volatile (RAM only, rebuilt after a crash), per the lecture?::The list of chunkservers holding each chunk (rebuilt via heartbeats), the identity of the primary, and the lease expiration time.

Why does the master use an append-only log plus periodic checkpoints instead of a B-tree-style structure for its on-disk metadata?::Appending to a log is a fast sequential disk write, while a B-tree-style update would require a slow random-access seek; checkpoints bound how much log the master must replay after a crash.

What does a chunk's version number let the master distinguish?::An up-to-date replica of a chunk from a stale replica (e.g., one that was offline and missed recent updates).

Why must the chunk version number be non-volatile?::So that even after a master crash, it can still tell a stale replica from a current one — losing this distinction risks treating old data as fresh.

What does GFS's "record append" operation let a client do?::Append a buffer of data to a named file, with the primary — not the client — choosing the exact offset within the chunk.

What is a GFS primary's "lease," and how long does the lecture say it lasts?::A time-limited grant of permission to act as primary for a chunk, lasting 60 seconds in the lecture's example — after which the primary must stop serving requests even without hearing from the master.

What happens when a client's record append fails because one secondary didn't acknowledge the write?::The primary reports failure to the client, but does NOT roll back the secondaries that already succeeded — those replicas keep the partially-applied write, producing divergent replica contents.

What does a client do after receiving a failure response to a record append?::Restart the entire append protocol from the beginning (re-asking the master for the current last chunk), which can produce a duplicate record at a new offset if the original partial write already landed on some replicas.

What is "split brain," per the lecture?::Two components (e.g., two chunkservers) each unilaterally believing they are the sole primary and independently accepting writes, typically caused by a network partition — producing diverging, conflicting copies of data.

Why is it unsafe for the master to immediately designate a new primary the moment it can't reach the old one?::The master can't tell whether the old primary crashed or is merely network-partitioned from the master while still alive and serving other clients — designating a new primary in the latter case creates two active primaries (split brain).

How does the lease mechanism prevent split brain without requiring the master to detect whether the old primary is truly dead?::The primary is contractually bound to stop serving once its own lease expires; the master only needs to wait out the remaining lease duration before safely designating a new primary, with no need to confirm the old one is actually down.

What four things does Robert Morris say a genuinely strongly-consistent redesign of GFS would need, beyond its default design?::Duplicate detection at the primary, secondaries that reliably execute (or are explicitly removed rather than silently failing), a two-phase-commit-style mechanism before exposing data to readers, and explicit resynchronization between a new primary and secondaries after a crash.

What technique does the lecture name as the standard way real strongly-consistent systems ensure an operation isn't exposed to readers until it's certain to succeed everywhere?::Two-phase commit — a first round where replicas promise to do an operation, and only once all have promised does a second round tell them to actually commit it.

What were GFS's explicit non-goals, per the lecture?::Replicating across distant data centers (single data center only), serving external customers directly (internal use only), and optimizing for small random-access operations (tailored for big sequential batch reads/writes instead).

What was GFS's "heretical" idea relative to the academic mindset of its time?::That it was acceptable for the storage system to sometimes return imperfect (duplicate, missing, or reordered) data, trading correctness guarantees for simplicity and performance.

What recovery mechanism did applications use to cope with GFS's imperfect data, per the paper as described in the lecture?::Applications were expected to attach their own checksums and clearly marked record boundaries to their data, so they could detect and recover from GFS serving imperfect data.

Per the lecture's retrospective, what were the main limitations that emerged in GFS's single-master design over its first several years at Google?::The master ran out of RAM for per-file/per-chunk metadata as file counts grew, the master's request-handling rate became a bottleneck under thousands of clients, some applications struggled with the odd consistency semantics, and master failover required slow (tens-of-minutes-plus) human intervention rather than being automatic.

## Lecture 2 — RPC and Threads
#flashcards/mit-6824/lecture2

What does Go call a thread, and how does the lecture treat the two terms?::A "goroutine" — Morris treats it as the same thing everyone else calls a thread.

What are the three main reasons the lecture gives for using threads?::I/O concurrency (overlapping waits, e.g. many outstanding RPCs), multi-core parallelism, and convenience for background/periodic work.

Define "I/O concurrency" as the lecture uses the term.::Overlapping the progress of multiple activities so that while one is waiting (e.g. on a network reply), others can keep making progress.

What is the main downside of event-driven (single-thread, single-loop) programming compared to threads, per the lecture?::It's harder to write — sequential logic must be chopped into small pieces resumable by the event loop — and a single loop doesn't get multi-core parallelism by itself.

What is the main upside of event-driven programming over one-thread-per-client, at very large scale?::Much lower overhead — avoids per-thread stack memory and scheduling bookkeeping costs that become real at very high thread counts (e.g. a million clients).

What is the two-stage scheduling structure the lecture describes for Go programs?::The OS schedules among OS-level threads (possibly across different processes); Go's own runtime additionally multiplexes many goroutines onto a smaller number of those OS threads.

What three machine-level steps does `n++` compile down to, per the lecture's classic race example?::Load n into a register, increment the register, store the register back to n's memory address.

Why is this class of bug called a "race"?::Correctness depends on whether one thread's store completes before another thread's load of the same location — i.e., which thread "wins the race" to the memory location first.

Which instruction sizes/types does the lecture say are reliably atomic, and which aren't?::A 32-bit store is extremely likely atomic; smaller stores and complex instructions like "increment memory location" are generally not guaranteed atomic (though atomic variants exist on many CPUs).

What association does Go actually maintain between a `sync.Mutex` and the data it protects?::None — the association exists purely in the programmer's head; Go enforces nothing.

What is the key risk of hiding a lock inside a shared data structure's own methods (encapsulated locking)?::Risk of lock-ordering cycles/deadlock if two such self-locking structures call into each other; also needless overhead if a caller knows an instance is never actually shared.

Define "coordination" as distinct from mutual exclusion, per the lecture.::Cases where threads intentionally need to interact and wait for each other (e.g. producer/consumer, waiting for a set of workers to finish) rather than just avoiding interference on shared data.

Define "deadlock," per the lecture's lock-ordering example.::Thread 1 holds lock A and wants lock B; thread 2 holds lock B and wants lock A; neither can proceed, and the program silently hangs.

What are the three real engineering challenges the lecture names for the web crawler case study?::Avoiding infinite loops on cyclic page graphs, fetching many pages in parallel for throughput, and detecting when the crawl is actually finished.

Why does the serial crawler's shared `fetched` map not need explicit pointer syntax to be shared across recursive calls?::A Go `map` variable is, under the hood, already a pointer to heap data; the language special-cases maps so no explicit `*`/`&` is needed.

What happens if you just add `go` in front of the serial crawler's recursive call, with no other changes?::It's broken — the outer function returns immediately after launching the goroutines, without waiting for them, so (especially if called from main) the program can exit before any of them do real work.

In the mutex-based crawler, what exact two operations must be made atomic with a lock, and why?::Checking whether a URL is already in the `fetched` map, and marking it fetched — without a lock, two goroutines can both see "not fetched" and both proceed to fetch the same URL.

What is the closure-over-loop-variable bug, per the lecture?::A goroutine that closes over a `for` loop's iteration variable directly (rather than receiving it as a function parameter) sees whatever value that variable holds when the goroutine actually runs — typically the loop's final value — not the value current when the goroutine was launched.

What is the standard fix for the closure-over-loop-variable bug used in the lecture's code?::Pass the loop variable as an explicit argument to the goroutine's function literal, forcing Go to copy its current value into a fresh variable at launch time.

Why doesn't string immutability prevent the closure-over-loop-variable bug?::The string itself isn't mutated — the *variable* that points to it is reassigned on each loop iteration, and it's the variable's changing binding a careless closure would observe.

Why does the Go compiler allocate a closure's captured variable on the heap instead of the stack?::So the variable can keep existing and be shared between the inner (closure) and outer function even after the outer function returns; the garbage collector frees it once no function still references it.

What do `wg.Add(1)`, `wg.Done()`, and `wg.Wait()` do, per the lecture's WaitGroup usage?::Add(1) increments an internal counter once per goroutine launched; Done() decrements it; Wait() blocks until the counter reaches zero.

Why does the lecture's crawler code use `defer wg.Done()` instead of a plain `wg.Done()` call?::So Done() is guaranteed to run no matter why/how the goroutine's function returns (including an early return on error), preventing the caller's Wait() from blocking forever.

What does the lecture say happens when you remove the lock from the mutex-based crawler and run it repeatedly on the small test graph?::It appears to work correctly every time, with no visible duplicate fetch — but the code is still wrong; the racy window is just too small relative to total execution to reliably trigger on a small test case.

How do you invoke Go's built-in race detector, per the lecture?::Pass the `-race` flag (e.g. `go run -race` / `go test -race`).

What exactly does the race detector report when it finds a race, per the lecture?::That a memory location was read with no intervening lock/unlock after a previous write, including the exact line numbers of both the read and the write.

How does the race detector work internally, per the lecture's description?::It allocates "shadow memory" tracking which threads recently read/wrote every memory location, plus tracking of lock acquire/release and other synchronization events, and flags a write followed by an unsynchronized read (or write).

What is the key limitation of the race detector regarding code coverage?::It only observes what actually executed during a given run — it does no static analysis, so code paths that weren't exercised are invisible to it.

Can the race detector report a "race" that never actually caused a wrong answer on that run?::Yes — it only needs to see an unsynchronized write-then-read pair; it doesn't need to observe the two accesses happening at the literal same instant.

What defect does the mutex-based crawler have regarding the number of threads it can create?::It has no bound — it could in principle spawn an unboundedly large number of goroutines (one per discovered URL), which is fine at small scale but unsafe at large scale.

What is the suggested fix for the mutex-based crawler's unbounded-goroutine-count defect?::Pre-create a fixed-size pool of worker goroutines that iteratively pull the next URL to crawl from a shared queue, instead of spawning one new goroutine per discovered URL.

What is structurally different about the channel-based crawler compared to the mutex-based one?::No shared memory and no locks at all — a single master goroutine privately owns the `fetched` map; workers never touch it, and only report results back to the master over one shared channel.

How does the channel-based crawler's master know when the crawl is complete?::It tracks a counter `n` of outstanding (launched but not yet reported) workers, incrementing on each new worker launched and decrementing on each channel read; when `n` reaches zero, the crawl is done.

Why does the channel-based crawler need a separate "seeding" goroutine before master's loop starts?::Because master's loop immediately tries to receive from the channel; without something already sent into it first, that receive would block forever.

Are concurrent sends/receives on the same Go channel from different goroutines a race, per the lecture?::No — a channel's internal implementation holds its own mutex that send/receive operations acquire automatically, so concurrent use of one channel is safe by construction.

## Lecture 4 — Primary-Backup Replication
#flashcards/mit-6824/lecture4

What is a "fail-stop" failure, per the lecture's definition?::A failure in which the computer simply stops executing entirely, rather than continuing to run and computing or returning incorrect results.

What two broad categories of failure does fault-tolerant replication explicitly NOT protect against?::Bugs in the replicated software (or in the replication scheme itself), and hardware defects that cause incorrect computation rather than a clean halt.

What is the "state transfer" replication strategy?::The primary periodically sends the backup a full copy of its entire state (e.g., the contents of memory), and the backup just stores the latest snapshot.

What is the "replicated state machine" (RSM) replication strategy?::The primary sends the backup only external, non-deterministic inputs/events; since both start from the same state and execute deterministically, seeing the same inputs in the same order keeps them in sync.

Why do people generally prefer replicated state machine schemes over state transfer?::Operations (what RSM transmits) are usually much smaller than the full state (what state transfer transmits) — e.g. a single key/value write versus an entire multi-gigabyte database.

What is unusual about what VMware FT replicates, compared to most other replication schemes (e.g. GFS)?::It replicates at the level of the entire virtual machine — all memory and all machine registers — rather than at the application level (e.g. GFS's chunk table); this lets it support arbitrary unmodified software but is far less efficient.

Why does the VMware FT design, as described in the lecture, not support multi-core virtual machines?::Instruction interleaving across multiple cores is itself non-deterministic, so primary and backup cores could legitimately produce different results even starting from identical state and inputs.

What is the "logging channel" in VMware FT?::The stream of forwarded inputs and other non-deterministic events that the primary's VMM sends to the backup's VMM to keep the backup synchronized.

How does VMware FT handle a non-deterministic instruction (e.g. get time-of-day) to keep primary and backup in sync?::The primary executes the real instruction and sends its result to the backup; the backup does not execute the instruction itself but instead fakes/supplies that same result at the matching point in its execution.

What hardware feature does the backup's VMM rely on to deliver a timer interrupt at exactly the same instruction number as the primary?::A CPU feature that lets the VMM tell the hardware to interrupt execution after a specific number of instructions have executed — standard on modern Intel chips.

What is the "bounce buffer" mechanism in VMware FT?::Incoming network packets are DMA'd into private VMM memory (not guest memory) first, so the VMM can suspend the guest, copy the packet in, and deliver a simulated interrupt at an exact, controlled instruction number on both primary and backup.

State the "output rule" from VMware FT.::The primary may not release any output (e.g., a reply packet) to the outside world until the backup has acknowledged receiving all log records up to and including the one that produced that output.

What specific disaster does the output rule prevent?::A client seeing a reply (e.g., an incremented counter value) that the backup never knew about, so that after a primary crash and failover, the backup processes the same logical event again and produces an impossible duplicate or inconsistent result.

Why must replicated output be logged in the backup's memory rather than the primary's own memory?::Because the primary's memory (including any local output log) disappears the instant the primary crashes — the backup has no way to retrieve it after the fact.

Why are duplicate output packets on failover considered an acceptable, rather than disastrous, outcome in VMware FT?::Because the backup's state is bit-for-bit identical to the primary's, it reproduces the exact same TCP sequence number on any duplicate reply, and the client's TCP stack silently discards it as a retransmission before the application layer ever sees it.

What is "split-brain," in the context of this lecture?::A scenario where a network partition prevents the primary and backup from talking to each other, but each can still reach clients, so both independently conclude the other is dead and both attempt to go live — causing divergent state.

How does VMware FT prevent split-brain?::Both primary and backup must successfully acquire a flag via an external test-and-set service before being allowed to go live; the test-and-set service guarantees only one of them can ever win.

Why must a replica always acquire the test-and-set lock before going live, even when it's confident the other replica is truly dead?::Because it is fundamentally impossible to distinguish "the other computer is dead" from "the network between us is broken" — you only know you've stopped receiving its packets, so the check must be unconditional.

What tension does Robert Morris explicitly acknowledge about the test-and-set server's role in VMware FT?::It is itself a single point of failure for a system explicitly designed to eliminate single points of failure — failover cannot happen if the test-and-set server itself is down.

## Lecture 5 — Go, Threads, and Raft
#flashcards/mit-6824/lecture5

Why does the lecture say concurrency (goroutines) is used in the Raft labs, if not for CPU performance?::For expressivity — some designs (like sending RPCs to all peers in parallel) are naturally and cleanly expressed as separate concurrent threads, independent of multi-core parallelism.

What bug does spawning goroutines in a loop like `go func(){ sendRPC(i) }()` introduce?::The closure captures the shared loop variable `i` by reference, not its value at spawn time — by the time the goroutine runs, `i` may have already changed, producing wrong/duplicate values.

What is the fix for the goroutine-loop closure-capture bug?::Pass the loop variable as an explicit argument to the closure (e.g. `go func(x int){ sendRPC(x) }(i)`), so each goroutine gets its own independent copy.

What happened when 1,000 goroutines incremented an unprotected shared counter in the lecture's demo?::The final count was 947, not 1000 — concurrent, unsynchronized read-modify-write operations clobbered each other's updates.

What do locks actually protect, per the lecture's bank-account example?::Invariants — properties of shared data (like "Alice + Bob always equals a constant total") that must hold whenever no lock is held, not just individual variable accesses.

Why did the bank-account example still show invariant violations even though every individual read/write was lock-protected?::Because the decrement and increment were each individually atomic but not atomic together — a window existed between the two locked regions where another thread could observe the invariant broken.

What is the fix for the bank-account invariant-violation bug?::Widen the critical section to cover the entire logical operation (both the decrement and the increment) inside one lock/unlock pair, so the invariant is never observable in a broken state.

What concurrency primitive is designed specifically to let a thread sleep until a shared-data condition becomes true, without busy-waiting or an arbitrary polling interval?::A condition variable (`sync.Cond` in Go), always associated with a mutex.

Why must you always re-check a condition variable's condition in a `for` loop after `Wait()` returns, rather than assuming it's true?::A wakeup doesn't guarantee the condition is still true — another thread could have changed things again, or the wakeup could be a spurious/irrelevant one from a `Broadcast` meant for a different waiter.

What is the lecture's blanket rule for this course regarding `Signal()` vs. `Broadcast()`?::Always use `Broadcast`, never `Signal` — `Signal` is only a minor efficiency optimization, and `Broadcast` avoids an entire class of subtle correctness bugs.

What is the single biggest misconception about Go channels that the lecture corrects?::That channels behave like queues with internal storage — in fact, unbuffered channels have zero storage and are purely synchronous: a send blocks until a receive is simultaneously ready.

What does the lecture recommend regarding buffered channels in lab code?::Avoid them — they solve very few problems unbuffered channels or other primitives don't already solve, and an arbitrary buffer-capacity number is itself a code smell.

What two patterns does the lecture say channels genuinely are the right tool for?::Producer–consumer handoff (multiple goroutines produce results, one consumer collects them) and WaitGroup-equivalent "wait for N goroutines to finish" patterns.

What does the TA say is their own personal preference between channels and mutexes/condition variables?::They personally avoid channels for the most part and use shared memory with mutexes and condition variables, finding them easier to reason about — reserving channels for cases that clearly fit (producer-consumer, WaitGroup-equivalents).

What caused the deadlock in the lecture's first live Raft bug (Bug 1)?::Each server held its own lock for the entire duration of its outgoing RequestVote RPC call; when two servers simultaneously called each other, neither server's incoming-RPC handler could acquire the lock it needed (held by the other server's still-in-flight outgoing call), producing a circular wait.

What is the fix for the lock-across-RPC deadlock (Bug 1)?::Don't hold the lock across the RPC call — read needed shared state (like the term) under the lock before the call, release the lock, make the call unlocked, and re-lock only afterward if needed to process the reply.

Beyond deadlock risk, what is the second reason the lecture gives for never holding a lock across an RPC call?::The test harness injects unreliable network delays (up to ~50ms); holding a lock across an RPC forces any other operation needing that lock to wait out the entire delay, hurting efficiency even when it doesn't deadlock.

What was the observed symptom of the lecture's second live Raft bug (Bug 2)?::Two servers became leader on the exact same term — a direct violation of Raft's Election Safety property (at most one leader per term).

What was the root cause of the stale-term-leader bug (Bug 2)?::After the Bug 1 fix removed the lock from around the RPC call, a server's term/role could legitimately change (e.g., granting a vote to a higher-term candidate) during the unlocked window between starting an election and tallying its votes — and the buggy code became leader without re-checking whether it was still a candidate on the same term it started with.

What is the fix for the stale-term-leader bug (Bug 2)?::Before transitioning to leader, re-check under the lock that the server is still a candidate AND still on the exact term it started the election for; abort becoming leader if either check fails.

Is checking only the role (still a candidate), without checking the term, sufficient to fix the stale-term-leader bug?::No — a server could have reverted to follower and then started a new election (becoming a candidate again) at a higher term, passing a role-only check while still being the wrong election. Checking the term alone is sufficient, since it pins down the exact election.

What is `DPrintf`, as used in the lecture's live debugging demo?::A toggle-able wrapper around `fmt.Printf`, controlled by a global debug flag, used to instrument code without permanently leaving print statements in or tediously adding/removing them.

What does pressing Ctrl+\\ (SIGQUIT) do to a running Go program, and why is this useful for debugging?::It dumps every goroutine's current stack trace before quitting — instantly revealing exactly where every goroutine (including deadlocked ones) is currently blocked, without needing to guess where to add print statements.

What does adding `-race` to a `go test` invocation do, and what is its key limitation per the lecture?::It enables Go's data-race detector, which reports data races actually observed during that run. It is NOT proof of the absence of races — it can only report races on interleavings that actually occurred during execution.

What practical technique does the lecture recommend for catching flaky, timing-dependent concurrency bugs before submitting a lab?::Run the test suite many times (the TA's own habit is around 1,000 iterations) in parallel across multiple cores, since a single passing run proves little for bugs that depend on exact goroutine scheduling.

## Lecture 6 — Fault Tolerance: Raft (1)
#flashcards/mit-6824/lecture6

What recurring pattern does this lecture identify across MapReduce, GFS, and VMware FT?::Each relies on a single, unreplicated entity (master or test-and-set server) to make the critical failover decision, even though the rest of the system is replicated.

What is split-brain?::A failure mode where two parts of a replicated system each independently believe they are the sole authority and act on that belief, producing conflicting outcomes.

Why is requiring a replicated service's clients to always talk to BOTH servers not a good solution to split-brain?::It makes the system less fault-tolerant than a single unreplicated server, since now both servers must be up and reachable for any progress at all.

Why is letting a client talk to just whichever server it can reach not a safe solution to split-brain?::If the network partitions (not crashes), two different clients could each reach a different, still-alive server and both get granted the lock/resource independently.

What is a quorum / majority in the context Raft uses it?::Strictly more than half of ALL configured servers in the cluster, not just the currently live or reachable ones.

What is the general formula for how many failures a Raft cluster of size N can tolerate?::N = 2F + 1, where F is the number of failures tolerated (e.g., 3 servers tolerate 1 failure, 5 tolerate 2).

Why can a network partition never produce two groups that both have a majority?::Because majority means more than half of the fixed total; if one side has more than half, the other side necessarily has less than half.

What is the majority overlap property, and why does the lecture call it the key to Raft's safety?::Any two majorities of the same server set, chosen at different times, are guaranteed to share at least one server — this is what lets a new leader learn about a previous leader's term and commits.

Which came first historically, Paxos or View-Stamped Replication (VSR), and which is Raft architecturally closer to?::Both were proposed around 1990. Raft is architecturally closer to VSR (invented at MIT), even though Paxos is the more widely known name.

Why does Raft use a designated leader instead of being fully leaderless like original Paxos?::A leader lets the common, failure-free case reach agreement in one round of messages instead of two, roughly doubling throughput, and is conceptually simpler to reason about.

In Raft's software stack, what are the two layers present on every replica?::An application layer (e.g. a key-value server) on top, and the Raft layer underneath it, which maintains the log and term/vote state.

In normal-case Raft operation, how many AppendEntries acknowledgments does the leader wait for before considering an entry committed?::A majority (including itself) — not all replicas, since waiting for all would destroy fault tolerance.

How does a follower learn that an entry is committed, if there's no separate commit message in Raft?::The leader's current commit index is piggybacked onto the next AppendEntries RPC it sends anyway (the next heartbeat or next real request).

What are the four jobs the Raft log performs, per the lecture?::(1) Ordering concurrent client operations, (2) holding tentative/uncommitted entries on followers, (3) acting as a retransmission buffer on the leader, (4) enabling crash recovery via replay.

After a Raft server crashes and restarts, does it initially know how much of its own log was committed?::No — it may have many uncommitted entries and zero known-committed ones; this is only re-established once a new leader forces log agreement via AppendEntries.

What does base Raft, as taught in this lecture, lack regarding a follower that executes commands more slowly than the leader commits them?::A flow-control mechanism — a slow follower's unexecuted backlog can grow unboundedly, eventually exhausting memory, with no built-in way for the leader to detect and throttle this.

What does Start() return to the application layer, and what does it NOT guarantee?::It returns immediately with the log index the command would occupy if committed (plus the current term) — it does NOT guarantee the command will actually be committed.

How does the application layer learn that a command passed to Start() has been committed?::Via an ApplyMsg delivered on the apply channel, a Go channel the Raft layer writes to and the application layer reads from.

Why must the key-value layer wait for the apply channel notification before replying to a client, even after Start() has already returned?::Because Start() returning only means the entry was appended to the leader's own log — the leader could still crash before achieving majority replication, so the command might never actually commit.

What triggers a Raft server to start a new election?::Its election timer expires without having heard any message (e.g., a heartbeat) from the current leader during that period.

What three things does a server do when it starts an election?::It increments its term, votes for itself, and sends RequestVote RPCs to all other servers.

What guarantees at most one leader can be elected per term in Raft?::Each server casts at most one vote per term, on a first-come-first-served basis — since votes are exclusive and a majority is required to win, two candidates can never both collect a majority in the same term.

What are the two distinct ways a Raft election can fail to produce a leader?::(1) Not enough live/reachable servers to ever assemble a majority, or (2) a split vote, where multiple simultaneous candidates each get some votes but none gets a majority.

Why does Raft use RANDOMIZED election timeouts instead of a fixed value?::Randomization desynchronizes servers' timers so that, usually, one candidate's timer fires meaningfully before any other's, giving it time to finish a full round of voting before a split vote can occur.

What happens if a server reuses the same election timeout value every time instead of drawing a fresh random one?::It risks permanently colliding with another server that happens to draw the same value, causing repeated split votes indefinitely.

What is the lower-bound consideration for setting the minimum election timeout?::It must be noticeably larger (a couple of multiples) than the heartbeat interval, so an occasionally dropped heartbeat packet doesn't falsely trigger an election.

What is the key consideration for setting the maximum election timeout?::The gap between the two smallest random timeout draws across servers must reliably exceed one full RPC round-trip time, while also keeping real-world failover latency acceptably low.

Why can't an old leader stranded in a minority partition fool a client into thinking it executed a request?::It can never assemble a majority of AppendEntries acknowledgments from only a minority of servers, so it can never commit the entry or reply to the client.

What network pathology does the lecture acknowledge as a genuine, unresolved gap in base Raft?::A leader whose outgoing network works (heartbeats go out, suppressing elections) but whose incoming network is broken (can't hear client requests or votes) can leave the system stuck with no progress, until an additional two-way-heartbeat-acknowledgment mechanism is added.

Is Raft Byzantine fault tolerant?::No — base Raft assumes only crash failures, not malicious or lying servers; Byzantine fault tolerance requires separate extensions.

## Lecture 7 — Fault Tolerance: Raft (2) #flashcards/mit-6824/lecture7

What two fields does every AppendEntries RPC carry to let a follower check log consistency?::prevLogIndex and prevLogTerm — identifying the slot immediately before the new entries and the term it should hold.

What does a follower do if its own entry at prevLogIndex doesn't match the prevLogTerm the leader sent?::It rejects the AppendEntries RPC (sends a negative reply) rather than accepting it.

What does the leader do, under the basic backup scheme, every time a follower rejects an AppendEntries RPC?::It decrements that follower's nextIndex by one and retries with an earlier prevLogIndex/prevLogTerm pair.

Once the leader finds the point where a follower's log agrees with its own, what does it send?::The complete remainder of its own log from that point forward — overwriting the follower's divergent suffix in one shot, not one entry at a time.

Why is it always safe to erase a log entry that exists on only a minority of servers?::It could never have been committed (commit requires majority ack), so it was never executed or replied-to — the client will simply resend its request after a timeout.

What is the "longest log wins" election rule, and why does Raft reject it?::A straw-man rule letting whichever server has the longest log become leader; rejected because a server with a long but entirely uncommitted, un-replicated log could force already-committed entries on other servers to be overwritten.

What is Raft's actual election restriction, per Section 5.4.1 of the paper?::A voter only grants its vote if the candidate's last log entry has a higher term than its own, OR (if terms are equal) the candidate's log is at least as long as its own.

Why does the Section 5.4.1 election restriction guarantee a winning candidate holds every previously committed entry?::Any committed entry sits on some majority; any two majorities overlap; so any candidate's winning majority must include a voter holding that entry, and that voter would only vote for a candidate at least as up to date as itself.

What is the "Figure 8" danger in Raft?::An entry from an older term can become replicated on a majority through a chain of leader crashes without any leader ever directly confirming it committed via its own current-term majority ack — making it unsafe to treat as committed on replication count alone.

What is Raft's rule for safely committing entries from a leader's own current term vs. older terms?::A leader may only directly count majority replication toward "committed" for entries from its OWN current term; older-term entries are only committed indirectly, once a current-term entry is confirmed on a majority.

What three extra fields does the fast-backup optimization add to an AppendEntries reply?::XTerm (term of the conflicting entry, or -1 if none), XIndex (first entry the follower has for XTerm), and XLen (length of the follower's log).

In the fast-backup scheme, what does the leader do if it has no entries at all for the follower's XTerm?::It jumps nextIndex back to XIndex — the first entry of that term on the follower — skipping the whole run in one step.

Why must the Raft log itself be persisted to disk?::Figure 2 does not require the application's own state to be persisted — the log is the only record from which application state can be reconstructed after a restart.

Why must votedFor be persisted?::To prevent a server from voting for two different candidates in the same term after a crash-and-restart that would otherwise forget its earlier vote — which could let two servers both win a majority in the same term.

Why must currentTerm be persisted?::To prevent surviving servers from forgetting which terms have already been used and accidentally reusing an old term number after a crash, reopening the double-leader-per-term risk.

Which four pieces of Raft state are volatile (safe to lose on crash) and why?::commitIndex, lastApplied, nextIndex[], and matchIndex[] — all are reconstructible after restart via the log plus a round of communication with other servers (majority-overlap reasoning).

Why is fsync, not plain write(), the real durability bottleneck in a naive Raft implementation?::write() only buffers data in the OS; fsync is what guarantees it's actually on stable media, and costs roughly 10ms on a mechanical disk — capping naive throughput at about 100 ops/sec.

What motivates log compaction / snapshotting in Raft?::Avoiding the need to replay a potentially huge, slow-growing log from scratch after every crash/restart — application state is typically far smaller than the log needed to produce it.

What does a Raft snapshot consist of, and who produces it?::A serialized copy of the application's current state, labeled with the log index it corresponds to — produced by the application layer, not by Raft itself (Raft doesn't understand the contents).

Why does Raft need the InstallSnapshot RPC in addition to AppendEntries?::Because a leader may have discarded log entries (via snapshotting) that a far-behind follower still needs; AppendEntries can only send entries the leader still has, so InstallSnapshot transfers the snapshot itself.

What is the definition of a linearizable execution history?::A history is linearizable if there exists a total order of its operations that respects real-time order for non-overlapping operations, and where every read returns the value of the most recent preceding write in that order.

What makes a history NOT linearizable?::No valid total order can be constructed satisfying both the real-time-order constraint and the reads-see-latest-write constraint — i.e., the ordering constraints form a cycle.

What is linearizability roughly equivalent to, in the consistency-model literature?::Strong consistency — the behavior of a single, never-crashing server executing client requests one at a time.

## Lecture 9 — More Replication, CRAQ
#flashcards/mit-6824/lecture9

Why is read-modify-write via plain ZooKeeper `Get`+`Put` not atomic?::Two concurrent clients can both read the same old value before either writes, so one client's increment is silently lost — neither write carries information about what the other assumed.

How does the ZooKeeper "mini-transaction" pattern fix the lost-update problem?::It reads the value AND its version via GetData, then does a conditional SetData that only succeeds if the version is still unchanged; a failed attempt retries, and only one concurrent writer can win per version.

What is a ZooKeeper "mini-transaction," and how does it differ from a real database transaction?::An atomic read-modify-write of a single piece of data via conditional writes — unlike a real transaction, it cannot span arbitrary multiple keys/operations.

What is the "herd effect" in the non-scalable ZooKeeper lock?::Every waiting client watches the same lock file, so releasing it notifies and triggers a retry from all waiters simultaneously, most of which fail and re-wait — O(n²) total work to drain n waiters.

What is the key design trick that makes the scalable ZooKeeper lock O(1) per acquire/release?::Each waiting client creates a sequential, ephemeral file and watches only the ONE file with the next-lower sequence number — not a shared lock file — so a release only ever notifies exactly one waiter.

Why must a waiting client in the scalable ZooKeeper lock re-list the directory after a watch fires, instead of re-waiting on the same file?::Because its predecessor might have died (ephemeral file auto-deleted) rather than released normally, meaning the next-lowest file to wait on could now be a different, earlier one.

Why don't ZooKeeper-style locks provide the same atomicity guarantee as a threading mutex?::A distributed lock holder can crash (or lose connectivity) partway through updating whatever the lock protects, leaving it in a garbage intermediate state — ZooKeeper just reassigns the lock, it doesn't guarantee the protected data was left consistent.

What is the "ready file" trick for making lock-protected updates crash-recoverable?::Delete a sentinel "ready" file first, perform all updates, then recreate the sentinel last — anyone who finds the sentinel missing knows a crash interrupted an update and can detect/recover from it.

In chain replication, where do writes go, and where do reads go?::Writes always go to the head and propagate node-by-node to the tail; reads always go to the tail, which answers from its own current state.

What is chain replication's core commit rule?::A write is committed only once it reaches and is applied by the tail — and reaching the tail requires having already passed through and been applied by every single node in the chain.

Why is chain replication's failure-recovery reasoning simpler than Raft's?::Because a write is either known to literally every node (if committed) or known to none beyond where it stopped (if not), avoiding the complex partially-divergent-log scenarios possible in Raft.

What must happen when chain replication's head fails?::The next node simply becomes the new head; any write that reached the old head but wasn't yet forwarded is safely droppable, since it was never acknowledged to the client.

What must happen when chain replication's tail fails?::The previous node becomes the new tail; no data is lost, since everything the old tail knew, its immediate predecessor already knew too (writes reach the tail only via that predecessor).

What must happen when a chain replication middle node fails?::It is dropped from the chain, linking its predecessor directly to its successor; the predecessor may need to resend its own recent writes to bring the new successor up to date.

Why does chain replication require duplicate-request suppression even in normal operation?::A write can become "retroactively committed" when the tail crashes holding writes its predecessor already has — the client, having received no ack, may resend a now-already-committed write.

What two structural advantages does chain replication have over Raft under high write load?::(1) The head forwards each write only once (to one successor) instead of to every replica like a Raft leader; (2) read load (at the tail) and write load (at the head) are split across two machines instead of concentrated on one leader.

What is chain replication's key weakness compared to Raft/majority replication?::A single transiently slow node anywhere in the chain delays every write passing through it, since every write must traverse every node — unlike Raft, which only waits for a majority and tolerates one slow follower.

Why is chain replication NOT by itself safe against network partitions?::If the network partitions a head from its successor, each may independently conclude the other died and try to take over, producing two independently diverging copies of the data (split-brain).

What is the role of the external "configuration manager" in a real chain-replication deployment?::It is the single, non-disagreeing authority (itself backed by Raft/Paxos/ZooKeeper) that decides current chain membership; chain members must always defer to it rather than making their own liveness judgments.

What recurring two-layer architecture does the lecture describe for large-scale replicated storage?::One small, majority-replicated configuration manager deciding membership and data sharding, plus many independently-operating chains (or other replication groups) underneath it that don't need their own partition-safety logic.

What unresolved network pathology does the lecture flag for the configuration-manager scheme?::Two chain-adjacent nodes might each be reachable from the configuration manager but unable to reach each other (a "gray failure"), which the basic scheme as described does not detect or handle.

What does CRAQ stand for, and what problem does it solve?::Chain Replication with Apportioned Queries — it lets any node in a chain-replicated system serve reads, not just the tail, while preserving full linearizability.

In CRAQ, what does it mean for a stored object version to be "dirty"?::It has been applied locally (received via normal write propagation) but this node does not yet know whether it has reached the tail and been committed.

In CRAQ, what does it mean for a stored object version to be "clean"?::It is known to have been fully committed — the tail has already applied it and an acknowledgment has propagated back to this node.

How does a CRAQ node answer a read when its latest version of the object is CLEAN?::It answers immediately and locally with that value — no extra round trip is needed, since "clean" guarantees no fresher value can exist yet.

How does a CRAQ node answer a read when its latest version of the object is DIRTY?::It asks the tail for the latest COMMITTED version number (not the data itself), then serves that specific version from its own already-held local history.

Why does CRAQ's slow-path "ask the tail" round trip stay cheap even under load?::It only requests a small version number, not the object's data, and the tail can answer from in-memory bookkeeping rather than performing a full data read.

Why does CRAQ work best specifically for read-mostly workloads?::The "dirty window" for any object is only open briefly after a write, so with infrequent writes almost every read lands on the fast clean path; frequent writes keep objects dirty more often, forcing more reads onto the slow path.

## Lecture 10 — Cloud Replicated DB, Aurora
#flashcards/mit-6824/lecture10

What was the main storage limitation of early EC2 instances for database workloads?::Storage was locally attached disk tied to whatever physical hardware the instance ran on; if that hardware crashed, the data on its disk was lost.

What is EBS (Elastic Block Store), and how is it implemented under the hood?::A service that looks to an EC2 instance like an ordinary hard drive, but is actually implemented as a chain-replicated pair of storage servers, each with its own attached disk.

Why was EBS not fault-tolerant against an entire data center outage?::For performance reasons, Amazon always placed both replicas of an EBS volume in the same availability zone, so EBS survives a single-server crash but has no story for an entire AZ going down.

What is an availability zone, in Amazon's terminology?::A particular physical data center; typically 2-3 nearby availability zones are connected by redundant high-speed networks.

What made the RDS / "Figure 2" mirrored-MySQL setup slow, per the lecture?::Every write had to be sent as a full data page (8KB+) across the network to a mirroring server in a second availability zone, which then wrote it to its own pair of EBS replicas — four total replicas, with large page-sized data crossing a slow inter-AZ link.

What are the two main design changes that give Aurora its ~35x throughput improvement over mirrored MySQL?::(1) Shipping only small log records over the network instead of full data pages, and (2) requiring acknowledgment from only a quorum (4 of 6) of storage replicas instead of waiting for all of them.

Why does a write-ahead log (WAL) need to be written before the actual data pages are modified on disk, in a conventional transactional database?::So that, after a crash, recovery software can reconstruct exactly what happened (or didn't happen) to each transaction, without ever exposing a partially completed transaction's changes.

Why do serious databases store the OLD value as well as the new value in each log record?::To allow the database to write an updated page to disk before a transaction commits (for cache management or long-running transactions), while retaining the ability to undo the change using the old value if the transaction never actually commits.

What is the classic quorum-system correctness requirement relating read quorum size R, write quorum size W, and total replicas N?::R + W > N, which guarantees any read quorum must overlap any write quorum in at least one server.

Why can't a quorum-system reader simply use majority voting among its read quorum's responses to determine the correct value?::Because the overlap guarantee only ensures the read quorum shares at least one server with the write quorum — it's possible for only one of several returned values to be correct, regardless of how many servers report other (stale) values.

What mechanism does a quorum-system reader actually use to pick the correct value?::Version numbers — every write is tagged with a strictly increasing version number, and the reader selects the value with the highest version number among its read quorum's responses.

What quorum sizes (N, W, R) does Aurora use, and what two fault-tolerance goals do they satisfy?::N=6, W=4, R=3 — W=4 tolerates one dead availability zone for writes; R=3 tolerates one dead availability zone plus one additional dead server for reads.

What does an Aurora storage server actually store for a page that has been recently modified by incoming log records?::An old snapshot of the page plus the list of pending log records affecting it; the log records are applied to produce an up-to-date page only when someone actually requests to read that page.

Why does Aurora's database server normally NOT need to perform a quorum read for an ordinary page access?::It separately tracks, for each storage server, the highest contiguous log entry that server has acknowledged, so it already knows which servers are fully up to date and can read directly from just one of them.

When DOES Aurora's database server need to perform quorum reads?::During database-server crash recovery, when a new database server instance has no prior bookkeeping about which storage servers are caught up and must discover the state of the log via quorum reads.

How does a recovering Aurora database server determine the safe log cutoff point after a crash?::It finds the first missing log-entry number — the lowest entry number not present across a read quorum — and instructs all storage servers to discard every log entry from that point onward.

Why is it guaranteed that this log-truncation procedure never discards a committed transaction's data?::A transaction can only commit after ALL of its log records reached a write quorum, and any write quorum is guaranteed to overlap any later read quorum used to find the cutoff point.

What does Aurora do with log entries that survive below the recovery cutoff but belong to a transaction with no commit record?::It detects the missing commit record and issues undo operations, using the old values recorded in those log entries, to roll back the transaction's partial changes.

What is a Protection Group (PG) in Aurora, and roughly how large is one?::A shard of a database's data, roughly 10 gigabytes, replicated across its own set of 6 storage servers, used to scale storage beyond what fits on a single machine's replicas.

How does Aurora decide which Protection Group(s) a given log record is sent to?::The database server inspects which data the log record modifies, determines which Protection Group(s) store that data, and sends the record only to the storage servers of the relevant PG(s).

Why does Aurora's parallel re-replication strategy recover from a storage-server crash so much faster than copying all its data through one machine pair?::A crashed storage server's data is actually many independent segments (one per Protection Group it hosted); each segment can be copied from a different surviving replica to a different replacement server, so all the copies run in parallel across disjoint machine pairs, scaling total time down by roughly the number of parallel transfers.

Why can Aurora support only one writer (the main database server) but up to 15 read-only replica databases?::Log entries must be sequentially numbered, which is trivial to coordinate with a single writer and extremely difficult with multiple uncoordinated writers; reads, by contrast, don't require any such ordering coordination.

How do Aurora's read-only replica databases stay reasonably up to date?::The main database server streams a copy of its log to each read-only replica, which applies the log entries to update its own cached pages, introducing a small lag behind the main database.

Why must read-only replicas avoid applying uncommitted transactions' log entries to their caches?::Because an uncommitted transaction might still be rolled back; applying its changes early could expose readers to data that is later undone.

What problem do Aurora's "mini-transactions" and the VDL/VCL (Volume Durable LSN / Volume Complete LSN) machinery solve?::They let the database server mark a bounded sequence of log entries that must be revealed to readers atomically — either entirely before or entirely after the sequence — preventing a reader from observing a structure like a B-tree in a corrupted, mid-rebalance state.

## Lecture 8 — Zookeeper
#flashcards/mit-6824/lecture8

What is the client-centric definition of a linearizable history?::A total order of all operations exists that respects real time (an operation finishing before another starts must come first) and in which every read returns the value of the most recently preceding write.

What proof technique shows a history is NOT linearizable?::Finding a cycle in the "this operation must precede that operation" precedence graph built from the history's real-time and value constraints.

In the lecture's worked example, why is a history with read(X)->2 followed by read(X)->1 not automatically non-linearizable?::If the two writes of 1 and 2 were concurrent, the system had genuine freedom to execute write(2) before write(1), so two later, non-overlapping reads can legitimately see 2 then 1 without any contradiction.

What general rule does the lecture state about linearizable systems and stale data?::A linearizable system can never return stale data — reads must return only the result of the most recently completed write, never an older value.

Under the lecture's reasoning about client retransmissions, over what real-time interval should linearizability be evaluated for a request that had to be resent?::From the very first transmission of the request to the final time the application actually received a response — not just from the retransmission itself.

Why is "strong consistency" treated as a fuzzier term than linearizability in the lecture?::Linearizability has one precise, universally agreed-upon definition, while "strong consistency" lacks a single standard definition, though it's usually used to mean something close to linearizability.

Why does the lecture look at ZooKeeper instead of just continuing with Raft?::Because Raft is only a library you must link into your own application, whereas ZooKeeper raises the question of whether a standalone, general-purpose coordination service usable off the shelf is possible.

What replication protocol does ZooKeeper run on top of, per the lecture?::Zab (ZooKeeper Atomic Broadcast), which the lecture treats as almost identical to Raft for purposes of this discussion.

In the naive "everything through the leader" design, what happens to system throughput as more replica servers are added?::Throughput decreases — it's roughly inversely proportional to the number of servers, since the leader has to forward every request to every additional replica with no corresponding reduction in its own workload.

Why doesn't exploiting commutativity (e.g., unrelated puts on different keys) help performance in this basic leader-based design?::Every request, regardless of which key it touches, still has to pass through the single leader bottleneck, which still has to forward it to every replica.

Why can't a replica safely answer a direct client read request in a linearizable system, per the lecture's three reasons?::It might not have been in the majority the leader waited for; it might have the log entry but not yet know it's committed; or it might be silently partitioned from the leader with no way to know it.

How does ZooKeeper achieve read performance that scales with the number of replicas, per the lecture?::By explicitly NOT providing linearizable reads — it redefines its own consistency contract so that stale reads are allowed, rather than trying to cheaply provide full linearizability.

What are ZooKeeper's two stated consistency guarantees (Section 2.3 of the paper)?::(1) Writes are linearizable — one global order respecting real time; (2) FIFO client order — each client's own operations execute in the order that client issued them.

What does FIFO client order guarantee specifically about a single client's successive reads?::They must observe the replica's log state at monotonically non-decreasing points — a client's later read is never allowed to see an older log position than an earlier read.

What does FIFO client order guarantee about a client's write followed by its own later read?::The read is not allowed to miss that client's own prior write; the replica must stall the read if necessary until it has caught up to that client's last write.

Does a client's FIFO ordering guarantee survive switching to a different replica after a failure?::Yes — if the client switches replicas, the new replica must still respect the monotonic ordering relative to what the client already saw from the old replica.

What is a zxid?::A monotonically increasing ZooKeeper transaction ID attached to every log entry, used to let clients and replicas compare how current any given state or watch registration is.

How does a client use the zxid to enforce FIFO client order across requests to different replicas?::It remembers the highest zxid it has ever seen and includes that value with every subsequent request, telling whichever replica it asks to never answer with anything older than that point.

What is ZooKeeper's sync() operation, and why is it needed?::A write-like operation injected into the replicated log (without modifying data) that lets a client force a subsequent read to observe fresh data, at the cost of a full round trip through the leader.

In the "ready file" configuration-management example, what order does the master write things in, and why does that order matter?::Delete the ready file, write all the configuration files, then recreate the ready file — FIFO client order guarantees this exact order is applied everywhere, so a worker that observes ready exists can trust the config files were fully written.

What specific failure can occur in the ready-file pattern even though FIFO client order holds, per the lecture?::The master can start a SECOND update (deleting ready again) after a worker's exists(ready) check succeeds but before the worker finishes reading all the configuration files, producing a damaged mix of old and new files.

What ZooKeeper mechanism fixes the ready-file pattern's mid-read-update failure?::A watch registered on the ready file — the replica guarantees the delete notification is delivered to the client before any read result reflecting a log position after that delete.

What does a replica's watch table track?::For each watched znode, which clients asked to be notified and at which zxid the watch was established, so notifications can be delivered at the correct point in each client's response stream.

What happens to a client's watches if the replica it was talking to crashes?::The new replica does not inherit the watch table, but the client receives a notification that its replica connection was lost, signaling it must re-establish all its watches from scratch.

What is the key technique behind the classic ZooKeeper distributed-lock recipe (sequential + ephemeral znodes)?::Each client creates its own sequential ephemeral znode as a "ticket"; the client holding the lowest-numbered ticket holds the lock, and every other waiter watches only its immediate predecessor (not the whole directory) to avoid a thundering-herd effect on every release.

Why does the EPHEMERAL flag matter for the ZooKeeper lock recipe's fault tolerance?::It guarantees the lock-ticket znode is automatically deleted if the holding client's session dies, so a crashed lock holder doesn't block everyone else forever.

## Lecture 11 — Cache Consistency: Frangipani
#flashcards/mit-6824/lecture11

What does Petal actually know about files, directories, or file systems?::Nothing — to a first approximation it is a pure block-storage service, addressed only by block number, with no file-system logic at all.

What is the single overriding invariant that drives Frangipani's cache coherence protocol?::No workstation is allowed to hold cached data unless it also holds the lock associated with that data.

What must a workstation do, in order, before it can cache any data?::First acquire the lock on the data from the lock server, and only afterward read the data from Petal into its cache.

What must a workstation do, in order, before it releases a lock on dirty (modified) cached data?::First write the modified data back to Petal, and only afterward release the lock back to the lock server.

What are the four message types in Frangipani's cache coherence protocol?::Request (workstation to lock server, asking for a lock), Grant (lock server to workstation, giving it), Revoke (lock server to current holder, asking for it back), and Release (workstation to lock server, giving it up).

What is the difference between a "busy" and an "idle" lock in Frangipani?::Busy means the workstation is actively using the lock inside a system call right now; idle means the system call finished but the workstation kept the lock anyway for possible future reuse.

Why do workstations keep idle locks instead of immediately releasing them?::Because a recently used file is very likely to be reused again soon by the same workstation, so retaining the lock avoids an unnecessary later round trip to the lock server.

What happens when a workstation receives a Revoke for a lock that is currently busy (mid-operation)?::It does not give up the lock yet — it finishes its current system call first, transitions the lock to idle, and only then processes the revoke.

How does Frangipani achieve atomicity for multi-step operations like rename or delete?::By acquiring every lock the operation needs, for every piece of data it will read or write, before starting, and not releasing any of them until the entire operation (including all writes to Petal) is complete.

Why is Frangipani's atomicity mechanism described as using locks for "almost opposite purposes" compared to coherence?::Coherence uses locks to make writes visible to readers as soon as possible (write-then-release); atomicity uses locks to hide writes from everyone else until an entire multi-step operation is completely finished (hold-until-done).

What crash-recovery technique does Frangipani use, and what analogous system from an earlier lecture also used it?::Write-ahead logging — the same technique Aurora (Lecture 10) uses, where intent is durably recorded before any of the actual data writes occur.

What two things are unusual about how Frangipani implements write-ahead logging, compared to most transaction systems?::(1) Each workstation keeps its own separate log, rather than one shared system-wide log; (2) each workstation's log is stored in shared Petal storage, not on that workstation's local disk.

Why does Frangipani store each workstation's write-ahead log in Petal rather than on local disk?::So that if the workstation crashes, a different, live workstation can still read its log from shared storage and replay it to complete or discard its unfinished work.

What does a Frangipani log entry actually contain, and what does it deliberately NOT contain?::It contains, for each modified piece of metadata, a block number, a version number, and the new data to write; it does not contain actual file content/user data, only metadata (inodes, directory entries, allocation bitmaps).

What is a log sequence number used for in Frangipani?::A strictly increasing number per log entry that lets a reader detect exactly where a workstation's log actually ends, by scanning until the sequence stops increasing.

Why must a workstation write its complete log entry to Petal before performing any of the operation's actual data writes?::So that if a crash happens partway through, a complete description of the intended operation is already durably available, guaranteeing recovery can finish the operation correctly (or determine nothing needs to be redone) rather than seeing a partial, undescribed state.

What triggers Frangipani's crash detection and recovery process?::Frangipani locks use leases; if the lock server sends a Revoke and receives no Release within the lease period, it concludes the workstation has crashed and asks a different, live workstation to replay its log.

Why can't a crashed workstation's log simply be replayed blindly, without checking anything?::Because by the time recovery runs, other workstations may have already modified the very same data the crashed workstation's log entry describes, so blindly replaying a stale entry could incorrectly undo newer, valid work.

How does Frangipani prevent a stale log entry from being incorrectly replayed during recovery?::Every piece of metadata in Petal carries a version number, and every log entry records the version its write would establish; recovery only replays a log entry's write if its version number is strictly greater than the version currently stored in Petal for that block.

In the lecture's worked example, why does workstation 3's recovery correctly skip workstation 1's stale "delete file F" log entry?::Because workstation 2 had already acquired the lock, created a new file also named F, and written the directory back to Petal at a higher version number than the one recorded in workstation 1's stale log entry.

Why can a recovery workstation safely read and write Petal blocks without acquiring any locks at all?::Because for any block a crashed workstation's log entry touches, either the lock was never released (so nobody else could have modified it) or it was released only after a write-before-release flush (so the version-number check alone correctly detects staleness) — both cases make lock-free replay safe, which also matters because a total power failure could have destroyed all lock-server state anyway.

Why does the lecture conclude that Frangipani had little lasting influence on later storage-system design, despite its good engineering?::Because its target environment — small trusted workgroups sharing files from individual workstations — was overtaken by database-style systems for small transactional data and GFS-style big-file systems for huge sequential data, neither of which benefits much from Frangipani's fine-grained local caching.

## Lecture 12 — Distributed Transactions
#flashcards/mit-6824/lecture12

What is the lecture's core reason distributed transactions come up at all?::Large systems shard their data across many servers for scale, but some logical operations (e.g. a bank transfer) need to read/write data that lives on more than one shard.

What does the "A" in ACID mean, per this lecture?::Atomic — a transaction with multiple writes either does all of them or none of them, despite a failure landing at an awkward moment mid-transaction.

What does the "C" in ACID mean, and does this lecture cover it?::Consistent — the database enforcing application-declared invariants; the lecture explicitly sets this aside as not its concern.

What does the "I" in ACID mean, and what's the precise technical property most people mean by it?::Isolated — transactions can't see each other's intermediate state; the precise technical meaning is serializable execution.

What does the "D" in ACID mean, and what does it require in practice?::Durable — once a transaction commits, its modifications survive later failures, which in practice requires writing to non-volatile storage like disk.

Define serializability, precisely.::A concurrent execution of a set of transactions is serializable if there exists some serial (one-at-a-time) order of those same transactions that produces the identical result — both final database state and any printed/returned output.

Why is serializability considered a good definition of correctness for programmers?::It lets you write a transaction as if nothing else is running, while still permitting true parallel execution of transactions that touch disjoint data.

What are the two major concurrency-control strategies this lecture names?::Pessimistic (locking) and optimistic (optimistic concurrency control, OCC).

When is pessimistic concurrency control faster than optimistic, and vice versa?::Pessimistic (locking) is faster when conflicts are frequent (OCC would cause many wasted aborts/retries); optimistic is faster when conflicts are rare (it avoids all locking overhead).

What are the two rules of two-phase locking (2PL)?::(1) Acquire a lock before using any record; (2) hold every lock you acquire until after you commit or abort — never release early.

Why are the two phases of 2PL called "growing" and "shrinking"?::The growing phase is acquiring locks one by one; the shrinking phase is releasing them all at once at the very end, never gradually in between.

Why can't a transaction release a lock immediately after it's done using that record, even before committing?::Because another transaction could then read a value that might later be undone if the first transaction aborts — producing a "phantom" value that, per the rules, never really existed in the database.

What is the inherent cost of two-phase locking, and how do real databases cope with it?::Deadlock — e.g. two transactions each holding a lock the other needs next; databases detect it via cycle detection (wait-for graphs) or timeouts, then forcibly abort one transaction and undo its work.

What problem does an atomic commit protocol solve that 2PL does not?::Atomicity against partial failure in a sharded, multi-server transaction — making sure every server involved either does its part of the transaction, or none of them do, even if a crash happens partway through.

What are the two roles in two-phase commit (2PC)?::The transaction coordinator (the single computer running the transaction's logic and making the commit/abort decision) and the participants (servers each holding and executing a different piece of the transaction's data).

What are the two phases of two-phase commit?::The prepare (voting) phase, where the coordinator asks every participant "can you commit?" and collects yes/no votes; and the commit phase, where the coordinator tells everyone the decision and they execute or undo, then acknowledge.

What must a participant durably write to disk, and when, during 2PC?::It must write its new values and the full list of locks it holds, durably to disk, BEFORE replying "yes" to a prepare message — so it can honor that promise even after a crash and reboot.

What must the coordinator durably write to disk, and when, during 2PC?::It must write its final commit/abort decision and the transaction ID to disk BEFORE sending the first commit or abort message to any participant — so it can recover and resend the same decision after a crash.

If a participant crashes before ever sending a "yes" vote, what is it entitled to do on reboot?::Unilaterally abort and forget the transaction — since it never voted yes, the coordinator could not possibly have committed it.

If a coordinator crashes before sending any commit message, what is it entitled to do on recovery?::Treat the transaction as aborted — since no commit message went out, nothing could have committed yet.

What is 2PC's most criticized property, and when exactly does it arise?::Blocking — a participant that has already voted "yes" and is waiting for the coordinator's decision can neither safely commit (some other participant might have voted no) nor safely abort (other participants might already be committing); it must wait indefinitely.

Why can't a participant that voted "yes" and is waiting for a decision safely abort on its own?::Because the coordinator may have already received yes votes from everyone and started telling other participants to commit, so aborting could contradict a commit that's already taken effect elsewhere.

Why can't that same waiting participant safely commit on its own either?::Because some other participant might have voted "no," and this participant just hasn't heard about the resulting abort decision yet.

When can a participant safely forget about a finished transaction?::After it has processed the final commit or abort message and sent its acknowledgement back to the coordinator.

When can the coordinator safely forget about a finished transaction?::After it has received acknowledgements from every single participant.

Why does the lecture say 2PC has "an evil reputation"?::It requires multiple message round trips, mandatory synchronous disk writes at both the participant (before voting yes) and coordinator (before deciding), and holds locks across all of that latency — plus its blocking failure mode can hold locks indefinitely.

Why is 2PC realistically only used within a single trusted administrative domain (e.g. one machine room), not between separate organizations?::Because no organization wants its own database's availability to depend on another organization's server crashing at the wrong time and leaving its own locks blocked indefinitely.

How does this lecture contrast 2PC with Raft in terms of availability?::2PC's participants each do different, necessary work and ALL must complete — any one crash can block everything; Raft's replicas all do the SAME work, so only a MAJORITY needs to respond, which is why Raft achieves high availability and 2PC does not.

What "combined system" does the lecture propose at the end, and what problem does it solve?::Replicate the transaction coordinator AND each participant with Raft (or Paxos), so that 2PC's atomic-commit guarantee is preserved while the single-coordinator-crash and single-participant-crash points of failure are removed — this is the actual design Spanner and CockroachDB use.

Does replicating the coordinator with Raft eliminate 2PC's blocking window, or just reduce how often it's triggered?::Just reduces how often it's triggered — the logical dilemma (a yes-voting participant can't infer the outcome on its own) is unchanged; replication only makes the coordinator far less likely to be unreachable for long.

## Lecture 15 — Big Data: Spark
#flashcards/mit-6824/lecture15

What is Spark, in relation to MapReduce?::A successor/evolutionary step beyond MapReduce that generalizes the map/reduce two-stage model into a full multi-step data flow graph, with native support for iterative applications.

What two limitations of MapReduce does Spark fix, per the lecture's PageRank example?::(1) Supporting multiple distinct processing steps within one job instead of chaining separate jobs by hand; (2) supporting iteration (loops), which MapReduce has nothing built in to express.

What is an RDD?::A Resilient Distributed Dataset — an immutable, distributed collection built only by applying a chain of deterministic transformations to raw input or to another RDD.

What is a lineage graph in Spark?::The DAG recording every transformation used to derive an RDD from its original input — the "recipe" for a computation, not the computation's result.

What is the difference between a transformation and an action in Spark?::A transformation (map, distinct, groupByKey, join, reduceByKey...) lazily extends the lineage graph without computing anything; an action (e.g. collect()) is what actually forces the lineage graph to execute.

What does it mean that Spark transformations are "lazy"?::Calling a transformation just appends a new node to the lineage graph — no data is read or processed until an action is later called.

Why does printing an RDD variable right after sc.textFile(...) not show you the file's contents?::Because that line hasn't actually read the file yet — it only built a lineage-graph node describing "read this file"; the read only happens once an action triggers real execution.

What is a narrow transformation?::A transformation whose output for a given partition depends only on that partition's own input, with no need to communicate with other partitions (e.g. map, filter).

What is a wide transformation?::A transformation that needs records sharing a key that may be spread across many partitions, requiring a shuffle (network data movement) to bring them together (e.g. distinct, groupByKey, join, reduceByKey).

Why does distinct() require a shuffle but map() does not?::Because finding duplicates requires bringing every instance of a given value together across partitions to recognize and collapse them, while map() only ever needs the one record directly in front of it.

What is a shuffle, in Spark's execution model?::The cross-network movement of data (e.g. by hashing each record's key) needed to bring together records with matching keys before a wide transformation can run — directly analogous to MapReduce's own shuffle between map and reduce.

What do cache() and persist() do?::Explicitly mark an RDD's materialized output to be kept (in memory by default, or durably on HDFS with certain persist options) and reused, instead of being recomputed from the lineage graph every time it's needed.

Why is cache()/persist() the single biggest reason Spark beats chained MapReduce jobs on iterative algorithms?::Because reusable data (like PageRank's links) can be computed once and kept in memory across every loop iteration, instead of being re-read from and re-written to GFS/HDFS at every stage the way chained MapReduce jobs must.

What is Spark's baseline fault-tolerance strategy when a worker fails?::Recompute whatever that worker was responsible for, from the lineage graph, on a different worker — rereading from durably-replicated HDFS input where needed — rather than relying on data replication of intermediate results.

Why can a failed worker's lost work often be recomputed in parallel across several other workers?::Because each worker typically owns multiple input partitions, so the lost partitions can be redistributed one-per-surviving-worker and recomputed simultaneously rather than dumped onto a single machine.

Why is recovering from a failure AFTER a wide transformation potentially much more expensive than recovering from one that occurred only among narrow transformations?::Because a wide transformation's intermediate output is normally discarded once consumed, so recovering requires input from every other partition that fed into it — but those partitions' workers have already moved on and discarded exactly that data, potentially forcing recomputation of the entire lineage graph on every worker.

What is Spark's checkpointing mechanism, and what problem does it solve?::Calling persist() with an option to durably save a transformation's output to HDFS; after a failure, Spark can reread the checkpoint directly instead of recomputing the entire lineage graph from the beginning, bounding recovery cost after wide transformations.

Why might cache() alone NOT be a reliable durability guarantee, per the lecture's own acknowledged uncertainty?::Because cached (in-memory) data may be evicted under memory pressure, and even when it isn't, losing it on a single crashed node can still force the same kind of expensive recomputation that persisting to HDFS specifically exists to avoid.

Why must RDDs be immutable and transformations deterministic?::Because Spark's entire recovery strategy depends on being able to safely redo just the lost part of a computation in isolation — which only produces the same result as the original run if nothing besides the record's own data and the transformation logic affects the output.

What historical design-constraint shift does the lecture say explains why distributed shared memory (DSM) systems fell out of favor for large clusters, compared to Spark-style designs?::As clusters grew from a handful of machines to hundreds or thousands, the probability that some worker fails during a long job approached certainty, making an efficient, local failure-recovery strategy the dominant design constraint — one that DSM's mutable, non-deterministic model could not satisfy as well as Spark's deterministic, immutable one.

Why does Spark build the entire lineage graph before executing any of it, rather than executing each transformation as soon as it's declared?::So it can inspect the whole computation graph at once and find optimizations — such as fusing consecutive narrow stages into one pass, or skipping a shuffle that a later wide transformation would otherwise need, if an earlier stage already left the data correctly partitioned.

What is the "driver" in Spark's architecture, and why isn't it replicated?::The machine running the user's control program that builds and triggers the lineage graph; it isn't replicated because any single machine crashing is rare enough to be an acceptable risk, at the cost of having to rerun the whole job if it does crash.

What two kinds of workloads does the lecture say Spark (as described in the RDD paper) is NOT well-suited for?::Transactional/online processing (e.g. bank transfers, live shopping carts) requiring low-latency mutable-state updates; and native stream processing, since the base model assumes all input is already available as a fixed dataset (later addressed by the Spark Streaming variant).

## Lecture 13 — Spanner
#flashcards/mit-6824/lecture13

What are the two "neat ideas" the lecture credits for making Spanner's wide-area transactions practical?::Running two-phase commit over Paxos-replicated participants (so a crashed coordinator can't block everyone), and using synchronized time (TrueTime) to make read-only transactions fast and lock-free.

Why does ordinary two-phase commit get called "widely hated," per the lecture?::Because if the transaction coordinator crashes or becomes unreachable, every transaction it was managing blocks indefinitely with locks held, until that specific machine comes back.

How does Spanner fix two-phase commit's coordinator-blocking problem?::By making the transaction coordinator itself a Paxos-replicated state machine — any surviving replica can take over leadership and find the commit decision already in its replicated log.

Where are read locks maintained in Spanner's read-write transaction protocol?::Only at the Paxos leader of the relevant shard — never on followers, and never on the client.

What real workload skew (per the paper's Table 6) motivated Spanner's separate, highly optimized read-only transaction design?::Billions of read-only transactions versus only millions of read-write transactions.

What is external consistency, as defined in this lecture?::If transaction A finishes committing and transaction B starts afterward in real time, B is required to see every write A made.

Why does "just read the latest value" break serializability for read-only transactions, per the lecture's T1/T2/T3 example?::Because the resulting mix of values (an old value for one record, a new value for another) doesn't match any possible one-at-a-time serial ordering of the transactions involved.

What is snapshot isolation, as used in Spanner's read-only transaction design?::A multi-version storage scheme where every transaction is given a timestamp, and reads return the highest-timestamped version of a record that is still less than or equal to the requesting transaction's timestamp.

Does snapshot isolation alone guarantee external consistency in a distributed system?::No — it guarantees serializability by itself, but external consistency additionally requires synchronized, bounded-uncertainty timestamps (TrueTime) plus the commit-wait rule, because otherwise independently-chosen timestamps have no guaranteed relationship to real time.

What is Spanner's "safe time" mechanism for?::It makes a replica delay answering a read for a given timestamp until it has received log entries (sent by its leader in strictly increasing timestamp order) at least up through that timestamp, preventing a lagging local replica from serving incomplete data.

What happens if a read-only transaction's clock runs too fast (timestamp too large)?::It's simply delayed by the safe-time mechanism until the local replica catches up — correct, but slower; not a correctness bug.

What happens if a read-only transaction's clock runs too slow (timestamp too small)?::It silently misses recently committed writes it was required to see — a genuine violation of external consistency, not just a performance problem.

What does Spanner's TrueTime API return when you ask "what time is it"?::A pair [earliest, latest] — a guaranteed bound on the true time, not a single precise value.

What is epsilon (ε) in the context of TrueTime?::The width of the [earliest, latest] interval — the system's honest uncertainty about the current time, driven by propagation delay, round-trip request/response delay, and local clock drift since the last sync.

What is Spanner's "start rule" for choosing a transaction's timestamp?::A transaction's timestamp must equal the latest half of a TT.now() call — for a read-only transaction, at its start; for a read-write transaction, when its coordinator begins committing.

What is Spanner's "commit-wait rule," and which transactions does it apply to?::Only read-write transactions: after choosing a commit timestamp, the coordinator must delay (repeatedly calling TT.now()) until the current call's earliest value exceeds the chosen timestamp, before actually committing and releasing locks.

Why does commit-wait guarantee a transaction's timestamp is in the past, rather than just making it probable?::Because the loop only exits once the system's own honest lower bound on the current time (earliest) has exceeded the chosen timestamp, and true time is always guaranteed to be at least earliest.

What two separable ideas does the lecture say combine to give Spanner external consistency?::Snapshot isolation (multi-version storage + timestamp order), which alone gives serializability; plus synchronized TrueTime timestamps and the commit-wait rule on top, which together additionally give external consistency.

What open-source database does the lecture name as explicitly borrowing much of Spanner's design?::CockroachDB.

According to the lecture, does external consistency impose any ordering requirement on two genuinely concurrent transactions (overlapping in real time)?::No — external consistency only constrains transactions where one finishes before the other starts; concurrent transactions may be placed in either serial order.

## Lecture 14 — Optimistic Concurrency Control
#flashcards/mit-6824/lecture14

What is FaRM's main performance bottleneck, as contrasted with Spanner's?::CPU time and network overhead on the servers themselves, since FaRM assumes all replicas are in one data center and "wishes away" speed-of-light delay.

How much faster is FaRM's transaction latency than Spanner's, per the figures cited in the lecture?::About 100x — 58 microseconds versus Spanner's 10-100 milliseconds.

What does FaRM's NVRAM scheme actually do?::It lets ordinary volatile RAM survive a power failure: a battery keeps servers running briefly after power loss, alerts them, each server copies its RAM to an SSD and shuts down, and restores from that SSD image on reboot.

Why doesn't FaRM's NVRAM scheme protect against an ordinary software crash?::Because the RAM-to-SSD save sequence is only triggered by the battery system detecting a power failure, not by any other cause of a reboot.

What is "kernel bypass" networking?::Letting an application talk directly to a NIC's registers and have the NIC DMA data directly into/out of application memory, with no system calls, interrupts, or kernel code in the path.

What is "one-sided RDMA"?::A remote NIC's own firmware directly reads or writes a target application's memory with zero involvement from the target's CPU or software.

Why can't pure one-sided RDMA, by itself, support transactions with replication and sharding?::Because protocols like two-phase commit and Spanner's version-tracking require active server-side software decisions (checking locks, finding the latest version, distinguishing committed from uncommitted data), and there is no software on the remote side of a one-sided RDMA operation to make those decisions.

What is the core difference between pessimistic and optimistic concurrency control?::Pessimistic schemes acquire a lock before touching data and block on conflict; optimistic schemes read without locking, buffer writes locally, and validate for conflicts only at commit time, aborting if a conflict is found.

Why is FaRM forced to use optimistic concurrency control rather than locking?::Because it wants reads to use fast one-sided RDMA, which has no server-software involvement to support an active lock manager — so it must defer correctness-checking to a later validation step instead.

What two things are packed into a single atomically-CAS-able header word on every FaRM object?::The lock bit (high bit) and the version number (remaining bits).

What three checks does a FaRM primary make when it processes an incoming LOCK message?::Whether the object is already locked (reject if so), whether the version number matches what the client originally read (reject if not), and if both pass, atomically set the lock bit and accept.

Does a FaRM primary ever block a conflicting LOCK message waiting for the lock to free up?::No — it immediately replies NO; there is no blocking or queueing, which avoids deadlocks but means contention directly costs aborted/wasted transactions.

What is the "validate" optimization in FaRM's commit protocol?::For objects a transaction only read (never wrote), the commit-time check is a one-sided RDMA re-read of the header checking that the version is unchanged and the lock bit is clear, instead of the heavier lock-message round trip.

Why does a fully read-only FaRM transaction need no lock phase and no commit phase at all?::Because nothing is being modified, so there's nothing to lock — only one-sided RDMA reads for the original reads and one-sided RDMA re-reads for the validates.

In the lecture's x/y serializability stress test (T1: if x==0 then y=1; T2: if y==0 then x=1), what is the one illegal outcome?::x=1 AND y=1 — no serial ordering of the two transactions can ever produce both writes taking effect.

What does the lecture identify as OCC's main downside?::It works best when conflicts are rare; under frequent conflicts, transactions abort and retry repeatedly, wasting the work already done.

What fault-tolerance guarantee does FaRM use for shard replicas, and how does it differ from Raft's?::FaRM requires only one live replica of F+1 to keep a shard available (not a majority), which is safe specifically because it relies on a trusted, ZooKeeper-based configuration manager and a single data center, unlike Raft's majority-overlap guarantee which needs no such external authority.

## Lecture 17 — COPS, Causal Consistency
#flashcards/mit-6824/lecture17

What is the primary performance goal COPS is designed to achieve?::Making BOTH reads and writes purely local to a datacenter — the client never waits on any other datacenter for either operation.

What guarantee does plain eventual consistency actually make?::If writes stop and all pending replication messages eventually arrive, all replicas will eventually converge on the same data — no guarantee about order along the way.

What is the photo/photo-list anomaly?::Under eventual consistency, a remote reader can see an updated photo list referencing a new photo before the photo write itself has arrived, so fetching the referenced photo returns nothing.

What is a COPS client's context?::A set of key-version pairs the client has read or (after a put) most recently written, accumulated transparently by the client library and attached to future writes as dependencies.

What does a COPS write's dependency list actually encode?::The key-version pairs that must already be visible (applied) at a datacenter before this write is allowed to be revealed there.

What does a remote COPS shard do when it receives a write whose dependencies are not yet satisfied locally?::It holds/delays the write and does not apply or reveal it to readers, until all declared dependencies become locally visible.

Why are datacenter IDs appended to the low bits of wall-clock-based version numbers?::To deterministically break ties when two writes from different datacenters get assigned the same timestamp.

What problem does the Lamport-clock Tmax scheme solve?::It prevents a datacenter with a fast-running clock from forcing every other datacenter to stall waiting for their own clocks to catch up before issuing a winning write.

How are version numbers computed under COPS's Lamport-clock scheme?::new_version = max(Tmax_seen_so_far + 1, current_wall_clock_time).

What is COPS's policy for resolving two genuinely concurrent conflicting writes to the same key?::Last-writer-wins, using the Lamport-clock version number as a deterministic tiebreaker, so every datacenter reaches the identical decision regardless of arrival order.

Why is last-writer-wins unsatisfying for something like a shared counter?::Two concurrent increments from 10 both produce 11 under LWW (one write discarded), when the application actually wants both increments preserved, yielding 12.

What does causal+ mean, as distinct from plain causal consistency?::Causal consistency plus a deterministic, convergent conflict-resolution rule (last-writer-wins) for writes that have no causal relationship to each other.

What is straw man 2 in the lecture, and what is its main drawback?::Eventual consistency plus an explicit sync(key, version) barrier that blocks until a write is visible everywhere; naive implementations have terrible fault tolerance since one down datacenter blocks every sync.

Why did the lecture reject a single-per-datacenter log-server design on the way to COPS?::A single log server, on both sending and receiving ends, becomes a scalability bottleneck as shard count and aggregate write rate grow.

What are the two ways causal dependencies are induced, per the paper's Figure 2 definition?::One: same-client program order, one operation follows another by the same client. Two: reads-from, a get returns a value some other client's put wrote. Plus transitivity across both.

Under causal consistency, what ordering obligation exists for two concurrent (unrelated) writes?::None. Different clients or datacenters may observe concurrent writes in different relative orders with no violation.

Why can causal consistency offer more parallelism than linearizability?::Linearizability orders ALL operations by a single global or real-time order regardless of relatedness; causal consistency only orders causally related operations, letting unrelated ones proceed with zero coordination.

What is the section-9 context-collapse optimization?::After a put, the client's context is replaced with just that put's own returned version, discarding prior history, which is safe because the put's own dependency list already transitively covers everything earlier.

What is a cascading dependency wait?::A remote shard's wait on one declared dependency may itself be gated on further, non-explicit dependencies further back in the chain, so delays can chain even with no failures at all.

What is the lecture's phone call example illustrating?::COPS only tracks causality it can directly observe through its own get/put API; causality conveyed through out-of-band channels, like a phone call, is invisible to it and not enforced.

Why does neither read order, ACL-then-list or list-then-ACL, work safely for the photo-list plus access-control-list example under plain causal consistency?::Because a concurrent, unrelated update can land between the two reads in either ordering, and causal consistency imposes no ordering constraint preventing it; the model cannot express 'give me a mutually consistent pair of values.'

What does COPS-GT add over plain COPS to handle the ACL/photo-list problem?::A get returns the full dependency set back to the client, letting the client-side library detect a mismatch, such as one value's dependency being further ahead than the other's fetched version, and re-fetch for a consistent pair.

What three real-world reasons does the lecture give for causal consistency's limited production adoption?::One, awkward to track per-client causality when users hit different web servers across requests. Two, causality tracked is only partial and non-ironclad, not an absolute guarantee. Three, the overhead of tracking, storing, and transmitting dependency metadata can be significant at scale.

Does causal consistency have any inherent relationship to real or wall-clock time?::No. Its only orderings come from program order and reads-from, plus transitivity; same-client ordering happens to usually match real time, but that is incidental, not a guarantee.

## Lecture 19 — Bitcoin
#flashcards/mit-6824/lecture19

Why does majority voting fail as a consensus mechanism in Bitcoin's open-membership setting?::Because nobody knows how many participants exist or who they are, and there's no way to give each real participant exactly one unforgeable vote — IP addresses and other identities can be cheaply faked or multiplied (a Sybil attack).

What specific resource does Bitcoin proof-of-work require a miner to genuinely expend, and why does that matter?::Real CPU/computational time — unlike an identity or IP address, it cannot be cheaply faked or duplicated, so it substitutes for "one vote per participant" with "one vote per unit of real, unforgeable effort."

What does a miner actually vary to try to produce a valid block?::The nonce — a 32-bit number stuffed into the block and varied by brute force until the resulting block hash has enough leading zero bits.

Why is proof-of-work described as "hard to find, easy to verify"?::Finding a nonce that produces a sufficiently low hash requires brute-force trial and error, but anyone can verify a claimed solution instantly with a single hash computation.

How does Bitcoin keep the average time between blocks at roughly 10 minutes despite changing total network mining power?::It dynamically adjusts the required number of leading zero bits (difficulty) based on how fast recent blocks have been appearing — faster than 10 minutes increases difficulty, slower decreases it.

What is a blockchain "fork," and why does the lecture say it happens "reasonably frequently"?::Two different, both individually valid, successor blocks to the same parent block, arising because many independent miners are simultaneously mining slightly different blocks (different pending transactions) and can find valid nonces at nearly the same time.

What is the "longest-chain rule," and what triggers a miner to switch which fork it's extending?::The rule that every peer always extends whichever valid chain has the most accumulated work (is longest); a miner switches the instant it sees a block belonging to a longer fork than the one it's currently mining on.

What happens to the transactions on a losing fork once the network converges on the longer chain?::They are discarded entirely — Bitcoin makes no attempt to merge forks or carry losing-fork transactions over to the winning chain.

Why can't an attacker safely modify a single block buried in the middle of a long-established chain?::Because every later block contains a hash of its predecessor; changing an old block changes its hash, breaking the hash-chain reference in every subsequent block, requiring the attacker to re-mine everything forward from that point.

Why should a recipient wait for multiple confirmation blocks before treating a high-value Bitcoin payment as final?::Because the block containing the payment might still be on a losing side of a fork; waiting for several more blocks to be mined on top of it makes it exponentially less likely that some other chain will still overtake and erase it.

What is a "51% attack," and what does it let an attacker do?::An attacker who controls more than half the network's total mining power can privately build an alternate chain faster than the honest network, then reveal it once longer — causing every honest peer to switch to it per the longest-chain rule and erase/reverse previously-confirmed transactions, enabling double-spending.

What single assumption does Bitcoin's entire double-spending defense ultimately rest on?::That most of the CPU/mining power in the system is controlled by non-malicious participants, so that most new blocks are produced honestly.

Why is it "easy to shoot down" a brand-new cryptocurrency using Bitcoin's design, per the lecture, while attacking Bitcoin itself is comparatively hard?::Because a new currency has little accumulated honest mining power, so an attacker can cheaply assemble more hashpower than the entire honest network; Bitcoin's honest network has grown large and expensive enough over time that matching or exceeding it is very costly.

How does Bitcoin achieve network-wide agreement on the current mining difficulty without any extra voting or messages?::Difficulty is a deterministic function computed over the blockchain's own already-agreed contents (e.g. recent block timestamps), so every peer looking at the same chain independently derives the identical difficulty value.

How does Bitcoin's "wait for confirmations" safety model fundamentally differ from Raft's majority-overlap safety property?::Raft's majority-overlap guarantee (Lecture 6) is an absolute mathematical certainty given a fixed, known server count; Bitcoin's confirmation-depth guarantee is only probabilistic, becoming practically (never absolutely) certain as more confirmations accumulate.

Why is Bitcoin only "reasonably anonymous against amateurs" rather than truly anonymous, per the lecture?::Because all transactions are permanently public on the chain, and real-world identifying clues (e.g. a shipping address tied to an Amazon purchase) let a determined adversary trace a public key back to a real identity and then follow that identity's full transaction history.

## Lecture 16 — Cache Consistency: Memcached at Facebook
#flashcards/mit-6824/lecture16

What is a "lookaside cache," and how does it differ from a "look-through cache"?::In a lookaside cache (what Facebook uses), the front end itself checks the cache and, on a miss, fetches from the database and installs the result; in a look-through cache, the cache itself forwards the miss to the database and installs the result on the client's behalf.

Why does memcached stay deliberately ignorant of MySQL rather than becoming a look-through cache?::Memcached is generic, reusable infrastructure not bound to one database, and more fundamentally, front ends often cache partially-processed results (not 1:1 database rows) — only the front-end PHP code knows how to reconstruct those from the database.

Why does a write send a delete to memcached instead of directly updating it with the new value?::Delete is idempotent/always-safe (it can never install stale data, only cost an extra miss later), while a concurrent slow writer's direct update/set can leave a wrong value cached forever, as the two-client increment race demonstrates.

What two consistency guarantees does Facebook's design actually commit to, given that it doesn't need second-by-second freshness?::Never serving data that is stale indefinitely, and read-your-own-writes (a user who just updated their own data must see the update).

What are Facebook's three nested levels of cache/database topology, and what problem does each solve?::Regions (full replicated data centers, keeping front ends talking to local data); clusters within a region (replicate popular keys for parallel serving, cap N-squared connection overhead); and the regional pool (a single shared copy for unpopular keys, saving memory).

Why does a brand-new, empty cluster threaten to overload the database, and what mechanism prevents this?::An empty cluster has a near-100% miss rate, which can multiply the database's total load by tens of times; cold-start mode has the new cluster check a warm cluster's memcached before falling back to the database.

What is the "thundering herd" problem?::When a popular key is deleted after a write, every front end polling that key misses simultaneously and all hit the database at once with the identical query, redoing the same work many times over.

How does Facebook's lease mechanism fix the thundering herd?::On a miss, memcached grants a unique lease token to only the first requester and tells any other front ends missing on the same key to wait instead of also querying the database; only the lease-holder actually fetches from the database and installs the result.

What happens if the front end holding a lease crashes before completing its database fetch?::The lease simply times out at the memcached server, and the next front end to miss on that key is granted a fresh lease and gets to try again.

What is a "gutter server," and why does it exist?::A small, normally-idle server that temporarily absorbs traffic for a failed memcached server (via the same hash-based routing, retried after a timeout) so the database isn't suddenly exposed to that server's full former load while automated replacement machinery catches up.

Why don't gutter servers receive explicit delete messages, and what keeps their data from staying wrong forever instead?::A gutter server might be standing in for several failed servers and caching almost any key, so sending it every ordinary delete would roughly double total delete traffic; instead gutter servers are configured to expire entries quickly on their own (short TTL).

Describe the stale-set race that leaves memcached wrong forever if leases aren't extended beyond thundering-herd protection.::Client 1 misses and starts a slow database read of the old value; client 2 writes a new value and deletes the key; client 1 then installs the old value it read, with nothing left to ever correct it, since no further write to that key is pending.

How does Facebook's lease mechanism also fix the permanent-staleness race, beyond just thundering herd?::A delete for a key also invalidates any outstanding lease for it, so a late set attempted with an already-invalidated lease is rejected by memcached, leaving the key simply absent (to be correctly refetched next time) instead of wrong.

In the stale-set race, what happens if the delete arrives after the stale set has already been accepted, rather than before?::The stale value briefly enters the cache (since the lease was still valid when the set landed), but the delete still fires and evicts it immediately afterward — the staleness window is extended slightly, never made permanent.

What tradeoff does the lecture use to frame partition versus replication for a fixed hardware budget?::Partitioning maximizes total distinct cached data (good when load is spread evenly across keys) but leaves a hot key stuck on one server; replication serves fewer total distinct items but lets a few hot keys be served in parallel across many servers.

According to the lecture's closing reflection, what is caching primarily valuable for at Facebook's scale, if not latency reduction?::Hiding enormous read load from storage (database) servers that could never handle that load directly — the lecturer states caching is "absolutely vital" for survival under load, not mainly for speed.

What does the lecturer say is the deeper root cause of this system's overall complexity?::That it was assembled from pieces (memcached and MySQL) that were designed independently and don't know about each other, rather than being co-designed from scratch for consistency, performance, and multi-site replication together.

## Lecture 18 — Fork Consistency, Certificate Transparency
#flashcards/mit-6824/lecture18

What basic trust assumption separates "open" systems (this lecture's topic) from "closed" systems (most of the rest of the course)?::Closed systems are run by one mutually-trusting organization that can simply be assumed correct; open systems have no single universally-trusted authority, so every participant must assume every other participant might be dishonest.

Why does Certificate Transparency describe itself as an audit system rather than a prevention system?::Because there's no reliable way to determine in advance whether a certificate request is legitimate, so instead CT forces every issued certificate to become public, so bogus ones can be noticed after the fact rather than relying on accidental discovery.

What does a certificate actually contain, and who signs it?::The web server's DNS name, the web server's public key, and a signature over both made with the certificate authority's private key.

Why do man-in-the-middle attacks become much harder once certificates/TLS exist?::Because an attacker's fake server cannot produce a valid signature proving it holds the real site's private key, and it cannot persuade a real CA to issue it a certificate for a name it doesn't own.

What is the core structural weakness in the pre-CT certificate authority ecosystem?::Any one of hundreds of CAs can issue a valid-looking certificate for any domain name, with no technical limit tying a CA to only the names it's actually entitled to certify.

What does a "monitor" do in the Certificate Transparency system?::It periodically polls log servers for new entries and compares them against what it independently knows is the correct certificate for the names it watches, to spot unauthorized or bogus certificates.

What two properties must a CT log have, even though the log operator may be malicious?::Append-only (no deletion of past entries) and no forks/equivocation (it cannot show two different log contents to two different parties).

What is a signed tree head (STH)?::The root hash of a log's Merkle tree, signed by the log server — a cryptographic commitment to one exact set of log contents that the signer cannot later deny or substitute.

Why can't a log server forge a valid inclusion proof for a certificate that isn't really in its log?::Doing so would require finding two different inputs to a cryptographic hash function that produce the same output — a hash collision, assumed computationally infeasible for practical purposes.

How large is a Certificate Transparency inclusion proof, relative to the size of the log?::O(log n) sibling hashes for a log of n entries — dramatically smaller than downloading the whole log.

What is a "fork" (equivocation) in the Certificate Transparency context?::A log server showing two different, divergent histories (via two different signed tree heads) to two different parties, so that one party sees a bogus certificate the other party never sees.

What is "gossip," as used in this lecture, and why is it necessary?::Participants periodically exchange and compare the signed tree heads they've independently seen; it's necessary because if participants never communicate, it's not possible to notice that a fork has occurred at all.

What does a consistency proof prove, and how does it differ from an inclusion proof?::A consistency proof proves that an older signed tree head's entire log is a prefix of a newer signed tree head's log; an inclusion proof instead proves that one specific entry sits at one specific position within a single log.

What is "fork consistency," as this lecture defines and names it?::The property that once a log server has shown a client/browser a particular (possibly forked) log, that client can never be silently switched to an incompatible log later, because doing so would require a consistency proof the log server cannot produce.

Why is fork consistency a detection guarantee rather than a prevention guarantee?::A forked client doesn't learn in the moment that it's been forked; the fork only becomes provable once gossip causes someone to compare the forked signed tree head against the legitimate one.

Why is it safe for Certificate Transparency to require a certificate be in only "at least one" accepted log, rather than every log?::Because monitors check all accepted log servers, so a bogus certificate placed in even a single accepted log will eventually be seen by whichever monitor watches that name.

Per the lecture, what happens when a log server or CA is found to have misbehaved, and who actually decides its fate?::There is no purely technical remedy — browser vendors, who maintain the lists of accepted CAs and log servers, judge whether the operator's explanation is convincing and decide whether to remove them from the accepted list.

What two topics does this lecture explicitly say this material ties to, one backward and one forward in the course?::Backward to consistency (CT is fundamentally about ensuring all parties see the same information) and forward to blockchain/Bitcoin, which the lecturer says reuses most of these same ideas.

What is SUNDR's "fork consistency" guarantee (per the note's SUNDR supplementary section, reconstructed from the actual 2004 paper, not from this lecture's transcript)?::If a malicious server shows two clients divergent histories of a shared untrusted data repository, the fork is guaranteed to be detected if and only if those two clients ever subsequently communicate with each other — otherwise the fork remains invisible.

Why does the YouTube title of this lecture ("Fork Consistency, Certificate Transparency") not match the actual talk's content?::The current MIT course schedule teaches "Fork Consistency, SUNDR" as a separate lecture from the Certificate Transparency lecture; the Spring 2020 recording's title merged both names even though the actual 1:13:39 talk is entirely about Certificate Transparency.

## Lecture 20 — Blockstack
#flashcards/mit-6824/lecture20

What three reasons does the lecturer give for why Blockstack is worth studying?::Building a global public key infrastructure (PKI) for names, testing whether blockchains are useful for non-cryptocurrency purposes, and proposing a genuinely different decentralized architecture for how websites/internet services should be built.

What does "decentralization" mean in this lecture's specific sense?::Applications built so that ownership of data moves out of centrally-controlled web servers and into the user's own hands, instead of a website like Facebook or Gmail essentially owning the user's data for them.

In the generic decentralized architecture (before naming it Blockstack specifically), where does application code run, and where does data live?::Application code runs entirely on the client device (like a downloaded app or Microsoft Word), and data lives in a cloud storage service the user owns and pays for, not in an application-specific server database.

What replaces HTML as the "main interface" once an architecture is built around user-owned cloud storage?::A generic storage interface (put/get or read/write), which is a much nicer interface for programmers and carries a much clearer notion that the user, not the website, owns the data.

Why does the lecture say the decentralized architecture is likely to hurt application performance?::A traditional website's web server can fetch from its own co-located database in tens of microseconds; an app fetching from a remote storage service across the internet pays roughly 10-100x the latency per fetch.

What is the "eBay/secret-bid" puzzle, and what does it show about this architecture?::To tell a bidder they're winning, the system must compare their bid against another user's private bid; if all app logic runs on a user-editable client, any scheme revealing a secret bid for comparison can be defeated by editing the client, so no auction system would trust this architecture without an added trusted server.

Why is sharing a file with a changing group (e.g., "all enrolled 6.824 students") cryptographically hard in this architecture?::Because group membership changes (e.g., a student drops the course) require noticing the change and re-encrypting/redistributing keys so dropped members lose access — key-management machinery that ordinary server-side access-control checks don't need.

What two things does a name need to map to, in Blockstack's naming system, and why?::A storage location (so you know where to find someone's data) and a public key (so you can verify, via signature, that fetched data really came from that person and wasn't forged by a dishonest storage server).

What are the three properties of Zooko's triangle?::Unique/globally meaningful, human-readable, and decentralized (no central entity allocates names) — historically hard to achieve all three simultaneously.

Why do raw public keys, used directly as names, satisfy two of Zooko's three properties but fail the third?::They are unique and decentralized (anyone can generate a fresh random keypair with no coordination), but they are not human-readable or memorable.

How does Blockstack use Bitcoin to achieve all three Zooko's-triangle properties at once?::It embeds hidden name-registration records inside otherwise-valid Bitcoin transactions; because everyone agrees on Bitcoin's single ordered transaction log, every Blockstack server independently applies a first-come-first-served rule and reaches the same accept/reject decision with no further coordination.

What happens when someone tries to register a name that's already taken, under Blockstack's rule?::Every honest Blockstack server, replaying the same ordered Bitcoin chain, sees the earlier valid registration first and ignores the later, conflicting registration attempt.

Why does bootstrapping a brand-new Blockstack server take a long time, per the lecture?::In principle the name database is just the result of interpreting the entire blockchain from the start, and a new server has to replay all of history before it's caught up — estimated at up to a couple of days in some papers, after which it only needs incremental updates.

What downsides does Blockstack explicitly inherit from piggybacking on Bitcoin?::Bitcoin's own criticized properties: questionable long-run scalability, high electricity/proof-of-work cost, and slow transaction-confirmation latency.

Why does the lecture argue human-readable Blockstack names become less useful as the system scales globally?::Because there's only one single global pool of names, so short readable names get consumed instantly worldwide, forcing most registrants into disambiguated identifiers (like RTM95587) that are no longer actually easy to read or remember.

Why does the lecture call readable-looking Blockstack names potentially deceptive?::Because a name's readable appearance suggests a meaningful affiliation or identity, but it actually conveys nothing beyond "whoever registered it first" — there's no guarantee the apparent meaning is accurate.

What two alternative naming approaches does the lecture pose instead of Blockstack's Zooko's-triangle-based scheme?::Abandon human-readability and use raw public keys directly (like phone numbers in a contact list), or abandon decentralization and rely on a centralized identity-verifying authority.

What is the role of Atlas in Blockstack's architecture?::A peer-to-peer layer that resolves the on-chain hash (too small to hold a full description) to the full zone record describing where a user's actual data is stored.

What is Gaia, in Blockstack's architecture?::The actual storage server network holding users' signed key-value data; zone records point into Gaia (or, per the paper's broader vision, could point to any compliant cloud storage).

What is a "burn address," and why does Blockstack require registration fees to be paid to one?::An address with no known private key, so money sent to it is permanently destroyed; requiring a burned fee for registration deters cheap mass name-squatting, echoing the real historical abuse of free DNS registration.

What is the Blockstack browser, and why does it exist?::A separate, trusted local program that holds the user's real master private key and mints per-app derived keys, so untrusted third-party apps never get direct access to the user's actual master key.

Why is private-key loss or theft an unresolved weakness in Blockstack, per the lecture?::There is no recovery mechanism — losing your device or passphrase means permanently losing access, since any convenient recovery mechanism (SMS code, security question) would itself become the easiest thing to attack.

What four open questions does the lecturer close the course with?::Whether Blockstack really needs Bitcoin specifically; whether it's convenient for programmers (his own experience says no); whether it's actually better for users' privacy; and whether users will be willing to pay directly for their own storage at all.

Why does the lecturer think Certificate Transparency likely can't substitute for Bitcoin in Blockstack's design?::CT logs can reveal that two people registered a conflicting name, but have no mechanism to force agreement on a single global order across independently-run logs, and no natural way to charge a registration fee to deter spam.

What is the lecturer's own final verdict on Blockstack, delivered as the literal last substantive words of the course?::He doesn't currently believe Blockstack in its present form displaces mainstream website architecture, but considers the overall direction "absolutely worth pursuing" in case decentralized systems eventually become serious competition.
