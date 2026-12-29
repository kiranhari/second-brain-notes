---
title: "Lecture 1 - First-Principles Assignments - Answers"
tags: [practice, first-principles, cmu-adb, lecture1, answers]
---

# Lecture 1 — First-Principles Assignments — Answers

Questions in [[Lecture 1 - First-Principles Assignments]].

## Assignment 1 — "Shared-disk architecture won because it's the better design"

1. **Plain restatement**: separating storage from compute beat keeping them bundled together on the same machines, for analytical databases.

2. **Assumption it depends on**: that "better" means better *on the dimensions that mattered to the industry* (operational flexibility, engineering cost, inherited vendor improvements) rather than better on raw per-query latency. If "better" instead meant "lowest possible latency for a fixed workload," the claim would be false outright, since the lecture states shared-nothing "potentially is faster."

3. **Ground truths required**: (a) object stores can provide durability/replication as a managed service at a quality bar good enough for production use, removing an entire engineering burden from the database team; (b) compute demand (query concurrency, CPU-bound work) and total stored data volume do not scale in lockstep for most real analytical workloads, so decoupling them avoids systematically over- or under-provisioning one to satisfy the other; (c) the object store vendor continues improving the storage layer over time (new features, lower latency) in ways the database automatically inherits without its own engineering effort.

4. **Rebuilt plainly**: if the thing holding your data and the thing computing on your data are allowed to grow and shrink independently, and if someone else is willing to handle the hard parts of keeping your data safe and available, you save a lot of engineering effort — effort that would otherwise go into manually replicating data, manually rebalancing clusters, and tracking vendor hardware improvements yourself. That savings compounds over the system's lifetime, even if any single query runs a little slower than it would on hardware you fully control.

5. **Boundary**: a workload with a stable, well-understood, bounded dataset size, extremely latency-sensitive queries (e.g., sub-millisecond analytical lookups feeding a real-time pricing engine), and a team with the resources to build and maintain their own replication/fault-tolerance layer — here, shared-nothing's raw speed advantage is worth paying for, because the "flexibility" shared-disk buys (decoupled scaling, inherited vendor improvements) isn't being exercised: the workload never needs to scale compute independently of storage, so there's nothing to decouple. This mirrors the lecture's own Yellowbrick case study in reverse — Yellowbrick found cloud object-store latency intolerable for *their* workload and had to re-engineer around it; a workload sensitive enough to latency from the start might reasonably decide shared-nothing is the better starting point rather than something to migrate away from later.

## Assignment 2 — "A Lakehouse is strictly better than a data warehouse"

1. **Plain restatement**: because a Lakehouse gives you more flexibility and automation around data formats and ingestion, it must always be the smarter choice over a traditional managed warehouse.

2. **Assumption it depends on**: that the organization actually needs the flexibility a Lakehouse provides — specifically, multiple independent producers/consumers writing and reading the same underlying data in open formats, or avoidance of vendor lock-in as a real, present concern. If neither applies, the "flexibility" is unused capability, not a benefit.

3. **Ground truths relied on**: a catalog (in either a warehouse or a Lakehouse) guarantees schema/location bookkeeping, but it does not by itself guarantee data *quality* or interpretability — per the lecture, "flexible ingestion" means anyone can write files without upfront schema/hardware provisioning, which pushes the burden of figuring out what the data actually means later down the pipeline. This is explicitly called out as "for better or worse" in the lecture — a genuine cost, not a free upgrade.

4. **Rebuilt plainly**: lowering the barrier to writing data in doesn't make the data any more useful once it's in — it just moves the work of making sense of it from "before you're allowed to write" to "after you've already written." A Lakehouse is a real improvement only if your organization was actually paying a cost from the *old* barrier (schema approval delays, vendor lock-in, needing multiple engines on the same data) — if you weren't paying that cost, you're just inheriting the new cost (figuring out messy, ungoverned data later) without the matching benefit.

5. **Boundary**: a small team running a single BI tool against a single managed warehouse, with one well-governed ingestion pipeline and no need for multiple query engines — here, the overhead of standing up and maintaining a catalog service, open table format tooling, and the discipline needed to keep ungoverned data interpretable is pure added complexity with no offsetting benefit; a managed warehouse's upfront schema enforcement is a feature here, not the limitation the Lakehouse paper frames it as, exactly as the practitioner pushback cited in the note's "community perspective" section argues (plain warehouse remains simpler and cheaper absent multi-engine or lock-in pressure).

## Assignment 3 — "The catalog is just bookkeeping"

1. **Plain restatement**: the catalog is a lightweight, simple record-keeper of where files live and what schema they have — nothing more complex than that.

2. **Assumption it depends on**: that catalog reads and writes never need to be consistent or atomic with respect to each other — i.e., that no two components will ever observe or cause a catalog state that's internally contradictory. This assumption breaks the instant you have concurrent scheduling decisions, concurrent catalog updates from multiple execution engines reporting new statistics, or a multi-step reassignment (like a node-scaling event) that must either fully complete or not happen at all.

