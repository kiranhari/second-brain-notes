---
title: "Chapter 1 - Quiz"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 1
tags: [book-notes, quiz, ddia]
status: done
---

# Chapter 1 - Quiz

Multiple choice. No answers here, check [[Chapter 1 - Quiz - Answers]] once you've picked an answer for each. Chapter note: [[Chapter 1 - Trade-Offs in Data Systems Architecture]].

## Medium

**M1.** What is the main read pattern of an OLTP system, per the chapter?
A. Aggregates computed over a huge number of records
B. Point queries that fetch individual records by key
C. Bulk imports scheduled on a nightly cycle
D. Ad hoc joins across many separate databases

**M2.** What does a data warehouse hold, according to the chapter?
A. A writable copy of every operational database, merged into one schema
B. The original, unprocessed files produced by every backend service
C. A read-only copy of data from the organization's OLTP systems
D. A cache of recent queries run by business analysts

**M3.** Per the chapter's definition, what makes something a "system of record"?
A. It is the database with the largest number of total rows
B. It holds the authoritative version of a fact, and wins if other copies disagree
C. It is any database that application code writes to directly
D. It is the most recently updated copy of a given dataset

**M4.** What does IaaS (infrastructure as a service) give you, per the chapter?
A. A fully managed database with no configuration required
B. A cloud vendor's opinionated, pre-built application logic
C. Virtual machines you administer yourself, similar to physical computers
D. A guarantee that your software will run with zero operational work

**M5.** What is the defining idea of "cloud native" architecture, per the chapter?
A. Software designed from the ground up to build on higher-level cloud services
B. Any software that happens to run inside a cloud provider's data center
C. Software licensed under an open source agreement
D. A system that avoids using managed services of any kind

**M6.** What is the key difference between a data lake and a data warehouse, per the chapter?
A. A data lake only stores text, never binary or structured data formats
B. A data lake imposes no particular file format, data model, or schema
C. A data lake is always more expensive to operate than a warehouse
D. A data lake can only be queried using standard, unmodified SQL

## Hard

**H1.** A database system advertises itself as HTAP. Per the chapter, what should you expect under the hood?
A. It genuinely has no internal separation between transactional and analytical processing
B. It often still couples an OLTP engine with a separate analytical engine behind one interface
C. It replaces the need for a data warehouse in every single case
D. It only supports analytical queries, despite the transactional name

**H2.** A team self-hosts PostgreSQL on a rented cloud VM, administering it themselves. Per the chapter's spectrum, where does this fall?
A. Fully in-house software and fully in-house operations
B. Off-the-shelf software with in-house operations, the IaaS middle ground
C. Off-the-shelf software with fully outsourced operations
D. A cloud native system built on disaggregated storage

**H3.** A product has users on three continents who need low-latency responses. Which reason from the chapter's list best explains why this alone can justify a distributed system?
A. Specialized hardware, since GPUs are needed for recommendation models
B. Sustainability, since renewable power varies by region and time
C. Latency, since nearby servers avoid long-distance network round trips
D. Legal compliance, since some countries require local data residency

**H4.** A two-team company splits into five microservices purely because "that's what big companies do," with no coordination problem to solve. Per the chapter's own framing, what is the most likely outcome?
A. Independent team velocity rises immediately, with no added operational cost
B. Added deployment, monitoring, and consistency overhead with little coordination benefit gained
C. The company automatically becomes eligible for cloud native performance gains
D. API evolution becomes easier, since each service now owns its own schema

**H5.** A system relies on an append-only log as its core storage design. Per the chapter, why does this create tension with GDPR's "right to be forgotten"?
A. Append-only logs cannot be encrypted, so they fail security audits outright
B. GDPR only applies to relational databases, not log-based storage
C. Deleting one record from the middle of a structure meant to be immutable is a hard engineering problem
D. Append-only logs are always located outside the EU, triggering residency law instead

## Very Hard

**V1.** The chapter says many HTAP systems still have an internal OLTP/analytical split. Given that, what is the most precise reason the chapter still finds the OLTP/OLAP distinction useful even when a vendor offers one "unified" system?
A. Because HTAP systems are always slower than running two separate systems
B. Because the distinction describes internal architecture, not just which product you bought
C. Because only OLTP systems can be trusted to hold a system of record
D. Because analysts are legally required to use separate systems from engineers

**V2.** The chapter claims no single data-system approach is fundamentally better than another. Under what condition does this claim stop being useful guidance?
A. When the workload is provably simple and stable, so trade-offs aren't actually in tension
B. When the company has more than one hundred employees
C. When the data is stored in the cloud rather than self-hosted
D. When the application has any users outside one country

**V3.** A microservice updates its own database, then calls a second service over the network, which times out before responding. The first service already committed its write. What combination of chapter concepts explains the main risk here?
A. Vendor lock-in combined with metered billing surprises
B. Cross-service consistency becoming the application's problem, plus the retry-safety/idempotency issue
C. The sushi principle colliding with the DataOps Manifesto
D. HTAP's internal engine separation causing a schema mismatch

**V4.** A company's analytical workload is extremely spiky: huge for ten minutes, then idle for hours. Combining the chapter's cloud-elasticity and sustainability points, what is the strongest argument for running this specific workload in the cloud?
A. Cloud storage is always cheaper per gigabyte than any self-hosted disk
B. Idle self-hosted capacity sized for peak load wastes money and resources between spikes
C. Supercomputing-style checkpointing makes spiky workloads safe on a single machine
D. Cloud vendors are legally required to prioritize renewable power for every customer

**V5.** A company practices reverse ETL, pushing a trained ML model's outputs back into its operational system, while also claiming to follow data minimization. What tension should this raise, per the chapter's own reasoning?
A. None, since reverse ETL and data minimization address entirely unrelated concerns
B. Whether the data retained to train and refresh that model still has a specific, justified, ongoing purpose
C. Whether the operational system is technically a data lake instead of a warehouse
D. Whether the ML model counts as a system of record instead of derived data
