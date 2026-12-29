# Lecture 8 — Quiz

Related note: [[Lecture 8 - B+Trees]] · Answers: [[Lecture 8 - Quiz - Answers]]

## Medium

**M1.** In a B+Tree, where can a data value (e.g., a record ID or full tuple) actually be stored?
A) In the root node only
B) In any inner node, chosen by hash
C) Only in leaf nodes
D) Split evenly between inner and leaf nodes

**M2.** What is the purpose of sibling pointers in a B+Tree's leaf level?
A) To let a range scan move across leaves without backtracking to a parent
B) To store the record ID of each tuple
C) To enforce the half-full invariant
D) To implement the null bitmap

**M3.** What is the standard rule for when a non-root B+Tree node must be rebalanced?
A) When it has more than one child
B) When it falls below half full
C) When it exceeds 8KB
D) When its parent is the root

**M4.** On an insert into a full leaf node, what is pushed up into the parent as a new discriminator key?
A) The largest key in the original node
B) A randomly chosen key from the node
C) The smallest key of the newly created sibling node
D) The parent's own existing middle key

**M5.** Why can a hash index not support a range query like `WHERE price > 100`?
A) Hash indexes don't support any lookups at all
B) Hashing destroys the notion of order between keys
C) Hash indexes can only store integers
D) Range queries require a composite key

**M6.** What does it mean for a table/index to be "clustered"?
A) The index has more than one column
B) The table's physical row order matches the index's key order
C) The index stores duplicate keys
D) The table uses a hash index instead of a B+Tree

## Hard

**H1.** A B+Tree index exists on composite key `(A, B)`. A query filters only on `B = 5` (no condition on A). What access pattern results?
A) A direct root-to-leaf traversal, same cost as filtering on A
B) A full lookup, since B is part of the key
C) A scan across all leaves (a skip scan), since there's no usable leading prefix
D) The query cannot be answered by this index under any circumstances

**H2.** In a classic B-tree (not a B+Tree), what must happen when a key is deleted?
A) Nothing — deletion is identical to a B+Tree
B) The key must be fully removed everywhere it appears, since it may be stored as a value anywhere in the tree
C) Only the leaf copy is removed; inner copies are left as guideposts
D) The entire tree must be rebuilt from scratch

**H3.** A delete causes a leaf to fall below half full, and its immediate sibling has only exactly the minimum number of keys. What must happen?
A) Steal a key from the sibling anyway
B) Merge the node with its sibling, and remove the now-unneeded parent discriminator
C) Leave the node under full indefinitely
D) Split the node instead

**H4.** Why does the lecture say appending a hidden record ID to a key is the correct way to handle duplicate keys, rather than chaining extra overflow pages under one key?
A) Overflow pages are illegal in B+Trees
B) The overflow-page approach collapses badly when a later insert forces a split that must scan and redistribute the whole overflow chain
C) Record IDs take up less space than any key
D) Duplicate keys are actually impossible in a correctly designed B+Tree

**H5.** Pointer swizzling replaces a page-number pointer with an actual in-memory pointer. What guarantee from the B+Tree's own structure makes this safe?
A) B+Trees never evict pages
B) A parent node is never safely evictable while one of its children is still pinned/resident, so the ordering of eviction is predictable
C) Swizzled pointers are automatically updated by the OS
D) Leaf nodes cannot be swizzled, only inner nodes

**H6.** Why do real systems often relax the "rebalance the instant you fall below half full" rule (e.g., Postgres's "nbtree")?
A) It is required by the SQL standard
B) Strict rebalancing risks thrashing — merging now only to split again on the very next insert — so delaying costs less I/O overall
C) Relaxed balancing is only used for hash indexes
D) It has no effect on performance either way

## Very Hard

**VH1.** A system stores leaf values as the primary key (not a record ID) in its secondary indexes, as InnoDB does. A table switches its primary key from an auto-increment integer to a 36-character UUID. What direct, compounding consequence follows for every secondary index on that table, and why?
A) None — primary key choice doesn't affect secondary indexes
B) Every secondary index's leaf entries grow larger, since each one now carries the full UUID instead of a small integer, increasing total index size and lookup-path I/O
C) Secondary indexes become hash-based automatically
D) The clustered index is deleted and rebuilt as a UUID-free structure

**VH2.** A composite index is `(created_at, tenant_id)`, but the application's dominant query pattern filters on `tenant_id = X` alone. Using §7's prefix/skip-scan logic, what's the cost consequence of this column ordering choice, and what would fix it?
A) No consequence — SQL is declarative so column order in the index never matters
B) The query can only be served via a full-leaf skip scan since tenant_id isn't a leading prefix; reordering the index to `(tenant_id, created_at)` would make it a prefix lookup instead
C) The query becomes impossible to answer with any index
D) The fix is to add a second, identical index with the same column order

**VH3.** Combine two ideas from the lecture: (a) a classic B-tree can terminate a lookup early if it finds the key in an inner node, and (b) B+Trees always descend fully to a leaf. Under heavy concurrent access (the topic flagged for next lecture), why would (a)'s apparent speed advantage actually become a liability rather than a benefit?
A) It wouldn't — classic B-trees are strictly better under concurrency too
B) Allowing reads/writes to terminate or modify at arbitrary tree depths means more of the tree's internal structure must be latched unpredictably, unlike B+Trees where only leaf-level content ever changes meaning and inner nodes stay comparatively stable
C) B-trees cannot be traversed concurrently under any implementation
D) Concurrency only affects leaf nodes, so the distinction is irrelevant

**VH4.** A write-optimized "B-epsilon"/fractal tree buffers a `delete key=10` entry in a root-level mod log without propagating it downward immediately. A concurrent range scan reaches the leaf level and finds `10` still physically present there. What must the scan logic do to return correct results, and why does this make the design harder to implement than a plain B+Tree scan?
A) Nothing — the leaf-level value is always authoritative
B) The scan must reconcile against buffered mod-log entries at every level above the leaf it's scanning, since a higher, unpropagated log entry can override what's physically still present at the leaf
C) Mod logs are only used for inserts, never deletes, so this situation cannot occur
D) The tree automatically propagates all mod-log entries before any scan begins, so no extra logic is needed

**VH5.** A table is clustered (physically sorted) by index I1, but a query uses a different, non-clustering index I2 to retrieve a range of rows. Naively following I2's record IDs one at a time risks what specific inefficiency, and what two-step fix does the lecture describe?
A) No inefficiency — record IDs always resolve in O(1) regardless of order
B) Repeated, out-of-order re-fetching of the same physical table page; the fix is to first collect all needed page IDs from the index scan, sort them, then fetch pages in that sorted order
C) The fix is to rebuild I1 to match I2 before every query
D) The inefficiency only occurs if I2 is a hash index
