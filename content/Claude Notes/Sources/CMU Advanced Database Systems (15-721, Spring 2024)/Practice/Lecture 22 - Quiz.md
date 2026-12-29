---
title: "Lecture 22 - Quiz"
tags: [book-notes, course-notes, practice, quiz]
---

# Lecture 22 — Amazon Redshift: Quiz

Multiple choice, no answers in this file. See [[Lecture 22 - Amazon Redshift Data Warehouse System]] for the full note. Answers: [[Lecture 22 - Quiz - Answers]].

## Medium

**M1.** What system did Amazon directly license the source code of to create Redshift?
A. Greenplum
B. ParAccel
C. Vertica
D. Data Allegro

**M2.** Approximately how much did Amazon pay to license the source code that became Redshift, per the lecture?
A. About $2 million
B. About $20 million
C. About $100 million
D. About $200 million

**M3.** What is Redshift Spectrum's primary function, as clarified in the lecture's Q&A?
A. A standalone compute tier with its own dedicated nodes, separate from regular compute
B. Software (on the regular compute/worker nodes) that can query raw Parquet/ORC files directly on S3 without first loading them into managed storage
C. A hardware accelerator layer sitting between compute and storage
D. The compilation service that transpiles queries into C++

**M4.** What was AQUA, as described in the lecture?
A. Redshift's query optimizer rewriting framework
B. A fleet-wide compilation cache
C. An FPGA-based computational storage layer doing predicate/aggregation pushdown
D. Redshift's proprietary compression encoding

**M5.** According to the lecture, what happened to AQUA around 2022?
A. It was expanded to also cover Redshift Spectrum
B. It was quietly retired/replaced without a formal public announcement
C. It was open-sourced
D. It was rebranded as Nitro

**M6.** What does Redshift do differently from most other systems covered this semester in its compilation strategy?
A. It avoids compilation entirely, using a purely interpreted execution model
B. It only uses pre-compiled primitives, never full compilation
C. It does both pre-compiled vectorized primitives (for scan/filter leaves) and full holistic C++ compilation
D. It compiles queries to WebAssembly instead of native code

**M7.** What company eventually acquired ParAccel after Amazon had already licensed its source code, and what happened to it?
A. Microsoft; rebranded as Azure Synapse
B. HP; rebranded as Vertica Cloud
C. Actian; rebranded as Actian Matrix, discontinued by 2016
D. EMC; merged into Greenplum

## Hard

**H1.** The lecture claims Redshift's fleet-wide compilation cache can safely reuse one customer's compiled query fragment for a completely different customer's query. What is the stated justification for why this introduces no security risk?
A. All Redshift customers sign a data-sharing agreement permitting cross-tenant code reuse
B. The cached fragments are encrypted so no customer can inspect another's code
C. Cached fragments encode only physical/structural shape (column type, filter pattern), not any actual customer data
D. Amazon manually reviews every cached fragment before it's shared across tenants

**H2.** Why, per the lecture, did Redshift's compute cluster and its hardware-acceleration/compilation services end up architected as separate, decoupled, multi-tenant services rather than being embedded directly in per-customer compute clusters?
A. AWS requires all internal services to be independently billable
B. Partly a remnant of Redshift's shared-nothing origins, which already forced a mental model of decoupled, non-cluster-tied infrastructure once something needed to serve more than one customer's nodes
C. Because FPGAs cannot physically be installed on general-purpose compute nodes
D. Because the Postgres optimizer requires a separate process for cost estimation

**H3.** The lecture contrasts Redshift's adaptive-query techniques with other systems covered this semester. Which of the following is one of the only two adaptivity mechanisms the Redshift paper actually discloses?
A. Reordering joins mid-query based on observed cardinalities
B. Oversizing a hash join's build-side Bloom filter when the hash table is spilling to disk, to reduce false positives
C. Switching between row-store and column-store formats mid-query
D. Dynamically repartitioning data across compute nodes during a shuffle

**H4.** According to the lecture, why do academic database papers more often benchmark against TPC-H while commercial vendors (including Redshift) more often report TPC-DS numbers?
A. TPC-H is proprietary and requires a commercial license
B. TPC-DS only works with columnar storage, which academic prototypes rarely implement
C. TPC-DS (with CTEs and more complex SQL) requires a substantially more capable optimizer and is harder to implement correctly, a higher bar for an academic project but a better stress test for a mature commercial system
D. TPC-H was deprecated by the TPC organization in 2018

