---
title: "Lecture 10 — Latching in Data Structures"
book: "[[CMU Intro to Database Systems - MOC|CMU Intro to Database Systems]]"
chapter: 10
tags: [book-notes, databases, concurrency, latching, course-notes, cmu-db]
status: done
---

# Lecture 10 — Latching in Data Structures

> [!cite] Source reference
> *CMU Intro to Database Systems (15-445/645, Fall 2025)*, Lecture 10: "Latching in Data Structures." Instructor: Andy Pavlo ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)), Carnegie Mellon University. Video: [YouTube](https://www.youtube.com/watch?v=YgOvfXl6pss&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=10), published 30 Sept 2025. Course site: https://15445.courses.cs.cmu.edu/fall2025/. Full runtime 1:22:19. Fetched via full transcript extraction on 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.

> [!summary] One-line takeaway
> Latches are cheap, short-lived, in-memory synchronization primitives (not locks) that protect the *physical* correctness of a data structure's internal pointers and bytes — and nearly every technique in this lecture (latch crabbing, optimistic latching, the kill-yourself-and-retry policy) exists to let many threads walk the same B+Tree concurrently without ever following a pointer into garbage, while holding as few latches, for as little time, as physically possible.

## Why this matters
Lectures 7–9 covered hash tables, B+Trees, and other index data structures under the simplifying assumption of a single thread touching them at a time. This lecture breaks that assumption: nearly every real DBMS runs many worker threads/processes against the same in-memory data structures simultaneously (the exceptions — Redis, Valkey — are explicitly single-threaded specifically to avoid this problem). Latching is also the direct prerequisite for Project 2 (a concurrent B+Tree), and it sets up vocabulary (latch vs. lock, physical vs. logical correctness) that recurs for the rest of the semester: locks and logical/transactional correctness return in Lecture 15+ as a *separate*, higher-level mechanism — this lecture deliberately defers that topic so latching's narrower scope stays clear.

## Direct quotes from the source
> [!quote] On why latches and locks are kept as separate concepts
> "these locks are going to represent higher level protection mechanisms for... logical concepts or logical entities in our database system... The thing we're talking about in this class today is the latches. We're protecting the internal workers of the database system that... are manipulating the low-level data structures." (8:50–10:32)

> [!quote] On physical vs. logical correctness
> "The thing that we care about in this lecture is physical correctness. Meaning the internal representation of whatever data structure we're using... will be... sound. ...if I follow a node in my B+ tree and has a pointer to some other node, that pointer better go to actually what I expect it to go to and not some random location in memory where I would have a seg fault." (7:19–7:49)

> [!quote] On why going to the OS is avoided at all costs
> "last but not least, which goes again [with] the major theme throughout the entire semester, at all costs, we want to avoid having to talk to the operating system because as soon as you have to make a sys call, now it's going to the kernel... Going to the operating system is always going to be more expensive." (16:25–16:54)

> [!quote] On why the technique is called "latch crabbing"
> "the reason why it's called latch crabbing is supposed to be like... the way a crab would walk, right, it moves one leg after another... we're going to acquire a latch for some parent or the root node that we start out with, then acquire the latch for the child that we need to go down to next... [and once] the parent is deemed as safe... we can go ahead and release the latch for anything we hold up above in the tree." (45:31–46:34)

> [!quote] On the resolution policy when a latch can't be acquired
> "there's three choices. One is you can just wait. Two, you can just kill yourself... and then just try it again. And then three is you kill the other thread... The correct answer is kill ourselves." (1:06:00–1:12:20)

## The chapter in full (so you never need to go back to the source)

### 1. Why concurrency control is suddenly necessary (0:00–5:51)
Lectures 8–9 assumed a single worker touching a data structure at a time, which sidesteps concurrency entirely. That assumption breaks in the real world: single-core clock speeds have stagnated, so performance gains now come from more cores (increasingly heterogeneous — mixed performance/efficiency cores), and a DBMS wants to use those extra cores both for raw parallelism and to hide disk stalls (one thread blocks on I/O while another makes progress, as in Project 1's buffer pool). Pavlo calls the general mechanism "latching" and notes it's how almost every real DBMS is built — with one notable exception: **single-threaded execution engines**. Redis is the canonical example (only one thread ever touches the data structures at a time, eliminating the entire problem by construction); Valky (Amazon's fork of Redis, created after a Redis licensing change) added a multi-threaded networking layer in front but kept a single-threaded execution engine behind it. These systems trade away core-parallelism for implementation simplicity — a deliberate, valid choice, just not the one most systems make.

### 2. Locks vs. latches — the core distinction (5:51–13:30)
The DBMS needs a **concurrency control protocol** — "traffic laws" for how workers (Pavlo's deliberately generic term, since Postgres uses processes while most other systems use threads) access shared structures. "Correctness" here is ambiguous and splits into two notions:
- **Logical correctness** — can a transaction see the data it's entitled to see (e.g., does my own insert become visible to my own later read; does someone else's concurrent delete hide a row from me)? This is covered **after the midterm**, under locks and transactions (Lecture 15+).
- **Physical correctness** — is the data structure's internal representation *sound*: does every pointer it holds actually point where it's supposed to, so that following it never seg-faults or reads garbage memory? **This lecture is entirely about physical correctness.**

**Locks** protect *logical*, transaction-level entities and are held for the duration of a transaction; if a transaction aborts, the DBMS itself (not the application) rolls back everything it did. Crucially, **lock deadlocks are the database system's problem to detect and break** (e.g., by killing one of the deadlocked transactions), because transactions originate from external, arbitrary application code the DBMS can't trust to behave well.

**Latches** protect *physical*, internal critical sections (e.g., a single B+Tree node) and are held for microseconds-to-nanoseconds — just long enough to make one small change and pop back out. Unlike locks, **there is no centralized deadlock detector for latches** — avoiding latch deadlocks is entirely the DBMS implementer's responsibility, enforced through coding discipline (specifically, always acquiring latches in a consistent top-down order, covered in §6). Pavlo cites a comparison table from Goetz Graefe's "Modern B-Tree Techniques" to frame the lock/latch split; note that OS literature calls both of these concepts "locks," which is exactly why the DB community insists on the separate word "latch" to keep the two mental models apart. Both of the two previous Lecture 9 quiz/data-structure lectures assumed physical correctness was free; this lecture revokes that assumption.

### 3. Latch modes and the compatibility matrix (13:30–14:57)
Latches have exactly **two modes**: **read mode** (multiple threads can hold the latch simultaneously, as long as none of them mutate the critical section) and **write mode** (exactly one thread may hold it, and it may freely mutate, with a guarantee that no other reader or writer is inside at the same time). The compatibility matrix is simple: read+read is compatible; any combination involving a write request is incompatible, and the later request must be denied/blocked.

### 4. Latch implementation goals, and the Linus Torvalds detour (14:57–19:53)
A production latch implementation targets four goals:
1. **Small memory footprint** (ideally bits/bytes), since a latch gets embedded directly inside every page/node of the data structure it protects (e.g., every B+Tree page carries its own latch) — a bloated latch steals space that could hold keys/values.
2. **Fast, low-overhead path when uncontended** — acquiring an unheld latch should require minimal work.
3. **Fully decentralized management** — no single, centralized "latch table" that every thread must consult, because that table itself becomes a hot spot/bottleneck (the same failure mode a centralized buffer-pool page table can hit).
4. **Avoid the OS at all costs** — a syscall crosses into kernel mode, incurring security-check and context-switch overhead; doing work in user space is always cheaper.

Pavlo contrasts this philosophy with a well-known 2020 Linus Torvalds mailing-list post telling database implementers *not* to write their own user-space spinlocks ("I repeat, do NOT use spinlocks in user space, unless you really know what you're doing... the likelihood that you know what you're doing is basically zero"). Pavlo's explicit counter-position, stated for the class: database engineers *do* know what they're doing here, and ceding control to OS-level mutexes costs exactly the overhead goal 4 above is trying to avoid — which is why most DBMSes ignore this advice and roll their own latches.

### 5. Latch implementation techniques (19:53–33:58)
Three concrete implementations, each a deliberate point on a sophistication/overhead spectrum:

**(a) Test-and-set spinlock.** The simplest and cheapest: an `atomic_flag` (effectively one bit). To acquire, a thread calls `test_and_set()` in a loop ("spins") until it observes the flag was previously false (meaning it just claimed it); to release, it clears the flag. This relies on the **compare-and-swap (CAS)** CPU instruction — available since roughly the 1980s — which atomically checks a memory location's current value against an expected value and, only if they match, swaps in a new value, all as one indivisible hardware operation (so no other thread can interleave between the check and the update). CAS is the foundational primitive every latching scheme in this lecture builds on. Spinlocks are cheap to store and fast when uncontended, but burn CPU cycles doing no useful work while contended (the OS scheduler can't tell the difference between "spinning uselessly" and "doing real work," so it keeps scheduling the thread), and they perform especially badly on **NUMA (non-uniform memory access)** multi-socket machines: if the latch's memory lives on a different socket's local DRAM than the spinning thread, every spin attempt crosses the slower inter-socket interconnect.

**(b) Blocking OS mutex.** What Torvalds' advice amounts to: `std::mutex` on Linux is `pthread_mutex`, which under the hood is a **futex ("fast user-space mutex")** — itself a two-level design with a user-space spinlock fast path and an OS-level fallback. If the user-space CAS fails to acquire, the thread falls through to the kernel, which parks it on an internal wait queue and wakes it (via a condition variable) only once the mutex is free. Pavlo's objection: this still eventually makes a syscall, and the OS's own wait-queue/scheduling bookkeeping is itself a hash table protected by its own latches living in a completely different region of memory — jumping between user-space and kernel-space data structures is strictly more expensive than staying entirely in cache-local user space. A further practical cost noted in discussion: blocking on an OS mutex also forecloses cooperative/non-preemptive scheduling tricks (e.g., yielding to another coroutine on failure to acquire) that a hand-rolled user-space latch can support.

**(c) Reader-writer latch.** Built from `std::shared_mutex` (a pthread read-write lock, itself a pthread mutex + condition variable combo): the latch tracks a mode (read/write) plus counts of current holders and waiters. Multiple readers can share the latch concurrently (incrementing a reader count); a writer must wait until the reader count drops to zero, and — for fairness — once a writer is waiting, later-arriving readers queue behind it rather than starving the writer out indefinitely. This is more sophisticated (and larger) than (a)/(b) and is the mode-aware building block latch crabbing (§6) actually uses.

Beyond these three, Pavlo name-drops (without deep coverage, since 15-445 treats this as background and defers depth to the advanced 15-721 course) more sophisticated real-world techniques: Apple's adaptive spinlock from its **"parking lot"** API/library (maintains per-latch worker pools so a thread can decide, based on how long a wait is likely to be, whether to spin or yield to the OS); **MCS locks** (queue-based, linked-list-style locks — used inside the Linux kernel itself — where each waiter gets its own memory location to spin on, reducing cache-line contention versus everyone spinning on one shared flag); **optimistic lock coupling**, used by some "German systems" (see the community-perspective section below for what this is); and **Cosmopolitan**, which uses Google's **NSync** synchronization library. The general advice: don't hand-roll this from scratch in production — use an existing, well-tested library (e.g., Apple's or a mature equivalent) unless you have a very specific reason not to.

### 6. Hash table latching (33:58–42:31)
Hash table latching is comparatively simple because **all threads traverse in the same direction** (e.g., linear-probing hash: hash the key, land on a slot, scan forward only) — nobody ever walks "backward" into another thread's path, so deadlock is structurally impossible for simple lookups/inserts. Resizing the table is the one tricky case, handled (in the simplest design) by taking a global write latch across the whole structure during the resize. Three granularities of latching are possible, trading simplicity for concurrency:
1. **Global latch over the entire hash table** — trivial to implement, but serializes the whole structure (effectively single-threaded).
2. **Page/block-level latch** — acquire a latch on each page/bucket before inspecting it; release it before moving to the next page once you know the probe sequence is linear and fixed (not reorganized under you). Demonstrated with a worked trace: thread T1 holds page 1 in read mode scanning for key D while T2 wants to insert E into the same page and must stall for a write latch; T1 finishes, moves to page 2 (releasing page 1 as it goes, since it knows the probe order is stable), and only then can T2 acquire page 1 in write mode.
3. **Slot-level latch** — one latch per slot, embedded in each slot's header. More fine-grained (two threads can touch two different slots of the *same* page concurrently) at the cost of more memory overhead — Pavlo stresses this trade-off is purely workload-dependent ("it depends" is the only honest general answer): if key-value pairs are small, a fixed-size latch per slot can cost nearly as much space as the data itself. A follow-up classroom question clarified that marking a page "dirty" (for eventual write-back by the buffer pool) doesn't itself need to be an atomic, latched operation if only the buffer manager reads that flag — only the actual key/value contents need latch protection.

### 7. Why B+Trees are harder: the core hazard (42:31–45:31)
Unlike a hash table, a B+Tree has genuine top-to-bottom structural dependencies, and mutations (splits, merges) can cascade upward and change what a concurrently-traversing thread will find. Pavlo's worked hazard scenario: Thread T1 deletes key 44 from a leaf, triggers an underflow, and begins rebalancing by moving key 41 from node H to node I — then gets descheduled by the OS mid-rebalance. Meanwhile T2, searching for key 41, has already traversed down to the guidepost pointing at node H (based on the *pre-rebalance* tree shape) and then also gets descheduled. When T1 resumes and finishes moving key 41 into I, then T2 resumes and follows its now-stale pointer into H, 41 is simply no longer there. This specific case is a **false negative** (T2 wrongly concludes the key doesn't exist) — bad, but not as bad as the alternative failure mode: following a stale/freed pointer into unrelated memory and segfaulting (or worse, silently reading garbage as if it were valid data). Pavlo's concrete stakes framing: "if it's your bank account and we can't find it and you're losing money, you would get pissed."

