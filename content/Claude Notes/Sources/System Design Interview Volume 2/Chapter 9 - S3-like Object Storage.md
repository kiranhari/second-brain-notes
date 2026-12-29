---
title: "Chapter 9 - S3-like Object Storage"
source: "System Design Interview, Volume 2"
author: "Alex Xu, Sahn Lam"
chapter: 9
tags: [system-design, sources/system-design-interview-vol2, chapter/9, storage, durability, erasure-coding]
status: complete
---

> [!cite] Source
> Alex Xu & Sahn Lam, *System Design Interview: An Insider's Guide, Volume 2*, Chapter 9: "Design S3-like Object Storage," pages 323–371.

## One-line takeaway
Design an S3-like object store (100PB, 6-nines durability, 4-nines availability) by splitting the system into an immutable **data store** (UUID-addressed object bytes, replicated 3x or erasure-coded) and a mutable **metadata store** (bucket/object name → UUID lookups), mirroring the classic UNIX filesystem split between inode and data blocks — and solve its two hardest problems, durability under hardware failure and listing a flat namespace efficiently, with erasure coding and a denormalized listing table, respectively.

## Why this matters
This chapter is the book's deepest dive into **storage engineering fundamentals**: replication vs. erasure coding, failure domains, checksums, write-ahead-log-style small-object packing, and consensus-backed metadata placement. It's the direct infrastructure layer underneath several earlier chapters — [[Chapter 8 - Distributed Email Service|Chapter 8]]'s attachment store (S3) and [[Chapter 6 - Aggregate Ad Click Events|Chapter 6]]'s alternative "S3 as columnar raw storage" option are both *this* system under the hood. The erasure coding vs. replication trade-off, and the separate-the-metadata-from-the-data principle, are two of the most broadly reusable ideas in all of large-scale storage design.

## Direct quotes
> "The design philosophy of object storage is very similar to that of the UNIX file system... the inode becomes the metadata store... the hard disk becomes the data store."

> "In summary, replication is widely adopted in latency-sensitive applications while erasure coding is often used to minimize storage cost."

> "Since object storage is tuned for vast scale and high durability, object listing performance is rarely a priority. In fact, all commercial object storage supports object listing with sub-optimal performance."

## The chapter in full

### Background: storage system taxonomy
Three broad categories, each a different performance/flexibility/cost trade-off:
- **Block storage** — raw disk blocks presented as a volume; the server formats/manages them directly (filesystem or application-managed, e.g., a database). Owned exclusively by one server (not shared), accessed via SAS/iSCSI/Fibre Channel. Highest performance, medium scalability, high cost.
- **File storage** — built atop block storage; adds a hierarchical directory abstraction, shared across many servers via SMB/CIFS or NFS. Medium-to-high performance, high scalability, medium-to-high cost.
- **Object storage** — the newest category; stores everything as **immutable** objects in a flat structure (no hierarchy), accessed via RESTful API, deliberately trading performance for durability, vast scale, and low cost. Targets "cold" data: archival and backup. Lowest cost, lowest-to-medium performance, vast scalability.

