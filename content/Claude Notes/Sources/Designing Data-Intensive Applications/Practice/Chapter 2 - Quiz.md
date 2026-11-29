---
title: "Chapter 2 - Quiz"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 2
tags: [book-notes, quiz, ddia]
status: done
---

# Chapter 2 - Quiz

Multiple choice. No answers here, check [[Chapter 2 - Quiz - Answers]] once you've picked an answer for each. Chapter note: [[Chapter 2 - Defining Nonfunctional Requirements]].

## Medium

**M1.** Per the chapter, what is throughput?
A. The elapsed time from request to received answer
B. The number of requests, or data volume, processed per second
C. The percentage of requests that return an error
D. The total number of servers allocated to a service

**M2.** What does the 95th percentile (p95) of response time mean?
A. 95% of requests take longer than this value
B. This value is 95% of the mean response time
C. 95 out of 100 requests take less than this value
D. The system can handle 95% of its maximum throughput at this value

**M3.** Per the chapter's precise definitions, what is a fault?
A. An event where the entire system stops meeting its SLO
B. A part of the system that stops working correctly
C. A bug discovered during code review before release
D. Any error message shown to an end user

**M4.** What does the chapter mean by "materialization" in the home-timeline case study?
A. Running the same query every time a user requests their timeline
B. Precomputing and storing the result of a query so reads become cheap lookups
C. Converting a SQL query into a NoSQL equivalent
D. Deleting old posts to save storage space

**M5.** Per the chapter, what does "linear scalability" mean?
A. Performance degrades at a constant, predictable rate as load grows
B. Doubling resources lets you handle double the load at the same performance
C. The system's architecture never needs to change as it grows
D. Cost grows faster than load, but in a straight-line, predictable way

**M6.** What is a single point of failure (SPOF), per the chapter?
A. The first component that was built when the system was originally designed
B. A part whose failure causes the failure of the whole system
C. The most expensive component in the system's infrastructure
D. A component that has never failed in production

## Hard

**H1.** A system's queueing delay grows so long that clients time out and resend requests, further increasing load. What is this specific phenomenon called?
A. Head-of-line blocking
B. Tail latency amplification
C. A retry storm, potentially leading to a metastable failure
D. Cascading horizontal scaling

**H2.** Two services report the exact same p99 response time, but Service A is called once per end-user request, and Service B is called five times in parallel per end-user request. What should you expect?
A. Both services produce an identical proportion of slow end-user requests
B. Service B's requests are more likely to appear slow overall, due to tail latency amplification
C. Service A's requests are more likely to appear slow, since it has fewer chances to recover
D. Neither service's percentile has any bearing on end-user-perceived speed

**H3.** A team adds a stricter approval checklist after an operator's config mistake caused an outage, without changing anything about the deployment pipeline itself. Per the chapter's view of human error, what is the most likely limitation of this fix?
A. It will probably prevent all future outages of any kind
B. It treats a symptom of the sociotechnical system as if it were the root cause
C. It is not actually related to reliability as the chapter defines it
D. It will reduce the system's operability by adding automation

**H4.** A company considers moving from one large, powerful database server to many independent, commodity servers coordinating over a network. Which architecture are they moving toward?
A. Shared-memory, to gain vertical scaling benefits
B. Shared-disk, to centralize storage across machines
C. Shared-nothing, trading single-machine simplicity for horizontal scalability
D. A single point of failure, by removing hardware redundancy

**H5.** A service separates storage into redundant, independent hardware while keeping it served from a single compute process. According to the chapter, why is hardware redundancy alone not equivalent to full fault tolerance?
A. Because redundancy only helps when faults are independent, and real failures are often correlated
B. Because redundancy techniques like RAID are incompatible with cloud environments
C. Because hardware faults are rarer than software faults, so redundancy is unnecessary
D. Because redundant disks always increase, not decrease, the uncorrectable error rate

## Very Hard

**V1.** A service's measured p99 looks excellent, but real users report frequent multi-second waits that never show up in the metrics. Combining the chapter's percentile and queueing concepts, what is the most likely measurement mistake?
A. The team is reporting the mean instead of a percentile, despite labeling it p99
B. The team is measuring response time on the server side, missing network and queueing delay the client experiences
C. The team is using an approximate percentile library instead of sorting the full list
D. The team is combining percentiles from multiple machines by adding histograms instead of averaging them

**V2.** A chaos engineering team deliberately kills random processes in production to "increase the fault rate." Per the chapter's own reasoning, what is the precise justification for this being a good idea rather than reckless?
A. It lowers the real-world fault rate by using up faults in advance
B. It continually exercises fault-tolerance code paths, building confidence they work when faults occur naturally
C. It satisfies a legal compliance requirement most cloud providers mandate
D. It replaces the need for redundant hardware entirely

**V3.** A startup argues "we're small, so scalability principles from this chapter don't apply to us at all." Using the chapter's own framing, what is the most precise correction to this claim?
A. Scalability principles only ever apply above a specific, universal user-count threshold
B. The principles still apply, but the correct current answer is to prioritize simplicity over premature scaling, not to ignore the topic
C. Small companies should still shard their database immediately to avoid rework later
D. Scalability and reliability are the same concept, so addressing one addresses the other

**V4.** A system tolerates up to two of ten nodes failing simultaneously, and the team wants to formally state its fault-tolerance guarantee. Per the chapter's own framing of fault tolerance, which statement is most accurate?
A. The system is fault-tolerant in general, with no need to specify which faults or how many
B. Fault tolerance claims are only meaningful when scoped to a specific number and type of fault
C. Since two is less than ten, the system is not meaningfully fault-tolerant at all
D. Fault tolerance guarantees become void once a system uses cloud infrastructure

**V5.** A postmortem concludes that an "emergent interaction between two independently-tested systems" caused an outage, with no single faulty component identifiable. Per the chapter, what category of software fault does this best describe, and what does it imply about prevention?
A. A correlated hardware fault, implying better RAID configuration would prevent recurrence
B. An interaction effect invisible in isolated testing, implying that testing components alone is not sufficient to catch it
C. A single point of failure, implying the fix is simply adding redundant hardware
D. A metastable failure, implying the fix is exponential backoff on the client
