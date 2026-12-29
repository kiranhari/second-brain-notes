---
title: "Lecture 15 — Big Data: Spark"
book: "[[MIT 6.824 Distributed Systems - MOC|MIT 6.824 Distributed Systems]]"
chapter: 15
tags: [book-notes, distributed-systems, spark, rdd, lineage, big-data, mit-6824]
status: done
---

# Lecture 15 — Big Data: Spark

> [!cite] Source reference
> *MIT 6.824: Distributed Systems (Spring 2020)* — Robert Morris (MIT CSAIL). Lecture 15: "Big Data: Spark." Source: YouTube, `https://www.youtube.com/watch?v=mzIoSW-cInA` (fetched via auto-generated transcript, full 1:08:12 lecture, 15 Apr 2020). Course site: https://pdos.csail.mit.edu/6.824/. Assigned reading: Zaharia et al., "Resilient Distributed Datasets: A Fault-Tolerant Abstraction for In-Memory Cluster Computing," NSDI 2012.

> [!summary] One-line takeaway
> Spark replaces MapReduce's rigid two-stage, disk-round-tripping model with RDDs — immutable datasets built lazily from a recorded, replayable chain of transformations (the lineage graph) — so iterative, multi-step computations can stay in memory and failures are repaired by recomputing only the lost pieces, not by replicating data or restarting from scratch.

## Why this matters
Lectures 1–2 established MapReduce as the baseline big-data model: a fixed two-stage map/reduce pipeline that always reads its input from GFS and always writes its output back to GFS. This lecture names MapReduce's two biggest practical pain points — no native support for multi-stage pipelines, and no support at all for iterative algorithms — and shows the system that fixed both: Spark. The fix is conceptually elegant and reuses an idea this course has leaned on before (deterministic replay for recovery, same spirit as Raft's log replay in Lecture 6/7) but applied to data-parallel batch computation instead of replicated state machines. Spark is also the clearest bridge in the course between "theory lecture" and "tool you've probably already used or will use" — it underlies a huge fraction of real-world data engineering.

## Direct quotes from the source
> [!quote] On what Spark is, in one sentence
> "spark say essentially a successor to MapReduce you can think of it as a kind of evolutionary step in MapReduce"

> [!quote] On why PageRank breaks MapReduce
> "PageRank involves a bunch of sort of distinct steps and worse PageRank involves iteration there's a loop in it that's got to be run many times and MapReduce just has nothing to say about about iteration"

> [!quote] On what a line of Spark code actually does
> "even though it looks like we've typed a line of code that's asking the system to read a file in fact it hasn't read the file and won't read the file for a while what we're really building here with this code... is not causing the input to be processed instead what this code does is builds a lineage graph it builds a recipe for the computation we want"

> [!quote] On when computation actually starts
> "the computations only gonna actually start to happen once we execute what the paper calls an action which is a function like collect for example to finally tell [Spark], oh look I actually want the output now please go and actually execute the lineage graph and tell me what the result is"

> [!quote] On Spark's actual recovery philosophy
> "the fault tolerance we're looking for is more like — well, it's expensive if we have to repeat the computation... but that's irritating, not the end of the world... spark's strategy if one of the workers fails is just to recompute whatever that worker was responsible for"

> [!quote] On why RDDs must be immutable and deterministic
> "that's what allows it to recover from failure by simply recomputing one partition instead of having to start the entire computation from scratch... there have been in the past plenty of proposed... distributed shared memory [systems that] support mutable data and... non-deterministic execution but because of that they tend not to have a good failure strategy"

## The chapter in full (so you never need to go back to the source)

### 1. Why Spark exists: MapReduce's two real limitations
The lecture motivates Spark entirely through a single running example: **PageRank**, Google's algorithm for ranking web pages by importance (from Section 3.2 of the RDD paper). PageRank is explicitly chosen because it is the textbook example of something MapReduce handles badly, for two separable reasons:
1. **Multiple distinct processing steps.** A real PageRank computation needs several logically different stages (parse links, dedupe, group, join, aggregate) chained together — MapReduce gives you exactly one map and one reduce per job, so a multi-stage pipeline means *multiple separate MapReduce jobs*, glued together by hand.
2. **Iteration.** PageRank is inherently a loop: you simulate a random web-surfer repeatedly following links until page-rank estimates converge. MapReduce "has nothing to say about iteration" — there is no built-in looping construct, so an iterative algorithm becomes a *sequence of separate MapReduce jobs*, one per loop iteration, orchestrated externally.
Both problems compound: every one of those externally-chained MapReduce jobs reads its input from GFS/disk and writes its output back to GFS/disk — every stage, every iteration. For a PageRank job with "many iterations," this means rereading and rewriting multiple terabytes of intermediate data, from disk, over and over, even though logically nothing about the *link structure* needs to be re-read every iteration.