**Core terminology:** **Bucket** (globally-unique-named logical container), **Object** (data/payload + metadata), **Versioning** (bucket-level feature retaining multiple object variants), **URI** (uniquely identifies a bucket or object resource), **SLA** (e.g., S3 Standard-IA's published 99.999999999% [11 nines] durability, 99.9% availability).

### Step 1 — Requirements

**Scope:** bucket creation, object upload/download, object versioning, listing objects in a bucket (`aws s3 ls`-equivalent). Must handle both massive objects (multi-GB) and huge numbers of small objects (tens of KB) efficiently.

**Non-functional requirements:** 100 PB/year, **6-nines (99.9999%) data durability**, **4-nines (99.99%) service availability**, and storage efficiency (minimize cost without sacrificing reliability/performance).

**Back-of-the-envelope:** assuming a size distribution of 20% small (<1MB, median 0.5MB) / 60% medium (1–64MB, median 32MB) / 20% large (>64MB, median 200MB), and a 40% storage-usage ratio: **100PB ÷ (weighted median size) × 0.4 ≈ 0.68 billion objects**, needing ~0.68TB just for 1KB-per-object metadata. The chapter also flags that the real bottleneck could be **disk capacity or IOPS** — a spinning disk does only ~100–150 random seeks/second, which matters enormously once billions of small objects are involved.

### Step 2 — High-level design

**Key observed properties that shape the whole design:**
- **Object immutability** — objects are deleted or wholly replaced, never incrementally edited.
- **Key-value access** — object URI (key) → object bytes (value); `GET /bucket1/object1.txt` is a pure KV lookup.
- **Write-once, read-many** — per LinkedIn's Ambry research, ~95% of operations are reads.
- **Bimodal size distribution** — both small and large objects must be handled efficiently.

**The UNIX-filesystem analogy is the design's organizing principle**: a UNIX inode stores a file's metadata and pointers to data blocks, separately from the data itself. Object storage mirrors this exactly — the **metadata store** is the inode-equivalent (object_id → bucket/name/version info), and the **data store** is the disk-equivalent (object_id → actual bytes), looked up via a network call rather than a block pointer. This separation lets each half be optimized completely independently: the data store handles immutable bulk bytes; the metadata store handles small, frequently-updated records.

**Components:** Load Balancer → **API service** (stateless, orchestrates calls to IAM/metadata/data stores) → **IAM** (authentication + authorization) → **Data store** (object bytes, addressed purely by UUID) → **Metadata store** (bucket/object info). Note: this split is logical, not universal — e.g., Ceph's RADOS Gateway persists everything, including bucket info, as RADOS objects with no standalone metadata store.

**Upload flow:** `PUT` bucket → IAM write-permission check → metadata store creates a bucket entry → `PUT` object → IAM write-permission check on the bucket → API service sends object bytes to the data store, which persists them and returns a UUID → API service writes a metadata entry `(object_name, object_id=UUID, bucket_id)`.

**Download flow:** `GET /bucket/object` → IAM read-permission check → metadata store maps the object name to its UUID → data store is queried by UUID → bytes are returned. The two-step "name → UUID → bytes" indirection is the inode analogy playing out directly in the request path.

### Step 3 — Deep dive

**Data store internals** — three components:
- **Data routing service** — stateless; queries the placement service for the right data node, then reads/writes data to/from data nodes.
- **Placement service** — decides which data nodes (primary + replicas) hold an object, via a **virtual cluster map** of physical topology; ensures replicas are placed in physically separate locations (critical for durability). Monitors data nodes via heartbeats (a missed 15-second grace period marks a node "down"). Being a critical, stateful coordination service, it's recommended to run as a **5- or 7-node Paxos/Raft consensus cluster** — a 7-node cluster tolerates 3 simultaneous node failures, since consensus only needs a majority healthy.
- **Data node** — stores actual bytes, replicates to a **replication group** of other data nodes, and runs a daemon that heartbeats disk/capacity info to the placement service; on first contact, the placement service assigns the node an ID and tells it where to replicate.

**Data persistence flow:** API service forwards bytes → data routing service generates a UUID and asks the placement service for the target node (looked up via **consistent hashing** over the virtual cluster map — deterministic, and stable across node additions/removals) → routing service writes directly to the primary data node → the primary replicates to secondary nodes and only acks the routing service once all secondaries confirm → UUID is returned.

**Consistency/latency trade-off in replication** (three acknowledgment policies, directly analogous to quorum tuning):
1. Ack after **all 3** replicas persist — strongest consistency, highest latency (the "wait for the slowest replica" trade-off).
2. Ack after **primary + 1 secondary** — medium consistency, medium latency.
3. Ack after **primary only** — weakest consistency (fully eventual), lowest latency.
Options 2 and 3 are both forms of **eventual consistency**.

**How data is organized on disk — avoiding the small-file problem.** Storing each object as its own file wastes space (every file still consumes at least one full disk block, typically ~4KB, regardless of actual size) and can exhaust a filesystem's fixed inode capacity under millions of small files — both degrade badly at this scale. **Fix: merge many small objects into large append-only files**, exactly like a **write-ahead log** — objects are appended sequentially to a "read-write" file; once that file hits a capacity threshold (a few GB), it's sealed read-only and a new read-write file takes over. Because writes to one read-write file must be serialized (objects are stored strictly in append order), a single file becomes a write-throughput bottleneck under many parallel cores — the fix is to give **each CPU core its own dedicated read-write file**.

**Object lookup within a data node** needs three facts per object: which file holds it, its byte offset, and its size — stored in an `object_mapping` table (`object_id, file_name, start_offset, object_size`). **Database choice for this mapping is a deliberate contrast with Chapter 6's/8's reasoning**: RocksDB (SSTable/LSM-based) is fast for writes, slower for reads; a relational database (B+tree-based) is fast for reads, slower for writes. Since the access pattern is write-once-read-many, **the relational database wins here** — the opposite conclusion from [[Chapter 8 - Distributed Email Service|Chapter 8]]'s LSM-tree choice, because that chapter's access pattern (reindexing) was write-heavy, not read-heavy. Since this mapping data is local to a single data node (never shared across nodes), the chapter recommends a simple, **per-node embedded relational database: SQLite** — no need for a distributed database cluster at all for this piece.

**Durability — the chapter's central engineering problem:**
- **Replication (3 copies).** Assuming a 0.81% annual hard-drive failure rate, 3 independent copies yield `1 - (0.0081)^3 ≈ 0.999999` (**6 nines**). Durability further depends on **failure domains** — a rack-level domain (shared network/power) and a node-level domain (shared motherboard/PSU/etc.) — so replicas should be spread across physically independent **Availability Zones**, which doesn't *increase* durability numerically but dramatically improves resilience to correlated large-scale failures (power outages, cooling failures, disasters).
- **Erasure coding** as an alternative/complement: data is chunked (e.g., 4 data chunks) and **parity chunks** are computed via linear algebra (e.g., `p1 = d1 + 2·d2 - d3 + 4·d4`), such that any subset of lost chunks up to the parity count can be mathematically reconstructed from the survivors. An **(8+4) scheme** spreads 8 data + 4 parity chunks across 12 independent failure domains and tolerates up to 4 simultaneous node failures. Per Backblaze's published analysis, (8+4) erasure coding achieves **~11 nines** of durability — dramatically higher than 3x replication's 6 nines.
- **The replication-vs-erasure-coding trade-off (Table 5 in the book):** erasure coding wins decisively on durability (11 vs. 6 nines) and storage efficiency (50% overhead vs. 200% for 3x replication — i.e., 1.5x total storage vs. 3x), but loses on compute cost (parity math vs. none), write latency (must compute parities before persisting vs. simple copy), and read performance (must read from *multiple* nodes, including a reconstruction step on failure, vs. reading from one healthy replica). **General rule: replication for latency-sensitive workloads, erasure coding for storage-cost-sensitive ones.** The chapter's own design focuses on replication for simplicity, explicitly noting erasure coding "greatly complicates the data node design" even though it's the more cost-efficient option.

**Correctness verification (data corruption, distinct from node failure).** A disk node failing outright is caught and handled as a data-node failure (erasure coding/replication recovers it). **In-memory data corruption**, however, is a different, "regular occurrence at large scale" problem, solved with **checksums** (e.g., MD5): a checksum is computed and appended to every object, and again to the whole file when it's sealed read-only. On read, the checksum is recomputed and compared — a mismatch means corruption, triggering a read from a different failure domain's copy (with erasure coding, this means repeatedly trying different pieces of the 8+4 set until all 8 needed pieces check out, then reconstructing).

**Metadata data model — schema and sharding.** Two tables, `bucket` and `object`, supporting: find object ID by name, insert/delete by name, list objects sharing a bucket prefix.
- **`bucket` table** stays small (assuming 1M customers × 10 buckets × 1KB/record ≈ 10GB) — fits on one server; read replicas handle read-scaling if needed.
- **`object` table** must be sharded. Three options are compared: shard by `bucket_id` (rejected — a single viral bucket with billions of objects becomes a hotspot shard); shard by `object_id` (evenly distributes load, but can't efficiently serve URI-based lookups, which is how most queries actually arrive); **shard by `hash(bucket_name, object_name)`** (chosen — matches the URI-based access pattern directly, at the cost of making the "list objects sharing a prefix" query harder, since matching objects are now scattered across shards).

**Listing objects in a bucket — the hardest query in the chapter.** S3's flat namespace uses **prefixes** (not real directories) to simulate folder-like listing: `aws s3 ls s3://bucket/abc/` returns names starting with `abc/`, rolling up anything with more slashes after the prefix into a single "folder-like" entry; `--recursive` lists everything under the prefix with no rollup. With a **single, unsharded database**, this is a straightforward `LIKE 'prefix%'` query with the rollup logic done in application code. With a **sharded** `object` table, the prefix-matching objects are scattered unpredictably across shards — a listing query must fan out to every shard, aggregate, and sort, and **pagination becomes genuinely hard**: each shard can return a different number of matching rows per page, so the server must track a separate offset per shard inside the pagination cursor, which gets unwieldy with hundreds of shards. **Chosen fix: denormalize listing data into a dedicated table sharded by `bucket_id`** — since object listing performance is explicitly a low priority for object storage in general (the chapter notes even commercial systems accept sub-optimal listing performance), isolating this one query pattern into its own purpose-built, differently-sharded table is a clean, pragmatic trade — the same "shape the data physically around the one hard query" move seen in [[Chapter 6 - Aggregate Ad Click Events|Chapter 6]]'s star schema and [[Chapter 8 - Distributed Email Service|Chapter 8]]'s read/unread denormalization.

**Object versioning.** With bucket-level versioning enabled, overwriting an object **never deletes the old metadata record** — instead a new row is inserted with the same `(bucket_id, object_name)` but a new `object_id` and a new `object_version` (a **TIMEUUID**, so the current version is simply "the row with the largest TIMEUUID for this name"). Deleting a versioned object inserts a **delete marker** as a new version — a `GET` against a delete-marker-current-version returns `404`, but every prior real version remains retrievable by its specific version ID.

**Optimizing uploads of large objects — multipart upload.** For multi-GB files, a single long-running upload risks having to restart entirely on any network failure. Fix: the client initiates a multipart upload (gets an `uploadID`), splits the file into parts (e.g., 1.6GB → 8×200MB), uploads each part independently (each returning an **ETag**, an MD5 checksum of that part, used for verification), then sends a "complete" request listing part numbers + ETags — the data store reassembles the object from its parts. This creates a new cleanup obligation: orphaned/leftover parts after reassembly (or from an abandoned multipart upload) need garbage collection.

**Garbage collection.** Garbage arises from lazy deletion (objects flagged deleted but not physically removed), orphaned multipart-upload remnants, and corrupted data. The garbage collector doesn't delete immediately — it periodically **compacts**: copying live (non-deleted) objects from an old read-only file into a new, smaller file (skipping anything flagged deleted), then updating the `object_mapping` table's `file_name`/`start_offset` for the objects that moved (wrapped in a database transaction for consistency). For replicated data, this deletion/compaction runs across all replicas (or, for (8+4) erasure coding, across all 12 chunks).

## Core concepts

| Concept | What it is | Why it's here |
|---|---|---|
| Block / file / object storage | Three storage tiers with different flexibility/cost trade-offs | Frames object storage's deliberate "slow but vast and cheap" niche |
| UNIX inode analogy | inode ≈ metadata store; disk blocks ≈ data store | The whole design's organizing principle |
| Placement service (Paxos/Raft) | Decides data node placement, monitors health via heartbeats | Critical coordination layer, run as a small consensus cluster |
| Consistent hashing (object → data node) | Deterministic, stable-under-churn lookup | Resolves "which node stores this object" |
| Ack-after-N-replicas | 3-of-3 / 2-of-3 / 1-of-3 acknowledgment policies | Consistency/latency trade-off in replication |
| Write-ahead-log-style object packing | Append small objects into large sealed files | Avoids disk-block waste and inode exhaustion |
| `object_mapping` table (per-node, SQLite) | `object_id → file_name, start_offset, object_size` | Local lookup within one data node; relational DB wins (read-heavy) |
| Replication (3x) | 6 nines durability, 200% storage overhead | Simple, fast, latency-friendly |
| Erasure coding ((8+4)) | 11 nines durability, 50% storage overhead | Cheaper, more durable, slower reads, more compute |
| Checksums (MD5) | Appended per-object and per-file | Detects in-memory/transmission data corruption |
| Sharding `object` table by `hash(bucket_name, object_name)` | URI-based access pattern matches sharding key | Avoids both hotspot shards and inefficient lookups |
| Denormalized listing table (sharded by `bucket_id`) | Separate table just for prefix-listing queries | Avoids the cross-shard pagination problem |
| Object versioning (TIMEUUID) | New row per version, same name, larger TIMEUUID = current | Non-destructive overwrite/delete |
| Multipart upload | Split large files into independently-uploaded, checksummed parts | Resilience against failed large-object uploads |
| Garbage collection / compaction | Periodically rewrite files, skipping deleted objects | Reclaims space from lazy deletes, orphans, corruption |

## Explain it simply (Feynman)
Think of a giant public storage warehouse. Instead of writing a customer's name directly on every box they store (which would be a mess to search), the warehouse keeps one big card catalog (the metadata store) that says "customer Alice's box 'photos.zip' is in Aisle 7, Shelf 3" — and the actual boxes (the data store) don't need to know anyone's name at all, just their own barcode (UUID). To make sure a warehouse fire never destroys anything irreplaceable, the warehouse either keeps three identical copies of every box in three different buildings (replication — simple, but triples your storage bill), or it splits each box's contents into pieces and adds a few "answer key" pieces calculated from the others, spread across many buildings, so even if a few buildings burn down, the answer-key pieces let you perfectly reconstruct exactly what was lost (erasure coding — cheaper overall, but slower to retrieve and more math up front).

## First-principles breakdown
**Why does the "right" database for the object_mapping table flip between Chapter 8's email search (LSM tree) and this chapter's data-node lookup (relational)?** Both decisions are governed by the exact same underlying rule — match the storage engine's optimized access path to the actual read/write ratio — but the two systems land on opposite answers because their *actual* ratios are opposite. Email search reindexing fires on every send/receive/delete (write-heavy relative to the comparatively rare user search), so an LSM tree's cheap-write/costlier-read trade-off wins. This chapter's `object_mapping` table, by contrast, is written exactly once per object (at upload time) and then potentially read many times afterward (every download needs this lookup) — a textbook write-once-read-many pattern, where a B+tree-based relational engine's cheap-read/costlier-write trade-off is the better fit. Neither chapter contradicts the other; they're the same principle correctly applied to two genuinely different ratios.

**Why does listing require an entirely separate, differently-sharded table, rather than just a smarter query against the existing sharded `object` table?** Sharding by `hash(bucket_name, object_name)` is optimal for point lookups (the dominant operation: get/put/delete by URI) precisely because it spreads related objects *apart* — but a prefix-listing query fundamentally needs objects that share a bucket to be found *together*. These two goals are in direct, structural tension: a sharding key that's good for point-lookup load-balancing is, by construction, bad for prefix-range queries, and no amount of query cleverness over the same physical layout can fix a layout optimized for the opposite goal. The only real fix is to maintain a second physical copy of the relevant data, organized around the axis the first copy deliberately avoided — the same "pay a storage/consistency cost to buy a cheap read along a different axis" trade seen in every denormalization example so far in this book.

## Visual representation

### High-level design
![[Ch9-Fig4-HighLevelDesign.png]]

```mermaid
flowchart TB
    Client --> LB[Load Balancer]
    LB --> API[API Service]
    API --> IAM[Identity & Access Management]
    API --> Meta[(Metadata Store)]
    API --> Data[(Data Store)]
```

### Data store components
![[Ch9-Fig8-DataStoreComponents.png]]

```mermaid
flowchart TB
    API[API Service] --> DR[Data Routing Service]
    DR --> PS[Placement Service - Paxos/Raft, virtual cluster map]
    DR --> DN1[Data Node - Primary]
    DN1 --> DN2[Data Node - Secondary]
    DN1 --> DN3[Data Node - Secondary]
    DN1 -.heartbeat.-> PS
    DN2 -.heartbeat.-> PS
    DN3 -.heartbeat.-> PS
```

### Data persistence flow
![[Ch9-Fig10-DataPersistenceFlow.png]]

```mermaid
sequenceDiagram
    participant API as API Service
    participant DR as Data Routing Service
    participant PS as Placement Service
    participant P as Primary Data Node
    participant S as Secondary Data Nodes
    API->>DR: forward object data
    DR->>DR: generate UUID
    DR->>PS: which node? (consistent hashing)
    PS-->>DR: primary data node
    DR->>P: write data + UUID
    P->>S: replicate to secondaries
    S-->>P: ack
    P-->>DR: ack (per consistency policy)
    DR-->>API: return UUID
```

### Erasure coding (4+2 example)
![[Ch9-Fig15-ErasureCoding.png]]

```mermaid
flowchart LR
    D[Original Data] --> C[Chunk into d1-d4]
    C --> P[Compute parities p1, p2]
    C --> Loss[d3, d4 lost to node crashes]
    P --> Reconstruct[Reconstruct d3, d4 from d1, d2, p1, p2]
    Loss --> Reconstruct
```

### Object versioning via TIMEUUID
![[Ch9-Fig23-VersionedMetadata.png]]

```mermaid
flowchart TB
    V1["version 1 (TIMEUUID=t1)"] --> V2["version 2 (TIMEUUID=t2 > t1)"]
    V2 --> V3["delete marker (TIMEUUID=t3 > t2) - current version"]
    V3 -.GET returns.-> NotFound[404 Object Not Found]
```

### Multipart upload
![[Ch9-Fig25-MultipartUpload.png]]

```mermaid
sequenceDiagram
    participant C as Client
    participant D as Data Store
    C->>D: initiate multipart upload
    D-->>C: uploadID
    loop each part
        C->>D: upload part + uploadID
        D-->>C: ETag (MD5 of part)
    end
    C->>D: complete upload (uploadID, part numbers, ETags)
    D->>D: reassemble object from parts
    D-->>C: success
```

## Worked example
Trace storing and later retrieving a 1.6GB video file, `video.mp4`, in bucket `my-archive`:
1. Client initiates a multipart upload; gets back an `uploadID`.
2. Client splits the file into 8×200MB parts, uploads each with the `uploadID`; each returns an ETag (MD5 of that part).
3. Client sends "complete multipart upload" with all 8 part numbers + ETags. The data store's data routing service generates a UUID for the final assembled object, asks the placement service (via consistent hashing over the virtual cluster map) which data node should hold it, and writes the reassembled bytes there — replicated to 2 secondaries (or erasure-coded across 12 failure domains if that policy is active), with a checksum appended.
4. The API service writes a metadata row: `(bucket_name="my-archive", object_name="video.mp4", object_id=<new UUID>, object_version=<TIMEUUID>)`.
5. Months later, someone lists `my-archive` filtered by prefix `vid`. Because listing is served from the **denormalized listing table** (sharded by `bucket_id`, not by `hash(bucket_name, object_name)`), this is a single-shard query rather than a slow cross-shard fan-out.
6. Someone downloads `video.mp4`: `GET` → IAM read check → metadata store maps `("my-archive", "video.mp4")` to its current-version UUID → data routing service fetches the bytes from the primary data node (or reconstructs them from 8-of-12 erasure-coded chunks if using that policy) → checksum is verified against the appended checksum → bytes are returned.
7. Someone later re-uploads `video.mp4` with a correction. Since versioning is enabled on the bucket, this inserts a *new* metadata row with the same name but a new UUID and a larger TIMEUUID — the old version remains fully retrievable, not deleted.
8. The garbage collector eventually compacts the read-only file holding the old parts/version once enough deleted/superseded data accumulates in it, copying only the still-live objects into a new, smaller file and updating `object_mapping` accordingly.

## Real-world implementation guide
- A real implementation would very likely start with an existing distributed object storage system (Ceph, MinIO, SeaweedFS) rather than build the data node / placement service / metadata store stack described here from scratch — this chapter's design is close to how Ceph's RADOS layer and Facebook's Haystack/f4 photo-storage systems actually work.
- The consistent-hashing-based placement service described here is conceptually identical to [[Chapter 1 - Proximity Service|Chapter 1]]'s and [[Chapter 6 - Aggregate Ad Click Events|Chapter 6]]'s uses of consistent hashing — worth cross-referencing as the same tool reused for a third distinct purpose (node selection rather than geo-lookup or Kafka partitioning).
- Real erasure-coding implementations (e.g., Reed-Solomon codes, as used by Azure, Ceph, and HDFS's Erasure Coding mode) use more sophisticated finite-field arithmetic than the chapter's simplified linear-equation example, but the structural trade-off (durability/cost vs. compute/read-latency) is identical.

## What the source doesn't tell you (community research)
- **Facebook's Haystack** (photo storage) and its successor **f4** are real-world systems matching this chapter's architecture almost exactly: Haystack solved the small-file/inode-exhaustion problem with large append-only files (just like this chapter's data-node design), and f4 later layered erasure coding on top specifically to cut storage costs for older, less frequently accessed photos.
- **Reed-Solomon erasure coding**, the actual mathematical technique behind most production erasure-coding systems (including this chapter's simplified example), is worth understanding at a deeper level if implementing this for real — it's based on polynomial interpolation over finite fields, more general than the chapter's illustrative linear equations.
- **Ceph's CRUSH algorithm** is a real-world, more sophisticated alternative to this chapter's "placement service + virtual cluster map," computing data placement algorithmically (no centralized lookup table needed) while still respecting failure-domain separation.

## Deeper commentary
This chapter is the book's clearest demonstration that **durability and consistency are tunable dials, not fixed properties of a system** — the same data store can offer 6 nines (replication) or 11 nines (erasure coding) of durability, and 3 different consistency/latency points within replication alone, purely by choosing different acknowledgment and redundancy policies. The deeper lesson: "durability" isn't a yes/no property you either have or don't — it's a continuous design parameter with a direct, quantifiable cost (storage overhead, compute, latency) attached to every increment, and the right choice depends entirely on what the data is actually worth and how it's actually accessed.

## In your own words
*(Use this space to restate, in your own words, why sharding the object table by `hash(bucket_name, object_name)` is right for lookups but wrong for listing, and why that forces a second, differently-sharded table rather than a cleverer query.)*

## Practical takeaways
- [ ] Separate immutable bulk data from mutable metadata whenever the two have very different size, access-frequency, and consistency needs — the inode/data-block split generalizes far beyond filesystems.
- [ ] Choose a storage engine (B+tree/relational vs. LSM/RocksDB) by the actual read/write ratio of the specific table in question, not by a system-wide default.
- [ ] When a sharding key optimized for one access pattern (point lookups) makes a different access pattern (range/prefix queries) expensive, consider a second, purpose-built denormalized table rather than forcing one layout to serve both.
- [ ] Treat durability as a tunable, quantifiable design parameter (nines of durability vs. storage overhead vs. compute vs. latency) rather than a binary property.
- [ ] For large uploads, always design for resumability (multipart-style chunked upload with per-chunk verification) rather than all-or-nothing transfer.

## Questions / things to decide for your own vault
- Still-open across the book: build a runnable `Examples/` artifact — this chapter's natural candidate is a small (4+2) erasure-coding simulator showing reconstruction from lost chunks, since the math is simple enough to demo concretely.
- Worth a dedicated cross-chapter note collecting every use of consistent hashing in the book so far (Chapter 1's geo-lookup, Chapter 6's Kafka partitioning, this chapter's data-node placement) as one running comparison of the same primitive applied to different problems?

## Practice
- [[Chapter 9 - Exercises]] / [[Chapter 9 - Exercises - Answers]]
- [[Chapter 9 - Quiz]] / [[Chapter 9 - Quiz - Answers]]
- [[Chapter 9 - First-Principles Assignments]] / [[Chapter 9 - First-Principles Assignments - Answers]]

## Video
- (Search: "S3 object storage system design" / "erasure coding vs replication" / "Facebook Haystack photo storage" for supplementary walkthroughs — none embedded here.)

## Sources
See [[System Design Interview Volume 2 - Links]] for all external links collected across chapters.

## Footnotes
Book's own numbered references for this chapter (as printed in the chapter's endnotes), mapped where identifiable:
1–2. Fibre Channel, iSCSI
3–4. SMB/CIFS, NFS
5. Amazon S3 strong consistency
6. Serial Attached SCSI
7–8. AWS CLI `ls`, S3 SLA
9. Ambry — LinkedIn's scalable geo-distributed object store
10. inode
11. Ceph RADOS Gateway
12. gRPC
13–14. Paxos, Raft
15. Consistent hashing
16–17. RocksDB, SSTable
18. B+ tree
19. SQLite
20. Backblaze — data durability calculation (erasure coding vs. replication)
21. 19-inch rack / failure domains
22–24. Erasure coding and its underlying mathematics

*(Exact citation text/URLs preserved in [[System Design Interview Volume 2 - Links]] rather than duplicated here.)*

## Claude's pick
The replication-vs-erasure-coding trade-off table is the standout — it's a rare, fully quantified comparison (6 nines/200% overhead vs. 11 nines/50% overhead) that makes an otherwise abstract durability discussion concrete and decision-ready.

## Related
- [[Chapter 8 - Distributed Email Service]] — uses this chapter's object storage as its attachment store, and makes the opposite database-engine choice (LSM tree) for the opposite reason (write-heavy vs. read-heavy access).
- [[Chapter 6 - Aggregate Ad Click Events]] — names S3+columnar formats as an alternative raw-data store, and shares this chapter's "denormalize for the one hard query" pattern via its star schema.
- [[System Design Interview Volume 2 - Cheat Sheet]]
