---
title: "Chapter 2: Defining Nonfunctional Requirements"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 2
tags: [book-notes, data-systems, performance, reliability, scalability, maintainability, beginner-friendly]
status: done
---

# Chapter 2: Defining Nonfunctional Requirements

> [!cite] Book reference
> *Designing Data-Intensive Applications*, 2nd Edition, Martin Kleppmann & Chris Riccomini. O'Reilly Media. Chapter 2: "Defining Nonfunctional Requirements." Source: the user's uploaded PDF.

> [!summary] One-line takeaway
> Performance, reliability, scalability, and maintainability are not vague adjectives, they are measurable properties (response-time percentiles, fault classes, throughput-vs-resource curves, and change-friction) that you can define precisely enough to design and test for.

## Prerequisite concepts (read this first if you are new to this topic)

- **Functional vs. nonfunctional requirements.** A functional requirement describes what the system does (the screens, buttons, and operations). A nonfunctional requirement describes how well it does it (how fast, how reliable, how easy to change). Both are requirements, not "nice to haves," even though nonfunctional ones are often left unwritten.
- **SQL JOIN.** An operation that combines rows from two or more database tables based on a related column between them. The case study's home-timeline query joins three tables; you do not need to know SQL syntax deeply to follow the chapter, only that a JOIN pulls related rows together.
- **Cache.** A smaller, faster store that holds a copy of data so a system does not have to recompute or refetch it every time. A cache trades extra write-time work for much faster reads.
- **SLA / SLO**, briefly: a service level objective (SLO) is an internal performance target; a service level agreement (SLA) is a contract about what happens if that target is missed. The chapter defines both precisely later; this is just enough to follow the early sections.

## Why this chapter matters

Chapter 1 gave you the big trade-off vocabulary (OLTP/OLAP, cloud/self-hosted, distributed/single-node). This chapter gives you the measurement vocabulary, response time, throughput, percentiles, fault vs. failure, scalability, maintainability, that every later chapter assumes you already have. The social-network case study that opens the chapter is not a throwaway example: fan-out, materialized views, and the read/write trade-off it introduces reappear directly in Chapter 4 (storage and retrieval) and Chapter 12 (stream processing).

## Direct quotes from the book

> [!quote] On what nonfunctional requirements actually are
> "In addition, you probably have nonfunctional requirements: for example, the app should be fast, reliable, secure, legally compliant, and easy to maintain. These requirements might not be explicitly written down, because they may seem somewhat obvious, but they are just as important as the app's functionality; an app that is unbearably slow or unreliable might as well not exist."

> [!quote] On response time versus throughput
> "Response time: The elapsed time from the moment when a user makes a request until they receive the requested answer... Throughput: The number of requests per second, or the data volume per second, that the system is processing."

> [!quote] On why percentiles beat averages
> "The mean response time is useful for estimating throughput limits. However, the mean is not a very good metric if you want to know your 'typical' response time, because it doesn't tell you how many users actually experienced that delay."

> [!quote] On faults versus failures
> "A fault occurs when a particular part of a system stops working correctly... A failure occurs when the system as a whole stops providing the required service to the user... in other words, when it does not meet the SLO."

> [!quote] On "human error"
> "What we call 'human error' is not really the cause of an incident, but rather a symptom of a problem with the sociotechnical system in which people are trying their best to do their jobs."[^73]

> [!quote] On scalability not being a single number
> "Scalability is not a one-dimensional label, it is meaningless to say 'X is scalable' or 'Y doesn't scale.' Rather, discussing scalability means considering questions like these: If the system grows in a particular way, what are our options for coping with the growth?"

## The chapter in full (so you never need to re-read it)

### Case study: social network home timelines

The chapter grounds every abstract idea that follows in one running example: a simplified X/Twitter-style social network. Assumptions: 500 million posts/day (5,800/second average, spiking to 150,000/second), average user follows 200 people and has 200 followers (with huge variance, some celebrities have 100+ million followers).

**The naive approach.** Store users, posts, and follows in three relational tables (Figure 2-1). To build a user's home timeline (recent posts from people they follow), join `follows` to find who the user follows, then join `posts` to fetch recent posts by those people, sorted by timestamp. If clients poll this query every 5 seconds and 10 million users are online, that is 2 million queries/second, each one fanning out to up to 200 per-followee lookups, roughly 400 million lookups per second in the average case, and far worse for users following tens of thousands of accounts.

**The better approach: materialization.** Instead of computing the timeline on every read, precompute it. When a user posts, look up all their followers and insert the post directly into each follower's stored home-timeline structure, like delivering mail to a mailbox (Figure 2-2). This is called **fan-out**: one post triggers many downstream writes (at 5,800 posts/second and a fan-out factor of 200, about 1 million timeline writes/second, far less than the 400 million read-time lookups it replaces). This precompute-and-store pattern is called **materialization**, and the stored timeline is a **materialized view**: faster reads, in exchange for more work on writes. During traffic spikes, timeline delivery can simply be queued and delayed slightly, since timelines are still served instantly from the materialized cache.

