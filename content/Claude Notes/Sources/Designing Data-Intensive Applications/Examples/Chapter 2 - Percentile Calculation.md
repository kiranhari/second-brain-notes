---
title: "Chapter 2 - Percentile Calculation (worked example)"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 2
tags: [book-notes, worked-example, ddia]
status: done
---

# Chapter 2 - Percentile Calculation

A small, runnable demo of the chapter's core claim: the mean response time hides the tail that percentiles reveal. Built for you specifically, not reproduced from the book (the book describes the concept and shows Figure 2-5, but does not include runnable code for this).

```python
import statistics

# Simulated response times (ms) for 20 requests: mostly fast, a few slow outliers,
# modeling the shape of Figure 2-5 (most bars short, a handful much taller).
response_times_ms = [
    45, 48, 50, 52, 47, 49, 53, 51, 46, 50,
    48, 52, 49, 51, 47, 600, 50, 48, 1200, 49,
]

mean = statistics.mean(response_times_ms)
sorted_times = sorted(response_times_ms)

def percentile(data, p):
    """Nearest-rank method: simplest correct percentile, not an approximation
    algorithm like the HdrHistogram/t-digest libraries the chapter names for
    production use at scale."""
    k = max(0, min(len(data) - 1, round(p / 100 * (len(data) - 1))))
    return data[k]

p50 = percentile(sorted_times, 50)
p95 = percentile(sorted_times, 95)
p99 = percentile(sorted_times, 99)

print(f"Mean:   {mean:.1f} ms")
print(f"p50:    {p50} ms")
print(f"p95:    {p95} ms")
print(f"p99:    {p99} ms")

assert p50 < mean < p99, "mean should sit between the median and the tail, pulled upward by outliers"
```

Actual output (verified by running the script):

```
Mean:   134.2 ms
p50:    50 ms
p95:    600 ms
p99:    1200 ms
```

The point this demonstrates concretely: the **mean (134.2 ms)** looks nearly 3x worse than the **median (50 ms)**, dragged upward by just two slow requests out of twenty, but the mean alone still does not tell you that 5% of requests take over half a second, and 1% take over a full second. A user hitting the p99 case has no idea the mean was ever a middling 134ms. This is the chapter's own point, made numerically instead of just visually: percentiles answer "how many users are actually unhappy," which the mean cannot.

Try it yourself: change `1200` to `50` (removing the one extreme outlier) and rerun. The mean drops a lot; p50 barely moves. That asymmetry is exactly why the book calls the mean a poor proxy for "typical" experience.