### 8. Latch crabbing / latch coupling — the core protocol (45:31–59:46)
The fix is a protocol the lecture calls **latch crabbing** (per older textbooks; Pavlo's reference textbook and Wikipedia instead call it **latch coupling**) — named for the sideways, one-leg-at-a-time gait of a crab, because a thread "walks" down the tree holding at most a small, shifting window of latches rather than the whole root-to-leaf path at once. The protocol:
1. Acquire a latch on the current node (starting at the root) in the mode appropriate to the operation.
2. Acquire a latch on the child you need to descend into next.
3. Once you can prove the **parent is "safe"** — meaning it is provably true that your operation cannot possibly force a structural change (split/merge) that would propagate up into this parent — release every latch you're holding above (and including) that parent.
4. Repeat until you reach the target leaf, then perform the operation.

**Defining "safe," precisely, by operation type:**
- **Search/read:** take read latches all the way down; as soon as a child's read latch is acquired, release the parent's — read latches never cause structural changes, so every node is trivially "safe" for this purpose.
- **Insert:** a node is safe if it currently has at least one open slot (so inserting into it, even if a key bubbles up from below, cannot force *it* to split).
- **Delete:** a node is safe if it's currently more than half full (so absorbing one deletion, even if a key is removed from below it, cannot force *it* to underflow into a merge).

**Worked traces from the lecture** (search is omitted here as trivial per the rule above):
- *Delete 38 (search-only path for the key, no structural change needed):* straightforward top-down read-latch-then-release.
- *Delete with no rebalance needed:* take write latches down to the target leaf; once a node below the root is confirmed to be more-than-half-full even after the delete, release everything above it immediately — releasing *A before B* (top-down, in acquisition order) rather than B before A, specifically because releasing the higher, larger-scope latch unblocks more of the tree sooner (a pure performance optimization; the release order never affects correctness, since nothing can reach B anyway while A is still held).
- *Insert 45, no split:* same idea — latches are released as soon as each descended-into node is confirmed to have room to absorb a bubbled-up key.
- *Insert 25, split required at a leaf:* the latch on that leaf's *parent* must be retained (because a split pushes a new guidepost key up into the parent), but the latch on the parent's own parent can still be released once it's known the parent itself has room for the newly bubbled-up key. A new leaf node is created, keys are redistributed, and the parent's guidepost is updated and pointed at the new node — all made safe because the write latch on that parent is still held throughout.
- **Sibling pointers:** a node's leaf-level siblings are *implicitly* protected by holding the latch on their shared parent — you don't need a separate latch on a sibling just to know it won't move underneath you, because any operation on a sibling must first go through the shared parent latch too.

### 9. The optimistic variant: the Bayer-Schlonik algorithm (59:46–1:01:37)
Always write-latching the root is safe but turns the whole tree into a bottleneck (every insert/delete/search-for-write starts by contending for the same root latch). The optimization — attributed to Rudolf Bayer (B+Tree co-inventor, with the other co-inventor from CMU, working at Boeing in the early 1970s) and a collaborator, hence "Bayer-Schlonik" — is to **optimistically assume no split/merge will be needed**: descend taking only read latches all the way to the level just above the target leaf (the thread tracks the tree's height, so it knows when it's one level above a leaf), then attempt to take a write latch only on the leaf itself. If the operation turns out not to require a structural change, the write latch on just the leaf suffices and the operation completes cheaply. If the assumption was wrong (a split/merge actually is needed), the thread **releases everything and restarts the traversal from the root taking write latches the whole way down** (the conservative, pessimistic protocol from §8) — rather than trying to patch up mid-traversal, which the lecture notes is possible in principle (keeping track of which ancestor nodes could plausibly absorb a bubbled-up key) but isn't worth the complexity, since by the time a restart happens the tree may already have changed underneath the thread, invalidating any such cached assumption anyway. Pavlo explicitly connects this optimistic-then-verify-then-retry-if-wrong pattern to **optimistic concurrency control** for transactions (also a CMU-originated idea from the 1980s, covered later in the semester) — the same underlying design philosophy recurs at a higher level of the system.

### 10. Leaf-node range scans: a new deadlock risk, and resolving contention (1:01:37–1:20:52)
Point lookups/inserts/deletes only ever move strictly downward (root → leaf), so deadlock is structurally impossible in the basic protocol — exactly like the hash table case. **Range scans across leaf-level sibling pointers break this guarantee**, because once at the leaf level a scanning thread may need to move *sideways* via sibling pointers in either direction, and now two threads approaching from different directions really can each hold what the other needs.

**Worked traces:**
- Two read-only range scans approaching the same pair of leaves from opposite directions: since read latches are compatible with other read latches (the key property making this safe), both threads simply share both leaves' latches simultaneously and complete without blocking — no problem here, because read+read is always commutative.
- A delete (T1, write latch on a leaf) concurrent with a range scan (T2, read latch, trying to follow a sibling pointer into the same leaf T1 holds in write mode): T2's request is incompatible and must be denied. Crucially, **T2 cannot learn anything about what T1 is doing** — there is no centralized bookkeeping of "who holds what," by design (per the latch-management decentralization goal in §4) — so T2 only knows *that* the latch is unavailable, not *why* or *for how long*.

**The three resolution options the class debated, and why the lecture lands on one:**
1. **Wait.** Viable here (this specific scenario isn't a true deadlock — T1 never needs anything T2 holds), but the class discussion generalizes: unbounded waiting risks starvation in other configurations, and there's no system-wide deadlock detector for latches (per §2) to rescue a thread that waits forever.
2. **Kill the other thread** and steal its latch. Explicitly rejected: there is no mechanism to even identify "which thread holds this latch" (since latch management is decentralized — no table maps latches to holder threads), and even if you could identify it, forcibly terminating a thread mid-operation would leave the data structure in a torn, half-modified state with no way to safely unwind partial changes made by a thread that didn't get to clean up after itself.
3. **Kill yourself (abort your own attempt) and retry.** The protocol the lecture adopts: a thread that cannot acquire a needed latch releases everything it currently holds, undoes any changes it made (tracked in a thread-local **write set** — every leaf node touched, and what was inserted/deleted there, while holding its write latch), and restarts its whole operation from the root. This is called a **"no-wait" policy**: never block waiting for a non-immediately-available latch. The rationale: self-abort is simple to implement (no held-latch metadata needed, no partner thread to coordinate with), and by the time the thread retries, the obstructing latch has very likely become available — in practice this converges quickly.

**Refinements and honest caveats raised in discussion:**
- A pure zero-wait self-abort policy can be relaxed slightly: a thread can wait a small, bounded amount of time before retrying (and increase that wait after repeated failures), trading a little latency for fewer wasted restarts.
- **Split/merge rollback asymmetry:** undoing a simple insert/delete on a leaf (from the write set) is cheap. Undoing a split or merge mid-structural-change is comparatively expensive, so (echoing a point from two lectures earlier on B+Tree rebalancing thresholds) it's sometimes acceptable to leave the tree in a slightly *unbalanced but still structurally valid* state after a failed/aborted operation rather than fully reversing a completed split — later inserts/deletes naturally re-balance things over time, and correctness never depended on perfect balance, only on the keys pointing to the right place.
- **Starvation is a real, acknowledged risk** of the kill-yourself policy, especially under extreme contention (Pavlo's example: every thread hammering the exact same single key, à la a Taylor Swift message-board post — at that point, the system is effectively single-threaded no matter what latching scheme is used, because there is fundamentally only one thing to contend over). The practical mitigation is a higher-level mechanism that detects repeated failures on the same resource and temporarily pauses other workers from entering that region of the data structure until the starved thread finishes.
- A classroom question about killing the *holder* instead of the *waiter* (e.g., a reader blocking a writer) surfaced the deeper issue that this bleeds into **logical correctness** (is it actually fine for a reader's in-flight result to become stale mid-read?) — a transaction-level question the lecture explicitly punts to the locks-and-transactions unit later in the semester, underscoring yet again why physical (latch) and logical (lock) correctness are kept conceptually separate.

### 11. Wrap-up (1:20:52–1:22:19)
Pavlo's closing framing: making any data structure thread-safe is "super, super tricky," which is precisely what Project 2 requires students to implement. His practical advice: build and fully debug the B+Tree **single-threaded first**, then retrofit latching — trying to get concurrency and correctness right simultaneously from scratch is a much harder debugging problem. The next lecture moves from data structures to actually executing queries against them (operator algorithms building up to full query plans).

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Latch | Short-duration, in-memory primitive protecting a data structure's *physical* correctness; two modes only (read/write); no deadlock detector |
| Lock | Higher-level primitive protecting *logical*/transactional correctness; held for a transaction's duration; DBMS detects and breaks lock deadlocks |
| Physical correctness | Every internal pointer in a data structure resolves to exactly the memory it should — no seg faults, no reading garbage |
| Logical correctness | Whether a transaction sees the data it's entitled to see; covered later under locks/transactions |
| Compare-and-swap (CAS) | CPU instruction (since ~1980s) that atomically checks-and-updates a memory value; foundation of all latching schemes shown |
| Test-and-set spinlock | Simplest latch: one atomic flag bit; cheap uncontended, wastes CPU cycles under contention, bad on NUMA |
| Futex | Linux's two-level mutex: user-space spinlock fast path, OS-managed sleep/wake fallback on contention |
| Reader-writer latch | Mode-aware latch allowing concurrent readers but exclusive single writer; built from counters + a mutex/condvar |
| Latch crabbing / coupling | Protocol: hold parent + child latch, release ancestors once the current node is proven "safe," repeat down to the leaf |
| Safe node | A node provably unable to propagate a structural change upward, given the current operation (has a free slot for insert; >half full for delete) |
| Bayer-Schlonik (optimistic) algorithm | Optimistic latch crabbing: read-latch down, write-latch only the leaf; full pessimistic restart if the optimism was wrong |
| No-wait policy | On failing to acquire a needed latch: abort own operation, undo tracked changes, and retry from the root — never block indefinitely |
| Write set | Thread-local record of every leaf-level insert/delete made while a write latch is held, used to undo on self-abort |
| Starvation | Risk under the no-wait policy that a thread repeatedly fails to acquire a contended latch; mitigated by a higher-level backoff/pause mechanism |

## Explain it simply (the Feynman test)
Think of a latch as a **single-occupancy bathroom stall lock** inside a shared office: you're not reserving the bathroom for your whole workday (that's a lock/reservation-book problem, covered later) — you walk up, check if the stall door is free, lock it for the thirty seconds you actually need it, and unlock it the second you're done. Nobody keeps a company-wide logbook of who's in which stall right now (that would be its own bottleneck); the only thing anyone can observe is "is this specific door currently locked," nothing about who's inside or for how long.

A **lock**, by contrast, is like booking a conference room for a two-hour meeting through a shared calendar system: the booking system (the DBMS) tracks who has which room reserved, for how long, and if two people's bookings conflict, an actual human (the DBMS's deadlock detector) steps in to cancel one of the meetings. Latches get none of that help — if you can't get into the stall, there's no system-wide office manager who will notice and sort it out. You're on your own.

**Latch crabbing** down a B+Tree is like climbing down a ladder where each rung has its own tiny gate: you open the gate at your current rung, step down, open the gate at the next rung down, and — only once you're sure the rung you just left couldn't possibly need to "snap" (split) because of what you're about to do below — you let go of the gate above you and keep climbing with just one or two gates held at a time, never the whole ladder.

The **kill-yourself-and-retry** policy is like trying a vending machine that's jammed: you don't stand there forever jiggling it (that's "wait," and you might wait forever), and you definitely don't try to shove the person currently using it out of the way (that's "kill the other thread" — and you can't even tell who they are). You just walk away, undo whatever you were mid-way through doing, and come back in a second to try the whole transaction again from scratch — because odds are good the machine will be free by then.

## First-principles breakdown

**Central claim**: "Latch crabbing is the minimum machinery required to let multiple threads safely descend a mutable tree structure concurrently, given that (a) physical pointer correctness must never be violated, and (b) no centralized coordinator is allowed to exist."

1. **Plain restatement**: because a B+Tree's internal structure can change shape (splits/merges) as a side effect of ordinary operations, and because the lecture's own design goals forbid a centralized "who's doing what" tracker (§4's decentralization goal), each thread must locally, incrementally prove to itself — one node at a time, using only information available right where it's standing — that releasing an ancestor's latch cannot later be invalidated by its own in-flight operation.
2. **Ground truths this depends on**: (a) a node's "could this propagate upward" property (full enough to absorb an insert; more-than-half-full enough to absorb a delete) is a strictly *local*, checkable fact — you don't need to know anything about siblings, cousins, or the rest of the tree to evaluate it; (b) once that local fact is known, nothing *else* in the system can make it false without itself first acquiring a write latch on that very node — meaning the safety property, once established, is stable for as long as needed because the protocol itself (not external luck) guarantees no concurrent mutator can sneak past; (c) the cost of occasionally being *wrong* about optimism (§9) is bounded and recoverable (a full restart from the root), which is only true because write operations track their own undo information locally (the write set) rather than relying on any shared rollback log.
3. **Empirical vs. asserted**: the claim that local safety-checking is *sufficient* (not just convenient) is a direct logical consequence of B+Tree invariants themselves — a split/merge can only ever propagate to the *immediate* parent of the node that changed size, never skip a level or jump sideways, so checking just the node at hand (not the whole ancestor chain) really is enough information. This is testable and not merely a design preference: the lecture's own worked traces (§8) show the rule correctly predicting exactly when each ancestor latch becomes safe to drop. By contrast, the claim that the **no-wait/kill-yourself policy is "correct"** rests more heavily on engineering judgment than a provable optimum — Pavlo frames it explicitly as "the easiest thing to do and sometimes the fastest thing to do," conceding starvation is a real, unsolved-at-this-layer risk, not something proven away.
4. **Rebuilt plainly**: any time a system needs many workers to safely mutate a shared, hierarchical structure without a referee, look for (i) a way to make "is it safe to let go of this ancestor" a purely local, cheaply-checkable question, and (ii) a cheap, local way to undo your own work if you guessed wrong about not needing broader coordination. Latch crabbing is simply this general pattern specialized to B+Trees; the optimistic Bayer-Schlonik variant (§9) is the same pattern applied one level up — betting that you mostly won't need even the local coordination, and falling back to it cheaply when you do.
5. **Boundary conditions this reveals**: the whole scheme depends on structural changes only ever propagating to the *immediate* parent — a data structure where a local change could silently ripple two or more levels up without the intervening node's own state reflecting it (an invariant B+Trees are specifically designed to preserve) would break the entire "check only your immediate neighbor" argument. Likewise, the no-wait policy's soundness depends on operations being short and retry being cheap; the lecture itself flags that this breaks down for very large write sets (a thread that touched millions of records has an expensive abort) and for extreme single-key contention (where no latching scheme at all can create parallelism that doesn't exist in the workload itself).

## Visual representation

### Latch crabbing descent (insert requiring a split)
```mermaid
sequenceDiagram
    participant T as Thread
    participant A as Root (A)
    participant B as Node B
    participant C as Node C
    participant F as Leaf F

    T->>A: acquire write latch
    T->>B: acquire write latch
    Note over B: B has room for a bubbled-up key → SAFE
    T-->>A: release latch (safe to drop ancestor)
    T->>C: acquire write latch
    Note over C: C has room for a bubbled-up key → SAFE
    T-->>B: release latch
    T->>F: acquire write latch
    Note over F: F is FULL → must split, NOT safe
    Note over T: keep latch on C (F's parent) — split will push a key into C
    T->>F: split F, create new leaf, update C's guidepost
    T-->>C: release latch (done modifying C)
    T-->>F: release latch
```

### Latch state machine for one node (no-wait / kill-yourself policy)
```mermaid
flowchart TD
    Free[Unlatched] -->|acquire read, no writer holds it| ReadHeld[Held — Read mode]
    Free -->|acquire write, nobody holds it| WriteHeld[Held — Write mode]
    ReadHeld -->|more readers acquire| ReadHeld
    ReadHeld -->|writer requests, must wait/deny| Free
    WriteHeld -->|holder releases| Free
    ReadHeld -->|all readers release| Free
    Free -->|requester can't get latch it needs| Abort[Requester: undo write set, release all held latches]
    Abort -->|restart traversal from root| Free
```

## Worked example — built directly in your vault
Built `Examples/Lecture10-latch-crabbing-sim.py`: a runnable, single-process Python simulation of latch crabbing over a small in-memory B+Tree-like structure. It models each node as carrying its own reader-writer latch object (acquire_read/acquire_write/release, with simple reference counting — no real OS threads needed to demonstrate the *protocol's* bookkeeping), implements the "is this node safe?" predicate separately for insert and delete per §8's rules, traces a root-to-leaf descent releasing ancestor latches exactly when each node is proven safe (printing each acquire/release so you can watch the crabbing pattern step by step), and includes a small assertion-based self-check confirming that a full-leaf insert correctly retains the parent latch while a non-full-leaf insert releases it immediately — mirroring the lecture's own "insert 45 vs. insert 25" contrast in §8.

## Real-world implementation guide
You work with Spring/JPA over Oracle and MongoDB day to day — you will essentially never hand-roll a latch yourself, but this lecture explains the concurrency primitives sitting underneath index structures you already depend on, and gives you a vocabulary for distinguishing "this is a latch problem" from "this is a lock/transaction problem" when diagnosing production issues:

1. **MongoDB (WiredTiger)**: WiredTiger's B-tree pages use exactly this kind of internal latching (it calls them "page locks," which — per §2's OS-vs-DB terminology clash — is the same concept as this lecture's "latch") to protect physical page structure, layered underneath MongoDB's separate, logical document-level locking. When you see "ticket" exhaustion or write-conflict retry errors in MongoDB under high concurrency, that's the logical layer (locks) — the physical layer (latches) this lecture covers is normally invisible unless you're reading WiredTiger's own internals/metrics.
2. **Oracle**: Oracle explicitly distinguishes **latches** (lightweight, internal, no queuing — Oracle's own docs literally use this lecture's vocabulary) from **enqueues/locks** (higher-level, queued, used for row/table-level contention). "Latch free" wait events in an AWR report are physical-layer contention exactly like this lecture describes — usually fixed by reducing hot-spot contention (e.g., sequence caching to avoid everyone hammering one index leaf for the next ID) rather than anything at the application/transaction level.
3. **Any high-concurrency index you design**: the single most transferable idea is the "safe node" check (§8) — whenever you design any concurrent tree/graph mutation protocol (even outside a DBMS, e.g., a custom in-memory cache with a tree index), ask whether "can this node's change propagate upward" is a purely local, cheap-to-check fact; if yes, a crabbing-style protocol is a strong default; if a change could ripple arbitrarily far upward, you need a fundamentally different (likely much more expensive) coordination scheme.
4. **Diagnosing "random" intermittent NullPointerException-style bugs in any hand-rolled concurrent cache/index your own team writes**: this lecture's hazard scenario (§7 — a reader following a now-stale pointer after a concurrent rebalance) is the exact shape of bug that shows up as a rare, hard-to-reproduce crash under load; the fix is never "add more synchronized blocks everywhere" but specifically "prove, before releasing any lock/latch, that nothing you still need could have changed."

Checklist for this week:
- [ ] Find one high-concurrency index or cache your team owns (application-level LRU cache, custom in-memory index, etc.) and ask whether it has any protocol at all for "is it safe to release this part of the structure" — most hand-rolled caches just use one big lock and never ask this question.
- [ ] If you operate Oracle in production, check whether "latch free" ever shows up in an AWR/ASH report for a hot table, and if so, identify which specific latch (it's usually named) is contended.
- [ ] Re-read the lecture's §2 distinction (latch vs. lock) before Lecture 15+ covers locks/transactions in depth — the vocabulary split is foundational and easy to blur if you don't anchor it now.

## What the source doesn't tell you — community perspective (2019–2025)
- **Optimistic Lock Coupling (OLC)**, the technique the lecture name-drops as used by "some German systems" (§5) without detail, is a real, published, highly-cited alternative to the reader-writer latches this lecture builds crabbing on top of. Instead of a reader acquiring any latch at all, each node carries a single monotonically-increasing **version counter**; a reader reads the node unsynchronized, then re-checks the version counter afterward — if it hasn't changed, the read was valid; if it has, the reader retries. This removes essentially all reader-side latch overhead and scales far better under high read concurrency than lock-coupling (the paper reports up to 4x better throughput, and beats the lock-free Bw-tree described below in their benchmarks). It underlies the LeanStore and Umbra research database systems from TU Munich (the same research lineage that produced several ideas referenced elsewhere in this course). *(Source: Leis, Kemper, Neumann et al., "Optimistic Lock Coupling: A Scalable and Efficient General-Purpose Synchronization Method," IEEE Data Engineering Bulletin, 2019 — http://sites.computer.org/debull/A19mar/p73.pdf)*
- **The Bw-Tree** (Microsoft Research) takes latch-freedom even further than OLC: instead of latching a node to modify it, a writer prepends an immutable "delta record" describing the update and atomically swaps an indirection-table pointer (via compare-and-swap — the exact same CAS primitive this lecture introduces in §5) to point at the new delta-plus-base-node chain, so readers and writers never block each other at all. It ships inside Microsoft SQL Server's in-memory **Hekaton** engine and (per related Microsoft publications) influenced Azure Cosmos DB's index design — direct evidence that fully latch-free structures are production-proven at scale, not just research curiosities. *(Source: Levandoski, Lomet, Sengupta, "The Bw-Tree: A Latch-Free B-Tree for Log-Structured Flash Storage," IEEE Data Engineering Bulletin, 2013 — http://sites.computer.org/debull/A13june/bwtree1.pdf)*
- **OLC itself has a known scalability ceiling that a 2023 paper directly measures and fixes.** Under heavy write contention on many-core machines, standard optimistic lock coupling's retry-on-conflict behavior can "collapse" — unbounded retries cause throughput to fall off a cliff rather than degrade gracefully, the opposite of what you'd want from an "optimistic, scales great" technique. The fix proposed (OptiQL) adds an MCS-style (§5's queue-based lock, mentioned by name in the lecture) fair queuing discipline on top of OLC's version-counter read path, recovering up to ~4x higher throughput under contention for both B+Trees and the ART trie index, while keeping OLC's fast uncontended read path. This is a genuinely current (post-lecture) data point on exactly the kind of "it depends on the workload" trade-off Pavlo repeatedly punts on in §6/§8. *(Source: Wang et al., "OptiQL: Robust Optimistic Locking for Memory-Optimized Indexes," SFU/CMU research — https://www.cs.sfu.ca/~tzwang/optiql.pdf)*

## Deeper commentary — how this applies to your setup specifically
Given your background running Spring/JPA against Oracle and MongoDB in production, the most transferable habit from this lecture is the discipline of asking "is this a physical (latch-layer) problem or a logical (lock-layer) problem?" before reaching for a fix. A classic mistake in application code that hand-rolls any kind of shared in-memory cache or index (a local `ConcurrentHashMap`-backed tree, a custom LRU, a Caffeine cache with a manually-maintained secondary index) is to treat *all* concurrency bugs as "need more synchronization," when the lecture's own hazard case (§7) shows the opposite failure mode is just as real: holding latches *too long* (serializing unnecessarily, killing throughput) versus releasing them *too early* (before proving safety, risking the stale-pointer bug). The "safe node" check (§8) is the generalizable lesson: before you release any guard on a structure you're about to stop protecting, ask explicitly what invariant you're relying on staying true, and whether anything else in the system could still violate it. This maps directly onto reviewing any PR that touches a shared, mutable, tree- or graph-shaped cache in your own codebase — the review question isn't "is there a lock here," it's "can you prove, locally, that releasing this lock here can't be invalidated by something you haven't checked."

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Run the checklist items in the Real-world implementation guide above against at least one production system or codebase you own.
- [ ] Before Lecture 15 (locks/transactions), make sure you can state from memory, in one sentence each, the difference between a latch and a lock, and why latch deadlocks are the implementer's problem while lock deadlocks are the DBMS's problem.
- [ ] Read and run `Examples/Lecture10-latch-crabbing-sim.py`, then manually trace through the "insert 25, split required" example from §8 using the simulation's print trace to confirm your mental model matches it exactly.

## Questions / things to decide for your own vault
- Whether to extend `Examples/Lecture10-latch-crabbing-sim.py` with real Python `threading` (not just a single-process simulation of the protocol's bookkeeping) once Project 2's actual concurrent B+Tree implementation is also in the vault, so the two compose into one genuinely multi-threaded toy example.
- Whether the Optimistic Lock Coupling research (community-perspective section) is worth a dedicated companion note of its own, given how directly it extends this lecture's §5/§9 material and how often OLC/LeanStore/Umbra are likely to recur later in 15-721-adjacent material.

## Practice
- Exercises: [[Lecture 10 - Exercises]] · Answers: [[Lecture 10 - Exercises - Answers]]
- Quiz: [[Lecture 10 - Quiz]] · Answers: [[Lecture 10 - Quiz - Answers]]
- First-principles assignments: [[Lecture 10 - First-Principles Assignments]] · Answers: [[Lecture 10 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cmu-db/lecture10` — see [[CMU Intro to Database Systems - Flashcards]]

## Sources (external, beyond the original material)
- [Leis, Kemper, Neumann — "Optimistic Lock Coupling: A Scalable and Efficient General-Purpose Synchronization Method" (IEEE Data Engineering Bulletin, 2019)](http://sites.computer.org/debull/A19mar/p73.pdf) — the "German systems" optimistic-lock-coupling technique the lecture name-drops without detail
- [Levandoski, Lomet, Sengupta — "The Bw-Tree: A Latch-Free B-Tree for Log-Structured Flash Storage" (IEEE Data Engineering Bulletin, 2013)](http://sites.computer.org/debull/A13june/bwtree1.pdf) — fully latch-free B-tree shipped in Microsoft SQL Server's Hekaton engine
- [Wang et al. — "OptiQL: Robust Optimistic Locking for Memory-Optimized Indexes" (SFU/CMU research)](https://www.cs.sfu.ca/~tzwang/optiql.pdf) — 2023 paper measuring OLC's contention collapse and proposing an MCS-queue-based fix

## Footnotes
[^1]: Graefe, Goetz. "Modern B-Tree Techniques" — the source of the locks-vs-latches comparison table Pavlo presents at 11:41–12:18, distinguishing latch modes/scope/deadlock-handling from the equivalent lock concepts.
[^2]: Torvalds, Linus. Linux kernel mailing list post (circa 2020), "I repeat, do NOT use spinlocks in user space, unless you really know what you are doing" — quoted/paraphrased by Pavlo at 17:03–17:36 as the explicit counter-position the database community's latch-implementation philosophy argues against.
[^3]: Bayer, Rudolf, and Schlonik [sp., per the lecture's spoken transcript] — originators of the optimistic latch-crabbing variant described in §9, developed some years after Bayer's original 1970s B+Tree work at Boeing (with a CMU co-inventor), referenced by Pavlo at 56:29–56:51 without a specific citation given in the transcript.

## Claude's pick — what I'd flag as most important
- The latch-vs-lock distinction (§2) is the single idea with the longest half-life from this lecture — it's the conceptual hinge the rest of the semester's concurrency-control material (Lectures 15+) pivots on, and it's exactly the kind of distinction that's easy to blur in casual engineering conversation ("just add a lock") without this lecture's vocabulary.
- The "safe node" predicate (§8) generalizes far beyond B+Trees — it's a reusable pattern for *any* concurrent mutation of a hierarchical structure: find the smallest, purely-local fact that proves "nothing above me needs protecting anymore," and you've found your crabbing protocol.
- The no-wait/kill-yourself policy (§10) is the most quietly profound engineering decision in the lecture — it trades a theoretically "nicer" (wait-based) design for one that's radically simpler to implement correctly *because* there's no centralized coordinator, which is a recurring theme of this entire course's design philosophy (decentralization over central coordination, consistently chosen even when it costs some efficiency).

## Related
- Previous: [[Lecture 9 - Vector Indexes Inverted Indexes Skip Lists and Bloom Filters]]
- Next: [[Lecture 11 - Sorting and Aggregation Algorithms]]
- MOC: [[CMU Intro to Database Systems - MOC]] *(not yet built — pending remaining lectures)*