**Two extreme cases the materialized approach must still handle:**
- A user following huge numbers of very active accounts generates a high write rate to their own timeline, but since they are not realistically reading every post anyway, it is acceptable to drop some of their timeline writes and show only a sample.
- A celebrity account posting once still fans out to millions of followers' timelines, and dropping those writes is *not* acceptable. The practical fix: store celebrity posts separately and merge them into a follower's timeline only at read time, avoiding millions of individual timeline writes per celebrity post, at the cost of extra engineering complexity.

### Describing performance: response time and throughput

Two core metrics:
- **Response time**: elapsed time from request to received answer, as experienced by the user.
- **Throughput**: requests (or data volume) processed per second; every hardware allocation has a **maximum throughput** it can sustain.

These two interact: as throughput approaches a system's maximum capacity, response time increases sharply, because of **queueing** (Figure 2-3), an already-busy CPU makes a new request wait its turn. Near the maximum, small increases in load cause disproportionately large increases in response time.

**A dangerous failure mode: when an overloaded system won't recover.** If queueing delay grows long enough, clients start timing out and resending requests, which increases the request rate further, worsening the overload, a **retry storm**. The system can get stuck in this bad state (a **metastable failure**) even after the original load spike passes, until it is explicitly rebooted or reset. Mitigations the chapter names: **exponential backoff with jitter** on the client (randomized, increasing delay between retries), **circuit breakers** or **token buckets** (temporarily stop calling a service that's been erroring/timing out), server-side **load shedding** (proactively reject requests near overload), and **backpressure** (explicitly tell clients to slow down).