**H5.** What is the stated purpose of Redshift's Query Rewriting Framework (QRF), and how does Pavlo characterize it relative to a system covered in the immediately preceding lecture?
A. A machine-learning model that predicts join order; comparable to Snowflake's adaptive optimizer
B. A DSL-based pattern-matching and transformation-rule system for one-off query-plan fixes; philosophically the same as Yellowbrick's hardcoded per-customer rule patching
C. A distributed consensus protocol for catalog updates; comparable to Yellowbrick's use of Kubernetes
D. A cost-based statistics estimator; comparable to Snowflake's use of FoundationDB

**H6.** Per the lecture, what practical advice does Amazon's own Redshift documentation give for a star-schema workload running partly on Spectrum (S3) data, to help the optimizer despite weak statistics on S3-resident tables?
A. Store all tables, fact and dimension, exclusively in Redshift Managed Storage
B. Put fact tables on S3 and dimension tables in Redshift Managed Storage, so the optimizer has real statistics to guide hash-join build-side selection
C. Disable the query optimizer entirely and specify join order manually
D. Always query through Athena instead of Spectrum for star-schema workloads

## Very Hard

**VH1.** The lecture's closing argument reclassifies most of this lecture's own technical content as "commoditized." Which of the following best captures the specific logical structure of that argument, as distinct from merely saying "Redshift is not special"?
A. Every technique this lecture describes (vectorization, push-based execution, compilation) is now available in open-source engines (e.g., Velox, DataFusion) and done comparably by every major competitor, so the differentiator has shifted to harder-to-measure qualities (UX, optimizer quality) that this lecture's own content doesn't primarily address
B. Redshift's revenue figures are not publicly disclosed, so no claim about its technical quality can be verified
C. Because ParAccel's source code was licensed cheaply, Redshift's entire technical architecture is derivative and therefore not worth studying
D. Because AQUA was retired, all of Redshift's hardware-related engineering claims should be treated as unreliable

**VH2.** A student in the lecture presses on why the cost of a cross-tenant global-cache lookup would be cheaper than simply recompiling locally, given that local compilation might only take "10 or 100 milliseconds." Which combination of facts from the lecture together resolves this apparent puzzle?
A. Local compilation is actually free, so the question is moot
B. The global cache lookup is billed separately and is therefore irrelevant to performance
C. At Amazon's reported query volume ("a billion times a day" for a given primitive), even a small per-call compilation cost compounds into a large aggregate cost, and Amazon's own telemetry — not an a priori assumption — is what revealed this was worth optimizing
D. GCC's compilation time is non-deterministic, so comparing it to a cache lookup is not meaningful

**VH3.** Considering both this lecture's account of AQUA's retirement and [[Lecture 1 - Modern OLAP Database Systems]]'s account of the 2024 discontinuation of S3 Select, what is the most defensible general inference about publicly marketed cloud-vendor features that these two cases jointly support?
A. AWS specifically has a pattern of poor product management compared to other cloud vendors
B. FPGA-based and predicate-pushdown-based accelerations are inherently unreliable technologies
C. A cloud vendor's specific implementation of a capability can be deprecated or absorbed into more general infrastructure (Nitro; Athena/Object Lambda) while the underlying *capability* (pushdown filtering) persists — so a feature name disappearing doesn't necessarily mean the underlying function is gone, but it does mean architectures built assuming a specific named feature's permanence are fragile
D. Both cases prove that FPGA acceleration is always a worse investment than general-purpose compute for database workloads

**VH4.** The lecture argues Snowflake, not Oracle, Teradata, or a cloud giant, disrupted the cloud data-warehouse market, attributing this to the "innovator's dilemma." Which of the following scenarios would most directly *undermine* the innovator's-dilemma explanation as Pavlo states it, if it were true?
A. Oracle and Teradata had cloud-equivalent OLAP technology ready internally at the same time Snowflake launched, chose not to deploy it for reasons unrelated to protecting existing on-prem revenue, and would have captured the same market even if they had deployed it a year later than Snowflake
B. Snowflake's engineering team included several ex-Oracle employees
C. Redshift itself was also a new entrant in the cloud warehouse market around the same time as Snowflake
D. AWS eventually added Serverless to Redshift several years after Snowflake offered an equivalent capability

**VH5.** Given this lecture's description of Redshift's dual pre-compiled-primitive-plus-full-compilation strategy (§6, §8) and the first-principles breakdown's claim that this strategy's benefit is tied to Amazon's query volume, which workload scenario would most *weaken* the case for adopting an identical dual-compilation strategy in a new, smaller-scale system?
A. A system serving a single enterprise customer with a small, highly repetitive set of query shapes run thousands of times a day
B. A system serving thousands of distinct small customers, each issuing genuinely novel, rarely-repeated query shapes, with no cross-customer structural overlap and far lower absolute query volume than Redshift's fleet
C. A system running exclusively on dedicated, non-shared hardware per customer
D. A system that already has a fully vectorized, interpreted execution engine with no compilation step at all
