---
title: "Lecture 1 - Quiz"
tags: [practice, quiz, mit-6824, lecture1]
---

# Lecture 1 — Quiz

No answers here — see [[Lecture 1 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, which of the following is the recommended first step when designing a new system?
A. Design for distribution from the start, since you'll need to scale eventually
B. Determine whether the problem can be solved on a single computer
C. Choose a consistency model before anything else
D. Decide how many replicas you'll need for fault tolerance

**M2.** Which of the following is explicitly listed in the lecture as one of the four reasons people build distributed systems?
A. To reduce the total number of lines of code
B. To achieve a security isolation goal
C. To avoid having to write tests
D. To simplify the programming model compared to a single machine

**M3.** In the lecture's word-count MapReduce example, what does the `Map` function emit for a word it encounters?
A. The word as the key, and a running count as the value
B. The word as the key, and the string "1" as the value
C. The filename as the key, and the word as the value
D. Nothing — `Map` only sorts words alphabetically

**M4.** What does "scalable speedup" mean, as defined in the lecture?
A. Any increase in hardware improves the user interface
B. Doubling the computers lets you solve the problem in half the time (or handle twice the throughput)
C. Adding computers always eventually doubles your storage capacity
D. A system that scales automatically without any design work

**M5.** Which non-volatile storage tool does the lecture name as one of the two biggest tools for fault tolerance?
A. In-memory caching
B. Replication
C. Load balancing
D. Compression

## Hard

**H1.** A web application currently runs on one web server and one database server. Traffic grows, and the team adds nine more web servers (ten total), all talking to the same single database. According to the lecture's reasoning, what is the most likely outcome?
A. Throughput scales linearly to 10x with no further changes needed
B. The database eventually becomes the bottleneck, and adding more web servers stops helping
C. The web servers will automatically shard the database among themselves
D. PHP or Python's inefficiency will become the limiting factor before the database does

**H2.** A system is described as "recoverable" but not "available." Which of the following best matches what will happen when a failure occurs?
A. The system continues serving all requests normally throughout the failure
B. The system stops responding until repaired, then resumes correctly with no lost correctness
C. The system permanently loses all data the moment any failure occurs
D. The system splits into two independently operating halves

**H3.** Two replicas of a key/value store are placed in the same server rack to minimize network latency between them. Based on the lecture's discussion of fault tolerance and replica independence, what is the main risk of this choice?
A. The replicas will have slightly different consistency models
B. A single shared failure (e.g., a tripped power cable) could take down both replicas at once, defeating the purpose of replication
C. The replicas will run MapReduce jobs more slowly
D. GFS will refuse to store data on co-located replicas

**H4.** In the MapReduce architecture described in the lecture, why does the master try to schedule a map task on the same machine that already stores its input data on local disk?
A. To avoid a network transfer and use a fast local disk read instead
B. Because GFS requires computation to happen on the exact machine storing the data
C. To reduce the number of reduce tasks needed later
D. Because only that machine has the correct version of the Map function

## Very Hard

**V1.** Suppose a distributed key/value store offers strong consistency, and its two replicas are placed on opposite sides of a continent (for failure independence). Based on the lecture's discussion of consistency and the physical constraints it mentions, which of the following best describes the unavoidable cost of this design?
A. None — strong consistency can always be made as fast as weak consistency with good engineering
B. Every operation requiring the strong-consistency guarantee must pay a latency cost on the order of the cross-continent network round-trip, because confirming or consulting the distant replica takes real time
C. The cost only appears during the initial replica setup, not during normal operation
D. Strong consistency is unaffected by replica distance; only weak consistency is

**V2.** A team wants to run an iterative algorithm (like PageRank) using the version of MapReduce described in this lecture, where each iteration's output feeds the next iteration's input. Based on what the lecture says about this limitation, which statement is most accurate?
A. MapReduce natively supports iteration with a single job; no extra work is needed
B. The team must manually chain multiple distinct MapReduce jobs together, each formatted to produce input the next job expects, since this version of MapReduce doesn't support this directly
C. This use case is impossible with MapReduce under any circumstances
D. Only the Reduce function needs to change; Map can stay identical across all iterations with no coordination needed

**V3.** Consider a MapReduce job where a single `Reduce` call for key "X" unexpectedly receives values that were produced by a buggy `Map` invocation with a side effect (e.g., it incremented a global counter outside its own arguments). Based on the lecture's description of what makes Map/Reduce safely parallelizable, why does this violate the model's core assumption, and what specific guarantee breaks as a result?
A. Nothing breaks — Map functions are allowed to have side effects as long as Reduce ignores them
B. It breaks the assumption that Map calls are pure functions of their own arguments only, which is what allows the framework to run, retry, or reorder Map invocations safely — a side effect could be applied multiple times (on retry) or in a run-dependent order, making results non-deterministic
C. It only affects the shuffle step's network cost, not correctness
D. It would only matter if the global counter were stored in GFS rather than in memory
