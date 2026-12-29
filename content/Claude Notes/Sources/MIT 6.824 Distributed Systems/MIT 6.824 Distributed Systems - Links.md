---
title: "MIT 6.824 Distributed Systems - Links"
tags: [links, mit-6824]
---

# MIT 6.824 Distributed Systems — Links

Every external link used across this course's notes, by lecture. Updated as each lecture is finished.

## Lecture 1 — Introduction
- [MIT 6.824 Distributed Systems (Spring 2020) — YouTube playlist](https://www.youtube.com/playlist?list=PLrw6a1wE39_tb2fErI4-WkMbsvGQk9_UB) — the source playlist itself
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers (linked in the video description)
- [MapReduce — Wikipedia](https://en.wikipedia.org/wiki/MapReduce) — used for the "What the source doesn't tell you" community-perspective section: DeWitt/Stonebraker criticism, Google's 2014 move away from MapReduce, and the iterative-algorithm limitation

## Lecture 2 — RPC and Threads
- [Lecture 2: RPC and Threads — YouTube](https://www.youtube.com/watch?v=gA4YXUJX7t8) — the source video itself
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and the course's own `crawler.go` tutorial file referenced throughout this lecture
- [Go (programming language) — Wikipedia](https://en.wikipedia.org/wiki/Go_(programming_language)) — "Concurrency: goroutines and channels" and "Lack of data race safety" sections, used for the community-perspective section
- [Some thoughts on Go and Erlang — Hacker News discussion](https://news.ycombinator.com/item?id=7657394) — practitioner commentary on goroutine cost and the race detector
- [Data Race Patterns in Go — Hacker News discussion](https://news.ycombinator.com/item?id=31698503) — closure-over-loop-variable bug confirmed as a widespread real-world footgun, with a link to the golang/go#20733 language-tracker issue (fixed at the language level in Go 1.22)
- [NSA urges orgs to use memory-safe programming languages — Hacker News discussion](https://news.ycombinator.com/item?id=33560227) — practitioner detail on how Go's race detector works and its cgo/performance tradeoffs

## Lecture 3 — GFS
- [Lecture 3: GFS — YouTube](https://www.youtube.com/watch?v=EpIgvowZr00) — the source video itself
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers (linked in the video description); assigned reading is Ghemawat, Gobioff, Leung, "The Google File System," SOSP 2003
- [Google File System — Wikipedia](https://en.wikipedia.org/wiki/Google_File_System) — used for the community-perspective section: GFS's 2010 retirement in favor of Colossus, and benchmarked throughput numbers
- [Origin and Evolution of the Google File System (GFS) — Hacker News discussion](https://news.ycombinator.com/item?id=4526499) — links to the McKusick & Quinlan ACM Queue retrospective likely referenced by the lecture itself

## Lecture 4 — Primary-Backup Replication
- [Lecture 4: Primary-Backup Replication — YouTube](https://www.youtube.com/watch?v=M_teob23ZzY) — the source video itself
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers (linked in the video description); assigned reading is the VMware FT technical report ("The Design and Evaluation of a Practical System for Fault-Tolerant Virtual Machines," Scales, Nelson, Venkitachalam, 2010)
- [Fault tolerance — Wikipedia](https://en.wikipedia.org/wiki/Fault-tolerant_computer_system) — background on fail-stop vs. Byzantine failure models and lockstep replicated hardware, used to frame the fail-stop discussion
- [State machine replication — Wikipedia](https://en.wikipedia.org/wiki/State_machine_replication) — background on the general replicated-state-machine technique and its determinism requirements
- [Hacker News: "We clone a running VM in 2 seconds" comment thread](https://news.ycombinator.com/item?id=43622514) — confirms VMware FT's historical single-vCPU limit (vLockstep) and its later multi-vCPU "Fast Checkpointing" successor
- [Hacker News: "VMware is now part of Broadcom" comment thread](https://news.ycombinator.com/item?id=38380137) — practitioner description of VMware FT's record-replay mechanism and practical tradeoffs

## Lecture 5 — Go, Threads, and Raft
- [Lecture 5: Go, Threads, and Raft — YouTube](https://www.youtube.com/watch?v=UzzcUS2OHqo) — the source video itself (MIT 6.824 Distributed Systems, Spring 2020)
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and the Go memory model reading referenced at the start of this lecture
- [Monitor (synchronization) — Wikipedia](https://en.wikipedia.org/wiki/Monitor_(synchronization)) — used for the "What the source doesn't tell you" section: the Hoare/Brinch Hansen monitor construct, and the Mesa-style wakeup semantics explaining why the `for cond.Wait()` loop pattern is required
- [Communicating sequential processes — Wikipedia](https://en.wikipedia.org/wiki/Communicating_sequential_processes) — used for the community-perspective section on Go channels' CSP/rendezvous design lineage
- [Go's Data Race Detector — golang.org](http://golang.org/doc/articles/race_detector.html) — official documentation on what `-race` guarantees and does not guarantee, backing the lecture's own caveat

## Lecture 6 — Fault Tolerance: Raft (1)
- [Lecture 6: Fault Tolerance: Raft (1) — YouTube](https://www.youtube.com/watch?v=64Zp3tzNbpE) — the source video itself (MIT 6.824 Distributed Systems, Spring 2020)
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers; assigned reading for this lecture is the Raft paper through Section 5
- [Raft Consensus Algorithm — official site](https://raft.github.io/) — home of "In Search of an Understandable Consensus Algorithm" (Ongaro & Ousterhout), the paper this lecture is based on
- [Raft (algorithm) — Wikipedia](https://en.wikipedia.org/wiki/Raft_(algorithm)) — used for the community-perspective section: Byzantine-fault limitation, leader-bottleneck criticism, reconfiguration safety history, production adopters (CockroachDB, etcd, Hazelcast, etc.), Pre-Vote/leadership-transfer extensions

## Lecture 7 — Fault Tolerance: Raft (2)
- [Lecture 7: Fault Tolerance: Raft (2) — YouTube](https://www.youtube.com/watch?v=4r8Mz3MMivY) — the source video itself (MIT 6.824 Distributed Systems, Spring 2020)
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers; assigned reading for this lecture is the Raft paper, Section 7 onward (Section 6, cluster membership changes, is explicitly NOT part of this lecture's reading)
- [Raft Consensus Algorithm — official site](https://raft.github.io/) — home of "In Search of an Understandable Consensus Algorithm" (Ongaro & Ousterhout); Section 5.3 (log replication/backup), 5.4.1 (election restriction), 5.4.2/Figure 8 (committing entries from previous terms), and Section 7 (log compaction) are all directly used in this lecture's note
- [Raft (algorithm) — Wikipedia](https://en.wikipedia.org/wiki/Raft_(algorithm)) — used for the Leader Completeness/safety-properties framing, the Log Compaction section, and the Byzantine-fault caveat
- [The Secret Lives of Data — Raft visualization](http://thesecretlivesofdata.com/raft/) — interactive animated walkthrough of log replication/backup, cited by Wikipedia's Raft article, recommended as a companion to sections 0-2 of the note
- [Porcupine: a fast linearizability checker written in Go — Hacker News](https://news.ycombinator.com/item?id=17945090) — real tooling for programmatically checking the linearizability definition from section 7 of the note
- [Knossos: Redis and Linearizability — Hacker News](https://news.ycombinator.com/item?id=6952702) — Kyle Kingsbury's Jepsen-adjacent linearizability checker, applied to Redis

## Lecture 9 — More Replication, CRAQ
- [Lecture 9: More Replication, CRAQ — YouTube](https://www.youtube.com/watch?v=IXHzbCuADt0) — the source video itself (MIT 6.824 Distributed Systems, Spring 2020)
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers; assigned reading for this lecture is the CRAQ paper
- [Object Storage on CRAQ: High-Throughput Chain Replication for Read-Mostly Workloads — USENIX ATC 2009 (PDF)](https://www.usenix.org/legacy/event/usenix09/tech/full_papers/terrace/terrace.pdf) — Terrace & Freedman, the assigned paper; source for the dirty/clean version mechanism in Part 3 of the note, since the live lecture ran out of time before reaching it
- [Delta: Highly available, strongly consistent storage using chain replication — Meta Engineering (2022)](https://engineering.fb.com/2022/05/04/data-infrastructure/delta/) — used for the community-perspective section: confirms chain replication's continued real-world production use
- [Hacker News discussion of "Delta"](https://news.ycombinator.com/item?id=49794844) — practitioner question about recovering-node anti-entropy protocol, a real open gap cited in the community-perspective section
- [State machine replication — Wikipedia](https://en.wikipedia.org/wiki/State_machine_replication) — background on the general replicated-state-machine framing (ordering inputs, 2F+1 fault bound, reconfiguration/state-transfer), reused here to frame chain replication's own recovery story

## Lecture 10 — Cloud Replicated DB, Aurora
- [Lecture 10: Cloud Replicated DB, Aurora — YouTube](https://www.youtube.com/watch?v=jJSh54J1s5o) — the source video itself (MIT 6.824 Distributed Systems, Spring 2020)
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers; assigned reading for this lecture is the Aurora paper
- [Amazon Aurora: Design Considerations for High Throughput Cloud-Native Relational Databases — ACM Digital Library](https://dl.acm.org/citation.cfm?id=3056101) — Verbitski et al., SIGMOD 2017, the paper this lecture is based on; source of Table 1 (35x throughput comparison) and Figures 2-3
- [Amazon Aurora — Wikipedia](https://en.wikipedia.org/wiki/Amazon_Aurora) — used for the community-perspective section: release/feature history (PostgreSQL support, Serverless, Backtrack, fast cloning), the 2019 SIGMOD Systems Award, and the official six-way/three-AZ replication description
- [Hacker News: "We were wrong about GPUs" discussion (2025)](https://news.ycombinator.com/item?id=43053844) — practitioner debate on what Aurora architecturally is, its I/O pricing model critique, and its reuse across DocumentDB/Neptune
- [Hacker News: CockroachDB TPC-C benchmark discussion (2019)](https://news.ycombinator.com/item?id=21541002) — practitioner contrast of Aurora's single-writer, read-optimized model against CockroachDB's partitioned-write model

## Lecture 8 — Zookeeper
- [Lecture 8: Zookeeper — YouTube](https://www.youtube.com/watch?v=pbmyrNjzdDk) — the source video itself (MIT 6.824 Distributed Systems, Spring 2020)
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers; assigned reading for this lecture is the ZooKeeper paper
- [ZooKeeper: Wait-free coordination for Internet-scale systems (USENIX ATC 2010)](https://www.usenix.org/legacy/event/usenix10/tech/full_papers/Hunt.pdf) — Hunt, Konar, Junqueira, Reed; the paper this lecture is based on, source of the Section 2.3 consistency guarantees and the Section 2.4 "ready file"/simple-locks recipes
- [Apache ZooKeeper — Wikipedia](https://en.wikipedia.org/wiki/Apache_ZooKeeper) — used for the community-perspective section: architecture/terminology, use cases, Chubby lineage, list of Apache projects that historically depended on it
- [Kafka without ZooKeeper — Confluent blog, via Hacker News discussion](https://news.ycombinator.com/item?id=26640095) — community discussion of Kafka's KIP-500/KRaft migration away from ZooKeeper, cited in the community-perspective section
- [The Discovery of Apache ZooKeeper's Poison Packet — PagerDuty engineering, via Hacker News discussion](https://news.ycombinator.com/item?id=27549901) — real production incident used in the community-perspective section

## Lecture 11 — Cache Consistency: Frangipani
- [Lecture 11: Cache Consistency: Frangipani — YouTube](https://www.youtube.com/watch?v=-pKNCjUhPjQ) — the source video itself (MIT 6.824 Distributed Systems, Spring 2020)
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers; assigned reading for this lecture is the Frangipani paper
- Thekkath, Mann, Lee, "Frangipani: A Scalable Distributed File System," SOSP 1997 — the paper this lecture is based on (cited per the course site's assigned reading; no stable open-access URL verified in this session, cited as a bibliographic reference only)
- [Journaling file system — Wikipedia](https://en.wikipedia.org/wiki/Journaling_file_system) — used for the community-perspective section's physical-vs-logical journal distinction and general write-ahead-logging background
- [LineFS: SmartNIC Offload of a Distributed File System with Pipeline Parallelism — Hacker News discussion](https://news.ycombinator.com/item?id=29456135) — modern (Assise/LineFS) persistent-memory successors to Frangipani's cache-coherent distributed file system problem space, used in the community-perspective section
- [SeaweedFS — Hacker News discussion](https://news.ycombinator.com/item?id=13319678) — practitioner commentary on why cache coherency in distributed file systems remains hard, used to frame Frangipani's version-number mechanism as close to necessary
- [Consensus Is Harder Than It Looks (2020) — Hacker News discussion](https://news.ycombinator.com/item?id=26075705) — practitioner notes on write-ahead-log/consensus implementation pitfalls, used to flag gaps this lecture leaves unaddressed (storage-layer corruption, checksum handling)

## Lecture 12 — Distributed Transactions
- [Lecture 12: Distributed Transactions — YouTube](https://www.youtube.com/watch?v=aDp99WDIM_4) — the source video itself (MIT 6.824 Distributed Systems, Spring 2020)
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers; this lecture's assigned reading covers transactions, two-phase locking, and two-phase commit
- [Two-phase commit protocol — Wikipedia](https://en.wikipedia.org/wiki/Two-phase_commit_protocol) — used throughout the community-perspective section: presumed abort/commit optimizations, Tree/Dynamic 2PC, the documented "coordinator + participant both fail" unrecoverable case, XA/common-architecture framing
- [It's Time to Move on from Two-Phase Commit — Daniel Abadi, via Hacker News (2019)](https://news.ycombinator.com/item?id=18999520) — practitioner pushback on the "2PC is just slow" folklore, cited in the community-perspective section
- [Starbucks Does Not Use Two-Phase Commit — Gregor Hohpe, via Hacker News](https://news.ycombinator.com/item?id=42872556) — widely-cited essay arguing most business processes shouldn't use a blocking atomic-commit protocol at all, cited in the community-perspective section

## Lecture 15 — Big Data: Spark
- [Lecture 15: Big Data: Spark — YouTube](https://www.youtube.com/watch?v=mzIoSW-cInA) — the source video itself (MIT 6.824 Distributed Systems, Spring 2020)
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers; assigned reading for this lecture is the RDD paper
- [Resilient Distributed Datasets: A Fault-Tolerant Abstraction for In-Memory Cluster Computing — Zaharia et al., NSDI 2012 (PDF)](https://www.usenix.org/system/files/conference/nsdi12/nsdi12-final138.pdf) — the paper this lecture is based on; source of the Section 3.2 PageRank example, the Figure 3 lineage-graph diagram, and the distributed-shared-memory failure-strategy criticism
- [Apache Spark — Wikipedia](https://en.wikipedia.org/wiki/Apache_Spark) — used for the community-perspective section: DataFrame/Dataset API and Catalyst optimizer prevalence, Structured Streaming superseding the older Spark Streaming/DStream API
- [Hacker News search: "spark shuffle" discussions](https://hn.algolia.com/api/v1/search?query=spark%20shuffle) — practitioner commentary confirming "shuffle" as the most commonly cited real-world Spark performance bottleneck, consistent with this lecture's wide-transformation cost analysis

## Lecture 13 — Spanner
- [Lecture 13: Spanner — YouTube](https://www.youtube.com/watch?v=4eW5SWBi7vs) — the source video itself (MIT 6.824 Distributed Systems, Spring 2020)
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers; assigned reading for this lecture is the Spanner paper
- [Spanner: Google's Globally-Distributed Database — OSDI 2012 (PDF)](http://static.googleusercontent.com/external_content/untrusted_dlcp/research.google.com/en//archive/spanner-osdi2012.pdf) — Corbett et al., the paper this lecture is based on; source of Tables 3 and 6 (latency figures) and Section 4.1.2 (start rule and commit-wait rule)
- [Spanner (database) — Wikipedia](https://en.wikipedia.org/wiki/Spanner_(database)) — used for the community-perspective section: SQL/Cloud Spanner productization history (2017), F1, GPS+atomic-clock hardware detail
- [Cloud Spanner: TrueTime and external consistency — Google Cloud docs](https://cloud.google.com/spanner/docs/true-time-external-consistency) — Google's own current explanation of TrueTime, referenced repeatedly across the Hacker News threads below
- [Hacker News: "Clock synchronization is a nightmare" discussion (Dec 2025)](https://news.ycombinator.com/item?id=46407300) — the same-timestamp "no happens-before relationship" edge case, quoted directly from Spanner's docs
- [Hacker News: "How Precision Time Protocol is being deployed at Meta" discussion (2022)](https://news.ycombinator.com/item?id=33696446) — the economic logic connecting clock accuracy to commit-wait length to server cost
- [Hacker News: "Amazon Time Sync Service now supports microsecond-accurate time" discussion (2023)](https://news.ycombinator.com/item?id=38306541) — practitioner commentary comparing PTP-based time sync to TrueTime

## Lecture 14 — Optimistic Concurrency Control
- [Lecture 14: Optimistic Concurrency Control — YouTube](https://www.youtube.com/watch?v=Cw6Nj2evjSs) — the source video itself (MIT 6.824 Distributed Systems, Spring 2020)
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers; assigned reading for this lecture is the FaRM paper
- [No compromises: distributed transactions with consistency, availability, and performance — SOSP 2015](https://www.sigops.org/s/conferences/sosp/2015/current/2015-Monterey/printable/091-dragojevic.pdf) — Dragojević, Narayanan, Nishtala, Castro; the primary paper this lecture is based on, source of Figure 4 (the OCC commit protocol) and the 58-microsecond transaction latency figure
- [FaRM: Fast Remote Memory — NSDI 2014](https://www.usenix.org/system/files/conference/nsdi14/nsdi14-paper-dragojevic.pdf) — the earlier paper by the same authors, referenced in the lecture, describing FaRM's RDMA-based architecture and transaction API
- [Optimistic concurrency control — Wikipedia](https://en.wikipedia.org/wiki/Optimistic_concurrency_control) — used for OCC's 1979/1981 Kung & Robinson origin, the phase breakdown, and real-world adopters (Kubernetes, DynamoDB, MediaWiki, Bugzilla, Redis, Entity Framework)
- [Remote direct memory access — Wikipedia](https://en.wikipedia.org/wiki/Remote_direct_memory_access) — used for RDMA's zero-copy/no-CPU-involvement mechanics and RoCE's post-2018 mainstreaming over ordinary Ethernet
- [Hacker News: "Borg: The Predecessor to Kubernetes" discussion](https://news.ycombinator.com/item?id=9428043) — used for the Google Omega/OCC-contention-storms community perspective
- [Hacker News: "The Future of NoSQL" discussion](https://news.ycombinator.com/item?id=8599198) — used for the pushback on over-crediting OCC as Spanner's key innovation versus TrueTime

## Lecture 17 — COPS, Causal Consistency
- [Lecture 17: COPS, Causal Consistency — YouTube](https://www.youtube.com/watch?v=fR_NB714EAI) — the source video itself (MIT 6.824 Distributed Systems, Spring 2020)
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers; assigned reading for this lecture is the COPS paper
- [COPS: Scalable Causal Consistency — project page, Princeton](http://sns.cs.princeton.edu/projects/cops/) — the paper authors' own project page for "Don't Settle for Eventual: Scalable Causal Consistency for Wide-Area Storage with COPS" (Lloyd, Freedman, Kaminsky, Andersen, SOSP 2011), the paper this lecture is based on
- [Causal consistency — Wikipedia](https://en.wikipedia.org/wiki/Causal_consistency) — used for the community-perspective section: formal consistency-hierarchy framing (PRAM vs. causal vs. sequential), vector-clock vs. dependency-graph implementation alternatives, and named real systems (MongoDB causally consistent sessions, AntidoteDB)
- [Don't Settle for Eventual Consistency (2014) — Hacker News discussion](https://news.ycombinator.com/item?id=14724459) — practitioner confirmation of the "strong locally, causal+ across datacenters" framing and the client-datacenter-locality caveat (losing causal consistency if a client connects to different datacenters)
- [Distributed Systems Classics (2017) — Hacker News discussion](https://news.ycombinator.com/item?id=49705406) — confirms the COPS paper's continued status as a widely-cited "classic" in distributed systems reading lists

## Lecture 19 — Bitcoin
- [Lecture 19: Bitcoin — YouTube](https://www.youtube.com/watch?v=K_euhRou98Y) — the source video itself (MIT 6.824 Distributed Systems, Spring 2020)
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers; assigned reading for this lecture is the Bitcoin whitepaper
- [Bitcoin: A Peer-to-Peer Electronic Cash System — Nakamoto, 2008 (bitcoin.org)](https://bitcoin.org/bitcoin.pdf) — Satoshi Nakamoto's original whitepaper describing the blockchain, proof-of-work, and longest-chain-rule mechanisms this entire lecture teaches
- [Bitcoin — Wikipedia](https://en.wikipedia.org/wiki/Bitcoin) — used for the community-perspective section: difficulty-recalibration cadence (2,016 blocks), block-size/SegWit/Bitcoin Cash fork history, halving schedule and 2140 reward exhaustion, 2025 energy-consumption estimate
- [Bitcoin Gold hit by 51% attacks, $72K in cryptocurrency double-spent — Hacker News discussion](https://news.ycombinator.com/item?id=22160035) — real-world confirmation of a 51%-attack double-spend, cited in the community-perspective section
- [Show HN: Cost of a 51% Attack on Popular Cryptocurrencies — Hacker News discussion](https://news.ycombinator.com/item?id=17173051) — practitioner cost estimates for 51% attacks, cited in the community-perspective section
- [Cost of a 51% attack for different cryptocurrencies? — Hacker News discussion](https://news.ycombinator.com/item?id=22160523) — further practitioner cost-estimate debate (crypto51.app), cited in the community-perspective section

## Lecture 18 — Fork Consistency, Certificate Transparency
- [Lecture 18: Fork Consistency, Certificate Transparency — YouTube](https://www.youtube.com/watch?v=UKdLJ7-0iFM) — the source video itself (MIT 6.824 Distributed Systems, Spring 2020); note's own warning callout explains the title/content mismatch (the actual talk is entirely about Certificate Transparency, not SUNDR)
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers
- [MIT 6.5840 (6.824) course schedule](https://pdos.csail.mit.edu/6.824/schedule.html) — used to confirm "Fork Consistency, SUNDR" is the current course's own separate lecture/reading, distinct from this Certificate Transparency lecture
- Li, Jinyuan; Krohn, Maxwell; Mazières, David; Shasha, Dennis, "Secure Untrusted Data Repository (SUNDR)," OSDI 2004 — the real paper behind SUNDR's fork consistency guarantee, used only in the note's clearly-labeled supplementary section, cited per the course's own current reading assignment for its separate "Fork Consistency, SUNDR" lecture
- [Certificate Transparency — Wikipedia](https://en.wikipedia.org/wiki/Certificate_Transparency) — used for the community-perspective section: mandatory-enforcement timeline across Chrome/Safari/Firefox, gossip's real-world absence, Static CT API/Sunlight migration, CT v2's lack of adoption, public-logging side effects
- [RFC 9162 — Certificate Transparency Version 2.0](https://www.rfc-editor.org/rfc/rfc9162) — current IETF CT standard, successor to RFC 6962 (contemporaneous with this 2020 lecture)
- [crt.sh](https://crt.sh/) — a public Certificate Transparency log search engine, referenced in the real-world implementation guide

## Lecture 16 — Cache Consistency: Memcached at Facebook
- [Lecture 16: Cache Consistency: Memcached at Facebook — YouTube](https://www.youtube.com/watch?v=Myp8z0ybdzM) — the source video itself (MIT 6.824 Distributed Systems, Spring 2020)
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers; assigned reading for this lecture is "Scaling Memcache at Facebook"
- [Scaling Memcache at Facebook — USENIX NSDI 2013 (PDF)](https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf) — Nishtala et al., the paper this lecture is based on
- [Memcached — Wikipedia](https://en.wikipedia.org/wiki/Memcached) — used for the community-perspective section: architecture, lack of a built-in lease primitive, and the 2018 DDoS amplification incident
- [Scaling Memcache at Facebook (2021) — Hacker News discussion](https://news.ycombinator.com/item?id=36397485) — practitioner retrospective confirming the architecture's continued relevance
- [Django - Avoiding dog-piling or thundering herd in memcached — Stack Overflow, via Hacker News](http://stackoverflow.com/questions/9858557/avoiding-dog-piling-or-thundering-herd-in-a-memcached-expiration-scenario) — confirms thundering herd/dog-piling as a general pattern beyond Facebook, cited in the community-perspective section
- [Roblox October Outage Postmortem — Hacker News discussion](https://news.ycombinator.com/item?id=30013919) — a 2022 real-world incident thread that directly cites the Scaling Memcache at Facebook paper, cited in the community-perspective section

## Lecture 20 — Blockstack
- [Lecture 20: Blockstack — YouTube](https://www.youtube.com/watch?v=XvXK_vZ0BNw) — the source video itself (MIT 6.824 Distributed Systems, Spring 2020, final lecture)
- [MIT 6.824 course site](https://pdos.csail.mit.edu/6.824/) — official schedule, labs, and papers; assigned reading for this lecture is the Blockstack paper
- [Blockstack: A Global Naming and Storage System Secured by Blockchains — USENIX ATC 2016 (PDF)](https://files.usenix.org/s3fs-public/cdn/atc16_paper-ali.pdf) — Ali, Nelson, Shea, Freedman, the paper this lecture is based on; source of the Namecoin-to-Bitcoin migration history used in the community-perspective section
- [Blockstack USENIX ATC '16 conference page](https://www.usenix.org/conference/atc16/technical-sessions/presentation/ali) — abstract, author list, slides, and presentation audio for the paper above
- [Stacks blockchain — Wikipedia](https://en.wikipedia.org/wiki/Stacks_blockchain) — used for the community-perspective section: the 2020 Blockstack-to-Stacks rebrand, the 2021 decentralization handoff and SEC exit report, and the CityCoins/MiamiCoin history
- [Blockstack created fake users to unlock investments — Hacker News discussion](https://news.ycombinator.com/item?id=22329781) — community concern about inflated adoption numbers, used in the community-perspective section
- [SEC Clears Blockstack to Hold First Regulated Token Offering — Hacker News discussion](https://news.ycombinator.com/item?id=20407766) — the 2019 SEC-qualified token-offering milestone referenced in the community-perspective section
