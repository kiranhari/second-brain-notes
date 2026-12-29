---
tags: [practice, quiz, cmu-adb, lec21]
---

# Lecture 21 — Quiz

Companion note: [[Lecture 21 - Yellowbrick Data Warehouse System]]. Answers: [[Lecture 21 - Quiz - Answers]].

## Medium

**M1.** What was Yellowbrick's original (pre-cloud) hardware architecture?
A. A shared-disk appliance using FPGA acceleration
B. A shared-nothing appliance using FPGA acceleration
C. A pure software-only shared-nothing cluster with no custom hardware
D. A GPU-accelerated shared-disk cluster

**M2.** Which existing database project did Yellowbrick originally fork to build its system?
A. MySQL
B. Postgres 9.5
C. SQLite
D. MonetDB

**M3.** According to the lecture, what kind of cache does Yellowbrick's worker-node local storage implement with respect to the object store?
A. A write-through cache
B. A write-back cache
C. A read-through cache with synchronous replication
D. No caching — data is always re-fetched per query

**M4.** What is the deliberate relationship between a worker pod and a worker node in Yellowbrick's Kubernetes deployment?
A. Many pods can share one node, scheduled dynamically like typical Kubernetes workloads
B. Exactly one pod maps to exactly one node, to avoid hardware-access conflicts
C. Pods are stateless and can migrate freely between nodes every few seconds
D. Nodes host no pods directly; all compute runs in a separate serverless layer

**M5.** What does Yellowbrick's "transpose operator" do?
A. Converts a row-oriented batch into columnar form before a scan
B. Converts a vectorized columnar batch into row-oriented form before a hash join or inter-worker transfer
C. Transposes a matrix for use in a machine-learning UDF
D. Swaps the build and probe sides of a hash join at runtime

**M6.** Why does Yellowbrick split a query plan into multiple fragments before compiling it to C++?
A. To let the query optimizer evaluate alternative plans in parallel
B. To allow LLVM, which is single-threaded per compilation unit, to compile independent pieces in parallel
C. To reduce the binary size of the compiled query plan
D. To allow different fragments to run on different programming languages

**M7.** What hashing technique does Yellowbrick use to assign files to worker nodes?
A. Consistent hashing with virtual nodes
B. Naive hash-modulo-N partitioning
C. Rendezvous (highest random weight) hashing
D. Round-robin assignment with no hashing

**M8.** What does Yellowbrick's approximate buffer-pool eviction policy most closely resemble?
A. A strict FIFO queue
B. MySQL InnoDB's young/old two-list LRU scheme
C. A random-eviction policy
D. A clock-sweep algorithm with a single hand

## Hard

**H1.** Why does Pavlo argue the Yellowbrick paper's own "shared-nothing" label is likely inaccurate for the cloud version?
A. Because the system runs entirely on Kubernetes, which only supports shared-disk designs
B. Because the described write-back caching behavior implies the object store, not local disk, is the system of record
C. Because shared-nothing systems cannot use custom network protocols
D. Because the paper never uses the term "shared-nothing" at all

**H2.** Yellowbrick's choice of Rendezvous hashing over consistent hashing trades which pair of properties?
A. Faster O(log n) lookup for simpler initialization
B. Simpler implementation and O(n) lookup for consistent hashing's O(log n) lookup and more complex ring management
C. Better load balancing for worse fault tolerance
D. Lower memory usage for higher CPU usage per file

**H3.** Why are Yellowbrick's on-disk chunks sized at 2MB specifically?
A. To match the default Postgres page size
B. To align with Linux huge-page sizing and comfortably fit within L3 cache
C. To match the TCP maximum segment size
D. Because 2MB is the maximum object size S3 permits per request

**H4.** What distinguishes transparent huge pages (THP) from explicitly-requested huge pages, as the key reason THP is dangerous for databases?
A. THP pages are smaller than regular huge pages, hurting TLB performance
B. THP merges pages in the background without the application's knowledge, blocking access during reorganization and risking wide invalidation on small writes
C. THP is only available on non-Linux operating systems
D. THP requires the database to explicitly opt in via a system call before every query

