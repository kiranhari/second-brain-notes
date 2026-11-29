---
title: "Chapter 6 - Quorum Overlap Checker (worked example)"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 6
tags: [book-notes, worked-example, ddia]
status: done
---

# Chapter 6 - Quorum Overlap Checker

A small, runnable implementation of the chapter's `w + r > n` quorum-overlap condition for leaderless replication. Built for you specifically, the book states the inequality and walks through examples in prose (Figure 6-13), but includes no runnable code.

```python
def quorum_overlap_guaranteed(n, w, r):
    """True if every read is guaranteed to overlap with every write's confirming set."""
    return w + r > n

tests = [
    (3, 2, 2, True),   # the book's own n=3, w=2, r=2 example (Figure 6-12/6-13)
    (3, 1, 1, False),  # too weak: w + r = 2, not > 3
    (5, 3, 3, True),   # the book's own n=5, w=3, r=3 example (tolerates 2 unavailable nodes)
    (5, 2, 2, False),  # too weak: w + r = 4, not > 5
    (3, 3, 1, True),   # w = n, r = 1: read-heavy workload the book names as a valid choice
]

for n, w, r, expected in tests:
    result = quorum_overlap_guaranteed(n, w, r)
    print(f"n={n} w={w} r={r} -> overlap_guaranteed={result}")
    assert result == expected
```

Verified output (ran this exact script):

```
n=3 w=2 r=2 -> overlap_guaranteed=True
n=3 w=1 r=1 -> overlap_guaranteed=False
n=5 w=3 r=3 -> overlap_guaranteed=True
n=5 w=2 r=2 -> overlap_guaranteed=False
n=3 w=3 r=1 -> overlap_guaranteed=True
```

This directly confirms the chapter's own worked examples: `n=3, w=2, r=2` and `n=5, w=3, r=3` (its two named configurations, Figures 6-12 and 6-13) both satisfy the overlap guarantee, while weaker choices like `w=1, r=1` on the same `n=3` do not, exactly the trade-off the chapter describes between guaranteed freshness and lower latency/higher availability.

Try it yourself: the chapter also mentions `w = n, r = 1` as a valid choice for read-heavy workloads. Confirm it still satisfies the inequality (it does, since `n + 1 > n` always), then check what happens to availability if you simulate one node being down, that single node outage now blocks every write, exactly the downside the book names for this configuration.
