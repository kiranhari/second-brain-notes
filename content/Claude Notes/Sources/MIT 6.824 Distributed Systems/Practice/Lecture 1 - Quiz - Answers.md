---
title: "Lecture 1 - Quiz - Answers"
tags: [practice, quiz, answers, mit-6824, lecture1]
---

# Lecture 1 — Quiz — Answers

See questions in [[Lecture 1 - Quiz]].

## Medium

**M1. Answer: B.**
The lecture opens with exactly this advice: if a problem can possibly be solved on a single computer, do it that way — it's always easier, and distributed systems are strictly harder, not simpler. (A) inverts this advice. (C) and (D) are real later concerns but not the *first* question to ask.

**M2. Answer: B.**
Security isolation (splitting computation across machines to contain untrusted/buggy code) is explicitly one of the lecture's four reasons, alongside performance, fault tolerance, and physical necessity. (A), (C), and (D) are not reasons given in the lecture — distributed systems generally *increase* code complexity and testing burden, not decrease it.

**M3. Answer: B.**
The lecture's word-count example has `Map` emit `(word, "1")` for every occurrence — the value is literally the string "1", not a running count (counting happens later, in `Reduce`). (A) describes counting logic that Map doesn't do. (C) reverses key and value incorrectly — the filename is Map's input key, which the lecture notes is typically *ignored* for word count.

**M4. Answer: B.**
Scalable speedup is defined as solving the same problem in proportionally less time (or handling proportionally more throughput) as you add computers — e.g., 2 computers → half the time or double the throughput. (A), (C), and (D) don't match the lecture's definition.

**M5. Answer: B.**
The lecture names two biggest tools for fault tolerance: non-volatile storage and replication. (A) caching is volatile and not fault-tolerant on its own. (C) and (D) aren't discussed as fault-tolerance tools in this lecture.

## Hard

**H1. Answer: B.**
This is the lecture's own worked example: adding web servers scales well up to a point, but eventually the single shared database becomes the bottleneck, and additional web servers stop improving throughput. (A) is the naive assumption the lecture explicitly warns against ("rarely infinite"). (C) describes a design the lecture says requires real, deliberate engineering work, not something that happens automatically. (D) inverts the lecture's framing — PHP/Python inefficiency is explicitly described as tolerable *as long as* the database isn't the bottleneck, i.e., the database hits its limit first in this scenario.

**H2. Answer: B.**
Recoverability is defined as: the system may stop responding entirely during a failure, but resumes with no loss of correctness once repaired. (A) describes availability, not recoverability — this is the key distinction the lecture draws between the two terms. (C) and (D) aren't part of either definition.

**H3. Answer: B.**
The lecture's own example: co-locating replicas in the same rack means a single shared failure (like someone tripping over the power cable) can take out both copies simultaneously, destroying the independent-failure assumption replication relies on for fault tolerance. (A), (C), and (D) are not risks the lecture associates with rack co-location.

**H4. Answer: A.**
The master's data-locality scheduling exists specifically to turn what would otherwise be a network transfer into a local disk read, given how network-bandwidth-constrained the 2004 system was (as detailed in the "network bottleneck" section of the note). (B) overstates it as a hard requirement rather than an optimization; GFS/MapReduce can and did fall back to network reads when locality wasn't possible. (C) and (D) aren't reasons given in the lecture.

## Very Hard

**V1. Answer: B.**
This follows directly from combining two things the lecture says: (1) strong consistency generally requires consulting/confirming replicas before answering, and (2) physically separated replicas (for failure independence) are separated by real distance, meaning real propagation delay. The unavoidable cost is a latency hit proportional to that distance on operations needing the guarantee — this is a physical constraint (speed of light / realistic network propagation), not an engineering shortcoming fixable by "good enough" code, which rules out (A) and (D). (C) misdescribes the cost as one-time rather than per-operation.

**V2. Answer: B.**
The lecture explicitly raises this limitation: MapReduce (as described) requires manually chaining multiple distinct jobs for iterative algorithms like PageRank, with each job's Reduce output formatted for the next job's Map input — this was named as a real shortcoming of the framework, which is why later, more sophisticated systems (mentioned as coming later in the course) handle full pipelines natively. (A) and (C) overstate in opposite directions; (D) invents a distinction (Map needing no changes) not discussed in the lecture.

**V3. Answer: B.**
The lecture states Map functions must be "completely independent" and "purely functional" — looking only at their own arguments, with no outside side effects — because this is precisely what lets the framework run Map invocations in any order, on any machine, and safely retry them (e.g., after a worker failure) without changing the result. A side effect on a shared resource (like a global counter) breaks that guarantee: a retried or re-ordered Map call could apply the side effect more than once or in a different order, making the job's result depend on execution details it was never supposed to depend on. (A) misstates the model's actual requirement; (C) and (D) misattribute the problem to the wrong mechanism.