**H5.** How does Yellowbrick's managed-storage model differ from the Lakehouse approach used by (post-Iceberg) Snowflake or Databricks?
A. Yellowbrick requires all data to be explicitly loaded/managed by the system before querying; it cannot query arbitrary files sitting in an object store in-situ
B. Yellowbrick has no persistent storage at all — everything lives in worker memory
C. Yellowbrick only supports querying through external federated connectors, never its own storage
D. Yellowbrick's Lakehouse support is identical to Snowflake's Iceberg integration

**H6.** What is the stated reason Yellowbrick built its own device drivers for NVMe and NICs?
A. To support hardware the vendor's own drivers didn't recognize
B. To eliminate the kernel-space memory copy that standard OS-mediated I/O otherwise requires
C. To enable live hot-swapping of hardware without downtime
D. Because Kubernetes forbids using standard Linux drivers inside containers

**H7.** Per the lecture's own benchmark discussion, what is the single biggest unaddressed confound in the cross-vendor TPC-DS comparison (Yellowbrick vs. Snowflake vs. Redshift vs. BigQuery vs. Synapse vs. Databricks)?
A. The benchmark used different scale factors for each system
B. Query plan quality differences across systems aren't accounted for, so the comparison can't explain *why* performance differs
C. The benchmark didn't measure cost at all, only runtime
D. TPC-DS cannot be run on cloud-native systems

## Very Hard

**V1.** A student argues that running only one query at a time across the entire cluster is a strange design choice for maximizing resource utilization. Which detail from the lecture is the best (if explicitly speculative) partial justification Pavlo offers?
A. Running multiple queries at once would violate Kubernetes' scheduling guarantees
B. Certain single-threaded coordination steps (e.g., a final result combine) may require isolating one query at a time, and workers could plausibly start a next query's early stages while finishing the current one's combine step
C. Yellowbrick's billing model only charges for one query at a time
D. The Postgres catalog cannot be queried concurrently by multiple sessions

**V2.** Why does Pavlo caution against taking Yellowbrick's "500x faster thread scheduler" claim as evidence of a proportional end-to-end query speedup?
A. Because the 500x figure was never actually measured, only estimated
B. Because of Amdahl's law — scheduling overhead is a small fraction of total query time, so even a huge improvement to it yields a much smaller overall speedup
C. Because the Linux thread scheduler is actually faster than Yellowbrick's for most workloads
D. Because the 500x figure only applies to single-threaded queries, which Yellowbrick doesn't run

**V3.** The lecture describes a per-CPU-thread queue affinity design for inter-worker networking, where a sending thread addresses a specific receiving CPU thread rather than a generic mailbox. What benefit does Pavlo attribute to this design?
A. It allows threads to migrate freely between workers without reconfiguration
B. It reduces lock/latch contention on the receiving hardware device, since there's no generic shared inbound queue being contended over
C. It eliminates the need for sequence numbers in the custom UDP protocol
D. It allows the receiving worker to skip deserializing incoming data entirely

**V4.** Which combination of facts, taken together, most directly undermines a naive reading of "Yellowbrick's custom engineering is what makes it fast," per this lecture's own evidence?
A. The custom allocator and scheduler claims (100x, 500x) describe narrow sub-component speedups, not end-to-end gains, and the team couldn't identify which single optimization mattered most when asked directly
B. The custom S3 client was slower than Amazon's own client in Pavlo's testing
C. Yellowbrick's benchmark numbers were run on a competitor's cloud infrastructure
D. The paper does not disclose any benchmark numbers at all

**V5.** Pavlo states that, if advising a new database startup today, he would favor a different low-level networking technology than the one Yellowbrick actually used. Which pairing is correct?
A. Yellowbrick used eBPF; Pavlo recommends DPDK today
B. Yellowbrick used DPDK; Pavlo recommends eBPF (noting io_uring could help too) today
C. Yellowbrick used RDMA over InfiniBand; Pavlo recommends TCP today
D. Yellowbrick used io_uring; Pavlo recommends RDMA today

**V6.** A skeptical student presses on whether the custom UDP network protocol's engineering cost was justified. Which specific measured detail from the lecture is the strongest evidence *in favor* of the investment, despite the otherwise modest average improvement?
A. The protocol passed a third-party security audit
B. One query in the TPC-DS workload, which transferred unusually large data volumes, showed roughly a 70% improvement
C. The protocol reduced Yellowbrick's cloud storage bill by half
D. The protocol was later adopted as an industry standard by a major cloud vendor
