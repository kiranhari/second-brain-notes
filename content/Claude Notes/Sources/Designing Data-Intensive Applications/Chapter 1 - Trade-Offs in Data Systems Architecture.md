---
title: "Chapter 1: Trade-Offs in Data Systems Architecture"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 1
tags: [book-notes, data-systems, architecture, databases, beginner-friendly]
status: done
---

# Chapter 1, Trade-Offs in Data Systems Architecture

> [!cite] Book reference
> *Designing Data-Intensive Applications*, 2nd Edition — Martin Kleppmann & Chris Riccomini. O'Reilly Media. Chapter 1: "Trade-Offs in Data Systems Architecture." Source: the user's uploaded PDF.

> [!summary] One-line takeaway
> Almost every decision in data-system design is a trade-off with no universally correct answer — this chapter teaches you the four biggest axes of trade-off (operational vs. analytical, cloud vs. self-hosted, distributed vs. single-node, business needs vs. user rights) and the vocabulary you need to reason about all of them.

## Prerequisite concepts (read this first if you are new to backend/data systems)

You do not need prior database experience to read this chapter, but a few terms are assumed. If any of these are new, read this box before the chapter itself.

- **Frontend vs. backend.** The frontend is the code that runs on the user's device (a web page in the browser, or a mobile app) and handles what the user sees and touches. The backend is the server-side code that frontends talk to over the network; it stores data on behalf of *all* users, not just one. This book is almost entirely about the backend.
- **Database.** Software that stores data durably (so it survives a restart) and lets you query it later. "Database" can mean the whole system (for example, "our PostgreSQL database") or sometimes loosely the data itself.
- **API (Application Programming Interface).** A defined way for one piece of software to ask another piece of software to do something or hand over data, usually over a network connection using HTTP.
- **Client and server.** The client sends a request; the server receives it, does the work, and sends back a response. The same process can be a server to one caller and a client to another (for example, a backend service calling a database).
- **Latency vs. throughput.** Latency is how long one request takes. Throughput is how many requests a system can handle per second. A system can have low latency but low throughput, or vice versa, they are not the same thing, and the book returns to this distinction constantly (see Chapter 2).
- **Node.** One machine (physical or virtual) participating in a system. A "distributed system" has more than one node that must communicate.
- **SQL.** A query language used to ask relational databases questions ("give me all orders from January") and to insert/update/delete data. You do not need to know SQL syntax to follow this chapter, only that it exists and is the default way to talk to a relational database.

## Why this chapter matters

This is the opening chapter of the book, and its job is different from most chapters that follow: instead of teaching you how one specific technology works, it hands you the vocabulary and the four central trade-off axes that every later chapter will refer back to. The terms defined here, OLTP, OLAP, system of record, derived data, cloud native, distributed system, microservices, are used without re-explanation throughout the rest of the book, so this chapter is worth reading slowly even though it contains no deep technical mechanics yet. Chapter 2 (performance, reliability, scalability, maintainability) builds directly on the "distributed vs. single-node" and "scalability" ideas introduced here, and Chapter 4 (storage and retrieval) revisits the OLTP/OLAP split in detail once it explains *how* each is implemented differently on disk.

## Direct quotes from the book

> [!quote] On what makes an application "data-intensive"
> "We call an application data-intensive if data management is one of the primary challenges in developing the application... While in compute-intensive systems the challenge is parallelizing a very large computation, in data-intensive applications we usually worry more about things like storing and processing large data volumes, managing changes to data, ensuring consistency in the face of failures and concurrency, and making sure services are highly available."

> [!quote] On the operational/analytical split
> "Operational systems consist of the backend services and data infrastructure where data is created... Analytical systems serve the needs of business analysts and data scientists. They contain a read-only copy of the data from the operational systems, and they are optimized for the types of data processing that are needed for analytics."

> [!quote] On systems of record vs. derived data
> "A system of record, also known as a source of truth, holds the authoritative or canonical version of data... Data in a derived system is the result of taking existing data from another system and transforming or processing it in some way. If you lose derived data, you can re-create it from the original source."

> [!quote] On the honest answer to "cloud or self-host?"
> "Whether using a cloud service is actually cheaper and easier than self-hosting depends very much on your skills and the workload on your systems... The biggest downside of a cloud service is that you have no control over it."[^22]

> [!quote] On why microservices exist
> "Microservices are primarily a technical solution to a people problem: allowing different teams to make progress independently without having to coordinate with each other."[^51]

> [!quote] On the book's ethical stance
> "Everyone who works on such systems shares a responsibility for considering the ethical impact of their decisions and ensuring that they comply with relevant laws."

## The chapter in full (so you never need to re-read it)

### What makes an application "data-intensive"

The chapter opens by contrasting data-intensive applications with compute-intensive ones. A compute-intensive system's hard problem is parallelizing a big calculation (think: scientific simulation). A data-intensive system's hard problem is storing and processing large data volumes, handling changes to that data over time, staying consistent despite failures and concurrent access, and staying highly available. Most modern web/mobile/SaaS products are data-intensive: they store data from many users in a shared backend, and users both read existing data and generate new data as they use the app.

Data-intensive applications are usually built out of standard building blocks rather than from scratch:
- **Databases**, store data so it (or another application) can find it again later.
- **Caches**, remember the result of an expensive operation to speed up reads.
- **Search indexes**, let users search or filter data by keyword.
- **Stream processing**, handle events and data changes as soon as they occur.
- **Batch processing**, periodically crunch a large amount of accumulated data.

The book's stated purpose is to teach you to ask the right questions to evaluate and compare these building blocks, because "no one approach is fundamentally better than others; everything has pros and cons." That single sentence is the thesis of the entire book, not just this chapter.

The chapter also notes an important human wrinkle: different people and teams working with the *same* dataset often have very different, sometimes unspoken, priorities, which is a recurring source of organizational friction around data systems, separate from any technical problem.

### Terminology aside: frontends and backends

Before going further, the book nails down vocabulary it will use throughout. The frontend is client-side code (runs in a browser or as a mobile app) and only ever has to deal with one user's data. The backend handles requests on behalf of *all* users and is where the hardest data infrastructure challenges usually live. A backend service is typically reachable over HTTP (sometimes WebSocket), reads and writes one or more databases, and is often *stateless*, once it finishes handling a request, it forgets everything about that request. Anything that must persist across requests has to be stored somewhere: on the client, or in the backend's own data infrastructure (databases, caches, message queues, collectively "data infrastructure").