**Latency vs. response time, precisely defined (Figure 2-4).** The book deliberately distinguishes terms often used interchangeably:
- **Response time**: everything the client sees, including every delay anywhere in the system.
- **Service time**: the duration the service is actively processing the request.
- **Queueing delay**: time spent waiting (for a CPU, for network buffer space) without being actively processed.
- **Latency**: the catch-all term for any time a request is not being actively processed; **network latency**/**network delay** specifically means time spent traveling through the network.

Response times vary request to request even for identical requests, random causes include background process context switches, TCP retransmission after a dropped packet, garbage collection pauses, page faults, even mechanical vibration in server racks. Queueing delay is often the single largest source of this variability: because a server can only process a limited number of things in parallel (bounded by CPU cores), a handful of slow requests can hold up many subsequent fast ones, an effect called **head-of-line blocking**. Because queueing delay is invisible from the server's own perspective, response times must be measured **on the client side** to be meaningful.

### Average, median, and percentiles

Response time should be treated as a **distribution**, not a single number (Figure 2-5). The **mean** (arithmetic average) is useful for estimating throughput limits, but a poor proxy for "typical" experience, because it does not tell you how many users actually hit that delay. **Percentiles** are usually better: sort all response times fastest to slowest; the **median** (50th percentile, p50) is the halfway point, half of requests are faster, half slower. Higher percentiles (p95, p99, p999) describe how bad the slow outliers are: a p95 of 1.5 seconds means 95 of 100 requests finish under 1.5s, and 5 do not.

High percentiles are called **tail latencies**, and they matter disproportionately: the book notes Amazon defines internal service targets around the 99.9th percentile (1 in 1,000 requests) specifically because the slowest requests often belong to the most valuable, highest-data-volume customers; optimizing further, to the 99.99th percentile, was judged not worth the cost for Amazon's purposes, since gains there are small and dominated by factors outside anyone's control.

**The evidence on user impact of latency is messier than commonly assumed.** The chapter is refreshingly skeptical here: a widely repeated 2006 Google claim (400ms to 900ms slowdown, 20% drop in traffic/revenue) is contrasted with a 2009 Google study finding only a 0.6% drop from a 400ms increase, and a same-year Bing finding of 4.3% ad-revenue loss from a 2-second load-time increase. A 2017 Akamai study claiming a 100ms slowdown cut ecommerce conversion by up to 7% is flagged as likely confounded, since the very fastest-loading pages in that dataset were often content-free error pages, meaning the study never isolated load-time effects from content effects. A cleaner 2018 Yahoo study, controlling for search-result quality, found 20-30% more clicks on faster results when the gap was 1.25 seconds or more.

**Tail latency amplification.** When serving one end-user request requires calling multiple backend services (even in parallel), the overall request is only as fast as its *slowest* parallel call (Figure 2-6). Even if just a small fraction of individual backend calls are slow, an end-user request touching many backend calls has a much higher chance that *at least one* of them lands in that slow percentile, so a larger proportion of end-user-facing requests end up slow than the per-backend-call percentile alone would suggest.

**SLOs and SLAs.** Percentiles underpin **service level objectives** (an internal target, e.g. "median under 200ms, p99 under 1 second, 99.9% non-error responses") and **service level agreements** (a contract specifying consequences, e.g. refunds, if the SLO is missed). Defining good availability metrics for SLOs/SLAs in practice is harder than it sounds.

**Computing percentiles in practice.** For dashboards, you need to calculate percentiles on a rolling window efficiently. The naive approach (store every response time, sort each minute) works at small scale; at larger scale, approximate percentile-estimation libraries exist (HdrHistogram, t-digest, OpenHistogram, DDSketch). One sharp warning: **averaging percentiles together is mathematically meaningless** (e.g. to combine data across machines or downsample over time); the correct way to combine percentile data from multiple sources is to add the underlying histograms, not average the percentile values themselves.

### Reliability and fault tolerance

Intuitively, reliable software does what the user expects, tolerates user mistakes, performs adequately under expected load, and prevents unauthorized access. The book sharpens this with a precise distinction:
- **Fault**: one part of the system stops working correctly (a disk fails, a machine crashes, a dependency has an outage).
- **Failure**: the *system as a whole* stops providing its required service, in other words, it stops meeting its SLO.

Fault and failure are the same event viewed at different levels: a single hard drive failing is a failure if that drive *is* the whole system, but merely a fault if the system has redundant drives that absorb it. A system that keeps serving correctly despite certain faults is **fault-tolerant**; a part whose failure guarantees the whole system fails is a **single point of failure (SPOF)**. Fault tolerance is always bounded, a system might tolerate 2 of 10 disks failing simultaneously, not all 10; "tolerate any number of faults" is not a coherent goal (the book's own joke: tolerating the entire planet being swallowed by a black hole would require hosting in space).

**Fault injection and chaos engineering.** Counterintuitively, deliberately triggering faults (randomly killing processes without warning) can *increase* confidence in a system's fault tolerance, by continually exercising the failure-handling code paths instead of letting them sit untested until a real crisis. **Chaos engineering** is the discipline built around this idea. The book notes an important exception: prevention beats tolerance specifically where no "cure" exists after the fact, security breaches being the clearest example, once an attacker has exfiltrated sensitive data, no amount of fault tolerance undoes that.

**Hardware faults**, with real numbers the book cites directly: magnetic hard drives fail at roughly 2-5% per year (so a 10,000-disk cluster should expect about one failure per day); SSDs fail at roughly 0.5-1% per year but have a *higher* uncorrectable-bit-error rate than magnetic disks even when fairly new; about 1 in 1,000 machines has a CPU core that occasionally computes a wrong result (manufacturing defects); even with error-correcting-code (ECC) memory, over 1% of machines hit an uncorrectable memory error in a given year; and whole datacenters can become unavailable or be destroyed (power outage, fire, flood, earthquake, even a solar storm damaging power grids and undersea cables). Traditional redundancy (RAID, dual power supplies, backup generators) reduces single-machine failure rates, but redundancy's benefit depends on faults being **independent**, and real-world component failures are measurably correlated, whole racks or datacenters do go down together more often than independence would predict. This is precisely why distributed, multi-datacenter fault tolerance (covered in Chapters 6 and 10) matters, and why cloud providers organize machines into **availability zones**, explicitly tracking which resources are physically co-located and therefore likely to fail together. A practical operational bonus of multi-node fault tolerance: **rolling upgrades** become possible, patching one node at a time without any user-visible downtime, instead of requiring a full outage window.

**Software faults** are a harder category precisely because they tend to be *highly correlated* rather than independent, many nodes run the same software, so they share the same bugs. The book's concrete examples: a 2012 leap-second bug froze many Java applications simultaneously across multiple internet services; a firmware bug caused an entire model of SSD to fail at exactly 32,768 hours of operation, destroying the data on every affected drive; a runaway process consuming a shared limited resource (memory, threads, bandwidth); a dependency slowing down or returning corrupted responses; emergent behavior from systems interacting in ways never seen in isolated testing; and **cascading failures**, where one overloaded component's slowdown overloads the next component in turn. There is no single fix; the book lists a basket of partial mitigations: careful assumption-checking, thorough testing, process isolation, allowing crash-and-restart, avoiding retry-storm feedback loops, and continuous production monitoring.

**Humans and reliability.** One cited study found configuration changes by human operators were the *leading* cause of outages at large internet services, more than hardware faults (10-25% of cases). The book takes a firm, non-obvious stance here: labeling this "human error" and responding with tighter rules/compliance is "counterproductive", human error is a *symptom* of a sociotechnical system's design, not a root cause in itself, and complex systems routinely produce emergent, unexpected failures from component interactions that no individual "made a mistake." The recommended cultural response is **blameless postmortems**: after an incident, everyone involved shares full details without fear of punishment, which actually surfaces systemic fixes (resourcing priorities, incentive problems, neglected areas) that blame would suppress. The book's explicit warning against *both* failure modes of postmortem analysis: "Bob should have been more careful" is unproductive, but so is "we must rewrite the backend in Haskell", both dodge the actual sociotechnical investigation needed.

**How important is reliability, really?** Beyond nuclear plants and air traffic control, the book grounds this in two very different, deliberately uncomfortable examples: a parent's only copies of childhood photos/videos corrupted by a buggy database, and the real **Post Office Horizon scandal**, where hundreds of UK postal branch managers were wrongfully convicted of theft or fraud between 1999 and 2019 because of undetected bugs in accounting software, a root legal cause being English law's assumption that computer output is reliable unless proven otherwise. The book is blunt that this is probably the largest miscarriage of justice in British history, and that "software engineers may laugh at the idea that software could ever be bug-free, but this is little solace to the people who were wrongfully imprisoned." The chapter does allow that reliability can be deliberately traded down for development speed (e.g. an early-stage prototype for an unproven market), but insists this trade-off should be made consciously, not by default.

### Scalability

Scalability is a system's ability to cope with *increased* load, whether more users, more data volume, or both. The book pushes back directly on the dismissive "you're not Google, just use a relational database" framing: for an early-stage product with few users, the right engineering goal is usually simplicity and flexibility to iterate, not speculative scale-readiness, which the book calls, in the best case, wasted effort, and in the worst case, an inflexible design that is *harder* to evolve later. Scalability only becomes a live concern once real growth reveals your actual bottlenecks.

Crucially, **"scalable" is not a yes/no label for a system**; the only coherent way to discuss it is via specific questions: if load grows in a specific way, what are the options for coping, how do you add resources, and at current growth rates, when do you hit your current architecture's limits?

**Understanding load** comes first, usually some throughput measure (requests/second, GB/day, checkouts/hour), sometimes a peak-concurrency measure (simultaneous online users). Other statistical characteristics of load matter too: read/write ratio, cache hit rate, items per user, and whether the *average* case or a small number of *extreme* cases actually dominates your bottleneck.

Given an understanding of load, you can ask the scaling question two ways: holding resources fixed, how does performance change as load grows? Or, holding performance constant, how much do resources need to grow? The ideal is **linear scalability**: doubling resources lets you handle double the load at the same performance. Occasionally you can do even better (economies of scale, better peak-load distribution), but it is far more common for cost to grow *faster* than linearly, since a given write might require more work once you already hold a lot of data, even at the same request size.

**Shared-memory, shared-disk, and shared-nothing architectures**, the three classic ways to add hardware:
- **Shared-memory (vertical scaling / scaling up)**: one more powerful machine, more cores/RAM/disk, accessed by multiple threads/processes sharing the same RAM. Cost grows faster than linearly (a machine with 2x the resources typically costs significantly more than 2x), and bottlenecks mean it rarely actually delivers 2x throughput either.
- **Shared-disk**: multiple machines with independent CPU/RAM, but sharing one array of disks over a fast network (NAS or SAN). Historically used for on-premises data warehousing; locking overhead and contention limit its scalability.
- **Shared-nothing (horizontal scaling / scaling out)**: a distributed system of fully independent nodes (own CPU, RAM, disk), coordinating only over an ordinary network. Advantages: genuine potential for linear scaling, freedom to pick the best price/performance hardware (especially in the cloud), easier elastic resizing, and the ability to spread fault tolerance across multiple datacenters/regions. Costs: it requires explicit sharding (Chapter 7) and inherits the full complexity of distributed systems (Chapter 9).

A notable modern hybrid: some cloud-native database systems separate storage and transaction-execution into distinct services, multiple compute nodes sharing one storage service, superficially resembling shared-disk, but avoiding its classic scalability problems by exposing a purpose-built API instead of a generic filesystem/block-device abstraction.

**Principles for scalability.** There is no one-size-fits-all "magic scaling sauce", a system built for 100,000 small requests/second looks completely different from one built for 3 huge requests/minute, even at matching total data throughput. An architecture appropriate for one load level typically cannot absorb a 10x increase without rethinking, so it is usually not worth planning scaling more than about one order of magnitude ahead. The most broadly useful principle: break the system into smaller, largely independent components (the shared underlying idea behind microservices, sharding, stream processing, and shared-nothing architecture itself), the hard part being *where* to draw that line. An equally important second principle, easy to forget: do not over-engineer. A single-machine database is often the right call if it genuinely suffices; autoscaling is appealing but a manually-scaled system can have fewer operational surprises when load is predictable; 5 services are simpler to reason about than 50.

### Maintainability

Software does not physically wear out, but requirements drift, dependencies and platforms change, and bugs surface, so most of software's total lifetime cost is in ongoing maintenance (bug fixing, operational upkeep, failure investigation, platform migration, new features, technical debt), not initial development. Legacy maintenance is especially hard once institutional knowledge of *why* a system was built a certain way has left with the people who built it; because systems are embedded in human organizations, maintenance is "as much a people problem as a technical one." Every system that survives long enough eventually becomes legacy, so the book argues for designing with maintenance in mind from the start, via three named principles:

- **Operability**: make it easy for the organization to keep the system running smoothly. Good operability means monitoring/observability support, not depending on any individual machine staying up, clear documentation and a predictable operational model ("if I do X, Y happens"), sensible defaults with override room for administrators, self-healing where appropriate paired with manual override where needed, and predictable, low-surprise behavior overall. The book quotes a sharp aphorism here: "good operations can often work around the limitations of bad (or incomplete) software, but good software cannot run reliably with bad operations." Automation is essential at scale, but is explicitly a double-edged sword, it still leaves edge cases needing skilled human judgment, and an automated system that misbehaves is often *harder* to debug than one with a human directly in the loop, so more automation is not unconditionally better.
- **Simplicity**: make the system easy for new engineers to understand, via well-understood, consistent patterns, minimizing unnecessary complexity (a severely over-complex project is sometimes called a "big ball of mud"). Complexity directly increases maintenance cost and bug risk, since hidden assumptions and unexpected interactions become easier to overlook in code nobody can fully hold in their head. The book is honest that "simplicity" resists an objective definition (hiding complexity behind a simple interface vs. exposing a genuinely simple implementation are both defensible claims to simplicity), and that the popular "essential vs. accidental complexity" framing is itself flawed, since that boundary shifts as tooling evolves. The best general-purpose tool for managing complexity is **abstraction**: a good abstraction hides implementation detail behind a clean interface and is reusable across many applications, so quality improvements to the abstraction benefit every consumer at once (the book's own examples: high-level programming languages abstracting machine code, SQL abstracting on-disk data structures and concurrency). This book's own scope is explicitly these general-purpose, infrastructure-level abstractions (transactions, indexes, event logs), not application-specific ones like design patterns or domain-driven design, which you can build on top of what this book covers.
- **Evolvability**: make future change easy, since requirements are "much more likely to be in constant flux" than stable, new facts, new use cases, shifting business priorities, new platforms, new regulation, and growth-forced architecture changes are all named as normal, expected pressures, not exceptions. Agile practices (TDD, refactoring) address this at the level of a single codebase; the book is specifically interested in agility at the level of a whole *data system* composed of multiple services, for which it reserves the distinct term **evolvability**. Evolvability is tightly linked to simplicity and good abstractions, loosely coupled systems are easier to change than tightly coupled ones. One major, underrated obstacle to change is **irreversibility**: a migration you can still roll back from is low-stakes; one you cannot is high-stakes by definition, so minimizing irreversible decisions directly buys you flexibility later.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Functional vs. nonfunctional requirement | What the system does, vs. how well it does it (speed, reliability, ease of change) |
| Response time | Elapsed time from request to answer, as the client experiences it |
| Throughput | Requests (or data volume) processed per second |
| Service time | Time the service is actively processing a request (excludes queueing) |
| Queueing delay | Time spent waiting, not being actively processed |
| Latency | Catch-all for non-processing time; network latency specifically means time in transit |
| Head-of-line blocking | Slow requests delaying unrelated faster requests behind them in the same queue |
| Percentile (p50/p95/p99/p999) | The response time below which that percentage of requests complete |
| Tail latency | High-percentile (slow outlier) response time |
| Tail latency amplification | One slow parallel backend call slows the whole end-user request that depends on it |
| SLO / SLA | Internal performance target / contractual consequence if that target is missed |
| Fault | One component stops working correctly |
| Failure | The whole system stops meeting its SLO |
| Fault tolerance | Continuing correct service despite certain faults |
| Single point of failure (SPOF) | A part whose failure guarantees total system failure |
| Chaos engineering | Deliberately injecting faults to build confidence in fault tolerance |
| Availability zone | A cloud provider's grouping of physically co-located, correlated-failure-risk resources |
| Rolling upgrade | Patching a multi-node system one node at a time with no downtime |
| Blameless postmortem | Incident review focused on systemic causes, not individual blame |
| Scalability | A system's ability to cope with increased load |
| Linear scalability | Doubling resources lets you handle double the load at equal performance |
| Shared-memory / shared-disk / shared-nothing | Vertical scaling / disk-sharing cluster / fully independent nodes (horizontal scaling) |
| Maintainability | How easily a system can be operated, understood, and changed over time |
| Operability | Ease of keeping the system running smoothly in practice |
| Simplicity | Ease of a new engineer understanding the system |
| Evolvability | Ease of changing/adapting the system as requirements shift |
| Materialization / materialized view | Precomputing and storing a query's result so reads become cheap lookups |
| Fan-out | The multiplying factor by which one request triggers many downstream requests |

## Explain it simply (the Feynman test)

Imagine you time how long it takes 100 different people to walk through a doorway, one at a time. If you just average all 100 times, one person who got stuck tying their shoe for 20 seconds can drag the "average" up and make it look like everyone is slow, when really 95 people walked through in under 2 seconds. A **percentile** fixes this by instead asking "what time did the slowest 5 people take" (that's your p95), which tells you something an average never can: how many people actually had a bad experience, not just a blurred-together number. That is the entire reason the chapter prefers percentiles over averages for computer response times.

**Fault vs. failure**, explained simply: a fault is like one light bulb burning out in your house. A failure is the whole house going dark. If you only have one bulb, a fault and a failure are the same thing. If you have backup bulbs that switch on automatically, a bulb can burn out (a fault) without the house ever going dark (no failure). Nothing about the bulb itself tells you which one it is, it depends entirely on whether something is standing by to take over.

**Scalability**, in one sentence: it is not a sticker you put on a system saying "scalable" or "not scalable," it is closer to asking "if twice as many people show up to this restaurant tomorrow, what exactly would we need to change to still serve everyone well, and how long until we'd need to change it again."

## First-principles breakdown

**Claim: "percentiles are a better metric than the average."** Strip this to fundamentals: the average collapses an entire distribution into one number by construction, so it necessarily erases exactly the information a percentile is designed to preserve, how many requests, and which ones, sit at the slow end. This matters because user-perceived reliability is not generated by the *typical* request, it is generated by whichever request each individual user happens to send, so the metric you optimize should match the thing users actually experience one request at a time, not a population-level summary statistic. The hidden boundary condition: percentiles only help if you also measure them where the user actually feels them, client-side, end-to-end, because a backend-only measurement that excludes network and queueing time can look excellent while the user's real experience is poor (the chapter's own point about measuring on the client side). A second boundary condition, surfaced directly by the chapter's own account of the Google/Bing/Akamai/Yahoo studies: even "does latency affect user behavior" is not a settled empirical fact in general, several widely-cited statistics turn out to be either unreplicated, contradicted by later internal data, or confounded by an unrelated variable (page content) the original study never controlled for. The first-principles lesson is sharper than "percentiles matter": a percentile number only becomes decision-useful once you have also confirmed what it is actually correlated with in your own system, not inherited uncritically from someone else's published number.

**Claim: "blaming human error is counterproductive."** The underlying mechanism: a sociotechnical system (people plus the software they operate) fails when some combination of incentives, information, tooling, and workload interacts badly, a human "mistake" is the proximate trigger, but the system's design determined whether that specific, entirely human kind of slip was survivable or catastrophic. Punishing the person who triggered the failure does nothing to change the conditions that made the trigger possible, so the same category of incident recurs with a different person at the console next time. This reasoning has a real boundary, though, not named explicitly in the chapter but implied by its own aside about security: when the "fault" is a deliberate, informed bad act rather than an honest operational mistake under system pressure (the chapter's own carve-out for things that cannot be "cured" after the fact), the blameless-postmortem logic weakens, since the person was not a victim of bad system design in the same sense. The chapter's reasoning is specifically about *mistakes*, not all human-caused incidents indiscriminately.

## Visual representation

![Figure 2-1 from the book: A simple relational schema for a social network](Images/Ch2-Figure-2-1-relational-schema.png)
*Figure 2-1 (the book's own diagram, cropped from the source PDF): the users/posts/follows schema the home-timeline query runs against.*

```mermaid
erDiagram
    USERS ||--o{ POSTS : writes
    USERS ||--o{ FOLLOWS : "follower_id"
    USERS ||--o{ FOLLOWS : "followee_id"
    USERS {
        int id
        string screen_name
        string profile_image
    }
    POSTS {
        int id
        int sender_id
        string text
        int timestamp
    }
    FOLLOWS {
        int follower_id
        int followee_id
    }
```

![Figure 2-2 from the book: Fan-out, delivering new posts to every follower](Images/Ch2-Figure-2-2-fan-out.png)
*Figure 2-2 (the book's own diagram). Mermaid recreation of the fan-out idea below:*

```mermaid
flowchart LR
    A[User makes a post] --> B[All posts for that user]
    B -->|fan-out: insert into each follower's timeline| C[Follower 1 timeline]
    B --> D[Follower 2 timeline]
    B --> E[Follower 3 timeline]
    C --> F[Fast read: serve straight from the materialized timeline]
    D --> F
    E --> F
```

![Figure 2-3 from the book: As throughput approaches capacity, response time increases sharply](Images/Ch2-Figure-2-3-throughput-vs-response-time.png)
*Figure 2-3 (the book's own diagram): the queueing curve, flat at low load, then rising sharply as throughput nears the hardware's maximum.*

![Figure 2-4 from the book: Response time, service time, network latency, and queueing delay](Images/Ch2-Figure-2-4-response-time-breakdown.png)
*Figure 2-4 (the book's own diagram), a diagram style used throughout the rest of the book: time flows left to right, each node is a horizontal line, and a thick diagonal arrow is a request/response message.*

```mermaid
flowchart LR
    A[Client: make request] -->|network latency| B[Service: queued]
    B -->|queueing delay| C[Service: processing]
    C -->|service time| D[Service: response queued]
    D -->|queueing + network latency| E[Client: receive response]
```

![Figure 2-5 from the book: mean and percentiles across 100 sample requests](Images/Ch2-Figure-2-5-percentiles-histogram.png)
*Figure 2-5 (the book's own diagram): most requests cluster near the median, with occasional tall outlier bars at p95 and p99.*

![Figure 2-6 from the book: a single slow backend call slows the whole end-user request](Images/Ch2-Figure-2-6-tail-latency-amplification.png)
*Figure 2-6 (the book's own diagram): tail latency amplification, one 487ms backend call (Backend 6) dominates an otherwise-fast set of parallel calls.*

```mermaid
flowchart TD
    Start([Define a nonfunctional requirement]) --> Q1{Is it about speed\nof individual requests?}
    Q1 -->|Yes| Perf[Performance: measure response-time percentiles, not just the mean]
    Q1 -->|No| Q2{Does it stop working\ncorrectly when things go wrong?}
    Q2 -->|Yes, should not| Rel[Reliability: define fault tolerance, find SPOFs]
    Q2 -->|No| Q3{Does it need to handle\nmore load over time?}
    Q3 -->|Yes| Scale[Scalability: understand load, pick an architecture, avoid over-/under-building]
    Q3 -->|No| Maint[Maintainability: operability, simplicity, evolvability]
```

## Worked example - built directly in your vault

This chapter's core worked example is the percentile-vs-average distinction, directly reproducible as a small calculation. See [[Examples/Chapter 2 - Percentile Calculation|Chapter 2 - Percentile Calculation]] for a runnable Python snippet that takes a sample list of response times, computes the mean, median, p95, and p99, and shows concretely why the mean understates the tail.

## Real-world implementation guide

Next time you ship anything that serves requests, even a side project:

1. **Pick one percentile you will actually track** (p95 is a reasonable default for most side projects) and write it down as an informal target, even if you never build dashboards for it.
2. **Measure on the client side**, not just server logs, if you can, since queueing delay is invisible to the server itself.
3. **Name your single points of failure** in one list: database, server, DNS, whatever you depend on with no backup.
4. **Write one load number down**: current requests/day, or users/day, whatever is the real throughput measure for your project, so "did it 10x" is answerable later.
5. **Pick one of operability, simplicity, or evolvability** and do one small concrete thing for it this week (add a health-check endpoint, delete a weird workaround, write down why a database migration would be reversible or not).

This week's checklist:
- [ ] Write down the one percentile you're targeting for your main user-facing action.
- [ ] List your current single points of failure.
- [ ] Pick one maintainability principle and do one concrete thing for it.

## What the book doesn't tell you - community perspective (2024-2025)

- Independent chapter-notes (e.g. llimllib's public book-notes site) covering this exact chapter highlight that the functional/nonfunctional split, while a useful starting frame, is itself a bit fuzzy in practice, performance requirements in particular often blur into "functional" territory once a feature is contractually required to respond within a time budget (e.g. a trading system), so treat the distinction as a teaching device, not a rigid taxonomy.
- Gil Tene's "How NOT to Measure Latency" talk (predating this book but still the canonical deep-dive on the subject, and cited indirectly since Tene created HdrHistogram, one of the percentile libraries this chapter names directly) adds a sharper warning the chapter only hints at: naive percentile measurement tools suffer from "coordinated omission", if your measurement tool itself pauses or stalls during a slowdown, it silently stops counting the very slow requests you most need to see, making real-world tail latency look better than it is. This is a common practical trap when implementing the chapter's own "computing percentiles" advice.
- Practitioner discussion around metastable failures (the chapter's own cited HotOS 2021 paper) has grown since publication into its own mini-field; production postmortems from major cloud providers increasingly cite metastable dynamics explicitly as a root cause category, distinct from a simple overload, reinforcing that this is now considered a first-class failure mode to design for, not an edge case.

## Deeper commentary - how this applies to your setup specifically

For a beginner building personal projects, the most load-bearing idea in this chapter is not any specific number, it is the instruction to measure response time as a *distribution* and to understand your own system's load profile before reaching for any scaling technique. A side project with a handful of users has no meaningful percentile tail to speak of and no fan-out problem; the value of this chapter for you right now is vocabulary and a mental checklist (fault vs. failure, SPOF, operability/simplicity/evolvability) you can apply the first time a real user reports something slow or broken, rather than techniques you need to implement today.

## In your own words (fill this in yourself)

Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique across every source on learning from technical books, stronger than re-reading or highlighting.

> *(leave this blank until you've tried recalling the chapter yourself)*

## Practical / actionable takeaways

- [ ] For any service you build, decide up front which percentile (not average) you actually care about, and write it down as an explicit target (an informal SLO), even for a side project.
- [ ] The next time something in your own project is "slow," ask whether you are measuring on the client side or the server side, queueing delay is invisible from the server's own perspective.
- [ ] Identify one single point of failure in your current setup (a database with no replica, a single server) and decide consciously whether that risk is acceptable right now, rather than by default.
- [ ] Before adding any scaling technique (sharding, caching, more servers), write down the actual load number driving the decision, not a hypothetical future one.
- [ ] Pick one of operability, simplicity, or evolvability and name one concrete thing in your current project that works against it.

## Questions / things to decide for your own vault

- Once Chapter 4 (storage and retrieval) is done, should this chapter's materialized-view/fan-out discussion get a forward cross-link, since Chapter 4 revisits materialized views in more technical depth?
- Should the percentile-calculation worked example be extended later with a real approximate-percentile library (e.g. a small HdrHistogram demo) once a later chapter needs it?

## Glossary (chapter-specific, beginner-oriented)

- **Jitter** - variation in network delay from one request to the next.
- **Big ball of mud** - an informal term for a software system that has become so complex it resists being understood or safely changed.
- **Sociotechnical system** - a system made of both technical components and the human processes/organizations operating them, where failures often result from the interaction of both, not either alone.
- **Cascading failure** - a failure that spreads because one overloaded component's slowdown overloads the next component downstream.
- **Economies of scale** - the phenomenon where, past a certain point, resource cost per unit of output can actually decrease as scale increases.

## Practice

- Exercises: [[Chapter 2 - Exercises]] - Answers: [[Chapter 2 - Exercises - Answers]]
- Quiz: [[Chapter 2 - Quiz]] - Answers: [[Chapter 2 - Quiz - Answers]]
- First-principles assignments: [[Chapter 2 - First-Principles Assignments]] - Answers: [[Chapter 2 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/ddia/ch2`, see [[Designing Data-Intensive Applications - Flashcards]]

## Video

"How NOT to Measure Latency" by Gil Tene (Strange Loop Conference), creator of HdrHistogram, one of the percentile-estimation libraries this chapter cites directly. [Watch on YouTube](https://www.youtube.com/watch?v=lJ8ydIuPFeU)

## Sources (external, beyond the book)

- [Chapter 2 - defining nonfunctional requirements - llimllib notes](https://notes.billmill.org/book_notes/Designing_Data-Intensive_Applications/Chapter_2_-_defining_nonfunctional_requirements.html)
- ["How NOT to Measure Latency" by Gil Tene (YouTube)](https://www.youtube.com/watch?v=lJ8ydIuPFeU)
- [The Tail at Scale - Jeffrey Dean & Luiz André Barroso, Communications of the ACM](https://cacm.acm.org/research/the-tail-at-scale/)

## Footnotes

[^4]: Raffi Krikorian. "New Tweets per Second Record, and How!" blog.x.com, August 2013. Archived at perma.cc/6JZN-XJYN
[^7]: Nathan Bronson, Abutalib Aghayev, Aleksey Charapko, and Timothy Zhu. "Metastable Failures in Distributed Systems." At Workshop on Hot Topics in Operating Systems (HotOS), May 2021. doi:10.1145/3458336.3465286
[^27]: Jeffrey Dean and Luiz André Barroso. "The Tail at Scale." Communications of the ACM, volume 56, issue 2, pages 74-80, February 2013. doi:10.1145/2408776.2408794
[^31]: Gil Tene. "HdrHistogram: A High Dynamic Range Histogram." hdrhistogram.github.io/HdrHistogram
[^72]: David Oppenheimer, Archana Ganapathi, and David A. Patterson. "Why Do Internet Services Fail, and What Can Be Done About It?" At 4th USENIX Symposium on Internet Technologies and Systems (USITS), March 2003.
[^73]: Sidney Dekker. The Field Guide to Understanding "Human Error", 3rd edition. CRC Press, 2017. ISBN: 9781472439055
[^78]: Mark Halper. "How Software Bugs Led to 'One of the Greatest Miscarriages of Justice' in British History." Communications of the ACM, volume 68, issue 3, pages 12-14, January 2025. doi:10.1145/3703779

*(The book's Chapter 2 contains 100 numbered references in full; the ones above are the most load-bearing for quotes and claims used in this note. The complete reference list is preserved in the chapter's raw extracted text for this vault's own archival purposes.)*

## Claude's pick - what I'd flag as most important

- The fault/failure distinction is quietly one of the most reusable ideas in the whole book: almost every later reliability technique (replication, consensus, sharding with failover) is just a way of making a lower-level fault *not* propagate into a higher-level failure.
- The chapter's treatment of "human error" is unusually opinionated for a technical book, and worth internalizing on its own merits, not just as DDIA trivia.
- The Post Office Horizon scandal example is doing real work here: it is the chapter's strongest argument that "nonfunctional requirements" are not an abstract engineering nicety, unreliable software has genuinely ruined real lives.

## Related

- Previous: [[Chapter 1 - Trade-Offs in Data Systems Architecture]]
- Next: [[Chapter 3 - Data Models and Query Languages]]
- MOC: [[Designing Data-Intensive Applications - MOC]]
- Cheat Sheet: [[Designing Data-Intensive Applications - Cheat Sheet]]
