---
title: "Chapter 11 - Quiz"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 11
tags: [book-notes, quiz, ddia]
status: done
---

# Chapter 11 - Quiz

Multiple choice. No answers here, check [[Chapter 11 - Quiz - Answers]] once you've picked an answer for each. Chapter note: [[Chapter 11 - Batch Processing]].

## Medium

**M1.** Per the chapter, what is the primary performance metric for a batch job, as opposed to an online system?
A. Response time
B. Throughput
C. Number of concurrent users
D. Memory footprint per request

**M2.** What does "human fault tolerance" refer to, per the chapter?
A. A hardware feature that detects operator errors
B. The ability to cheaply fix a buggy batch job by rolling back code and rerunning, since output is regenerated from scratch
C. A consensus algorithm that tolerates Byzantine faults
D. A monitoring dashboard for on-call engineers

**M3.** Per the chapter, why is the term "shuffle" potentially confusing?
A. Because it actually produces a sorted order, not a random one, unlike shuffling a deck of cards
B. Because it only works on already-sorted data
C. Because it is a synonym for sharding
D. Because it was renamed from "scramble" in newer frameworks

**M4.** What is the role of a mapper in MapReduce?
A. To merge sorted output from multiple reducers
B. To extract a key and value from each input record, independently of other records
C. To manage cluster-wide resource allocation
D. To store cluster metadata such as file-to-block mappings

**M5.** Per the chapter, what is the main architectural difference between a distributed filesystem like HDFS and an object store like S3?
A. Object stores support directories natively; DFSs do not
B. DFSs can run computation on the same node that stores the relevant data block; object stores generally separate storage from compute
C. Object stores cannot replicate data; DFSs always can
D. There is no real difference between the two

**M6.** Why does the chapter recommend against writing a batch job's output directly, record by record, into a production database?
A. Because production databases cannot accept writes from batch frameworks at all
B. Because per-record network requests are far slower than batch throughput, concurrent tasks can overwhelm the database, and the all-or-nothing output guarantee is lost
C. Because production databases do not support SQL
D. Because batch jobs are not allowed to have any output at all

## Hard

**H1.** Per the chapter, why does sorting handle a working set larger than available memory better than an in-memory hash table?
A. Because sorting never requires reading the full dataset
B. Because sorted data can be processed in memory-sized chunks that are spilled to disk and later merged, using sequential access patterns that perform well on disk
C. Because hash tables are always faster regardless of size
D. Because sorting eliminates the need for disk storage entirely

**H2.** Per the chapter, what does a "secondary sort" let a MapReduce reducer do?
A. Sort the final output file a second time after the job completes
B. Arrange records within one key's group in a specific order, such as ensuring a user's profile record arrives before that user's activity events
C. Run two separate reduce functions per key
D. Avoid sorting entirely by using a hash index instead

**H3.** Per the chapter, why can dataflow engines like Spark fuse consecutive map and filter operators into a single task?
A. Because fused operators don't change the data's sharding, so there's no need to redistribute data between them
B. Because Spark eliminates the need for operators entirely
C. Because fusing operators is required to use SQL
D. Because MapReduce already does this by default

**H4.** Per the chapter, why is gang scheduling (waiting until all requested cores are simultaneously available) risky for cluster utilization?
A. It always runs faster than any other scheduling strategy
B. It can leave nodes idle while waiting for the full allocation, risking deadlock if other jobs are also waiting to reserve resources
C. It is only used for single-node jobs
D. It eliminates the need for a resource manager

**H5.** Per the chapter, why does Spark's lineage-tracking approach to fault tolerance avoid MapReduce's heavy DFS-write overhead?
A. Spark writes everything to DFS twice to be safe
B. Spark keeps intermediate data in memory (spilling to local disk if needed) and tracks how it was computed, so lost data can be recomputed instead of always being durably written to a replicated DFS
C. Spark does not support fault tolerance at all
D. Spark requires every task to complete before any data is written anywhere

## Very Hard

**V1.** Per the chapter, why does the NP-hardness of optimal cluster resource allocation matter in practice?
A. It means clusters can never allocate resources to more than two jobs at once
B. It means real schedulers must use heuristics (FIFO, dominant resource fairness, bin-packing, etc.) rather than computing a provably optimal allocation at scale
C. It means scheduling decisions are made randomly
D. It means only single-node clusters can schedule jobs at all

**V2.** A team migrates a DataFrame pipeline from a single-machine Pandas script to a distributed Spark job and notices unexpected behavior around row ordering. Per the chapter, what is the most likely explanation?
A. Spark always preserves Pandas' exact row order and indexing
B. Local DataFrames (Pandas) are typically indexed and ordered, while distributed DataFrames (Spark) generally are not
C. Spark does not support DataFrame APIs
D. Pandas and Spark use identical execution models, so no difference should appear

**V3.** Per the chapter, why does pushing batch job output through a streaming system (like Kafka) not automatically restore the all-or-nothing output guarantee that direct database writes lose?
A. Because streaming systems guarantee all-or-nothing by default, so no further action is needed
B. Because consumers must still hide not-yet-finalized data until an explicit "job complete" signal arrives, conceptually like an uncommitted transaction under read-committed isolation
C. Because streaming systems cannot buffer data from batch jobs at all
D. Because Kafka only supports one consumer per topic
