---
title: "Chapter 3.4 — Exercises — Answers"
tags: [book-notes, algorithms, exercises, answers]
---

# Chapter 3.4 — Exercises — Answers
Questions: [[Chapter 3.4 - Exercises]]

1. The contract requires `a.equals(b)` to imply `a.hashCode() == b.hashCode()`. If you override only `equals()`, two "equal" objects could get different hash codes (from the default, address-based `hashCode()`), causing a hash table to put them in different buckets — `get()` would then fail to find a key that `equals()` says is present. If you override only `hashCode()`, `equals()` might still use reference equality, breaking the ability to find logically-equal-but-distinct-object keys at all. Both must change together to keep the contract intact.
2. Setting a deleted slot to `null` can prematurely terminate the probe sequence for a *different* key that was inserted later into the same cluster (which, remember, continues past occupied slots until hitting a null one). If that key's probe sequence passes through the now-null slot, `get()` for it would incorrectly report a miss, even though the key is still present further along in the cluster. The correct fix is to remove the key, then walk forward re-inserting every subsequent key in the cluster via full `put()` calls.
3. No. At α = 0.9, Proposition M gives average probes for a search hit ≈ ½(1 + 1/(1-0.9)) = ½(1+10) = 5.5, and for a search miss ≈ ½(1 + 1/(0.1)²) = ½(1+100) = 50.5 — both are far worse than the ~1.5/~2.5 probes typical at α=0.5. The book explicitly caps linear probing's operating load factor at 1/2 via resizing specifically to avoid this degraded regime.
4. Average list length is total keys divided by total lists (N/M) by simple arithmetic, regardless of distribution — this is true even in the worst case where all N keys land in one list (average is still N/M, computed as (N+0+0+...+0)/M); what distribution *does* affect is the variance/spread around that average (Proposition K's concentration result), not the average itself.
5. If `M = 2^k`, then `key % M` only depends on the key's lowest `k` bits — all higher-order bits of the key are completely ignored. For keys with structured/non-random high-order bits (like IP addresses, which have historically non-random prefixes), this can produce extremely poor dispersion, since many distinct keys sharing the same low-order bits collide identically. A prime `M` forces the modulus computation to depend on the key's full bit pattern, avoiding this structural blind spot.
