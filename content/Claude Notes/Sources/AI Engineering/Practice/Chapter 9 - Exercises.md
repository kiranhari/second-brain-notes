---
title: "Chapter 9 — Exercises"
tags: [book-notes, ai-engineering, practice]
---

# Chapter 9 — Exercises

Back to [[Chapter 9 - Inference Optimization]].

1. Explain why prefill is compute-bound while decode is memory bandwidth-bound, using the chapter's own description of what each phase does.
2. A service completes 100 requests per minute, but only 40 satisfy its defined SLO (TTFT ≤ 200ms, TPOT ≤ 100ms). What is its goodput? Why is this a more honest metric than raw throughput for user experience purposes?
3. Calculate the MBU for a 13B-parameter model in FP16 achieving 150 tokens/s on a chip with 1.5 TB/s theoretical bandwidth. Show your work using the chapter's formula.
4. Explain why speculative decoding's "free verification" benefit disappears if a system's MFU is already maxed out, using the chapter's own reasoning about idle FLOPs during decode.
5. A team wants to reduce TTFT for long-document chat queries at the cost of somewhat higher TPOT. Using the chapter's discussion of prefill/decode instance ratios, what adjustment should they make?
6. Explain why pipeline parallelism, despite increasing per-request latency, remains common in training but is typically avoided for latency-sensitive inference.
