# Lecture 8 — Quiz — Answers

Related note: [[Lecture 8 - B+Trees]] · Questions: [[Lecture 8 - Quiz]]

## Medium

**M1. Answer: C** — Values exist only in leaf nodes in a B+Tree; inner nodes hold only discriminator keys for routing (§4). (A), (B), (D) all misdescribe where data actually lives.

**M2. Answer: A** — Sibling pointers (the 1981 B-link tree contribution) let a leaf-level scan move sideways without returning to the parent (§3). (B) record IDs are a separate concept; (C), (D) are unrelated.

**M3. Answer: B** — The core balance invariant is that every non-root node stays at least half full; falling below triggers steal/merge (§3, §6). (A), (C), (D) are not the actual rule.

**M4. Answer: C** — On a leaf split, the smallest key of the newly created sibling node is pushed up to the parent as the new discriminator (§5). (A), (B), (D) misstate which key is chosen.

**M5. Answer: B** — Hashing scrambles keys into bucket positions with no preserved order, so there's no way to answer "give me everything greater than X" (§2). (A) is false — point lookups work fine; (C), (D) are unrelated/false.

**M6. Answer: B** — Clustering means physical row storage order matches the index's key order (§8). (A), (C), (D) describe unrelated properties.

## Hard

**H1. Answer: C** — With no leading prefix available, there's "nothing really magical you can do" — every leaf must be scanned, though it can be parallelized (§7, skip scan). (A) and (B) wrongly assume a usable prefix exists; (D) is false, it can be answered, just less efficiently.

**H2. Answer: B** — In a classic B-tree, values can live at any depth, so a deleted key must be fully removed wherever it exists (§4). (A) is false — this is exactly where B-trees and B+Trees differ; (C) describes the B+Tree behavior, not the B-tree's; (D) is an overstatement.

**H3. Answer: B** — If the only sibling is itself at the exact minimum, lending a key would also push it below half-full, so the lecture's protocol requires a merge instead, deleting the now-unnecessary parent discriminator (§6). (A) would create a second underflow; (C) violates the balance invariant; (D) is the wrong direction — splitting is an insert-side operation.

**H4. Answer: B** — The down-the-page overflow-chain approach is explicitly flagged as broken under later splits, which must scan/redistribute the entire chain and can leave overflow on both resulting halves (§9). (A) is false — the record-ID approach is itself a form of controlled key growth, not a ban on overflow; (C), (D) are false/unsupported claims.

**H5. Answer: B** — Because a parent is never safely evictable while a child it points to is still pinned/resident, the tree's own structure guarantees a safe, predictable invalidation order for swizzled pointers (§10). (A), (C), (D) misstate the mechanism.

**H6. Answer: B** — Strict immediate rebalancing risks merge-then-immediately-split thrashing on the next insert; relaxing the threshold (Postgres's "nbtree") avoids this unnecessary I/O at the cost of slightly lower average occupancy (~69-70%) (§10). (A), (C), (D) are false claims the lecture doesn't support.

## Very Hard

**VH1. Answer: B** — Because InnoDB-style secondary indexes store the primary key as their leaf value, a wider primary key (UUID vs. small integer) directly bloats every secondary index's size and lookup-path I/O, not just the primary index's own storage (§3, and the MySQL documentation cited in "What the source doesn't tell you"). (A) is false — this is a direct, compounding cost; (C), (D) are unsupported/false.

**VH2. Answer: B** — Since `tenant_id` isn't the leading column, a query filtering only on it can't use a prefix lookup and must skip-scan every leaf; reordering the index so `tenant_id` leads turns the same query into a cheap prefix lookup (§7). (A) is false — column order absolutely matters for what a single index can serve as a prefix vs. skip scan, even though SQL itself is declarative about predicate order; (C), (D) are not the described fix.

**VH3. Answer: B** — Allowing a read or write to terminate/modify at any depth (as a classic B-tree permits) means latches must potentially be held or acquired unpredictably at every level during concurrent access, whereas a B+Tree's "only leaves hold live data" property keeps inner-node content comparatively stable and predictable to latch (§4's framing, extended toward the next lecture's concurrency topic). (A), (C), (D) are false or overstated.

**VH4. Answer: B** — Because a higher-level mod-log entry (like a buffered delete) can be more recent than what's still physically sitting at the leaf, a correct scan must check buffered entries at every level above the leaf it's traversing, not just trust leaf-level content — this is exactly the extra complexity Pavlo cites as why fractal/B-epsilon trees are hard and therefore rare (§10). (A) and (C) are false; (D) contradicts the whole point of deferred/batched mod-log propagation.

**VH5. Answer: B** — Naively following record IDs from a non-clustering index one at a time can repeatedly jump between the same physical pages out of order; the described fix is to first collect all needed page IDs, sort them, then fetch in sorted order so each page is read exactly once (§8). (A) is false — record ID resolution still requires a real page fetch with real I/O cost; (C) and (D) are not the lecture's described solution.
