# Lecture 7 — Exercises

Related note: [[Lecture 7 - Database Hash Tables]] · Answers: [[Lecture 7 - Exercises - Answers]]

1. A teammate proposes replacing your DBMS's internal page directory (currently a custom hash table) with `std::unordered_map` to "save engineering time." Explain, from the lecture's own reasoning, exactly what breaks if you do this, and under what circumstances (if any) it would actually be safe.

2. You're designing a hash join operator. Walk through why the build-side hash table needs to be backed by the buffer pool rather than plain process memory, and describe what would happen at each of: (a) a build side larger than available RAM, (b) a crash mid-join, (c) a crash during a simple `SELECT` that doesn't use a hash table at all.

3. A junior engineer implements linear probe hashing but deletes keys by simply setting the slot to `None`. Design a minimal test case (fewer than 10 keys) that would expose the resulting bug, and explain precisely which later operation fails and why.

4. Compare cuckoo hashing and linear probing on three axes: worst-case lookup time, average-case throughput, and insert complexity. Then explain why a system optimizing for *average* throughput would choose differently than a system with a hard *latency SLA* on every individual lookup.

5. Trace through an extendible hashing table with global depth 2 (4 buckets) where bucket `10` overflows. Describe exactly which bucket(s) get read from disk, which get written back, and which are left completely untouched — and explain why this matters for a disk-backed (not pure in-memory) implementation.

6. Postgres's internal hash table design is linear hashing, where the bucket that splits is not necessarily the bucket that overflowed. Explain why this is still correct (i.e., why you can't "lose" a key or fail to find one), using the split-pointer and re-hash-on-lookup mechanism from the lecture.
