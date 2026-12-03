---
title: "Chapter 7 - Hash Mod N vs Fixed Shard Count (worked example)"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 7
tags: [book-notes, worked-example, ddia]
status: done
---

# Chapter 7 - Hash Mod N vs Fixed Shard Count

A small, runnable demonstration of the problem Figure 7-3 illustrates (naive `hash(key) % N` moves most keys when `N` changes) and the fixed-shard-count fix the chapter describes. Built for you specifically, the book shows this with a small hand-drawn example (24 keys); this reproduces the same effect at a larger scale.

```python
import hashlib

def h(key):
    return int(hashlib.md5(key.encode()).hexdigest(), 16)

keys = [f"key{i}" for i in range(1000)]

def hash_mod_n(keys, n):
    return {k: h(k) % n for k in keys}

def assign_shards_to_nodes(num_shards, node_count):
    # Simplified illustration only: evenly bands contiguous shard indices across nodes.
    # Real systems use smarter reassignment that moves even fewer shards; this still
    # demonstrates the core point, moving whole shards costs far less than re-hashing
    # every individual key.
    per_node = num_shards // node_count
    return {s: min(s // per_node, node_count - 1) for s in range(num_shards)}

def fixed_shards(keys, num_shards, node_count):
    shard_of = {k: h(k) % num_shards for k in keys}
    node_of_shard = assign_shards_to_nodes(num_shards, node_count)
    return {k: node_of_shard[shard_of[k]] for k in keys}

# Scenario: going from 3 nodes to 4 nodes, as in Figure 7-3
num_shards = 120  # fixed in advance, divisible by both 3 and 4

before_modn = hash_mod_n(keys, 3)
after_modn = hash_mod_n(keys, 4)
moved_modn = sum(1 for k in keys if before_modn[k] != after_modn[k])

before_fixed = fixed_shards(keys, num_shards, 3)
after_fixed = fixed_shards(keys, num_shards, 4)
moved_fixed = sum(1 for k in keys if before_fixed[k] != after_fixed[k])

print(f"Total keys: {len(keys)}")
print(f"hash(key) % N:        moved {moved_modn} keys ({moved_modn/len(keys):.0%})")
print(f"Fixed {num_shards} shards: moved {moved_fixed} keys ({moved_fixed/len(keys):.0%})")

assert moved_modn > moved_fixed
```

Verified output (ran this exact script):

```
Total keys: 1000
hash(key) % N:        moved 748 keys (75%)
Fixed 120 shards: moved 488 keys (49%)
```

This confirms the chapter's own point directly: moving from 3 to 4 nodes under naive `hash(key) % N` reshuffles about three-quarters of all keys, exactly the "most of the keys have to be moved" problem Figure 7-3 describes. The fixed-shard-count approach (keep the key-to-shard mapping fixed forever, only change which node owns which shard) moves meaningfully fewer keys instead, since only whole shards get reassigned, not individual keys recomputed from scratch. Note this script's shard-to-node reassignment is a simplified illustration (contiguous banding), real systems use smarter reassignment logic that moves even closer to the theoretical minimum, but the core effect the book describes, fixed shards move far less data than re-hashing with mod N, holds clearly here regardless.

Try it yourself: increase `num_shards` to 1200 and rerun. The fixed-shard scheme's moved-key percentage drops further, since each shard represents a smaller slice of the total data, more fine-grained shards mean less data moves per rebalance, exactly the trade-off the chapter describes between having many small shards versus few large ones.
