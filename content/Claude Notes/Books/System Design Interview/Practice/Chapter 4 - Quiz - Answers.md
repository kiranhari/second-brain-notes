---
title: "Chapter 4 Quiz — Answers"
tags: [book-notes, quiz, answers, system-design]
---

# Chapter 4 quiz — answers

Quiz: [[Chapter 4 - Quiz]].

## Medium

1. **B.** The book states directly that client requests can be forged and you may not control the client's implementation. (A) is not the stated reason. (C) is factually false. (D) is not a claim the book makes.

2. **D — 429.** The book's own worked example returns HTTP 429 (too many requests) for throttled requests. (A) is a success code, (B) a redirect, (C) a not-found error, none of which matches "too many requests."

3. **A.** Token bucket's two parameters are bucket size (maximum tokens) and refill rate (tokens per second). (B) describes fixed window counter instead. (C) and (D) each name only one, incomplete parameter.

4. **B — Lyft.** The book cites Lyft's open-sourced rate-limiting component with YAML-style rules as its real-world example. (A), (C), and (D) are not the company named in this specific context.

5. **B.** EXPIRE sets a timeout after which the stored counter automatically deletes. (A) is far too broad and not what EXPIRE does. (C) describes INCR instead. (D) is not EXPIRE's function.

## Hard

6. **B.** The book's own example shows traffic concentrated at a window boundary letting through up to double the allowed quota. (A) is the opposite, fixed window counter is actually memory efficient. (C) is false, Redis is the exact tool used to implement it. (D) is not a stated requirement for this specific algorithm.

7. **B.** The book is explicit that locks "will significantly slow down the system," conflicting directly with the chapter's own low-latency requirement, which is why atomic Redis-native mechanisms are preferred instead. (A) is false. (C) is not a real claim. (D) misstates where locks actually fail; the issue is performance, not scope.

8. **A.** The book recommends a centralized data store (Redis) that every rate-limiter instance reads from and writes to, explicitly rejecting sticky sessions as neither scalable nor flexible. (B), (C), and (D) are not solutions the book proposes.

9. **C — Sliding window counter.** The book cites Cloudflare's own measurement showing only 0.003% of requests wrongly allowed or rate limited at 400 million requests, specifically for the sliding window counter algorithm. (A), (B), and (D) are not the algorithm this specific statistic is attached to.

10. **B.** The header tells the client the number of seconds to wait before retrying without being throttled, sent alongside a 429 response. (A), (C), and (D) all misstate its actual, narrower purpose.

## Very Hard

11. **B.** The community research section describes production systems assigning different token costs per endpoint under token bucket (for example a bulk export costing 10 tokens versus a status check costing 1), letting one bucket represent genuinely unequal load naturally, since each request simply consumes a different number of tokens. (A), (C), and (D) either misassign this capability or deny it exists anywhere in the chapter's covered algorithms.

12. **B.** The chapter note's first-principles section argues this explicitly: low latency and distributed correctness are both non-negotiable requirements stated earlier in the chapter, and since locking-based strong consistency would violate the latency requirement, the solution space narrows specifically to atomic, eventually-consistent mechanisms that satisfy both constraints simultaneously. (A), (C), and (D) each misstate either a technical fact or the book's actual reasoning.

13. **B.** The chapter note explicitly reframes all five algorithms as different answers to one question: how much memory to spend for how much accuracy about exactly which requests happened in exactly which window. (A) is false, their mechanisms genuinely differ. (C) misreads the chapter note's own analysis. (D) is also false; several factors (burst tolerance, outflow stability) distinguish them beyond memory and accuracy alone.

14. **B.** The chapter note draws this connection directly: rejecting sticky sessions for a rate limiter's state is the identical underlying tradeoff as Chapter 1's stateless-web-tier argument against pinning a user's session to one specific server, just applied to a different kind of shared state (a counter instead of session data). (A), (C), and (D) are unrelated tradeoffs from other chapters, not the one this note explicitly connects.

15. **B.** The community research specifically flags token bucket, since its refill timing depends on elapsed time since the last refill, meaning clock skew across distributed nodes can meaningfully distort the effective rate it enforces, a failure mode worth testing explicitly. (A), (C), and (D) either misattribute this specific vulnerability or describe algorithms whose primary weaknesses lie elsewhere (the edge-of-window problem for A, raw memory cost for C, and queue-size tuning for D).