### 2. The PageRank example, walked through concretely
- **Input format:** one line per web link, each line holding two URLs — the page containing the link, and the page it links to. The lecture's toy example has just 3 pages (u1, u2, u3) with 5 links total: u1→u3, u1→u1, u2→u3, u2→u2, u3→u1 — small enough to trace by hand.
- **The PageRank model:** each page has an estimated "importance." The algorithm models a user clicking links: with **85% probability** the user follows a randomly chosen link from their current page, and with **15% probability** the user jumps to an arbitrary unlinked page (as if they'd typed a URL directly). PageRank repeatedly simulates this process for every page in parallel/iteratively, pushing each page's current rank fractionally to the pages it links to, until the ranks converge to stable values.
- **Running it live:** the lecturer downloads a precompiled Spark, runs the included PageRank example on the toy 3-page input, and gets back three numbers — one page (u1) ends up with the highest rank. The lecture does not belabor *why* that particular ranking falls out (not the point of the lecture) — the point is *how Spark executes it*.

### 3. RDDs and the lineage graph — Spark's core abstraction
Spark's foundational data structure is the **RDD (Resilient Distributed Dataset)**: an immutable, distributed collection, built only by applying a chain of **transformations** to either raw input or another RDD. The lecture demonstrates this by feeding the PageRank program to the Spark interactive shell **one line at a time** rather than running it all at once, specifically so each step's actual behavior is visible:
1. `sc.textFile(...)` — reads lines from HDFS (Hadoop's GFS-equivalent: large files auto-sharded into many partitions across many servers, typically more partitions than workers, so each worker owns several). **Critically, this line does not actually read anything yet.** Printing the resulting variable doesn't show file contents — it shows that what you hold is a *piece of a lineage graph*, a "recipe" node that says "read this file," not the file's data.
2. Calling **`collect()`** (an **action**) on that variable is what finally forces Spark to go read the file and hand back real results. This is the first concrete demonstration of Spark's **lazy evaluation**: nothing computes until an action is called.
3. Each subsequent line of the program — `map`, `distinct`, `groupByKey`, `join`, `reduceByKey`, `mapValues` — is a **transformation**: it *extends* the lineage graph with a new node, it does not execute anything. Calling `collect()` after any of these intermediate steps (as the lecturer deliberately does, purely for teaching purposes — "you wouldn't ordinarily do that") forces Spark to materialize bytecode for the whole chain so far, pick workers, run it, and fetch results back — and then **throws that materialization away**; nothing is kept from one `collect()` to the next unless the programmer explicitly asks for it (see §5).
4. The lecture repeatedly stresses: **the lineage graph is literally the figure 3 diagram from the RDD paper** — a DAG (never cyclic — a loop in the program just appends more nodes to the graph rather than creating a graph cycle) of transformation stages with data flowing between them. A loop in the *source code* produces a **longer straight-line chain** in the lineage graph, one join+reduceByKey pair per iteration — the loop is unrolled into the DAG, not represented as a cycle.

### 4. Walking the actual PageRank transformation chain
Tracing the concrete calls, in order, as demonstrated live:
1. **`lines = sc.textFile(input)`** — one record per input line, no computation yet.
2. **`links1 = lines.map(s => { parts = s.split(" "); (parts(0), parts(1)) })`** — a **narrow transformation**: splits each line into a (fromURL, toURL) pair. Runs independently per record — no record depends on any other record, so this executes "totally in parallel on all the workers on all their partitions," with zero network communication.
3. **`links2 = links1.distinct()`** — removes duplicate links (if a page links to another page more than once, PageRank should only count it once). This is **not** narrow: finding duplicates across a multi-terabyte, randomly-ordered dataset requires bringing identical records together, which requires a **shuffle** — data physically moves across the network (via hashing each record's key, or possibly a distributed sort; the lecturer is candid that he doesn't know Spark's exact internal choice here).
4. **`links3 = links2.groupByKey()`** — groups all (fromURL, toURL) pairs by `fromURL`, collapsing each page's outgoing links into one record: `(pageURL, [list of pages it links to])`. In principle this is another shuffle-requiring **wide transformation**, but the lecturer flags that Spark can likely optimize it away here: because `distinct` already had to group identical records by key (same key, "fromURL"), the data may *already* be correctly partitioned by the time `groupByKey` runs, letting Spark skip a second shuffle.
5. **`links4 = links3.cache()` (`persist()` in the paper's terminology)** — a critical decision point. Up to here, every `collect()` call the lecturer has made has caused Spark to **recompute everything from scratch**: reread the file, rerun `map`, rerun `distinct`, rerun `groupByKey`. Because `links` will be reused on **every iteration of the PageRank loop**, redoing that chain every single iteration — on potentially terabytes of link data — would be enormously wasteful. `cache()`/`persist()` is the explicit programmer signal: "keep this RDD's materialized result (in memory, by default) and reuse it, rather than recomputing it from the lineage graph each time it's needed." This is presented as **the single biggest practical reason Spark can outperform chained MapReduce jobs on iterative workloads** — MapReduce has no equivalent concept; every MapReduce stage must round-trip through GFS.
6. **Before the loop starts:** `ranks` is initialized — a mapping from every page's URL to an initial rank of 1 (a probability, not a final "rank"). This is NOT mutated in place during the loop — each iteration produces a brand-new RDD (and brand-new lineage-graph nodes), since RDDs are immutable.
7. **Inside the loop, each iteration:**
   - `join(links, ranks)` — combines, per page, its current rank *and* its list of outgoing links into one record. This is a **wide transformation** ("join... needs to join together all keys from both inputs") — but again, the lecturer notes Spark may skip the shuffle if `links` and `ranks` already happen to be partitioned identically by key.
   - `contribs = ...map(...)` — for each page, divides its current rank evenly among the pages it links to, producing one `(targetURL, contributionAmount)` record *per outgoing link* — a narrow, per-record operation.
   - `reduceByKey(_ + _)` — sums up all the rank contributions landing on each target page. This **is** a genuine wide/shuffle transformation: all contributions for a given page, scattered across workers, must be brought together to be summed.
   - `mapValues(v => 0.15 + 0.85*v)` — applies the 85%/15% random-surfer formula to the summed contribution, producing the next iteration's `ranks`. A narrow, local operation.
   - Each pass through the loop body therefore appends exactly **one join + one reduceByKey pair of lineage-graph nodes** (plus the narrow map/mapValues in between) — the loop's iteration count becomes the lineage graph's depth, not a cycle in it.
8. **Only after the loop, the real program finally calls `collect()`** on the final `ranks` — and *that single action* is what triggers Spark to read the input, run every map/distinct/groupByKey/join/reduceByKey/mapValues across every iteration, and ship the final answer back to the **driver** (the paper's term for the machine actually running the Scala/Spark control program that built and triggered the lineage graph).
9. **The payoff, stated explicitly:** this entire multi-stage, iterative PageRank algorithm is about 21 lines of Spark code — doing the work that would otherwise require "many separate MapReduce programs," each round-tripping through GFS.

### 5. Execution model: how the lineage graph actually runs on a cluster
- Spark assumes the input already sits pre-partitioned across HDFS (e.g., 64MB chunks). It tries to place each worker's computation near the HDFS partitions it will read ("might actually try to run the computation on the same machines that store the HDFS data").
- **Narrow transformations stream, they don't batch.** Spark does not read an entire partition and then run `map` on the whole thing — it streams record by record, running as many chained narrow transformations as possible on *each record* before moving to the next, so arbitrarily large partitions never need to be fully buffered. A whole run of consecutive narrow stages therefore collapses into one in-memory, per-record pass per worker — "we've eliminated the reading, writing" that chained MapReduce jobs would otherwise pay between every stage.
- **Wide transformations require an explicit shuffle barrier.** Because a wide transformation (distinct, groupByKey, join, reduceByKey) needs to see *all* records sharing a key — which may be scattered across every worker — Spark must: (a) let every worker finish all the narrow stages it can, bucketing its output by the hash of each record's key (mod the number of downstream workers); (b) only then let the next stage's workers fetch their relevant bucket from every other worker. This is explicitly compared to MapReduce's shuffle: "the implementation is a lot like your implementation of MapReduce." Wide transformations are therefore (a) expensive — potentially all the data crosses the network — and (b) a synchronization barrier — nothing in the next stage can start until every worker finishes the current one.
- **Whole-graph optimization.** Because Spark builds the *entire* lineage graph before executing any of it (unlike a system that executes operator-by-operator as it's declared), it can look across stage boundaries for optimizations: fusing consecutive narrow stages into one pass (already covered above), and — the concrete example given — recognizing that `distinct` and `groupByKey`, both grouping by the same key back-to-back, may only need **one** shuffle instead of two, since the first shuffle already leaves the data correctly partitioned for the second.

### 6. Fault tolerance: recompute, don't replicate
Spark's fault-tolerance bar is deliberately lower than a database's: "it's expensive if we have to repeat the computation... but that's irritating, not the end of the world" — contrasted explicitly with "a database that never loses data."
- **The driver is not replicated.** If the driver machine crashes, the whole job is lost and must be rerun — accepted as low-risk, since any one machine crashing is rare ("every few months").
- **Input data's durability is HDFS's job, not Spark's.** HDFS (like GFS) already replicates input blocks across multiple servers, so a worker failure never risks losing the *original* input.
- **The core recovery strategy: recompute the lost worker's output from the lineage graph.** If a worker dies, Spark re-derives whatever that worker was responsible for by re-running the relevant lineage-graph chain on a different worker, using (ultimately) the durable HDFS input. Because each worker typically owns multiple input partitions, Spark can spread a failed worker's reconstruction work across *several* surviving workers in parallel — one replacement worker per lost partition — rather than dumping all the lost work onto a single machine.
- **The catch with wide dependencies.** Ordinary Spark execution discards each transformation's intermediate output once it's been consumed by the next stage (keeping everything would far exceed memory for a long PageRank-style lineage). This is fine for recovering a chain of purely narrow transformations: just reread the original input and redo the narrow steps. But if the failure happens **after** a wide transformation, recovering the lost worker needs input from *every other partition at that stage* — and those other workers, having already moved past that point, have already discarded exactly that intermediate data. Left unaddressed, this could force recomputing the *entire* lineage graph on *every* worker, all the way back to the original input — "the same amount of work... the same day to recompute a day's computation" — defeating the entire point of partial recovery.
- **Checkpointing is the fix.** The programmer can call `persist()` with an option that tells Spark to additionally **save a transformation's output to HDFS** (not just keep it in memory). After a failure past that point, Spark can reread the checkpointed data straight from HDFS instead of recomputing the entire lineage from scratch. For PageRank specifically, a natural checkpoint target is `ranks` (checkpointed, e.g., only every 10th iteration, trading checkpoint-write cost against how much recomputation a failure forces) — checkpointing *every* iteration would itself be expensive at terabyte scale, so this is a genuine, acknowledged tuning knob.
- **An explicitly unresolved question raised live:** does `cache()` alone (memory-only persistence) also protect against this problem, since it does make a stage's output available afterward? The lecturer is honest that he does not know the definitive answer — the paper doesn't say — but reasons that `cache()` is very likely only "advisory" (data may be evicted under memory pressure, and even if not evicted, a single node losing its cached data still forces exactly the same kind of partial recomputation `persist()`-to-HDFS exists to avoid). His best guess: `persist()` with replication is a firmer guarantee than plain `cache()`, but this is explicitly flagged as the lecturer's own uncertainty, not settled fact.

### 7. Why immutability and determinism are load-bearing, not incidental
The lecture draws a direct causal line from Spark's recovery strategy back to two of RDDs' defining properties:
- **RDDs are immutable**, and **transformations must be deterministic.** This is *why* losing one partition only requires recomputing that one partition, rather than some unbounded, unpredictable amount of related state. If RDDs were mutable or transformations could behave non-deterministically, recomputing a lost piece in isolation might produce a different (inconsistent) result than what the rest of the still-alive computation is expecting.
- **Contrast with distributed shared memory (DSM) systems**, explicitly named by the lecture as the prior-generation alternative: DSM systems support mutable shared data and non-deterministic execution, and "because of that they tend not to have a good failure strategy." The lecture frames this as a historical turning point: on small clusters (~30 years ago, "a big cluster was for computers"), failure probability was low enough that this didn't matter and many computation models seemed equally reasonable. As clusters grew to hundreds or thousands of machines, the probability that *some* worker fails during a long job "really does start to approach one," so **failure-recovery strategy became the dominant design constraint** — and only designs with a cheap, local recovery story (like Spark's recompute-from-lineage) survived that transition. The RDD paper itself makes this exact criticism of DSM systems.

### 8. What Spark is explicitly NOT good for
The lecture closes with honest scoping of Spark's weaknesses, directly from the paper's own framing:
- **Not for transactional/online processing.** Spark is "geared up for batch processing of giant amounts of data" — if you're running a bank processing transfers or balance queries, or maintaining an e-commerce shopping cart, Spark is "just not relevant to that kind of processing." (Spark might still be useful *offline*, e.g., analyzing customer buying-habit history — just not for the live transactional path.)
- **Not natively built for streaming input.** The RDD paper assumes all input is already available as a fixed, finite dataset. Many real workloads are actually continuous streams (e.g., logging every user click to analyze behavior), which the base model has "nothing to say about." The lecture notes this gap was later closed by **Spark Streaming**, a variant that buckets a continuous stream into small batches and runs ordinary Spark-style batch processing on each bucket.

### 9. Closing synthesis
Spark is framed as part of a broader industry shift toward making the **data-flow graph explicit** — thinking of a computation as the figure-3-style DAG of stages and the data moving between them — rather than as an opaque sequence of map/reduce calls. That explicitness is what enables both of Spark's headline wins simultaneously: (a) **optimization** (the whole-graph view lets Spark fuse/skip stages it couldn't otherwise know were redundant) and (b) **fault tolerance** (the same graph is the recipe for recomputing exactly what was lost). The concrete performance wins the lecture attributes to this design: keeping data in memory between transformations instead of round-tripping through GFS/HDFS at every stage boundary, and `cache()`/`persist()` letting the programmer explicitly mark an RDD for reuse — both "easy in Spark and hard to get at in MapReduce."

## Core concepts (quick-scan version)

| Concept | What it means | Why it matters |
|---|---|---|
| RDD (Resilient Distributed Dataset) | Immutable, partitioned, distributed collection built via a chain of deterministic transformations | Spark's core data abstraction; immutability + determinism is what makes cheap partial recovery possible |
| Lineage graph | The DAG of transformations recording how an RDD was derived from its inputs | Both the "recipe" for lazy execution and the recovery mechanism after a failure |
| Transformation | An operation that builds a new RDD from existing ones (`map`, `distinct`, `groupByKey`, `join`, `reduceByKey`, ...) | Lazy — only extends the lineage graph, never executes immediately |
| Action | An operation that actually triggers execution and returns/stores a real result (`collect`, etc.) | The only thing that forces the lineage graph to run |
| Narrow transformation | Operates on each record independently, no cross-partition communication | Streams record-by-record, chains for free, cheap to recompute (just reread input) |
| Wide transformation | Needs records with the same key possibly spread across all partitions (`distinct`, `groupByKey`, `join`, `reduceByKey`) | Requires a shuffle (network move) and acts as a synchronization barrier; expensive to recompute after discard |
| Shuffle | The cross-network data movement a wide transformation requires | Analogous to MapReduce's own shuffle between map and reduce |
| `cache()` / `persist()` | Explicitly marks an RDD's materialized output to be kept (in memory, or on HDFS) rather than discarded after use | The single biggest lever for making iterative algorithms fast in Spark |
| Checkpointing | `persist()` to HDFS specifically | Bounds how much must be recomputed after a failure past a wide transformation |
| Driver | The machine running the user's control program that builds/triggers the lineage graph | Not replicated — its crash means rerunning the whole job |
| Lazy evaluation | Transformations never run until an action demands results | Lets Spark see (and optimize) the whole computation graph before running any of it |

## Explain it simply (the Feynman test)
Imagine you're writing a very long recipe for a cake, but instead of baking as you go, you just keep writing down steps on a card: "crack 3 eggs," "add flour," "stir," "repeat the stirring step 10 times." Nothing actually happens in the kitchen yet — you're just building a recipe card (that's the **lineage graph**). Only when someone finally says "okay, now actually bake this and bring me the cake" (that's the **action** — `collect()`) do you actually start doing the steps in order.

Some steps you can do to each egg separately without needing to see the other eggs — crack this one, crack that one, anyone can do their own egg in any kitchen, no coordination needed (that's a **narrow transformation**). But some steps need everyone's contribution gathered in one bowl before they can happen — like "mix everything together" — you can't do that until every ingredient has actually arrived in the same place (that's a **wide transformation**, and physically carrying ingredients to one bowl is the **shuffle**).

If your kitchen catches on fire halfway through (a worker crashes), you don't throw out the whole cake and start over from scratch — you just look at the recipe card, find exactly which steps that burned ingredient needed, and redo *just that part* using the original grocery list (the durably-stored input in HDFS). That only works because your recipe never says "do something different depending on your mood" (determinism) and never lets you scribble corrections directly onto an already-used egg (immutability) — otherwise redoing just one part might produce a different cake than the rest of the kitchen is expecting.

## First-principles breakdown

**Claim 1 — "Recomputing from lineage is a strictly cheaper fault-tolerance strategy than replicating all intermediate data."**
1. Strip the framing: this is a storage-cost-vs-recompute-cost trade, not a uniquely clever Spark insight.
2. Ground truths it depends on: (a) the original input is *already* durably stored elsewhere (HDFS/GFS replication) — Spark is not providing durability from nothing, it's borrowing it; (b) every transformation is a *pure function* of its inputs — same inputs always produce the same outputs, with no hidden state; (c) the lineage graph itself (the sequence of operations) is small and cheap to keep around, regardless of how large the data flowing through it is.
3. What's empirically grounded vs. assumed: the "recompute is cheaper" claim is only true when the *amount of work* needed to recompute a lost partition is bounded and parallelizable — which is exactly why the lecture spends real time on the wide-dependency problem (§6 above): without checkpointing, a wide dependency can make "recompute the lost piece" silently balloon into "recompute almost everything," which is *not* cheaper than replication. The lecture is explicit that this is a real, lecturer-acknowledged weak spot in the naive story, fixed only by adding checkpointing — i.e., falling back to a limited amount of actual replication (to HDFS) after all.
4. Rebuilt plainly: "recompute instead of replicate" is really "recompute instead of replicate, as long as you've replicated *just enough* strategic checkpoints to keep recomputation bounded" — a hybrid, not a pure substitute.
5. Boundary condition this reveals: the strategy degrades gracefully only if checkpoint placement is chosen well relative to how deep/wide the lineage graph gets — a long chain of wide transformations with no checkpoints anywhere is exactly the "recompute the whole day's job" failure case the lecture describes.

**Claim 2 — "Immutability and determinism are necessary, not just convenient, for Spark's recovery model."**
1. Plain claim: you can only safely redo *part* of a computation in isolation if redoing it is guaranteed to produce the same result as the original attempt would have.
2. Ground truths: (a) if transformations could read or write shared mutable state, a recomputed partition could observe a different state than the original computation saw (e.g., if another part of the cluster has since moved on), producing a divergent result; (b) if a transformation were allowed to be non-deterministic (e.g., consult wall-clock time, a random seed not derived from the data itself, or external I/O), rerunning it after a failure could legitimately produce a different answer than the lost original did, silently corrupting the overall computation without any error being raised.
3. What's empirically grounded vs. assumed: the lecture backs this with a real historical data point, not just logical argument — distributed shared memory (DSM) systems, which *do* support mutable, non-deterministic execution, are cited (via the RDD paper itself) as having historically had a poor failure-recovery story, and as having fallen out of favor specifically as cluster sizes grew and failure probability approached certainty. This is a genuine causal claim grounded in system-design history, not merely Spark's own marketing.
4. Rebuilt independent of Spark's branding: any system that wants "redo-just-the-lost-part" recovery must restrict itself to computations where isolated replay is guaranteed equivalent to the original — immutability and determinism are simply the two properties that make that guarantee hold.
5. Boundary/hidden assumption surfaced: this constrains the *kinds* of programs Spark can express well — anything requiring genuinely stateful, order-dependent, or externally-nondeterministic computation (e.g., live interaction with an external mutable system, true random-number generation not seeded from input data) sits outside what Spark's recovery model can safely support, which is part of why the lecture explicitly rules Spark out for transactional/online workloads (§8) — those workloads are inherently about managing live mutable state, the exact thing RDDs are designed to avoid.

## Visual representation

```mermaid
flowchart LR
    subgraph Lineage["RDD Lineage Graph (built lazily, never executed until an action)"]
        A["sc.textFile(input)\n— read lines (RDD0)"] --> B["map: split into (from, to)\nRDD1 — narrow"]
        B --> C["distinct()\nRDD2 — wide (shuffle)"]
        C --> D["groupByKey()\nRDD3 — wide (maybe skipped:\nalready partitioned)"]
        D --> E["cache()\nlinks4 — persisted in memory"]
        E --> F["join(links, ranks)\nRDD — wide"]
        F --> G["map: compute contribs\nRDD — narrow"]
        G --> H["reduceByKey(sum)\nRDD — wide (shuffle)"]
        H --> I["mapValues: 0.15+0.85*v\nranks(1) — narrow"]
        I -.loop back: join again.-> F
        I --> J["... more iterations append\nmore join+reduceByKey pairs ..."]
        J --> K["collect()\n— ACTION: triggers real execution\nof the ENTIRE chain, once"]
    end
```

```mermaid
flowchart TD
    subgraph Recover["Recomputing a lost partition via lineage replay"]
        HDFS[("HDFS — durably replicated\noriginal input")] --> W1["Worker A: re-read its\ninput partition"]
        W1 --> N1["Redo narrow transformations\n(map) — local, no network"]
        N1 -->|"if next step is WIDE\nand its intermediate output\nwas already discarded"| Problem{{"Needs matching output\nfrom OTHER workers too —\nthey already moved past\nand discarded it!"}}
        Problem -->|"no checkpoint"| Bad["Must recompute from\nthe very beginning,\non every worker (expensive!)"]
        Problem -->|"checkpoint exists\n(persist to HDFS)"| Good["Read the checkpointed\nintermediate RDD straight\nfrom HDFS instead"]
        Good --> Resume["Resume the lineage chain\nfrom the checkpoint forward"]
        Bad --> Resume
    end
```

```mermaid
flowchart LR
    Code["Spark program\n(transformations only)"] -->|"lazy: just builds nodes"| Graph["Lineage graph / DAG\n(Figure 3 of the RDD paper)"]
    Graph -->|"collect() called:\nACTION triggers execution"| Compile["Compile graph to bytecode,\npick workers, inspect whole\ngraph for optimizations"]
    Compile --> Run["Workers execute:\nstream narrow stages,\nshuffle at wide stages"]
    Run --> Result["Driver collects\nfinal result"]
```

## Worked example — built directly in your vault
See `Examples/Lecture15-rdd-lineage-sim.py` — a small Python sketch simulating a chain of RDD-style transformations (`map` → `distinct`-like dedupe → `reduceByKey`-style aggregation) over partitioned toy data, recording each step as a node in an explicit lineage graph exactly the way the lecture describes (nodes are "recipes," not materialized data, until an `action()` call). It then simulates losing one partition's cached output and shows two recovery paths side by side: (a) naive replay from the very beginning of the lineage (demonstrating how expensive this gets after a wide/shuffle step), and (b) replay from the nearest upstream checkpoint, demonstrating why Spark's `persist(..., to HDFS)` checkpointing bounds the cost. This is the concrete, runnable version of §3–§6 above.

## Real-world implementation guide
For an engineer with a Java/Spring/Oracle background building toward systems-architect depth:
1. **If your stack ever runs actual Apache Spark (PySpark, Spark SQL, Databricks, EMR, Dataproc), map every term in this lecture directly onto the real API**: `.map()`/`.filter()` are narrow transformations; `.groupBy()`/`.join()`/`.reduceByKey()`/`.distinct()` are wide (watch for the "shuffle" warnings Spark's own UI surfaces — that UI is literally showing you this lecture's narrow/wide distinction); `.cache()`/`.persist()` is exactly the lecture's reuse-avoidance mechanism; `.checkpoint()` is exactly the lecture's HDFS-persistence recovery mechanism, now a first-class API call rather than an overloaded `persist()` argument.
2. **The next time you design any batch/ETL pipeline (Spring Batch, a nightly reconciliation job, a data-warehouse load), explicitly ask: is this job's recovery strategy "replicate everything defensively" or "rerun deterministically from a known checkpoint"?** This lecture's Spark-vs-DSM framing (§7) is a direct, reusable design lens: if your job steps are deterministic and your checkpoints are durable, you can design in the same "rerun just what's needed" cheapness Spark gets, even without using Spark itself.
3. **When you next evaluate whether to introduce Spark (or any Spark-family tool) into a system, apply the lecture's own exclusion list (§8) as a filter first**: is this workload genuinely a large, mostly-static batch computation (good fit), or is it transactional/low-latency/stateful (bad fit — look at Kafka Streams, Flink, or a plain OLTP database instead)?
4. **Practice spotting "hidden iteration" in requirements the way this lecture spots it in PageRank** — any time a business requirement says "repeat until converged" or "run N passes over the data," that's a flag that a naive multi-job batch pipeline (MapReduce-style) will be slow and clunky, and a Spark-style (or Spark-literal) iterative, in-memory-cached approach is the better architectural fit.

Checklist for this week:
- [ ] If PySpark or Spark SQL is installed anywhere you have access to (or install it locally), run a 3-line transformation chain and call `.explain()` (the real Spark API's lineage-graph inspector) to see your own version of this lecture's "lineage graph, not a result" demonstration.
- [ ] Find one batch/ETL job in your current stack that round-trips through a database or file store between stages, and sketch (on paper) whether those intermediate stages could instead be narrow, in-memory-chained transformations if rebuilt Spark-style.
- [ ] Write down, for that same job, what a sensible checkpoint policy would look like if you had to recover from a mid-job worker failure — which stage's output is expensive enough to redo that it deserves a checkpoint, and which stages are cheap enough to just rerun from scratch.

## What the source doesn't tell you — community perspective (Wikipedia, Hacker News, 2026)
- **Spark's dominance has only grown since 2020.** Per Wikipedia's Apache Spark article, Spark is now commonly paired with (and often replaces pieces of) the broader Hadoop ecosystem, and its DataFrame/Dataset APIs (built on top of the RDD model this lecture covers) and Spark SQL's Catalyst query optimizer have become the more commonly used, higher-level interface in production — most real-world Spark code today is written against DataFrames, not raw RDDs, though RDDs remain the underlying execution model this lecture describes.
- **The "narrow vs. wide" terminology is universal in practitioner discussion of Spark performance tuning.** Searching Hacker News for Spark discussions repeatedly surfaces "shuffle" as the single most commonly blamed cause of Spark job slowness and out-of-memory errors in production — exactly the wide-transformation cost this lecture flags, now a well-known operational pain point with an entire body of tuning advice (partition count tuning, broadcast joins to avoid a shuffle entirely for small tables, salting skewed keys) that postdates this lecture.
- **Spark Streaming (mentioned briefly at the end of this lecture) has itself been substantially superseded.** Structured Streaming, Spark's newer streaming engine built on the DataFrame/Dataset API, is now the recommended approach over the older DStream-based Spark Streaming API this lecture alludes to — a real, dated gap the lecture itself flags as an active limitation at the time it was recorded.
- **The lecturer's own uncertainty about `cache()` vs. checkpointing (§6) is a documented real nuance, not just a hedge.** Spark's own documentation and community discussion confirm that `cache()`/`persist()` to memory is indeed best-effort and can be evicted under memory pressure (LRU eviction of cached partitions), while `.checkpoint()` to a reliable filesystem (HDFS or equivalent) is the durable guarantee — validating the lecturer's live guess as essentially correct, though Spark has since made `.checkpoint()` an explicit, separate API call rather than an overloaded argument to `persist()`.
- **A real, still-debated criticism:** the RDD/lineage model assumes recomputation is always acceptable collateral damage; for very long-running streaming/interactive workloads where "recompute from scratch" isn't tolerable at any scale, alternative models (e.g., Flink's checkpoint-based exactly-once state management) are often preferred specifically because they don't share Spark's "just rerun it" assumption for every kind of failure.

## Deeper commentary — how this applies to your setup specifically
Given your Java/Spring/Oracle background: the most direct real-world translation is that Spark (and the RDD lineage idea generally) formalizes something you may already do informally in batch jobs — designing a pipeline stage to be idempotent and safely rerunnable rather than trusting a single long-running transaction. The "narrow vs. wide" distinction is also a genuinely transferable mental model for *any* distributed aggregation you design, Spark or not: ask "does this step need to see every record with a given key, or can each record be handled completely independently?" before deciding whether a step needs a shuffle-equivalent (a sort, a partition-by-key database operation, a network hop) at all. Open question worth deciding for yourself: if you adopt Spark (or a Spark-like tool) at work, will you default to RDDs or DataFrames? Given that DataFrames/Spark SQL sit on top of this exact RDD execution model and add a query optimizer, most production teams today default to DataFrames — but understanding *this* lecture's RDD-level mechanics is what lets you actually reason about a DataFrame job's execution plan and shuffle behavior when something goes wrong, rather than treating Spark SQL as a black box.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to state, from memory, the difference between a transformation and an action, and why that distinction (lazy evaluation) is what lets Spark build and optimize the whole lineage graph before running anything.
- [ ] Be able to draw the lineage-graph diagram for the PageRank example from memory, correctly marking which steps are narrow and which are wide.
- [ ] Be able to explain, out loud, exactly why a failure after a wide transformation is more expensive to recover from than a failure after only narrow transformations, and what checkpointing does about it.
- [ ] Be able to explain why RDD immutability and transformation determinism are necessary (not incidental) for Spark's "recompute, don't replicate" recovery strategy.

## Questions / things to decide for your own vault
- Do you want a dedicated "Spark vs. MapReduce" comparison table added to the course's eventual Cheat Sheet (Step 5b), once the MOC/Cheat Sheet pass runs after Lecture 20?
- Is it worth extending `Lecture15-rdd-lineage-sim.py` into a second variant that also simulates Spark's own narrow-stage fusion optimization (§5) empirically, to see the speedup from fusing versus not fusing consecutive narrow stages? Flagged here as optional — not built in this pass.

## Practice
- Exercises: [[Lecture 15 - Exercises]] · Answers: [[Lecture 15 - Exercises - Answers]]
- Quiz: [[Lecture 15 - Quiz]] · Answers: [[Lecture 15 - Quiz - Answers]]
- First-principles assignments: [[Lecture 15 - First-Principles Assignments]] · Answers: [[Lecture 15 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/mit-6824/lecture15` — see [[MIT 6.824 Distributed Systems - Flashcards]]

## Sources (external, beyond the original material)
- [Apache Spark — Wikipedia](https://en.wikipedia.org/wiki/Apache_Spark) — used for the community-perspective section: DataFrame/Dataset API and Catalyst optimizer prevalence, Structured Streaming superseding the older Spark Streaming/DStream API
- [Resilient Distributed Datasets: A Fault-Tolerant Abstraction for In-Memory Cluster Computing — Zaharia et al., NSDI 2012](https://www.usenix.org/system/files/conference/nsdi12/nsdi12-final138.pdf) — the paper this lecture is based on; source of the Figure 3 lineage-graph diagram and the distributed-shared-memory failure-strategy criticism referenced in §7
- [Hacker News search: "spark shuffle" discussions](https://hn.algolia.com/api/v1/search?query=spark%20shuffle) — practitioner commentary confirming "shuffle" as the most commonly cited real-world Spark performance bottleneck, consistent with this lecture's wide-transformation cost analysis

## Footnotes
[^1]: Zaharia, Matei; Chowdhury, Mosharaf; Das, Tathagata; Dave, Ankur; Ma, Justin; McCauley, Murphy; Franklin, Michael J.; Shenker, Scott; Stoica, Ion (2012). "Resilient Distributed Datasets: A Fault-Tolerant Abstraction for In-Memory Cluster Computing." NSDI 2012. https://www.usenix.org/system/files/conference/nsdi12/nsdi12-final138.pdf — the paper referenced throughout this lecture (Section 3.2's PageRank example, Figure 3's lineage graph, and the distributed-shared-memory criticism).

## Claude's pick — what I'd flag as most important
- The single idea to hold onto is: **a Spark program doesn't run anything — it only builds a recipe (the lineage graph) — until an action forces execution.** Every other mechanic in this lecture (optimization, fault tolerance, the narrow/wide split) is a direct consequence of Spark having the *entire* recipe in hand before it ever starts cooking.
- The **narrow vs. wide distinction** is the single most practically useful piece of vocabulary from this lecture — it's the right lens for predicting both performance (wide = shuffle = expensive + a barrier) and recovery cost (wide = can't cheaply recompute in isolation without a checkpoint) in any Spark job you'll ever read or write.
- The lecturer's own candid uncertainty about `cache()` versus `persist()`-to-HDFS (§6) is worth remembering as a lesson in intellectual honesty as much as a technical fact — a good engineer says "I don't know, here's my best guess and why" rather than inventing false confidence, and the community research above confirms his guess was essentially right.

## Related
- Previous: [[Lecture 14 - Optimistic Concurrency Control]]
- Next: [[Lecture 16 - Cache Consistency Memcached]]
- Flashcards: [[MIT 6.824 Distributed Systems - Flashcards]]
- Links: [[MIT 6.824 Distributed Systems - Links]]