3. **Ground truths the catalog actually needs**: transactionality (a reassignment or schema update either fully applies or doesn't apply at all — no partial states visible to readers), fault tolerance (the catalog itself can't become a single point of failure for the whole system, since every other component depends on it), and the capacity to serve many concurrent readers/writers correctly under load. This is exactly why the lecture highlights Snowflake running an entire separate transactional database (FoundationDB) just to implement its catalog — these guarantees require real database engineering, not a flat file or a simple key-value store with no isolation guarantees.

4. **Rebuilt plainly**: "it just records where files are" undersells the problem the moment more than one thing can change that record at the same time. A record-keeper that multiple untrusted, concurrent processes depend on for correctness isn't a filing cabinet — it's a database in its own right, with all the same correctness requirements (atomicity, consistency, isolation) any other shared, concurrently-accessed state needs.

5. **Boundary**: during a node-scaling event using consistent hashing (per the note's worked example), if the catalog update reassigning key ranges to the new node is not transactional, a scheduler could read a partially-updated catalog mid-reassignment and dispatch a query against a node that no longer (or doesn't yet) actually own the data it's being asked to serve — producing silently wrong or incomplete results with no crash or error raised, exactly the kind of correctness bug Exercise 3's answer walks through in detail.

## Assignment 4 — "Predicate pushdown to the storage layer is always a win"

1. **Plain restatement**: whenever the storage layer can filter data for you before sending it, you should always take advantage of that, since it means less data crosses the network.

2. **Assumption it depends on**: that each unit of stored data (e.g., a file or block) is touched by, at most, one query's worth of filtering work — i.e., that there's no meaningful reuse of the same underlying bytes across multiple different queries with different predicates. The claim stops holding the moment that assumption is false.

3. **Ground truth about actual cost-effectiveness**: pushdown's cost is roughly proportional to the number of separate "ask the storage layer to filter this for me" requests you make, while caching's cost is roughly proportional to how much data you fetch *once*, regardless of how many different ways you subsequently filter it locally. Whichever total cost is lower depends entirely on the access pattern: how many distinct queries touch the same block, and how different their filters are.

4. **Rebuilt plainly**: pushdown saves you from transferring data you don't need for *this one query* — but if ten different queries are going to touch the same underlying block with ten different filters, pushdown makes you pay the "ask the storage layer" cost ten separate times, when fetching the block once and filtering all ten queries against a local copy would have paid that cost only once. Pushdown optimizes for "this query, this data" in isolation; caching optimizes for "this data, across many queries" — which one wins depends on whether your workload actually has that cross-query reuse.

5. **Boundary**: the BI-dashboard scenario from Exercise 6 — many analysts, slightly different filters, same underlying large file, high query frequency throughout the day. Here, always pushing down each analyst's individual filter means paying S3's per-request overhead and round-trip latency redundantly for heavily overlapping data, when a single shared fetch into a local/shared cache would serve all of them far more cheaply — exactly the tradeoff Pavlo names explicitly in the lecture.

## Assignment 5 — "Persistent data and intermediate data can be treated the same way"

1. **Plain restatement**: since both kinds of data are things the system computed or stored, it's simpler to just apply one uniform durability/storage policy to everything the system produces.

2. **Assumption it depends on**: that both kinds of data need to survive for the same length of time and under the same failure conditions. This is false whenever a piece of data's usefulness is scoped to a single query's execution (intermediate) versus scoped to the system's entire operating lifetime (persistent) — two fundamentally different survival requirements hiding inside one apparently uniform category ("data the system produced").

3. **Ground truths that differ**: persistent data is the system's *source of record* — losing it is a permanent, unrecoverable loss of information the system is supposed to retain indefinitely, so it needs real durability guarantees (replication, backup). Intermediate data's entire value expires at the end of the query that produced it — once the query completes (successfully or not), nothing downstream needs that data to still exist, so protecting it with the same guarantees spends resources on a problem that doesn't exist (data loss that nobody will ever notice, because nobody needs that data anymore anyway).

4. **Rebuilt plainly**: ask "if this data vanished right now, would anyone downstream, ever, need it again?" For persistent data, the answer is always yes (it's the whole point of storing it). For intermediate data, the answer is "only until the current query finishes" — and once it finishes, the answer becomes permanently no. Applying persistent-grade protection to something with a "no" answer wastes money and latency on protection nobody will ever rely on; applying intermediate-grade (non-durable) protection to something with a "yes" answer risks losing data the system was actually supposed to keep.

5. **Boundary — two concrete failure modes**:
   - **Over-applying durability to intermediate data**: writing Spark shuffle files (or any pipeline-stage scratch state) to durable, replicated, versioned object storage "just to be safe" — paying real S3-style write/read latency and storage cost on every single query execution for data that's discarded the moment the query finishes, exactly the "costs money, it's slow" problem the lecture names directly (§12 of the note) for unnecessarily persisting intermediate data to the object store.
   - **Under-applying durability to persistent data**: treating a pipeline's final output table as disposable scratch space — e.g., writing it to a single node's local, unreplicated disk because "it's just data the system computed, like everything else" — means a single node failure after the job completes can permanently destroy the one copy of what was supposed to be the system's actual deliverable, with no object-store-level durability guarantee to fall back on. This is the more dangerous failure mode of the two, because it produces no symptom at all until the exact moment the underlying hardware fails.
