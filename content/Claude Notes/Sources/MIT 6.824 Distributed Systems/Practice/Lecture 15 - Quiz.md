---
title: "Lecture 15 — Quiz"
tags: [practice, mit-6824, lecture15, quiz]
---

# Lecture 15 — Quiz

Multiple choice, no answers here — see [[Lecture 15 - Quiz - Answers]]. Back to the note: [[Lecture 15 - Big Data Spark]].

## Medium

**M1.** What is an RDD, per this lecture?
A. A replicated on-disk file format used by HDFS
B. An immutable, distributed collection built via a chain of deterministic transformations
C. A mutable, shared-memory structure visible to all Spark workers
D. A single-node in-memory cache used only by the driver

**M2.** In Spark's programming model, what actually happens when you call a transformation like `.map()`?
A. The function is applied immediately to every record in the RDD
B. The system reads the full dataset into the driver's memory
C. A new node is appended to the lineage graph; no data is processed yet
D. The transformation is sent directly to HDFS for execution

**M3.** What finally triggers real computation in a Spark program?
A. Declaring a new RDD variable
B. Calling an action, such as `collect()`
C. The Spark shell starting up
D. Writing the program to a `.scala` file

**M4.** Why couldn't the lecture's PageRank example be implemented as a single MapReduce job?
A. MapReduce cannot read files larger than one GB
B. MapReduce has no way to read from GFS
C. PageRank requires multiple distinct steps and iteration, which MapReduce's one-map/one-reduce model doesn't support directly
D. PageRank's input format is incompatible with key-value pairs

**M5.** What does calling `.cache()` (or `.persist()` in memory) on an RDD do?
A. Permanently writes the RDD to HDFS for durability
B. Marks the RDD's materialized output to be kept and reused rather than recomputed from the lineage graph each time
C. Forces the RDD to execute immediately
D. Converts the RDD into a narrow transformation

**M6.** Which best describes a "narrow" transformation?
A. One that reduces the number of partitions to one
B. One whose output depends only on the corresponding input partition, with no shuffle needed
C. One that only works on numeric data
D. One that must run on the driver machine

## Hard

**H1.** Why does `distinct()` on an RDD require a shuffle, even though `map()` does not?
A. `distinct()` always sorts the entire dataset, while `map()` never does
B. `distinct()` must compare each record against every other record, requiring records with equal values to be brought together across partitions, while `map()` only needs each record's own data
C. `distinct()` only works on single-partition RDDs
D. `map()` is implemented in Java while `distinct()` is implemented in Scala

**H2.** In the lecture's PageRank program, why might Spark be able to skip the shuffle for `groupByKey()` immediately after `distinct()`?
A. `groupByKey()` never requires a shuffle under any circumstances
B. Because `distinct()`'s own shuffle may have already left the data partitioned by the same key `groupByKey()` needs, so no second shuffle is required
C. Because `groupByKey()` is a narrow transformation by definition
D. Because the data is small enough to fit entirely on the driver

**H3.** A worker fails immediately after a narrow transformation but before any wide transformation in the lineage graph. What does Spark need to do to recover?
A. Recompute the entire lineage graph on every worker in the cluster
B. Reread the relevant input partition(s) from HDFS and redo only the narrow transformations for the lost partition(s), in parallel with other workers if more than one partition was lost
C. Nothing — narrow transformation output is always checkpointed automatically
D. Restart the driver and rerun the whole program from the command line

**H4.** Why does the lecture say `cache()` might only be "advisory" rather than a reliable durability guarantee?
A. Because `cache()` is deprecated in modern Spark
B. Because cached data may be evicted under memory pressure, and even where it isn't, a single node losing its cached partition can still force the same kind of recomputation persisting to HDFS exists to avoid
C. Because `cache()` only works for RDDs smaller than 1MB
D. Because `cache()` requires the driver to be restarted after every call

**H5.** Which of the following is the most accurate description of why Spark can outperform a sequence of MapReduce jobs on an iterative algorithm like PageRank?
A. Spark workers use faster CPUs than MapReduce workers
B. Spark avoids repeatedly writing to and reading from GFS/HDFS between iterations by keeping reusable data like `links` cached in memory across iterations
C. Spark always uses fewer total CPU cycles per iteration than MapReduce
D. Spark replicates all data three times by default, unlike MapReduce

## Very Hard

**VH1.** Consider a lineage graph with a wide transformation W, followed later by several narrow transformations, with no checkpoint anywhere. A worker holding a partition produced after W fails. What, precisely, must happen to recover that partition, and why is this potentially much more expensive than recovering a lost partition that was produced entirely by narrow transformations?
A. Nothing extra is needed — Spark just rereads the original HDFS input for that one partition, since all input is replicated
B. Because W's own output was discarded by the workers that already moved past it, recovering requires re-deriving W's output for the relevant keys — which may require re-running W and everything upstream of it for every partition that originally fed into W, not just the one that was lost
C. The entire job must be restarted from the driver, since wide transformations cannot be partially recomputed under any circumstances
D. Spark automatically checkpoints the output of every wide transformation by default, so this situation cannot occur

**VH2.** The lecture argues that RDD immutability and transformation determinism are necessary for Spark's "recompute a lost partition instead of replicating everything" strategy to be safe. Which scenario below would most directly violate the assumption this strategy depends on?
A. A transformation that doubles every numeric value in a record
B. A transformation whose output for a given record depends on the current wall-clock time at the moment it runs, rather than only on the record's own data
C. A transformation that filters out records matching a fixed predicate
D. A transformation that groups records by a key derived from the record's own fields

**VH3.** Why does the lecture explicitly contrast Spark's design with distributed shared memory (DSM) systems, and what historical shift does it claim explains why DSM-style designs fell out of favor for large clusters?
A. DSM systems are slower at single-machine computation than Spark, regardless of cluster size
B. DSM systems support mutable shared state and non-deterministic execution, which undermines cheap partial recovery; as clusters grew from a handful of machines to hundreds or thousands, the probability of some worker failing during a job approached certainty, making a cheap, local recovery strategy (like Spark's) the dominant design constraint that DSM-style systems could not satisfy
C. DSM systems were never actually used in production and are purely theoretical
D. DSM systems require more total disk space than RDD-based systems, which made them too expensive to deploy at scale

**VH4.** Combining ideas from this lecture and Lecture 6 (Raft): both Raft's log replay after a crash and Spark's lineage-graph replay after a worker failure rely on a similar underlying principle. What is that shared principle, and where does it break down differently in each system?
A. Both rely on having a human operator manually verify the recovery was correct before resuming
B. Both rely on replaying a recorded, deterministic sequence of operations to reconstruct lost state — Raft's log replay can be bounded cheaply via snapshots (Lecture 7), while Spark's lineage replay can be bounded cheaply via checkpointing after wide transformations; without either mechanism, both systems would need to replay from the very beginning
C. Both rely on randomized timeouts to decide what to recompute
D. Both require replicating all data to a majority of servers before any recomputation is allowed
