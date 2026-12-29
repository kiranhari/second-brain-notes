---
title: "Lecture 1 — Introduction"
book: "[[MIT 6.824 Distributed Systems - MOC|MIT 6.824 Distributed Systems]]"
chapter: 1
tags: [book-notes, distributed-systems, mapreduce, course-notes]
status: done
---

# Lecture 1 — Introduction

> [!cite] Source reference
> *MIT 6.824: Distributed Systems (Spring 2020)*, Lecture 1: Introduction. Instructor: Robert Morris, MIT CSAIL. Video: [MIT 6.824 Distributed Systems (Spring 2020) — YouTube playlist](https://www.youtube.com/playlist?list=PLrw6a1wE39_tb2fErI4-WkMbsvGQk9_UB), video 1/20, published 7 Feb 2020. Course site: https://pdos.csail.mit.edu/6.824/. Fetched (transcript extracted) 2026-12-28. This note is built from the lecture's full auto-generated transcript, not a secondhand summary.

> [!summary] One-line takeaway
> Distributed systems trade a single easy-to-reason-about computer for many unreliable, concurrently-executing ones, purely to buy scalable performance, fault tolerance, or physical/security separation that a single machine can't give you — and MapReduce is the course's first case study in how to hide that complexity behind a programmer-friendly abstraction.

## Why this matters
This is lecture 1 of 20 — everything else in the course (RPC, Raft, GFS, Zookeeper, Spanner, Bitcoin, etc.) is a deeper instance of the three cross-cutting themes introduced here: **scalability**, **fault tolerance**, and **consistency**. MapReduce is chosen as the opening case study because, as Morris says, it "illustrate[s] most of the ideas that we've been talking about" — it's a complete, real system (used at Google on tens of terabytes of web data) small enough to explain in under an hour.

## Direct quotes from the source
> [!quote] On what a distributed system is
> "the core of it is a set of cooperating computers that are communicating with each other over network to get some coherent task done"

> [!quote] On why distributed systems are a last resort
> "if you're designing a system... you need to solve some problem — if you can possibly solve it on a single computer... you should do it that way... distributed systems [are] not simpler"

> [!quote] On the economics of scalability
> "you can buy computers with just money... [the alternative is] you have to pay programmers to restructure your software... that's an expensive way to go"

> [!quote] On why failures are routine at scale
> "with a thousand computers that means you're going to have like about three computer failures per day"

> [!quote] On MapReduce's one real limitation, raised live by a student
> "it's great if the algorithm you need to run is easily expressible as a map followed by this sort of shuffling of the data by key followed by a reduce... many people want to run much longer pipelines... with MapReduce you have to sort of cobble that together from multiple distinct MapReduce jobs"

## The chapter in full (so you never need to go back to the source)

### 1. What a distributed system is, and why anyone builds one (0:00–7:08)
A distributed system is a set of cooperating computers communicating over a network to accomplish one coherent task — storage for big websites, big-data computation (MapReduce), peer-to-peer file sharing. Morris is explicit that this is a *last resort*: if a problem can be solved on one computer, do that — it's always easier, and distributed systems are strictly *harder* to build, not simpler. People are driven to multiple computers for exactly four reasons:

1. **Performance** — parallelism across many CPUs, memories, and disk arms, to get work done faster than one machine could.
2. **Fault tolerance** — if two computers do the same job, one failing lets you cut over to the other.
3. **Physical necessity** — some problems are inherently spread out in space (a bank in New York and a bank in London both need their own computer, and those computers must talk to reconcile a transfer).
4. **Security isolation** — splitting computation across machines so that code you don't fully trust (buggy or malicious) is confined to its own machine, talking to you only over a narrow, defined protocol.

The course's main focus is reasons 1 and 2 (performance and fault tolerance); the other two surface incidentally through the constraints of the case studies studied later.

**Why distributed systems are hard** — four compounding reasons:
- **Concurrency** — many parts execute at once, so you inherit every hard problem of concurrent programming (races, timing-dependent bugs).
- **Partial failure** — a single computer basically either works or it's down. A system of many computers can have *some* parts fail while others keep running, or the network itself can partially fail while every computer is fine. This is qualitatively different from single-machine failure modes.
- **Tricky performance scaling** — the original motivation (buy N computers, get N× the performance) is surprisingly hard to actually achieve; there are "a lot of roadblocks."
- (The fourth, implicit, reason threaded throughout the rest of the lecture: once you have multiple copies of data for either performance or fault-tolerance reasons, you now have to define what consistency even means.)

Why take the course at all: the problems are technically interesting, some have good known solutions and some don't (research opportunity), distributed systems now underpin huge amounts of real infrastructure (websites, "entire warehouses full of computers"), and the course has a hands-on lab sequence (Labs 1–4) where you build real, if simplified, distributed systems.

### 2. Course logistics (7:08–17:33)
- **Staff**: Robert Morris (lectures) + TAs (office hours, lab support).
- **Components**: lectures, one paper to read per lecture (mix of classic and modern papers — today's is the original 2004 MapReduce paper), two exams (midterm before spring break, final during finals week), 4 programming labs, and an *optional* final project (in place of Lab 4) done in teams of 2–3, proposed to staff for approval, demoed on the last day of class with a written report.
- **Reading discipline**: one paper/week, due with a submitted answer *and* a submitted question by midnight the night before lecture — lectures assume you've already read the paper, since there isn't time in class to both explain the paper and discuss what it means.
- **Exams**: focus mostly on the papers and labs; 20 years of old exams + solutions are posted and are the recommended way to prepare, since questions recur across years (same papers get re-asked about).
- **The four labs** (programming, in Go):
  1. **Lab 1 — MapReduce**: implement your own simplified version of the paper discussed in this lecture. Due the following Friday.
  2. **Lab 2 — Raft**: implement the Raft consensus algorithm, which (in theory) can make *any* system fault-tolerant via replication, including automatic cutover/failover if a replica fails.
  3. **Lab 3 — Fault-tolerant key/value server**: use your Lab 2 Raft implementation to build a replicated, fault-tolerant key/value store.
  4. **Lab 4 — Sharded key/value service**: clone your Lab 3 server into multiple independent *replicated groups*, splitting ("sharding") the key space across them to get parallel speedup, while migrating chunks of data between groups as they come and go, without dropping data.
  - *(Optional alternative to Lab 4: a self-proposed project in the same spirit as the course's case studies.)*
- **Grading on labs**: you get the exact test suite the staff uses (no hidden tests) — pass all tests, get full score. The catch: these are genuinely hard to debug because concurrency + distribution produces strange, non-reproducible failures, so Morris explicitly warns **start labs early**, don't leave them to the last moment.
- A student asks how grading weights are split; Morris doesn't recall exactly but confirms it's on the course website, and that **the labs are the single most important graded component**.

### 3. Core infrastructure concepts: storage, computation, communication (17:33–21:04)
The course frames everything as **infrastructure** (what this course builds) vs. **applications** (what other people — "the customer" — build on top of that infrastructure). Three kinds of infrastructure recur:
- **Storage** — the course's biggest focus, because it's a well-defined, useful, relatively simple abstraction that people have gotten good at making replicated, fault-tolerant, and high-performance.
- **Computation** — e.g., MapReduce (today's topic).
- **Communication** — a *tool* the course mostly just consumes (e.g., calling it to move data between machines), not a topic studied for its own sake (that's the domain of a different course, 6.829).

**The dream (rarely fully achieved)**: build an interface to distributed storage/computation that *looks and behaves* exactly like the simple, familiar non-distributed version (e.g., a plain file system) — hiding the distributed machinery underneath entirely. The course tracks how close different real systems get to this dream.

### 4. Scalability and performance (21:04–29:07)
Two general topics recur across almost every paper in the course:

**Implementation tools.** RPC (remote procedure call) — masks the fact that you're really communicating over an unreliable network. Threads — a technique to harness multi-core hardware and, more importantly for this course, to structure concurrent operations in a way that simplifies the programmer's mental model; because threads are used heavily, concurrency control (locks, etc.) becomes a necessary companion topic. These tools surface throughout the papers but hit hardest in the labs, where you must actually build working distributed code.

**Scalability ("scalable speedup")**: if solving a problem with 1 computer takes time T, and buying a 2nd computer lets you solve it in T/2 (or handle 2× the problem instances per minute), that's scalable speedup — "a huge hammer," because it means you can buy your way to more performance with money rather than paying engineers to hand-optimize software. The canonical illustration: a website starts on one computer (web server + database). As traffic grows, you add web servers (easy — if each web server's load on the database stays low, you can add many web servers with near-linear speedup, since e.g. PHP/Python inefficiency doesn't matter as long as the *database* isn't the bottleneck). But **scalability is rarely infinite**: eventually the database itself becomes the bottleneck, and adding more web servers stops helping — you've simply *moved* the bottleneck from the web tier to the database tier. At that point, splitting/refactoring a single database across multiple machines is real, often awkward, design work — and this is exactly the scenario (a single-database system running out of gas) that motivates many of the storage systems studied later in the course.

### 5. Fault tolerance (29:07–37:03)
**Why scale changes the failure calculus**: a single, well-run computer can stay up for years (Morris: "I have servers in my office that have been up for years without crashing"). But at the scale of *thousands* of computers, even if each one individually has a 1-year MTBF, you get roughly **3 failures per day** across the fleet. Big distributed systems turn "a failure so rare you can ignore it" into "a failure that is essentially constant" — there is *always* something broken (a crashed machine, a flaky network cable, an overheated switch). This means fault-tolerance can't be an afterthought; it has to be designed in from the start, so that application programmers don't each need their own bespoke failure-handling story.

**Two flavors of fault tolerance** (not mutually exclusive):
- **Availability** — the system keeps providing full, undamaged service *despite* certain failures (e.g., one of two replicas crashes, the other keeps serving). Availability is always bounded: available "up to" some number of simultaneous failures; beyond that threshold, service stops.
- **Recoverability** — a weaker guarantee: the system may *stop* responding entirely when something breaks, but once repaired, it resumes with no loss of correctness, as if nothing bad had happened (requires persisting state to survive the outage, e.g. to disk). A well-designed available system is usually also recoverable once failures exceed its availability threshold.

**The two biggest tools for fault tolerance**:
1. **Non-volatile storage** — survives power loss/crashes (disk, flash/SSD); used to checkpoint or log state. The historical cost: moving a disk arm / waiting for platter rotation is "agonizingly slow" relative to GHz CPUs; flash is much better but still requires careful engineering for good performance. A large fraction of "fault-tolerant system design" work is clever avoidance of unnecessary non-volatile writes.
2. **Replication** — multiple copies of system state. The fundamental hazard baked into every replication design studied later in the course: replicas can accidentally **drift out of sync** and silently stop being true replicas of each other. Managing replicated copies correctly is "pretty complex," and is the entire subject of Lab 2 (Raft).

### 6. Consistency (37:03–46:44)
Consistency is the *specification* for what distributed operations are allowed to mean, and it matters specifically because replication (for performance or fault tolerance) or caching creates multiple, potentially divergent, copies of the same logical data.

**Worked failure scenario** (a key/value store with `put(key, value)` and `get(key)`, 2 replicas): a client's `put(1, 21)` reaches replica A, but the client crashes before sending the same `put` to replica B — so A now holds `1→21` while B still holds the stale `1→20`. A later `get(1)` may now return 21 or 20 *depending on which replica answers* — and even a "always ask the primary first" rule degrades under fault tolerance, since you must fail over to the backup when the primary is down, which can expose the stale value. Without a precise spec, there's no way to say whether this behavior is "wrong."

**Strong consistency** — a `get` is guaranteed to return the value of the most recently completed `put`. Correct-feeling, but expensive: implementing it generally requires either the reader or the writer (or both) to consult *every* replica before answering, because you can't otherwise be sure which replica (if any) holds the latest write.

**Weak consistency** (many different flavors exist) — makes no such guarantee; a `get` may return a stale value for an unbounded amount of time after a `put`. Attractive specifically because it avoids the communication strong consistency requires.

**Why this tradeoff becomes brutal at scale/distance**: for genuine fault tolerance, you want replica failures to be as *independent* as possible — co-locating two replicas in the same rack means one dropped power cable kills both. The fix is geographic separation (different cities, even different continents), so a correlated disaster (earthquake) can't destroy both copies. But geographic separation means speed-of-light latency: tens of milliseconds to reach a replica across a continent. If strong consistency requires consulting every replica on every operation, and your CPU executes ~1 billion instructions/second, you're burning 10-30 **million** instructions' worth of time waiting on every single `put`/`get`. This is *the* reason weak-consistency research exists: to get useful semantics while updating/consulting only the *nearest* copy, avoiding this cross-datacenter round trip.

### 7. MapReduce case study (46:44–end)
**The problem Google had (circa 2004)**: huge computations (e.g., building a web index, or running link analysis to rank pages) over tens of terabytes of crawled web data — equivalent in cost to sorting the entire dataset, which would take weeks/months/years on one machine. Google needed to run such jobs on thousands of machines so they'd finish quickly. The old approach — have skilled distributed-systems engineers hand-write bespoke distributed code for every analysis — was wasteful of scarce, specialized engineering talent; Google wanted *any* engineer, not just distribution experts, to be able to write giant distributed computations easily.

**The abstraction**: the programmer writes only two ordinary, sequential functions — `Map` and `Reduce` — that know *nothing* about distribution, networks, or failure. The MapReduce framework (master + many worker processes) handles everything else.

- **Map(key, value) → list of (key, value) pairs.** Input is pre-split into many files/chunks (e.g., big files of crawled web pages). Map runs on each chunk *independently and in parallel* — an "obvious" source of parallelism, since each Map call only looks at its own input.
- **Word-count walkthrough** (the canonical simplest MapReduce job): `Map(filename, contents)` ignores the filename, splits `contents` into words, and emits `(word, "1")` for every occurrence. E.g. input1 = "a b" → emits `(a,1),(b,1)`; input2 = "b" → emits `(b,1)`; input3 = "a c" → emits `(a,1),(c,1)`.
- **Terminology**: the whole computation is a **job**; one call to Map or Reduce is a **task**; a job consists of many map tasks and many reduce tasks.
- **The grouping step**: the framework collects *every* emitted instance of a given key — across every map task, wherever it ran — and hands the complete list to exactly one call to `Reduce` for that key. For word count: `Reduce(key, values)` doesn't even need to inspect the values (they're all `"1"`), just count how many there are — e.g. `Reduce("a", ["1","1"]) → 2`.
- **Key properties that make this safe to parallelize**: every Map invocation must be a pure function of its own arguments only (no shared state, no side effects) — this is what lets the framework run and re-run Map calls anywhere, in any order, concurrently.
- **Chaining jobs**: real usage routinely feeds one MapReduce job's output as the next job's input (e.g., Google's PageRank, an iterative algorithm that converges only after running MapReduce multiple times). This is flagged as a genuine limitation: MapReduce is excellent when an algorithm is naturally expressible as one map → shuffle → reduce pass, but a longer, multi-stage pipeline has to be manually "cobbled together" from several distinct MapReduce jobs, each one aware of the data format the next stage needs. More advanced systems (studied later in the course) let you specify a whole pipeline and have the framework optimize it end-to-end.

**How it actually runs, mechanically** (walking Figure 1 of the paper):
1. A **master** server tracks, e.g., 5,000 input files and farms out map *invocations* to **worker** servers ("worker 7, run map on this input file").
2. Each map worker reads its input file, calls the user's `Map` function, and every time `Map` calls `emit`, the worker process **writes that output to its own local disk** — accumulating all keys/values produced by maps run on that worker.
3. Once map tasks finish, the framework must **shuffle**: to run `Reduce` for key "a", the reduce worker has to contact *every* other worker server, ask it to find all locally-stored instances of key "a" among its map output, and send them over the network. This is real, unavoidable network communication — reduce can't start until it's collected everything.
4. Once a reduce worker has gathered all values for its assigned key(s), it calls the user's `Reduce` function; `Reduce`'s own `emit` writes final output to **GFS** (Google File System), a distributed/replicated cluster file system.
5. **Where input/output actually live**: both are files in GFS. GFS automatically splits any big file into 64MB chunks, spread evenly across all available servers — meaning a 10TB crawled-web file is already pre-distributed, so a 1,000-worker MapReduce job can read it with 1,000-way parallel read throughput "for free."

**The 2004-era network bottleneck, and the tricks played to avoid it** (this is the paper's actual central engineering problem, not an incidental detail):
- GFS servers and MapReduce workers ran on the *exact same* 1,000 physical machines.
- The master deliberately scheduled each map task on (or near) the machine that already held its input file on local disk — making that "arrow" (worker ← input data) a **local disk read**, not a network transfer, whenever possible.
- Map output is written to the *local* disk of the machine that ran the map — again no network cost at write time.
- The **shuffle step is unavoidably networked**: grouping by key means physically moving every map-emitted key/value pair from "stored by row, by the map that produced it" to "stored by column, by the reduce that needs it" — Morris calls this transformation (row-storage → column-storage) genuinely the expensive part of MapReduce.
- **Why this mattered so much**: Morris worked out, from the paper's own evaluation numbers (~2,000 machines sharing one root network switch), that each machine's *share* of total network capacity was only ~50 megabits/second — tiny next to disk or CPU speed. This single root-switch bottleneck is why the paper's design goes to such lengths to avoid network traffic wherever physically possible.
- Reduce output is *also* written to GFS — and because GFS always keeps 2–3 replicated copies of everything (for fault tolerance, independent of MapReduce's own concerns), writing reduce output requires at least one more hop across the network no matter how cleverly you schedule things.
- **How this has changed since 2004**: modern datacenter networks use many root switches (not one), with traffic spread across them, giving far more aggregate throughput — so it's no longer worth the complexity of co-locating compute with data the way the original paper did. Morris notes Google itself stopped using MapReduce "a few years ago" (as of 2020) specifically because this network-avoidance obsession stopped paying for itself once networks got fast.

## Core concepts (quick-scan version)

| Concept | One-line definition | Where it recurs later in the course |
|---|---|---|
| Scalable speedup | N× the computers → N× the throughput, without reprogramming | Every system in the course; the recurring design goal |
| Availability | System keeps full service despite some failures | Raft, replicated key/value systems (Labs 2–4) |
| Recoverability | System may pause on failure but resumes correctly after repair, no data loss | Non-volatile logging/checkpointing designs throughout |
| Strong consistency | `get` always returns the most recently completed `put`'s value | Raft, Spanner, distributed transactions |
| Weak consistency | `get` may return a stale value for an unbounded time | CRAQ, COPS, causal consistency, cache-consistency lectures |
| Partial failure | Some components fail while others keep working — unique to multi-machine systems | Fault-tolerance design throughout the course |
| Map | Pure function: (key, value) → list of (key, value) pairs, run independently per input chunk | Lab 1 |
| Reduce | Function called once per unique key, given *all* values emitted for that key | Lab 1 |
| Shuffle | The networked step that regroups map output by key for reduce | Lab 1; the performance-critical step of any MapReduce-like system |
| GFS | Google's distributed, replicated, chunked (64MB) cluster file system underlying MapReduce's I/O | Lecture 3 (GFS, dedicated lecture) |

## Explain it simply (the Feynman test)
Imagine you and 999 friends are each handed a phone book and told "count how many times the name 'Smith' appears across all of our phone books combined." You can't do it alone — too many books — so you split the work:
1. **Map step**: everyone flips through their *own* phone book and, every time they see a name, shouts out "I saw [name]!" — they don't try to count anything themselves, they just report raw sightings. This is like a librarian ("Map") skimming one shelf and shouting out every book title they see, one at a time — not caring yet what the final tally will be.
2. **Shuffle step**: a separate team of "sorters" stands between everyone and collects all the "I saw Smith!" shouts from *everyone*, no matter who shouted them, into one pile labeled "Smith," a different pile labeled "Jones," and so on. This is the only part that requires people to physically walk around and hand pieces of paper to each other — like a kid on one side of the room running every "Smith" ticket over to the one friend assigned to count "Smith" tickets.
3. **Reduce step**: the one friend holding the "Smith" pile just counts how many tickets are in it and announces the final number — they never had to look at any phone book themselves.

The genius of this setup is that the 1,000 phone-book-flippers never had to talk to each other (step 1 is "embarrassingly parallel"), and the one "Smith"-counter doesn't care *which* friend originally spotted each Smith (step 3 only needs the count). The only genuinely annoying, "walk around the room" part is step 2 — physically moving everyone's shouted sightings into the right pile. That's exactly why the lecture spends so much time on the *shuffle*: it's the one piece of this whole plan that can't be done by a single person sitting alone at their desk — it is a real cost paid in footsteps (network traffic) every single time.

**Consistency, simply**: imagine you and a friend each keep an identical notebook with everyone's current age. If I tell you "update Alice's age to 30" but my phone dies before I can tell your friend the same thing, your two notebooks now disagree. If someone asks *you* for Alice's age, you'll say 30; if they ask your *friend*, they'll say the old number. "Strong consistency" is the promise that no matter who you ask, you always get the latest answer — which usually means you first have to call around to check everyone's notebook before answering, which takes time. "Weak consistency" just shrugs and says "you might get a stale answer for a while" — faster, but riskier.

## First-principles breakdown

**Claim examined**: "Buying more computers gives you proportionally more performance (scalable speedup)."

1. **Plain restatement**: adding N× the hardware yields N× the useful work done per unit time, with no extra programmer effort.
2. **Decomposition into ground truths**: this can only hold if (a) the workload is genuinely *divisible* into independent pieces that don't need to constantly talk to each other, and (b) whatever single component *does* have to coordinate all the pieces (a shared database, a single master, a single network switch) can keep up with N times the load without itself becoming the limiting factor. Scalability is therefore not a property of "adding computers" in the abstract — it's a property of *how little shared, serializing state the workload requires*.
3. **Empirical vs. narrative**: the lecture's own web-server/database example is itself evidence *against* unconditional scalability, not for it — Morris explicitly walks through the case where it *breaks down* (the database becomes the bottleneck). The "you can just buy computers" framing is true only up to the point where the system's design stops being embarrassingly parallel; past that point it's exactly as true as "you can solve any problem by throwing money at it," which is to say, situationally true and easy to over-generalize from a success story.
4. **Rebuilt plainly**: parallel hardware helps exactly in proportion to how *independent* the units of work are. MapReduce's Map phase scales beautifully because each Map call touches only its own chunk of input; its Reduce phase scales less perfectly because all values for one key must converge on one machine; and the overall job's ceiling is set by whatever single resource every worker must eventually share — in the 2004 paper, that resource was the network's root switch.
5. **Boundary this reveals**: any claim of "N× computers → N× performance" should immediately prompt the question "what's the shared resource that *isn't* being multiplied by N?" — for a web app it's the database; for 2004 MapReduce it was the network switch; for a replicated, strongly-consistent store it's the communication every write must do with every replica. Scalability claims that don't name this shared bottleneck are incomplete.

**Claim examined #2**: "Strong consistency is simply the 'correct' way to build a replicated store; weak consistency is a compromise."

- **Ground truth**: physical information cannot travel faster than light. Two replicas thousands of miles apart cannot both learn about an update in less time than light (realistically, fiber-optic signal) takes to cross that distance — on the order of tens of milliseconds for continental distances.
- **Chain**: if you want both (a) geographically separated replicas (necessary for genuinely independent failure probability — the lecture's own earthquake argument) and (b) a guarantee that every read reflects the very latest write, (b) necessarily requires paying the cross-continent latency cost on every single operation that needs the guarantee. Strong consistency isn't "better but slower" as a design taste — it is a *direct, physical consequence* of insisting on both guarantees simultaneously. You cannot engineer around the speed of light with a cleverer algorithm.
- **Boundary**: this means the real design question is never "should I use strong or weak consistency" in the abstract — it's "which operations in my application can tolerate a stale read, and which genuinely cannot" (e.g., a bank double-spend check almost certainly cannot; a 'likes' counter on a social post usually can). The lecture doesn't say this explicitly, but it falls directly out of combining its own earthquake-independence argument with its own millisecond-latency argument.

## Visual representation

### MapReduce data flow (what the lecture walks through at ~1:02–1:19)
```mermaid
flowchart TD
    subgraph GFS["GFS: input files, split into 64MB chunks, spread across all servers"]
        F1[input file 1]
        F2[input file 2]
        F3[input file N]
    end

    M1[Map task 1\nlocal read, local emit]
    M2[Map task 2\nlocal read, local emit]
    M3[Map task N\nlocal read, local emit]

    F1 -->|local disk read| M1
    F2 -->|local disk read| M2
    F3 -->|local disk read| M3

    M1 -->|writes intermediate\nkey/value pairs to LOCAL disk| D1[(local disk 1)]
    M2 -->|writes intermediate\nkey/value pairs to LOCAL disk| D2[(local disk 2)]
    M3 -->|writes intermediate\nkey/value pairs to LOCAL disk| D3[(local disk N)]

    D1 -->|SHUFFLE: network fetch\nof every key this reducer owns| R1[Reduce task: key A]
    D2 -->|SHUFFLE: network fetch| R1
    D3 -->|SHUFFLE: network fetch| R1
    D1 -->|SHUFFLE: network fetch| R2[Reduce task: key B]
    D2 -->|SHUFFLE: network fetch| R2
    D3 -->|SHUFFLE: network fetch| R2

    R1 -->|network write,\nreplicated 2-3x| OUT[(GFS output files)]
    R2 -->|network write,\nreplicated 2-3x| OUT

    style D1 fill:#333,color:#fff
    style D2 fill:#333,color:#fff
    style D3 fill:#333,color:#fff
```
The only two network-crossing arrows in this whole diagram are the **shuffle** (fetching every instance of a key from wherever it was produced) and the **final write to GFS** (because GFS replicates). Every other arrow is a local disk operation — exactly the optimization the 2004 paper obsessed over.

### Scalability bottleneck (the web-server/database example, 25:21–28:59)
```mermaid
flowchart LR
    U1[Users] --> W1[Web server 1]
    U1 --> W2[Web server 2]
    U1 --> W3[Web server N\n— keep adding these, cheap]
    W1 --> DB[(Single database)]
    W2 --> DB
    W3 --> DB
    DB -.->|"eventually THIS becomes\nthe bottleneck — adding\nmore web servers stops helping"| BOTTLENECK{Scalability\nceiling}
```

### Fault-tolerance spectrum
```mermaid
flowchart LR
    A[No fault tolerance\nany failure = total outage] --> B[Recoverable\npauses on failure,\nresumes correctly after repair]
    B --> C[Available\nkeeps serving through\ncertain failures, no pause]
    C --> D["Available + Recoverable\n(the goal — e.g. Raft-based systems in Lab 2+)"]
```

## Worked example — built directly in your vault
Built `Examples/Lecture1-wordcount-sequential.go`: a single-machine, sequential Go implementation of exactly the `Map`/`Reduce` word-count functions sketched on the whiteboard at ~55:40–58:11, plus a tiny driver that performs the Map → Shuffle (group-by-key) → Reduce pipeline by hand, matching the lecture's own A/B/C worked example (`input1="a b"`, `input2="b"`, `input3="a c"` → `a:2, b:2, c:1`). This is deliberately *not* distributed — no network, no master/worker split, no GFS — so you can see the programmer-facing `Map`/`Reduce` contract in complete isolation before Lab 1 asks you to wrap it in the real distributed machinery (worker processes, master coordination, intermediate files on disk, failure handling) that this file leaves out on purpose.

## Real-world implementation guide
This lecture is conceptual/orientation, not a "go build this in production" unit — but the three cross-cutting questions it raises are ones you can apply to any system you're designing *this week*, including work from your [[project_dsa_architect_roadmap|DSA/System Design roadmap]]:
1. Before reaching for multiple machines/services for a design, explicitly ask: "could this run correctly and fast enough on one machine?" If yes, the lecture's advice is to do that — distributed-by-default is a common and expensive over-engineering trap in system design interviews and real architecture decisions alike.
2. When you *do* design a scaled-out system, name the one shared resource that *isn't* being multiplied by your scale-out (database, lock, queue, cache) — that's where your scalability ceiling actually lives, per the first-principles breakdown above.
3. When a design needs replication, decide *up front* which specific read/write paths need strong consistency and which can tolerate staleness — don't apply one blanket consistency policy to an entire system; identify the few operations (money, inventory counts, unique-ID allocation) that truly need strong guarantees and let everything else go weak for speed.

Checklist for this week:
- [ ] Pick one system you've designed or are designing (work or interview-prep) and write down, in one sentence, what single resource would become its bottleneck first if load grew 100×.
- [ ] For that same system, list which 2–3 operations would break silently under weak consistency, and which would be fine.
- [ ] Skim the actual 2004 MapReduce paper's Figure 1 (referenced repeatedly above) before Lecture 2 — the lecture assumes you've read it.

## What the source doesn't tell you — community perspective (Wikipedia, HN; 2024–2026)
- **MapReduce's novelty was formally disputed.** Database researchers David DeWitt and Michael Stonebraker argued MapReduce's interface was "too low-level," comparable to 1970s-era CODASYL programming, and that 20-year-old parallel database systems (e.g. Teradata) already did equivalent work — disputing the "paradigm shift" framing MapReduce's proponents used. A later (2009) head-to-head benchmark by the same authors found relational databases outperform MapReduce/Hadoop for structured, repeated-query workloads, while MapReduce remains easier to adopt for simple or one-off processing jobs. *(Source: Wikipedia, "MapReduce" § Criticism.)*
- **Google itself walked away from MapReduce.** By 2014, Google's own senior VP of technical infrastructure stated "we don't really use MapReduce anymore," having moved to newer systems (Percolator, FlumeJava, MillWheel) that support incremental/streaming updates instead of MapReduce's pure batch model — directly confirming what Morris mentions near the end of the lecture ("Google sort of stopped using MapReduce a few years ago").
- **The restriction the lecture flags live (a student's question about chaining jobs) is MapReduce's most cited structural weakness.** Iterative algorithms (PageRank-style convergence, many graph algorithms, and multi-pass machine-learning training) don't fit a single acyclic map→shuffle→reduce pass, forcing developers to "cobble together" multiple MapReduce jobs by hand — exactly the shortcoming Morris names at ~1:00:02–1:01:15. This is precisely the gap that successor systems (e.g. Spark, covered later in this course at Lecture 15) were built to close, by keeping data in memory across iterations instead of round-tripping through GFS/disk between every stage.
- **Open question the lecture doesn't resolve**: whether a more "streaming" reduce (processing values as they arrive rather than waiting for the complete batch) could have been built instead — a student asks this almost exactly, and Morris explicitly says he hasn't thought it through, noting only that modern successor systems do move toward stream processing.

## Deeper commentary — how this applies to your setup specifically
This maps directly onto your [[project_dsa_architect_roadmap|DSA + System Design architect roadmap]] (Phase 1) and your stated preference for first-principles depth over pattern-matching: the lecture's framing — scalability, fault tolerance, consistency as the three forces every distributed design balances — is a reusable mental checklist you can run against *any* system-design-interview prompt, not just the specific systems this course covers. Given your 12 years of Java/Spring/Oracle/Mongo background, the most useful translation to hold onto going forward: your intuitions about a single Oracle/Mongo instance's consistency and durability guarantees (ACID transactions, WAL/journaling) are exactly the "single computer, relatively unambiguous put/get semantics" baseline Morris contrasts against — the rest of this course is essentially "what breaks, and what you must now specify explicitly, the moment you replicate or shard that single instance."

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Read the actual 2004 MapReduce paper ("MapReduce: Simplified Data Processing on Large Clusters," Dean & Ghemawat) before Lecture 2 — this lecture assumes it as background.
- [ ] Start thinking about Lab 1 (sequential/distributed MapReduce in Go) early, per Morris's explicit warning that distributed-systems labs produce hard-to-reproduce bugs.
- [ ] Run `Examples/Lecture1-wordcount-sequential.go` yourself and try modifying it to count character frequency instead of words, to confirm you understand the Map/Reduce contract before Lab 1 adds real distribution on top of it.

## Questions / things to decide for your own vault
- Whether to keep a running "bottleneck resource" note per system design problem you tackle in your roadmap — this lecture suggests it as a standing habit, but whether to formalize it as a template is your call.
- Whether you want the optional Lab 1–4 progression simulated later in this course's vault folder (i.e., whether future lecture notes should include "build a toy version of this lab" worked examples, or stay conceptual like this one).

## Practice
- Exercises: [[Lecture 1 - Exercises]] · Answers: [[Lecture 1 - Exercises - Answers]]
- Quiz: [[Lecture 1 - Quiz]] · Answers: [[Lecture 1 - Quiz - Answers]]
- First-principles assignments: [[Lecture 1 - First-Principles Assignments]] · Answers: [[Lecture 1 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/mit-6824/lecture1` — see [[MIT 6.824 Distributed Systems - Flashcards]]

## Sources (external, beyond the original material)
- [MapReduce — Wikipedia](https://en.wikipedia.org/wiki/MapReduce) — criticism section, Google's 2014 move away from MapReduce, and the iterative-algorithm limitation
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers

## Footnotes
[^1]: Dean, Jeffrey; Ghemawat, Sanjay. "MapReduce: Simplified Data Processing on Large Clusters." OSDI 2004. Referenced throughout the lecture as "the paper," and as "Figure 1" for the worker/master architecture discussed at ~1:02:46.
[^2]: Sverdlik, Yevgeniy. "Google Dumps MapReduce in Favor of New Hyper-Scale Analytics System." Data Center Knowledge, 2014-06-25 — source for Google SVP Urs Hölzle's "we don't really use MapReduce anymore" statement, cited via Wikipedia's MapReduce article.

## Claude's pick — what I'd flag as most important
- The three-way framing (scalability / fault tolerance / consistency) is the single most reusable idea in this lecture — it's the lens the rest of the course (and most real distributed-systems design work) gets filtered through.
- The network-bottleneck arithmetic (50 Mbps/machine in 2004) is worth internalizing as a concrete example of "always name the shared resource that isn't scaling with you" — it's the first-principles habit this lecture teaches best by example rather than by stating it outright.
- The live student question about chaining MapReduce jobs is worth lingering on — it's the seed of why Spark (Lecture 15) and the whole "beyond MapReduce" era of big data systems exists.

## Related
- Next: [[Lecture 2 - RPC and Threads]]
- MOC: [[MIT 6.824 Distributed Systems - MOC]] *(not yet built — pending remaining lectures)*
