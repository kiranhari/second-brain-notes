---
tags: [practice, exercises, answers, cmu-adb, lecture10]
---

# Lecture 10 — Exercises — Answers

Related note: [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]] · Questions: [[Lecture 10 - Exercises]]

### 1. Why every binary ordering of a 4-cycle join risks blowup
The query `A(x,y) ⋈ B(y,z) ⋈ C(z,w) ⋈ D(w,x)` is a 4-cycle: x connects to y (via A), y to z (via B), z to w (via C), and w back to x (via D), closing the loop. Any binary join plan must pick some linear sequence of pairwise joins — e.g., `(A ⋈ B) ⋈ C) ⋈ D`. The problem is that `A ⋈ B` on `y` produces every `(x, y, z)` combination consistent with A and B *before* the D-driven constraint linking `w` back to `x` has had any chance to filter anything out, because D hasn't been touched yet. If the data is at all "cyclic-friendly" (e.g., many x's share the same y, many y's share the same z), this `(x, y, z)` intermediate can be large — potentially approaching the Cartesian product of A and B's matching rows — even though the final 4-way join, once D's constraint is applied, might select only a small fraction of those paths. This holds for *any* linear ordering you pick, because every ordering leaves at least one cycle-closing table unconsulted until some intermediate step, and that intermediate can't benefit from information only the unconsulted table has. A WCOJ avoids this specific risk by comparing all four tables' constraints on each shared attribute (y, z, w, x) together, attribute by attribute, so a candidate is discarded the moment any one of the four tables fails to match it — never fully expanding a partial path that can't survive to be a real output tuple.

### 2. Trie trace for R(a,b,c) with order a,b,c
Tuples (sorted): `(1,5,9)`, `(1,5,10)`, `(1,7,9)`, `(2,5,9)`.

- **Root** → two distinct `a` children: `a=1` and `a=2` (de-duplicated: both `(1,5,9)` and `(1,5,10)` and `(1,7,9)` share `a=1`, so there's exactly one `a=1` node, not three).
  - Under `a=1`: two distinct `b` children: `b=5` and `b=7` (`(1,5,9)` and `(1,5,10)` share `b=5`, so one `b=5` node, not two; `(1,7,9)` gets its own `b=7` node).
    - Under `a=1, b=5`: two distinct `c` leaves: `c=9` and `c=10` (no further de-duplication possible — leaves are the full tuples).
    - Under `a=1, b=7`: one `c` leaf: `c=9`.
  - Under `a=2`: one `b` child: `b=5`.
    - Under `a=2, b=5`: one `c` leaf: `c=9`.

De-duplication happens at every *internal* level where multiple input tuples share the same prefix of attribute values (e.g., the single `a=1` node serving three tuples, the single `b=5` node under `a=1` serving two tuples). It does *not* collapse anything at the leaf level where the full tuples genuinely differ (c=9 vs. c=10 under a=1,b=5 remain two distinct leaves, as they must — these are different output rows).

### 3. Handling a hash collision in Umbra's hash trie
If two genuinely different attribute values hash to the same 64-bit value, the trie's lookup for one value would find a hash-table entry seemingly corresponding to the *other* value. The algorithm cannot simply trust the hash match: it must perform a final **tuple-level equality check** against the actual underlying value (or tuple) the pointer resolves to, only once a hash-level match is found — if the real values differ despite the hash collision, that candidate is a false positive and gets discarded without producing an output tuple. This doesn't undermine the performance benefit because collisions are rare (a good 64-bit hash function spreads values essentially uniformly across a 2^64 space, so the chance of two actual join-key values colliding is vanishingly small for realistic data sizes) — the expensive full-value comparison only runs on the rare collision case, while the overwhelming majority of non-matches are rejected cheaply via the hash comparison alone, which is exactly the "first peek, cheap as possible" design goal described in §7.

### 4. Thought experiment: when binary wins vs. when WCOJ wins
**Binary wins**: a classic star-schema fact/dimension query — `Orders ⋈ Customers ⋈ Products` where `Orders.customer_id` is a foreign key to `Customers.id` (primary key) and `Orders.product_id` is a foreign key to `Products.id` (primary key). Each join step is guaranteed not to expand the row count beyond the fact table's own size (a foreign key can match at most one dimension row), so there's no blowup risk at all — the binary join's per-row hash-probe cost is cheap and there's nothing for a WCOJ's extra bookkeeping (trie construction, attribute-order coordination) to save you from.

**WCOJ wins**: a social-network "mutual friends" / triangle-finding query on a single `Follows(follower_id, followee_id)` edge table, self-joined three ways: `F1.followee = F2.follower AND F2.followee = F3.follower AND F3.followee = F1.follower`. This is exactly the cyclic self-join case the lecture names explicitly (§11) as blow-up-prone — a densely-connected social graph has many users with large follower/followee sets, so a binary join plan's first pairwise step (e.g., `F1 ⋈ F2`) materializes every 2-hop path in the graph, vastly outnumbering actual triangles, exactly as the worked example in this note's `Examples/Lecture10-generic_join_triangle.py` demonstrates numerically.

### 5. Factorization-unaware SUM aggregate
Suppose a join produces a factorized intermediate representing a single distinct tuple `(product_id=42, amount=100)` with a counter value of `5` (meaning this combination would have appeared 5 times had the join been fully materialized). A factorization-*aware* `SUM(amount)` would correctly compute `100 × 5 = 500` for this group. A factorization-*unaware* `SUM` that ignores the counter column and treats the factorized representation as if it were a single ordinary row would instead compute just `100` — undercounting by a factor of 5, silently producing a wrong answer with no error raised. This is exactly why §12 stresses that factorization "can't be bolted on as an invisible internal detail" — every operator downstream of a factorized intermediate (aggregates, further joins, projections) must explicitly know to read and respect the counter column, or correctness silently breaks.

### 6. Singleton optimization vs. lazy expansion — synthesis
Both avoid unnecessary trie *work*, but at different moments and for different reasons:
- **Singleton (§9)** is a **structural/shape** optimization: it avoids allocating and traversing a full intermediate hash-table *node* for a trie level that, once built, turns out to have exactly one entry — regardless of whether that level was built eagerly or lazily. It's about the *representation* of a one-entry level being wasteful (a whole hash-table bucket structure for a single child is overkill; a direct fast-path pointer suffices).
- **Lazy expansion (§10)** is a **timing** optimization: it avoids building *any* intermediate level at all — one-entry or many-entry — until a traversal actually needs to go there. It's about *when* work happens, not how much structure a given level needs once it exists.
A trie implementation could have one without the other: you could lazily expand levels on demand but still always build a full hash-table node once you do expand (no singleton shortcut) — you'd avoid wasted *premature* work but still pay full structural cost for one-entry levels once touched. Conversely, you could eagerly pre-build the entire trie up front but still apply the singleton shortcut to any one-entry level you encounter while building it — you'd avoid structural waste but not timing waste. Umbra's design (per the lecture) combines both: lazy about *when*, and singleton-shortcut-aware about *what shape* to build once it does.
