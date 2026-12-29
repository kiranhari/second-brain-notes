---
title: "Lecture 13 — TrueTime Commit-Wait Worked Example"
tags: [examples, mit-6824, lecture13, truetime, commit-wait]
---

# Lecture 13 — TrueTime Commit-Wait Worked Example

> [!note] What this is
> A concrete numeric walkthrough of Spanner's **start rule** and **commit-wait rule** (see [[Lecture 13 - Spanner]], sections 11–13), using an explicit epsilon (clock uncertainty) value instead of the lecture's abstract 1/10/11/20-style placeholders. This is built to make the mechanism's timing completely tangible — exactly how long a read-write transaction has to wait, and exactly why a later read-only transaction is guaranteed to see its write.

## Setup

Assume TrueTime's uncertainty bound is a constant **ε = 7 milliseconds** — i.e., every call to `TT.now()` returns an interval `[earliest, latest]` where `latest - earliest = 7ms`. (In real Spanner, ε varies over time and across machines depending on time-since-last-sync and network conditions; the paper reports typical values in the single-digit-milliseconds range. We hold it constant here purely to make the arithmetic easy to follow.)

All times below are given in milliseconds on an arbitrary clock, starting at t = 0.

## Step 1 — Read-write transaction T1 reaches commit

T1 has finished its reads and writes and its coordinator is ready to decide to commit. It calls `TT.now()` to choose its commit timestamp, per the **start rule**.

Suppose the true (unknowable, Platonic) time at this instant is **100.0ms**. Because of clock uncertainty, `TT.now()` doesn't return 100.0 — it returns a bound that is guaranteed to contain it:

```
TT.now() = [earliest = 97.0, latest = 104.0]     (width = ε = 7ms)
```

**Start rule:** T1 must choose the `latest` half as its timestamp.

```
T1.timestamp = 104.0
```

Notice this is already 4ms *ahead* of the true time (100.0) — the start rule deliberately overshoots, because `latest` is defined to be a value the true time is guaranteed not to exceed.

## Step 2 — T1's commit-wait period

T1 cannot commit yet. The **commit-wait rule** says it must keep calling `TT.now()` in a loop until the `earliest` half of the *current* call exceeds its own chosen timestamp (104.0).

True time is advancing in the background. Let's say T1 polls `TT.now()` every couple of milliseconds:

| True time (ms) | `TT.now()` returns | `earliest` > 104.0 ? |
|---|---|---|
| 101.0 | [98.0, 105.0] | No (98.0 ≤ 104.0) |
| 103.0 | [100.0, 107.0] | No (100.0 ≤ 104.0) |
| 105.0 | [102.0, 109.0] | No (102.0 ≤ 104.0) |
| 107.0 | [104.0, 111.0] | No (104.0 ≤ 104.0, boundary) |
| **109.0** | **[106.0, 113.0]** | **Yes (106.0 > 104.0)** |

At true time ≈ **109.0ms**, T1's commit-wait loop finally exits. **T1's commit-wait period lasts roughly 9ms** (from true time 100.0, when it chose its timestamp, to true time 109.0, when it's allowed to actually commit) — which not coincidentally is a bit more than `2 × ε` (14ms would be a conservative worst case; the actual wait here is shorter because T1's *own* uncertainty window at the moment of choosing its timestamp already pushed its chosen value ahead of true time, so the system only needs to wait for true time to catch up to that already-inflated value, then for the *next* interval's `earliest` to clear it).

T1 now commits: writes become visible, locks are released, all stamped with timestamp **104.0**.

## Step 3 — Read-only transaction T2 starts afterward

Suppose T2 starts at true time **115.0ms** — safely after T1 finished committing at true time 109.0. T2 calls `TT.now()` to pick its own timestamp, per the start rule (read-only transactions use the `latest` value at *start* time, not after any wait):

```
TT.now() = [earliest = 112.0, latest = 119.0]
T2.timestamp = 119.0   (the latest half, per the start rule)
```

## Step 4 — Why T2 is guaranteed to see T1's write

T2 reads X "as of timestamp 119.0." The multi-version store returns the highest version with a timestamp ≤ 119.0. T1's write is stamped 104.0, and 104.0 < 119.0 — so (assuming the safe-time mechanism confirms the local replica has caught up at least through timestamp 119.0) **T2 sees T1's write**, guaranteed, not by luck.

**Why this holds in general, not just with these numbers:** the chain of inequalities is:

```
T1.timestamp (104.0)
  <  true time when T1's commit-wait exits (≈109.0)      [by construction of commit-wait]
  <  true time when T2 starts (115.0, by assumption T2 starts after T1 finishes)
  <= T2.timestamp (119.0)                                  [start rule always picks >= true time]
```

So **T1.timestamp < T2.timestamp** is forced by the protocol's own rules, regardless of the specific numbers chosen — which is exactly what the multi-version snapshot read needs in order to guarantee T2 sees T1's write.

## What changes if ε doubles (ε = 14ms instead of 7ms)

If Spanner's clock infrastructure degrades (e.g., a GPS receiver outage forces a fallback to a less accurate local oscillator, and the time master correctly widens its reported uncertainty), the same scenario plays out with a longer, but still provably correct, commit-wait:

- T1's `TT.now()` call at true time 100.0 would return something like `[93.0, 107.0]` (width 14ms) → `T1.timestamp = 107.0`.
- Commit-wait now has to wait until some later `TT.now()` call's `earliest` exceeds 107.0 — which, by the same kind of arithmetic, takes roughly **twice as long** as in the ε = 7ms case (commit-wait duration scales directly with ε).
- **Correctness is unaffected** — T2, starting afterward, still gets a timestamp provably greater than T1's, by the identical chain of reasoning above. **Only latency changes.** This is the direct, concrete version of the lecture's and the community-research section's claim that tighter clock accuracy (smaller ε) is purely a performance lever, not a correctness one — correctness holds for *any* fixed, honestly-reported ε, but smaller ε means shorter commit-wait, which means higher read-write transaction throughput.

## Takeaway

The commit-wait rule converts an uncertain clock reading into a provable ordering by **always waiting at least ε (and a little more, due to overshoot from the start rule) past the moment a timestamp was chosen** before letting anything depending on that timestamp become visible. The price is a small, bounded delay per read-write transaction, directly proportional to the clock infrastructure's honest uncertainty bound — never a risk of incorrect ordering, no matter how large or small ε is, as long as it's reported honestly.

## Related
- Main note: [[Lecture 13 - Spanner]]