### Trade-off 1: Operational versus analytical systems (OLTP vs. OLAP)

Three groups of people typically touch an organization's data: **backend engineers** (build the services that read/write data on behalf of users), **business analysts** (generate reports to help management decide things, "business intelligence," or BI), and **data scientists** (look for novel insights, or build user-facing ML/AI features like recommendations, fraud scoring, or search ranking). Analysts and data scientists differ in tools and workflow, but share two traits: both do *analytics* (look at data generated by users/backend services) and both generally do *not* modify the original data (though they may create new derived datasets from it).

This produces a foundational split used throughout the whole book:

- **Operational systems**: where data is *created*, backend services and their data infrastructure. Application code both reads and writes.
- **Analytical systems**: read-only copies of operational data, optimized for the query patterns analysts and data scientists need.

**Why the split exists at the access-pattern level.** Historically a database write corresponded to a commercial transaction (a sale, an order, a salary payment), hence the word "transaction" stuck even once databases started storing social media posts, game moves, and address-book contacts. An operational system's typical access pattern is a **point query**: look up a small number of records by key, insert/update/delete based on user input. Because this is interactive, it's called **online transaction processing (OLTP)**.

Analytics has a very different access pattern: an analytical query scans a *huge* number of records and computes an aggregate statistic (count, sum, average) rather than returning individual rows. Example analytical questions from the book: "What was the total revenue of each store in January?", "How many more bananas than usual did we sell during our latest promotion?", "Which brand of baby food is most often bought with brand X diapers?" This pattern is called **online analytical processing (OLAP)**. The book is explicit that the "online" in both OLTP and OLAP is a bit of a historical misnomer, in OLAP's case it probably just signals that analysts use the system interactively for ad hoc exploration, not only predefined reports.

| Property | Operational (OLTP) | Analytical (OLAP) |
|---|---|---|
| Main read pattern | Point queries (fetch individual records by key) | Aggregates over large numbers of records |
| Main write pattern | Create/update/delete individual records | Bulk import (ETL) or event stream |
| Human user example | End user of a web/mobile app | Internal analyst, for decision support |
| Machine use example | Checking if an action is authorized | Detecting fraud/abuse patterns |
| Type of queries | Fixed, predefined by the application | Arbitrary, ad hoc, exploratory |
| Query volume | Lots of small queries | Few queries, each complex |
| Data represents | Latest state (current point in time) | History of events over time |
| Dataset size | Gigabytes to terabytes | Terabytes to petabytes |

