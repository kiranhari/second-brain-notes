---
tags: ["algorithms", "practice", "first-principles"]
---

# Chapter 1.5 — First-Principles Assignments

1. **Restate the claim.** Restate "weighted quick-union is O(log N)" in terms of the actual mechanism that produces that bound (not just citing the result) — i.e., explain what specific design choice, and what inductive fact about tree sizes, together produce the log N guarantee.

2. **Name the assumption.** The union-find API and all three implementations assume sites are already identified by integers 0 to N-1, with N known in advance. Name the real-world situation this assumption would fail to cover, and describe (at a high level, no code needed) what additional data structure you would need to bridge the gap.

3. **Ground truths.** Starting only from "a tree/forest can represent equivalence classes via parent pointers" and "find() cost is proportional to the depth of the queried node," rebuild from scratch why quick-union alone offers no guarantee against a worst-case linear-depth tree, and why the weighted-attachment rule specifically closes that gap.

4. **Rebuild the idea.** Without looking at the chapter note, rebuild Proposition H's inductive proof: state the inductive hypothesis, the base case, and the inductive step (what happens to tree height when a size-i tree is attached under a size-j tree with i ≤ j), and show algebraically why `1 + lg i ≤ lg(i+j)` when `i ≤ j`.

5. **Find the boundary.** Path compression plus weighted union gives amortized cost bounded by the inverse Ackermann function — not truly constant. Describe a scenario (even a purely hypothetical one) where this "not quite constant" gap would actually matter in practice, versus a scenario where it clearly wouldn't.
