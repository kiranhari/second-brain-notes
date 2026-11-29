---
title: "Chapter 2 - Quiz - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 2
tags: [book-notes, quiz, answers, ddia]
status: done
---

# Chapter 2 - Quiz - Answers

Answer key and explanations for [[Chapter 2 - Quiz]].

## Medium

**M1. Correct: B.** Throughput is requests (or data volume) processed per second. (A) describes response time instead. (C) describes an error rate, a different metric the chapter never calls throughput. (D) describes a resource allocation, not a measured rate.

**M2. Correct: C.** The chapter's own definition: a p95 of X means 95 out of 100 requests take less than X. (A) inverts the definition. (B) confuses percentile with a ratio of the mean, two unrelated concepts. (D) conflates a latency percentile with a throughput-capacity measure.

**M3. Correct: B.** A fault is one part of the system failing to work correctly. (A) is the chapter's definition of failure instead. (C) and (D) are not technical terms the chapter uses this way at all.

**M4. Correct: B.** Materialization means precomputing and storing a query's result, so later reads are cheap lookups instead of expensive recomputation. (A) describes the naive polling approach the chapter rejects. (C) and (D) are unrelated operations the chapter never ties to materialization.

**M5. Correct: B.** Linear scalability is explicitly defined as doubling resources enabling double the load at the same performance. (A) describes a degradation pattern, the opposite of the good outcome linear scalability names. (C) overstates the claim, the chapter is clear architectures do need rethinking at new orders of magnitude. (D) describes superlinear cost growth, which the chapter calls the common, undesirable case, not linear scalability.

**M6. Correct: B.** An SPOF is a part whose failure causes the whole system to fail. (A), (C), and (D) describe unrelated properties (build order, cost, failure history) the chapter never uses to define an SPOF.

## Hard

**H1. Correct: C.** This exact sequence, growing queueing delay, timeouts, resends, more load, is the chapter's own description of a retry storm, which can push a system into a metastable failure that persists even after the original load spike passes. (A) describes a different effect, slow requests blocking faster ones behind them in a queue, not a load-amplifying feedback loop. (B) describes amplification from parallel calls within one request, a different mechanism. (D) is an invented term combining two unrelated chapter concepts.

**H2. Correct: B.** This is tail latency amplification exactly as the chapter describes it: Service B needs all five parallel calls to succeed, so it has five chances for one call to land in the shared p99 tail, making a slow overall result more likely than Service A, which only has one chance. (A) ignores the amplification effect the chapter specifically names for this scenario. (C) has the direction backwards, more calls increases risk of slowness, not fewer. (D) contradicts the chapter's entire point about why percentiles matter for user experience.

**H3. Correct: B.** The chapter argues directly that "human error" is a symptom of the sociotechnical system, not its root cause, so a checklist alone, without investigating or changing the system conditions that made the mistake easy and consequential, misses the real fix. (A) overclaims what any single fix could guarantee. (C) is false, this is squarely a reliability question under the chapter's own fault/failure framing. (D) misapplies operability, a checklist is a process change, not system automation.

**H4. Correct: C.** Independent machines with their own CPU/RAM/disk, coordinating only over a conventional network, is the chapter's exact definition of shared-nothing architecture (horizontal scaling). (A) describes the opposite move, toward one bigger machine. (B) describes a different architecture, independent compute nodes sharing one disk array, not what's described here. (D) misapplies an unrelated reliability concept to a scalability decision.

**H5. Correct: A.** The chapter states plainly that redundancy is most effective when faults are independent, but experience shows real component failures are often correlated, so hardware redundancy reduces but does not eliminate correlated-failure risk, which is why multi-datacenter, software-level fault tolerance still matters on top of it. (B) is factually wrong, the chapter discusses RAID and similar techniques as standard cloud-era practice. (C) misstates the chapter's point, which is about correlation, not relative frequency. (D) inverts a specific stated fact (ECC memory *reduces*, but does not eliminate, uncorrectable errors; it does not increase them).

## Very Hard

**V1. Correct: B.** The chapter is explicit that queueing delay is invisible from the server's own point of view, and that response times must be measured on the client side to be meaningful, server-side-only measurement is the classic way a dashboard's p99 looks great while real users still suffer. (A) describes a different, simpler mislabeling error not implied by the scenario. (C) describes a legitimate production technique (approximate percentile libraries) that the chapter does not frame as a source of this kind of blind spot. (D) describes the chapter's warning about aggregating percentiles incorrectly, a related but distinct mistake from what's described here.

**V2. Correct: B.** The chapter's precise justification is that deliberately injecting faults keeps the fault-tolerance machinery continually exercised and tested, increasing confidence it will work correctly when faults occur naturally and unplanned, not that it reduces the underlying fault rate. (A) misstates the mechanism entirely, chaos engineering does not reduce real-world faults. (C) invents a legal requirement the chapter never mentions. (D) overstates chaos engineering's role, the chapter never claims it replaces redundancy.

**V3. Correct: B.** The chapter's actual claim is nuanced: for a system with few users, the engineering priority should be simplicity and flexibility rather than speculative scale-readiness, which is different from saying scalability thinking is irrelevant entirely, the questions ("what happens if load grows," "where are the limits") still apply, just with a different current answer. (A) invents a threshold the chapter never states. (C) contradicts the chapter's explicit warning against premature optimization. (D) conflates two concepts the chapter treats as distinct throughout the chapter.

**V4. Correct: B.** The chapter is explicit that fault tolerance is always bounded to a certain number and type of fault, "tolerate any number of faults" is called an incoherent goal, so a precise fault-tolerance claim must say what it tolerates (e.g., 2 of 10 nodes). (A) contradicts this directly. (C) misreads the chapter, tolerating a bounded, specified set of faults is exactly what meaningful fault tolerance looks like, not a disqualifying weakness. (D) invents a claim about cloud infrastructure the chapter never makes.

**V5. Correct: B.** The chapter lists "an interaction between different systems results in emergent behavior that does not occur when each system is tested in isolation" as its own explicit category of software fault, precisely matching this scenario, and the direct implication is that per-component isolated testing is insufficient to catch this class of bug. (A) misapplies a hardware-fault category to a software interaction problem. (C) misapplies SPOF, which is about one component's failure causing total failure, not an interaction between two working components. (D) misapplies metastable failure, which is specifically about load/retry feedback loops, not emergent cross-system interaction.