*(This is the book's own Table 1-1, reproduced in full, the whole point of the "quick-scan" section below is to let you re-derive this at a glance.)*

OLTP systems normally do **not** let end users run arbitrary SQL, that would let them read/modify data they shouldn't, or run expensive queries that slow the system for everyone else. So OLTP mostly runs a fixed set of queries baked into the application code. Analytical databases, by contrast, usually *do* give users freedom to write arbitrary SQL by hand, or generate it via a BI/dashboard tool (Tableau, Looker, Power BI are named examples).

A third category gets a name here too: **product analytics / real-time analytics** systems (Pinot, Druid, ClickHouse are named) are analytical workloads embedded directly into user-facing products. They ingest data in real time and optimize for low-latency responses, unlike traditional OLAP systems which batch-ingest and optimize for high query throughput instead.

### Data warehousing, and the move "beyond" it

In the earliest days, the *same* database handled both transaction processing and analytics, SQL is flexible enough for both. In the late 1980s/early 1990s, a trend emerged: stop running analytics on the OLTP system and run it on a separate database instead, called a **data warehouse**.

The book gives four concrete reasons OLTP systems shouldn't be queried directly by analysts:
1. The data of interest may be spread across many separate operational systems, a problem called **data silos**.
2. Schemas/layouts good for OLTP are poorly suited to analytics.
3. Analytical queries can be expensive and would degrade OLTP performance for other users.
4. OLTP systems may sit behind a network boundary analysts aren't allowed into (security/compliance).

A data warehouse holds a **read-only copy of data from all the OLTP systems** in the company. Getting data there is called **ETL (extract–transform–load)**: extract from OLTP (periodic dump, or continuous stream of updates), transform into an analysis-friendly schema, clean it, load into the warehouse. Sometimes the order of transform/load is swapped (**ELT**), transform *after* loading, inside the warehouse itself.

![Figure 1-1 from the book: A simplified outline of ETL into a data warehouse](Images/Ch1-Figure-1-1-ETL-into-data-warehouse.png)
*Figure 1-1 (the book's own diagram, cropped from the source PDF). Below is the same flow recreated as an editable Mermaid diagram, generalized beyond the book's specific ecommerce/warehouse/vehicle-routing example.*

```mermaid
flowchart LR
    subgraph OLTP["Operational (OLTP) systems"]
        A1[Customer-facing website DB]
        A2[Point-of-sale DB]
        A3[Inventory DB]
        A4[Supplier management DB]
    end
    A1 -->|Extract| E[Extract]
    A2 -->|Extract| E
    A3 -->|Extract| E
    A4 -->|Extract| E
    E --> T[Transform\nclean + reshape into analysis-friendly schema]
    T --> L[Load]
    L --> DW[(Data Warehouse\nread-only, analysis-optimized)]
    DW --> BI[Business analysts\nBI tools: Tableau, Looker, Power BI]
```

Sometimes ETL sources are external SaaS products (CRM, email marketing, credit-card processing) reachable only through a vendor API, specialist "data connector" services (Fivetran, Singer, Airbyte are named) handle this.

**HTAP (hybrid transactional/analytical processing)** systems try to support both OLTP and OLAP in one system without ETL. The book is careful to note many HTAP systems are, under the hood, still an OLTP engine coupled to a separate analytical engine behind one unified interface, so the conceptual split remains useful even when the physical systems are merged. HTAP doesn't replace data warehouses; it's useful specifically when *the same application* needs both fast point updates and large analytical scans together (fraud detection is the book's example).

A broader historical trend is named here too: as workloads get more demanding, systems get more specialized for particular workloads rather than staying general-purpose.

**From data warehouse to data lake.** A data warehouse's relational model, queried via SQL, suits business analysts well but poorly suits data scientists doing two kinds of work the book calls out specifically:
- **Feature engineering**, turning rows/columns into numeric vectors/matrices ("features") to train an ML model, which is awkward to express in SQL.
- **NLP / computer vision on unstructured data**, extracting structured signal (sentiment, topics) from text, or structured information from images, which a relational schema doesn't naturally hold.

Many data scientists prefer Python libraries (Pandas, scikit-learn), R, or distributed frameworks like Spark over working directly in a relational warehouse. This need gave rise to the **data lake**: a centralized repository holding *any* data that might be useful for analysis, fed by ETL from operational systems, but, unlike a warehouse, imposing **no particular file format, data model, or schema**. A data lake might hold database records encoded as Avro/Parquet, but equally text, images, video, sensor readings, sparse matrices, feature vectors, or genome sequences. It's also usually cheaper, since it can sit on commoditized object storage (for example, S3). This "store it raw, transform later" idea is sometimes called the **sushi principle**: "raw data is better," because each consumer can transform the raw data into whatever shape best suits *their* needs, rather than everyone being locked into one warehouse schema decided in advance.

**Beyond the data lake.** As analytics practice matured, organizations started paying more attention to governance/privacy/compliance around pipelines (the **DataOps Manifesto** is cited), partly driven by GDPR/CCPA. Analytical data is also increasingly delivered as **streams of events** rather than only files/tables (Chapter 12 covers this), letting analytical systems react in seconds rather than waiting for the next daily batch run, which matters for use cases like blocking fraud in near-real-time. Sometimes outputs of analytical systems flow back into operational systems, called **reverse ETL**, for example, deploying a trained ML model (via tools like TFX, Kubeflow, MLflow) so it can serve live recommendations.

### Systems of record and derived data

This is a second, related distinction the book introduces, and it is one of the most reused concepts in the rest of the book:

- **System of record** (a.k.a. **source of truth**): holds the authoritative, canonical version of data. New data (for example, user input) is written here first. Each fact is represented exactly once, typically in normalized form. If another system disagrees with the system of record, the system of record wins by definition.
- **Derived data system**: the result of taking data from elsewhere and transforming/processing it. If you lose derived data, you can always recompute it from the original source. Caches are the classic example, serve from cache if present, fall back to the underlying database otherwise. Denormalized values, indexes, materialized views, and ML models trained on a dataset are all derived data too.

Derived data is technically redundant (it duplicates information that exists elsewhere) but is often essential for read performance, and you can derive several different datasets from one source to view the data from different angles. Analytical systems are, in general, derived data systems (they consume data created elsewhere). An important nuance: **most databases and query languages are not inherently "system of record" or "derived"**, that's a property of *how you use the tool*, not the tool itself. Being explicit about which data is derived from which other data brings clarity to otherwise confusing architectures. When data in one system derives from another, you need a process to keep the derived copy updated when the source changes, Chapter 11 covers **data pipelines** as the general approach to this kind of integration.

### Trade-off 2: Cloud versus self-hosting

This is a "build vs. buy" question at its core: should you build/run something in-house, or outsource it? A common rule of thumb: keep core competencies / competitive advantages in-house; outsource what's non-core, routine, or commonplace (the book's deliberately extreme example: companies don't fabricate their own CPUs).

Two separate decisions exist here, **who builds** the software and **who deploys/operates** it:

![Figure 1-2 from the book: The spectrum of decisions on outsourcing software and its operations](Images/Ch1-Figure-1-2-outsourcing-spectrum.png)
*Figure 1-2 (the book's own diagram, cropped from the source PDF). Same spectrum recreated as Mermaid below, with concrete examples added at each point:*

```mermaid
flowchart LR
    A[Bespoke software\nyou write + run in-house] --> B[Off-the-shelf software\nyou self-host\ne.g. install MySQL yourself]
    B --> C[Managed / cloud service\ne.g. a hosted database, or full SaaS]
    style A fill:#eef,stroke:#88a
    style B fill:#efe,stroke:#8a8
    style C fill:#fee,stroke:#a88
```

Self-hosting can mean your own hardware ("on premises", even if it's really a rented rack in someone else's datacenter) or a cloud VM (**infrastructure as a service**, IaaS). Deployment tooling choices (for example, Kubernetes) matter but the book explicitly puts them out of scope, since other factors shape data-system architecture more.

**Pros and cons of cloud services.** Cloud vendors claim their services save time/money and let you move faster than self-hosting. Whether that's true genuinely depends on your team's existing skills and how predictable your load is: if you already know how to run the system and load is steady, self-hosting is often cheaper. If you *don't* already know how to run it, or hiring/training staff to do so would be expensive, a cloud service is often faster to adopt. A vendor specializing in running a system at scale may do it better than you could (economies of expertise), but running it yourself lets you tune it for *your* specific workload in ways a shared vendor service won't customize for you. Cloud services shine when load is **highly variable** over time (analytical queries are the book's example: a big query needs a lot of parallel compute briefly, then resources sit idle), you can return unused capacity instead of paying for idle machines sized for peak load.

The book lists concrete downsides of ceding control to a cloud vendor:
- Missing feature → you can only ask the vendor, not implement it yourself.
- Outage → you just wait.
- A bug/performance problem triggered by your usage is hard to diagnose without access to internals (logs, OS-level metrics) that a vendor doesn't expose.
- Vendor shuts the service down, raises prices, or changes the product → you're forced to migrate, and because most cloud services lack standard compatible APIs, switching cost is high (**vendor lock-in**).
- Geopolitical risk: provider in another country + political conflict → risk of being locked out via sanctions.
- You must trust the provider to keep your data secure, which can complicate regulatory compliance.

Despite these, cloud adoption keeps growing, including hybrid approaches. But cloud will never subsume everything, pre-cloud legacy systems and specialist requirements (the book's example: high-frequency trading needing full hardware control for latency) still need in-house systems.

**Cloud native system architecture.** "Cloud native" describes architecture *designed* to exploit cloud services, not merely software that *could* be self-hosted but happens to run on a VM. Systems built cloud-native from the ground up show measurable advantages: better performance on the same hardware, faster failure recovery, easier scale-up/down, and support for larger datasets. Examples: self-hosted MySQL/PostgreSQL/MongoDB vs. cloud-native AWS Aurora/Azure SQL DB Hyperscale/Google Cloud Spanner (OLTP); self-hosted Teradata/ClickHouse/Spark vs. cloud-native Snowflake/BigQuery/Azure Synapse (OLAP).

**Layering of cloud services.** Most self-hosted software just needs generic resources: an OS, files on a filesystem, TCP/IP networking (a few need special hardware like GPUs or RDMA). Running that kind of software on a cloud VM/instance is really just IaaS, faster to provision and more flexible in size than physical machines, but conceptually the same: you administer it yourself. Cloud-*native* services go further: they build **higher-level services on top of lower-level cloud services**. Example: object storage (S3, Azure Blob Storage, Cloudflare R2) offers a more limited API than a real filesystem (basically just reads/writes of whole objects) but hides the underlying machines entirely, the service spreads your data across many machines automatically, and losing a disk or even a machine loses no data. Other services build on top of *that*: Snowflake (a cloud analytical warehouse) itself relies on S3 for storage, and some services build on top of Snowflake in turn. General abstraction-layer wisdom applies: higher-level systems fit their intended use case well with little hassle; if nothing higher-level fits your need, you build from lower-level components yourself.

**Separation of storage and compute.** Traditionally the same computer handles both storage (disk) and computation (CPU/RAM); RAID protects against individual disk failure at that single machine. In the cloud, a VM's *local* disk is treated more like an ephemeral cache than durable long-term storage, because the local disk becomes inaccessible the moment its instance fails or is replaced (for example, resized to adapt to load). Cloud providers instead offer **virtual/detachable disks** (Amazon EBS, Azure managed disks, Google persistent disks), not a physical disk, but a *service*, emulating a block device (typically 4 KiB blocks), provided by a separate set of machines. This lets you run traditional disk-based software in the cloud, but the emulation adds overhead, and every I/O becomes a network call, making the app sensitive to network glitches. Cloud-native services therefore typically avoid virtual disks and build on dedicated storage services instead: object stores like S3 suit large files (hundreds of KB to several GB); individual database rows/values are usually much smaller, so cloud databases manage small values in a separate service and batch larger blocks of many values into the object store (Chapter 4 covers mechanisms for this).

```mermaid
flowchart TB
    subgraph Traditional["Traditional architecture"]
        M1[One machine: CPU + RAM + local disk\nstorage and compute coupled]
    end
    subgraph CloudNative["Cloud-native / disaggregated architecture"]
        C1[Compute instances\nCPU + RAM, ephemeral local disk only]
        C2[(Object storage service\ne.g. S3 — durable, scaled independently)]
        C1 <-->|network calls| C2
    end
```

The broader name for this split is **disaggregation**: storage and compute responsibilities move to separate, independently scaled services, which means moving data between them means moving it over the network (see the "distributed systems" trade-off below). Cloud-native systems are also often **multitenant**, several customers share the same hardware rather than each getting a dedicated machine, improving utilization and scalability but requiring careful engineering so one customer's activity can't hurt another customer's performance or security.

**Operations in the cloud era.** Traditionally called DBAs (database administrators) or sysadmins, this role has evolved: **DevOps** merges dev and ops responsibility into shared teams; **SRE (site reliability engineering)** is Google's specific implementation of that philosophy. Operations' job: reliably deliver services (configure infra, deploy apps) and keep production stable (monitor, diagnose). Self-hosted ops traditionally means a lot of machine-level work, capacity planning, provisioning, moving services between machines, OS patching. Cloud services hide individual machines behind an API, for example, metered billing replaces fixed-size disk planning; you pay for space used, not space provisioned in advance, and many cloud services stay highly available even when individual machines fail.

DevOps/SRE philosophy emphasizes: automation over manual one-off work; ephemeral VMs/services over long-running servers; frequent app updates; learning from incidents; preserving institutional knowledge as people come and go. A role bifurcation has resulted: infra-company ops teams specialize deeply in running a service reliably for many customers, while customer-side ops spend minimal time/effort on raw infrastructure, focusing instead on choosing the right service, integrating services together, and migrating between them. Metered billing turns **capacity planning into financial planning**, and **performance optimization into cost optimization**, but cloud resource quotas (for example, max concurrent processes) still exist and must be planned around. What *cannot* be outsourced to a cloud vendor: your own application's security and its dependencies, the interactions between your own services, monitoring your own service's load, and tracking down the root cause of your own outages/degradations. The need for operations hasn't gone away, its shape has just changed.

### Trade-off 3: Distributed versus single-node systems

A **distributed system** involves several machines ("**nodes**") communicating over a network. The book lists the concrete reasons you might choose one:

| Reason | Why |
|---|---|
| Inherent distribution | Multiple interacting users on separate devices, communication *must* cross a network |
| Requests between cloud services | If data lives in one service but is processed in another, it must cross the network |
| Fault tolerance / high availability | Redundant machines mean one failing doesn't take the whole system down |
| Scalability | Spread load across machines when it exceeds what one machine can handle |
| Latency | Serve geographically distant users from a nearby server/region |
| Elasticity | Scale resources up/down with demand, hard to do cheaply on one fixed machine |
| Specialized hardware | Different parts of the system use different hardware (for example, GPUs for ML, many-disk machines for object storage) |
| Legal compliance | Data residency laws require data to stay within a specific country/jurisdiction |
| Sustainability | Flexibility in *where/when* jobs run lets you favor renewable power and cut carbon emissions |

**Problems with distributed systems** are the counterweight. Every network call must tolerate the possibility of failure: the network can drop a request, the remote service can be slow or crash, and a timeout leaves you *not knowing* whether the request was actually processed, so blindly retrying may be unsafe (Chapter 9 goes deep on this). Even on a fast datacenter network, a remote call is far slower than an in-process function call, so for large data volumes, it's often faster to bring the computation *to* the machine holding the data than to ship the data across the network. More nodes aren't automatically faster: the book cites a real finding that a simple single-threaded program on one computer can beat a 100+ core cluster in some cases ("Scalability! But at What COST?", a paper referenced directly). Troubleshooting is also harder: if a distributed system is slow, finding *where* the problem lives requires **observability** tooling (distributed tracing tools like OpenTelemetry, Zipkin, Jaeger are named) that tracks which client called which server, for which operation, and how long each call took. Finally, when each service owns its own database, keeping data *consistent* across services becomes the application's problem, distributed transactions (Chapter 8) are one possible technique, but they're rarely used in microservices because they work against the goal of keeping services independent, and many databases don't even support them.

For all these reasons: a single machine is often simpler and cheaper when it's actually sufficient. Modern hardware (CPUs, memory, disks) has grown large/fast/reliable enough that many workloads genuinely fit on one node now, paired with single-node databases like DuckDB, SQLite, or KùzuDB (Chapter 4 explores this further).

**Microservices and serverless.** The most common way to distribute a system is the **client/server** split, usually over HTTP (one process can be both, a server to its callers and a client to services it calls). This pattern, historically called **service-oriented architecture (SOA)**, has been refined into **microservices**: each service has one well-defined purpose, exposes an API other services call over the network, and is owned by one team. Benefits: independent updates per service (less cross-team coordination), hardware tailored per service, and implementation details hidden behind the API (so an owning team can change internals freely). Data-storage convention: each service gets its *own* database, not shared, a shared database would effectively make the whole schema part of the public API (hard to change later) and let one service's queries hurt another's performance.

Downsides: more services = more complexity. Testing one service in isolation is hard if it depends on many others. Every service needs its own deployment/scaling/logging/monitoring/alerting infrastructure, orchestration frameworks like Kubernetes exist partly to manage this. Evolving microservice APIs is tricky: adding/removing fields can silently break clients, often only discovered once deployed to staging/production; API description standards (OpenAPI, gRPC) help manage this (Chapter 5 goes deeper). The book's blunt framing: **"Microservices are primarily a technical solution to a people problem"**, valuable at large-company scale where many teams need to move independently, but likely unnecessary overhead for a small company/team, where the simplest possible implementation is preferable.

**Serverless / function as a service (FaaS)** outsources infrastructure management entirely to the vendor: instead of you choosing when to start/stop a VM, the provider allocates/frees resources automatically based on incoming requests, and you pay only for execution time (not provisioned capacity), the same "metered billing" idea applied to code execution instead of storage. Trade-offs: execution time limits, constrained runtime environments, and "cold start" latency the first time a function is invoked. The name is also a bit misleading, code still runs *on* a server, just one you don't manage, and consecutive invocations might land on different servers entirely. (Some infra products like BigQuery and various Kafka offerings also borrow "serverless" terminology just to signal autoscaling + usage-based billing, even outside the strict FaaS model.)

**Cloud computing vs. supercomputing.** A useful contrast most readers haven't considered: **high-performance computing (HPC)** / supercomputing is a *different* large-scale-computing tradition with different priorities. HPC targets computationally intensive scientific workloads (weather/climate modeling, molecular dynamics, large optimization problems); cloud computing targets online services needing continuous high availability. An HPC node failure typically means stopping the whole cluster, fixing the node, and restarting from the last checkpoint, unacceptable for a cloud service that must keep serving users. HPC nodes communicate via shared memory/RDMA assuming high mutual trust; cloud networks assume mutual *distrust* between tenants and need stronger isolation (VMs), encryption, authentication. Cloud datacenter networks use IP/Ethernet in Clos topologies for high bisection bandwidth; supercomputers often use specialized mesh/torus topologies instead, tuned for known communication patterns. Cloud nodes can be globally distributed; supercomputer nodes are assumed to sit close together.

### Trade-off 4: Data systems, law, and society

The chapter's final trade-off is less technical and more about responsibility: data-system architecture is shaped not just by technical/business goals but by **privacy regulation** and broader social responsibility. Since 2018 the **GDPR** has given EU residents stronger legal control over personal data; similar laws exist elsewhere (the book names **CCPA** in the US); AI-specific regulation (the **EU AI Act**) adds further restriction on personal-data use in AI systems.

Beyond direct regulation, the book flags wider societal effects: social media's influence on news consumption and political opinion/elections; automated systems increasingly making consequential decisions about individuals (loan/insurance approval, interview invitations, crime suspicion). Everyone building such systems "shares a responsibility" for the ethical impact of their decisions, even without becoming a legal expert, the book treats a baseline awareness of legal/ethical principles as being as foundational as distributed-systems knowledge itself.

A concrete, genuinely hard engineering tension the book raises: GDPR grants a **"right to be forgotten"** (right to have your data erased on request), but many data systems are built around **immutable, append-only logs** by design. How do you delete one record from the "middle" of something meant to be immutable? What about data that's already been folded into *derived* datasets, for example, used as ML training data? There's no established, universally agreed technical answer to "what counts as GDPR-compliant architecture," because the regulation deliberately avoids mandating specific technologies (which would quickly become outdated) and instead states high-level principles open to interpretation.

The book also widens the lens on "the cost of storing data": beyond the literal storage bill (for example, your S3 invoice), the real cost-benefit calculation includes liability/reputational risk if data leaks, and legal/fine risk if storage/processing turns out non-compliant. Governments/police can also compel companies to hand over stored data, and the book gives sobering real examples: data revealing criminalized behavior (for example, homosexuality in some countries, or seeking an abortion in some US states) can create genuine physical safety risk for users, sometimes inferable just from location/IP logs over time.

This leads to the principle of **data minimization** (German: *Datensparsamkeit*), sometimes it's reasonable to decide some data simply isn't worth storing at all, and should be deleted. This runs directly counter to the "big data" instinct of hoarding everything speculatively in case it's useful later, but it aligns with GDPR, which requires personal data be collected only for a specific, explicit purpose, never reused for an unrelated purpose, and not retained longer than necessary.

Businesses have their own compliance regimes layered on top: **PCI (Payment Card Industry)** standards for anyone handling card payments, enforced via independent audits; **SOC 2 (Service Organization Control Type 2)** standards increasingly demanded of software vendors by their buyers, also independently audited. The chapter's closing message: balance business needs against the rights of the people whose data you collect, a theme the book returns to in full in Chapter 14.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Data-intensive application | Data volume/complexity, not raw computation, is the main engineering challenge |
| OLTP | Online transaction processing, small point queries/writes, operational systems |
| OLAP | Online analytical processing, large aggregate scans, analytical systems |
| Data silo | Related data stuck in separate systems, hard to combine in one query |
| Data warehouse | Separate, read-only, analysis-optimized copy of OLTP data, fed by ETL |
| ETL / ELT | Extract-transform-load (or extract-load-transform), the process of getting data into a warehouse |
| HTAP | Hybrid transactional/analytical processing, one system supporting both access patterns |
| Data lake | Schema-less, format-agnostic store of raw data for any kind of analysis, incl. ML |
| Sushi principle | "Raw data is better", store data unprocessed, let each consumer transform it their own way |
| Reverse ETL | Pushing analytical/ML outputs back into operational systems |
| System of record | The authoritative, canonical copy of a fact; the tiebreaker if other copies disagree |
| Derived data | Data computed/copied from another source; always re-creatable, often redundant but fast |
| IaaS | Infrastructure as a service, renting raw VMs in the cloud |
| Cloud native | Architecture designed from the ground up to exploit higher-level cloud services |
| Vendor lock-in | High switching cost from relying on a cloud vendor's non-standard APIs |
| Disaggregation | Separating storage and compute into independently scaled services |
| Multitenancy | Multiple customers sharing the same underlying hardware/service |
| DevOps / SRE | Merging dev and ops responsibility; SRE is Google's specific flavor of this |
| Distributed system | Multiple networked nodes cooperating; trades simplicity for scale/resilience/latency/etc. |
| Observability | Tooling/practice for diagnosing problems in (especially distributed) systems |
| Microservices | Independently owned, independently deployed services, each with one clear purpose |
| Serverless / FaaS | Vendor fully manages infra; you pay per execution, not per provisioned resource |
| Data residency law | Legal requirement that certain data stay stored within a specific jurisdiction |
| GDPR / CCPA | Major EU / California privacy regulations giving individuals rights over their data |
| Right to be forgotten | GDPR right to have your personal data erased on request |
| Data minimization (Datensparsamkeit) | Deliberately not storing data you don't have a clear, present need for |
| PCI / SOC 2 | Compliance standards for payment handling / vendor security practices, independently audited |

## Explain it simply (the Feynman test)

Imagine you run a small library. Some people come in constantly asking "do you have today's newspaper," and you need to hand it to them in one second. Other people come in once a month asking "how many newspapers did we get in total last year, broken down by month." Those are very different jobs. If you set up your whole library to answer the second kind of question super fast (everything sorted by month, boxed up, archived), the first kind of question becomes slow, you'd have to dig through boxes every time someone wants today's paper. That is the entire idea behind **OLTP vs. OLAP** (operational vs. analytical systems): "fetch me this one specific thing right now" and "tell me a big-picture pattern across everything" are such different jobs that trying to do both equally well with one setup usually does neither well, so most organizations build one fast "front desk" system and a separate "archive room" system, and have a process (ETL) that copies things from the front desk into the archive room periodically.

**Cloud vs. self-hosting**, explained the same way: it's like deciding whether to cook dinner yourself or order delivery. Cooking yourself (self-hosting) means more control over exactly what you get and can be cheaper if you already know how to cook and eat the same thing every night. Ordering delivery (cloud) means you pay a bit more, but you don't need to own a kitchen, learn to cook, or clean up, and it's great when what you want changes every night (unpredictable load). Neither is "the right answer," it depends on whether you already have the skill and whether your needs are steady or spiky.

**Microservices**, in one sentence a total beginner could use: it's splitting one big team's shared homework assignment into separate individual assignments, so no one person has to wait for everyone else to finish their part before turning in their own. That only helps if there actually are several separate people; one student splitting their own homework into five folders just makes it more annoying to find anything.

## First-principles breakdown

**Claim: "No one data-system approach is fundamentally better than another, everything is a trade-off."** Strip away the book's own framing and ask what has to be true for that to hold. It rests on a basic resource-allocation fact: every data system optimizes a request-handling strategy (what to keep in memory vs. on disk, how to index, how to distribute work) for *some* distribution of read/write patterns, data volume, and latency requirements, and optimizing for one distribution (for example, many tiny point lookups) measurably costs you performance on a different distribution (for example, huge aggregate scans), because the data layout and access path that makes one fast makes the other slow (this becomes concrete in Chapter 4's B-tree vs. LSM-tree discussion). So "OLTP vs. OLAP" isn't an arbitrary industry convention, it's a direct consequence of the fact that no single physical data layout is simultaneously optimal for "find one row fast" and "scan a billion rows fast." The same logic underlies cloud vs. self-host (optimizing for *your* specific workload vs. optimizing for average cost across many tenants) and distributed vs. single-node (optimizing for scale/resilience vs. optimizing for simplicity/latency of a single machine). The hidden assumption worth flagging: this claim only holds while your workload is genuinely mixed or uncertain. If you can prove your workload will *always* look like simple point lookups at modest scale, "it depends" stops being useful advice, a single-node OLTP database is just correct, and reaching for a distributed or analytical system would be solving a problem you don't have. The trade-off framing is a tool for genuine uncertainty or genuine mixed demand, not a reason to over-engineer by default.

**Claim: "Microservices are a people problem, not a technical one."** Decomposed to fundamentals: a microservices architecture's core mechanism is an enforced API boundary between teams, which converts a *coordination cost* (two teams must agree on a shared internal data model and ship in lockstep) into a *contract cost* (two teams must agree only on an API's external behavior, and can otherwise evolve independently). This only pays off when the coordination cost it removes (lots of teams, lots of concurrent change) exceeds the contract cost it adds (network calls, observability tooling, deployment infrastructure, API versioning discipline) for *every* service boundary. In a one- or two-team organization, there's essentially no coordination cost to remove, so the contract cost is pure overhead, which is exactly what the book states directly, and what a first-principles read predicts without needing the book to say so.

## Visual representation

```mermaid
flowchart TD
    Start([New data system need]) --> Q1{Point lookups by key,\nor aggregate scans\nover many rows?}
    Q1 -->|Point lookups| OLTP[Operational / OLTP design]
    Q1 -->|Aggregate scans| OLAP[Analytical / OLAP design]
    OLTP --> Q2{Do you already know\nhow to run this system,\nand is load predictable?}
    OLAP --> Q2
    Q2 -->|Yes| SelfHost[Self-host / IaaS]
    Q2 -->|No, or load is spiky| Cloud[Managed cloud service]
    SelfHost --> Q3{Does one machine\nactually handle the\ndata volume / load?}
    Cloud --> Q3
    Q3 -->|Yes| Single[Single-node system]
    Q3 -->|No, or need HA\nacross failures/regions| Distributed[Distributed system]
```

```mermaid
flowchart LR
    SoR[(System of record\nauthoritative, written first)] -->|derive| D1[Cache]
    SoR -->|derive| D2[Search index]
    SoR -->|derive| D3[Materialized view]
    SoR -->|derive| D4[Trained ML model]
    SoR -->|derive| D5[Data warehouse / lake copy]
    style SoR fill:#fee,stroke:#a55
```

## Worked example, built directly in your vault

This chapter is conceptual/comparative rather than a step-by-step technical procedure, so no runnable artifact was built. Instead, the **study plan** and **glossary** below (built for you specifically) act as the practical scaffolding: use the decision-tree diagram above the next time you're actually choosing between an operational and analytical design, or between self-hosting and a managed service, as a real worked checklist rather than just reading material.

## Real-world implementation guide

Next time you start a new project (side project or at work), walk through this sequence before writing any infrastructure code:

1. **Classify your workload.** Write one sentence: "this system mostly does point lookups/writes" (OLTP) or "this system mostly does aggregate scans over lots of rows" (OLAP), or both, in which case, plan for two separate systems, not one that tries to do both.
2. **Name your system of record for every piece of data you plan to store**, in a one-line list. Anything not on that list that you are tempted to store is derived, and should be rebuildable, not treated as precious.
3. **Answer the cloud-vs-self-host checklist from this chapter literally**: do you already know how to run the self-hosted option, is your load predictable, and how bad would vendor lock-in actually be? Write down your answer, don't just default to whichever is trendy.
4. **Default to a single machine** unless you already have a concrete, named reason (not "just in case") pulled from this chapter's own list (inherent distribution, fault tolerance, scale, latency, elasticity, specialized hardware, legal compliance, sustainability).
5. **If you store any personal data**, write the specific purpose it's collected for, in one sentence, before you collect it, and set a rough deletion plan, even informally.

This week's checklist:
- [ ] Write the one-sentence OLTP/OLAP classification for your current project.
- [ ] List your systems of record vs. derived data for that project.
- [ ] Decide self-host vs. cloud using the chapter's own three questions, and write down why.

## What the book doesn't tell you, community perspective (2024–2025)

- Community reviewers (for example, on DEV Community and Medium write-ups of this exact chapter) consistently note that Chapter 1 deliberately avoids technical internals and instead front-loads terminology, some find this opening slower than the more hands-on chapters that follow, so don't worry if it feels abstract; the payoff is in Chapters 4, 6, and 9 reusing these terms constantly.
- In a 2024 Pragmatic Engineer podcast interview about the 2nd edition, Kleppmann notes the book cut MapReduce coverage significantly compared to the 1st edition because "practically nobody uses it anymore" in practice, Spark and Flink have taken over that role, which is a useful signal that even this book's own emphasis shifts as the industry does, and a reminder to treat named tools as illustrative rather than as an endorsed permanent stack.
- The same interview observes that in the cloud era, replication for fault tolerance has become relatively more important than manual sharding for most teams, since cloud providers increasingly absorb the operational burden that used to force teams into sharding earlier than they needed to.
- Independent practitioner essays referenced in the chapter's own footnotes are themselves worth reading as "the other side" of the cloud-vs-self-host debate in real companies' own words, notably David Heinemeier Hansson's "Why We're Leaving the Cloud" (37signals left AWS) and Nima Badizadegan's "Use One Big Server," both cited directly in the book's references as real-world counterpoints to defaulting to cloud/distributed.

## Deeper commentary, how this applies to your setup specifically

As a beginner building personal or small projects, almost everything in this chapter will initially point you toward the *simpler* side of each trade-off: a single-node OLTP database (for example, SQLite or PostgreSQL) is almost always the right starting point over a data warehouse, a managed cloud database is usually easier than self-hosting until you have specific skills or cost pressure to justify otherwise, and a single server is almost always preferable to microservices or a distributed system until you have an actual team-coordination or scale problem the book describes. Treat this chapter less as "which of these four things should I pick" and more as "here is the full menu of trade-offs, so that when your project eventually does grow, you recognize *which specific pain point* (point-query vs. scan performance, vendor control, team coordination, multi-region latency) is pushing you to the other side of each axis, instead of adopting complexity speculatively.

## In your own words (fill this in yourself)

Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique across every source on learning from technical books, stronger than re-reading or highlighting.

> *(leave this blank until you've tried recalling the chapter yourself)*

## Practical / actionable takeaways

- [ ] Before building anything, classify your planned workload as OLTP-shaped (point lookups, frequent small writes) or OLAP-shaped (aggregate scans, bulk writes), this single decision affects which database engine/design you should even be considering (previewed here, detailed in Chapter 4).
- [ ] For any new project, explicitly decide which data is your system of record and which is derived, write it down, even informally, so you always know which copy is the tiebreaker if two disagree.
- [ ] Before picking a cloud-managed service by default, ask: do I already know how to run the self-hosted alternative, and is my load predictable? If yes to both, self-hosting may genuinely be cheaper.
- [ ] Before splitting anything into microservices, identify the actual *team-coordination* problem it would solve, if there's only one team, the book's own claim says you likely don't need it yet.
- [ ] If your project stores any personal data, write one sentence stating the specific purpose that data is collected for, and set a plan for when you'll delete it, this is the practical seed of data minimization and GDPR-style compliance thinking, even for a side project with no legal obligation yet.

## Questions / things to decide for your own vault

- Do you want a dedicated "Where Does This Go" quick-reference note for *this* book, similar to the one built for other books in this vault, once more chapters (especially Chapter 4's storage internals) give it more concrete content to classify?
- Should the general DDIA study plan (below) live as its own standalone guide file once all chapters are done, or be expanded chapter-by-chapter as you go?

## Study plan for this book (overview, expand as you progress)

DDIA is long and dense; the book itself groups its 14 chapters into three rough parts, which is the natural pacing structure to study by:

```mermaid
flowchart LR
    subgraph Part1["Part I — Foundations of Data Systems (Ch. 1-5)"]
        P1A["Ch 1: Trade-offs (this chapter)"]
        P1B["Ch 2: Nonfunctional requirements"]
        P1C["Ch 3: Data models & query languages"]
        P1D["Ch 4: Storage & retrieval"]
        P1E["Ch 5: Encoding & evolution"]
    end
    subgraph Part2["Part II — Distributed Data (Ch. 6-10)"]
        P2A["Ch 6: Replication"]
        P2B["Ch 7: Sharding"]
        P2C["Ch 8: Transactions"]
        P2D["Ch 9: Trouble with distributed systems"]
        P2E["Ch 10: Consistency & consensus"]
    end
    subgraph Part3["Part III — Derived Data & Responsibility (Ch. 11-14)"]
        P3A["Ch 11: Batch processing"]
        P3B["Ch 12: Stream processing"]
        P3C["Ch 13: Philosophy of streaming systems"]
        P3D["Ch 14: Doing the right thing"]
    end
    Part1 --> Part2 --> Part3
```

Suggested beginner pacing (roughly one sitting per chapter, more time for the denser ones):
1. **Week 1, Ch. 1–2**: vocabulary + the four nonfunctional requirements (performance, reliability, scalability, maintainability). Don't rush; these are the lens for everything after.
2. **Week 2, Ch. 3–4**: how data is actually modeled and physically stored. Ch. 4 (storage engines, B-trees vs. LSM-trees) is one of the most technically dense chapters, budget extra time.
3. **Week 3, Ch. 5**: encoding formats and how systems evolve without breaking each other, shorter, but foundational for microservices thinking from this chapter.
4. **Weeks 4–6, Ch. 6–10 (Part II)**: the hardest material in the book, replication, sharding, transactions, distributed-systems failure modes, and consensus. Expect to re-read sections; this part rewards slow, careful study, ideally with the diagrams redrawn by hand.
5. **Weeks 7–8, Ch. 11–13**: batch and stream processing, and how the book ties them together philosophically (the "unbundling databases" idea in Ch. 13 is a satisfying payoff after Parts I and II).
6. **Week 9, Ch. 14**: ethics/law, shorter and non-technical, but worth real reflection given how much of Part II focused on pure mechanism.

As each chapter's note is completed, this plan will be updated with chapter-specific study tips and any prerequisite callbacks.

## Glossary (chapter-specific, beginner-oriented)

- **Point query**, a lookup that fetches one (or a few) specific record(s) by key, as opposed to scanning many records.
- **Aggregate**, a single summary value (count, sum, average, etc.) computed over many rows.
- **Append-only log**, a data structure that is only ever written to at the end, never modified in place; makes the "right to be forgotten" genuinely hard to implement.
- **Normalization**, structuring data so each fact is stored exactly once, avoiding duplication (expanded fully in Chapter 3).
- **Feature (ML sense)**, a numeric or categorical input value derived from raw data, used to train a machine learning model.
- **Block device**, a storage abstraction where data is read/written in fixed-size chunks ("blocks"), the traditional unit a disk (virtual or physical) is addressed in.
- **Checkpoint (HPC sense)**, a saved snapshot of a long-running computation's state, so it can resume from that point instead of restarting from zero after a failure.

## Practice

- Exercises: [[Chapter 1 - Exercises]] · Answers: [[Chapter 1 - Exercises - Answers]]
- Quiz: [[Chapter 1 - Quiz]] · Answers: [[Chapter 1 - Quiz - Answers]]
- First-principles assignments: [[Chapter 1 - First-Principles Assignments]] · Answers: [[Chapter 1 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/ddia/ch1`, see [[Designing Data-Intensive Applications - Flashcards]]

## Video

"Designing Data-Intensive Applications - Martin Kleppmann, Chris Riccomini", a talk with both authors of the 2nd edition discussing the book directly. [Watch on YouTube](https://www.youtube.com/watch?v=EG1ZPJCEZ1I)

## Sources (external, beyond the book)

- [DDIA #1: Trade-Offs in Data Systems Architecture — DEV Community](https://dev.to/lis-r-barreto/ddia-1-trade-offs-in-data-systems-architecture-2ij7)
- [DDIA 2nd Edition: Chapter 1 Review — Medium](https://medium.com/@nikk_jcubz/ddia-2nd-edition-chapter-1-review-ce09134f597f)
- [Designing Data-Intensive Applications: The Cloud & Doing the Right Thing — The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/designing-data-intensive-applications-book-excerpt)
- [Designing Data-intensive Applications with Martin Kleppmann — Pragmatic Engineer podcast](https://newsletter.pragmaticengineer.com/p/designing-data-intensive-applications)
- [Designing Data-Intensive Applications - Martin Kleppmann, Chris Riccomini (YouTube)](https://www.youtube.com/watch?v=EG1ZPJCEZ1I)

## Footnotes

[^1]: Richard T. Kouzes, Gordon A. Anderson, Stephen T. Elbert, Ian Gorton, and Deborah K. Gracio. "The Changing Paradigm of Data-Intensive Computing." *IEEE Computer*, vol. 42, issue 1, pages 26–34, January 2009. doi:10.1109/MC.2009.26
[^22]: Nima Badizadegan. "Use One Big Server." specbranch.com, August 2022. Archived at perma.cc/M8NB-95UK
[^45]: Frank McSherry, Michael Isard, and Derek G. Murray. "Scalability! But at What COST?" At 15th USENIX Workshop on Hot Topics in Operating Systems (HotOS), May 2015.
[^50]: Jordan Tigani. "Big Data Is Dead." motherduck.com, February 2023. Archived at perma.cc/HT4Q-K77U
[^51]: Sam Newman. *Building Microservices*, 2nd edition. O'Reilly Media, 2021. ISBN: 9781492034025
[^62]: "Regulation (EU) 2016/679 of the European Parliament and of the Council of 27 April 2016 (General Data Protection Regulation)." Official Journal of the European Union L 119/1, May 2016.

*(The book's Chapter 1 contains 62 numbered references in full; the ones above are the most load-bearing for quotes and claims used in this note. The complete reference list is preserved in the chapter's raw extracted text for this vault's own archival purposes.)*

## Claude's pick, what I'd flag as most important

- The **system of record vs. derived data** distinction is the single most reusable idea in this chapter, it will make every later chapter on caching, indexing, replication, and materialized views click faster, because they are all, structurally, "derived data" problems.
- The chapter's honest refusal to declare a winner on cloud-vs-self-host or microservices-vs-monolith is itself the skill being taught: the right move is learning to name *which specific pain point* (coordination cost, control, latency, cost variability) is pushing you toward one side, not memorizing a default.
- As a beginner, resist the urge to reach for the "advanced" side of every trade-off (distributed, cloud-native, microservices) by default, the book repeatedly signals that the simpler side is usually correct until a concrete, named problem forces the move.

## Related

- Next: [[Chapter 2 - Defining Nonfunctional Requirements]]
- MOC: [[Designing Data-Intensive Applications - MOC]]
- Cheat Sheet: [[Designing Data-Intensive Applications - Cheat Sheet]]
