---
title: "Chapter 4 Quiz"
tags: [book-notes, quiz, system-design]
---

# Chapter 4 quiz

Multiple choice, no answers here — see [[Chapter 4 - Quiz - Answers]].

## Medium

1. Why does the book say client-side rate limiting is unreliable?
   - A. Clients are always too slow to enforce limits
   - B. Client requests can be forged, and you may not control the client's implementation
   - C. Clients cannot send HTTP requests at all
   - D. Rate limiting is illegal to implement on clients

2. What HTTP status code does the book use to indicate a rate-limited request?
   - A. 200
   - B. 301
   - C. 404
   - D. 429

3. What two parameters does the token bucket algorithm take?
   - A. Bucket size and refill rate
   - B. Window size and threshold only
   - C. Only a threshold, no other parameter
   - D. Outflow rate only

4. Which company's rate-limiting component does the book cite as an open-source example with YAML-style rules?
   - A. Google
   - B. Lyft
   - C. Netflix
   - D. Microsoft

5. What does Redis's EXPIRE command do, in this chapter's design?
   - A. Deletes all data in the database immediately
   - B. Sets a timeout after which a counter automatically deletes
   - C. Increments a counter by 1
   - D. Encrypts the stored counter

## Hard

6. What is the core weakness of the fixed window counter algorithm, per the book?
   - A. It uses too much memory
   - B. Traffic spikes at window boundaries can let through up to twice the allowed quota
   - C. It cannot be implemented with Redis
   - D. It requires locks to function at all

7. Why does the book recommend atomic operations (Lua scripts, Redis sorted sets) over simple locks for handling race conditions?
   - A. Locks are impossible to implement in Redis
   - B. Locks would slow the system down meaningfully, which conflicts with the low-latency requirement
   - C. Atomic operations are required by law for rate limiters
   - D. Locks only work on a single server, never in Redis

8. What does the book recommend instead of sticky sessions for synchronizing rate limiter state across multiple instances?
   - A. A centralized data store (Redis) shared by every instance
   - B. Disabling rate limiting across multiple instances entirely
   - C. Having each instance independently guess the global count
   - D. Requiring users to always connect from the same IP address

9. Per the book, which algorithm does Cloudflare's own measurement show has a very low (0.003%) real-world error rate at scale?
   - A. Fixed window counter
   - B. Sliding window log
   - C. Sliding window counter
   - D. Leaking bucket

10. What is the chapter's stated purpose of the X-Ratelimit-Retry-After header?
    - A. It tells the client how many total requests the server has ever received
    - B. It tells the client how many seconds to wait before retrying without being throttled
    - C. It authenticates the client's identity
    - D. It is only used for internal server logging, never sent to clients

## Very Hard

11. A system needs to support variable request "cost," where a bulk export is more expensive than a status check. Per the community research in this chapter note, which algorithm naturally supports this, and how?
    - A. Fixed window counter, by using a separate window per cost tier
    - B. Token bucket, by having a request consume a different number of tokens depending on its cost
    - C. Sliding window log, since it stores exact timestamps per request
    - D. None of the algorithms in this chapter can represent variable request cost

12. A rate limiter must choose between strong consistency across nodes (with added latency) and eventual consistency (faster, but briefly inconsistent). Per this chapter's first-principles reasoning, why does the book favor eventual consistency here specifically?
    - A. Because strong consistency is technically impossible in Redis
    - B. Because the chapter's own non-negotiable requirements (low latency and distributed correctness) together rule out locking-based strong consistency, leaving atomic, eventually-consistent mechanisms as the only option satisfying both
    - C. Because eventual consistency guarantees perfectly accurate rate limiting
    - D. Because the book considers rate limiting unimportant enough to ignore consistency entirely

13. Why does this chapter note frame all five algorithms as answering the same underlying question, rather than as five unrelated techniques?
    - A. Because they are actually identical in implementation
    - B. Because each one represents a different tradeoff between memory spent and the accuracy of knowing exactly how many requests happened in exactly the right time window
    - C. Because the book presents them in a list with no real differences
    - D. Because only memory usage distinguishes them; accuracy is identical across all five

14. A system switches from sticky sessions to a centralized Redis store for rate limiter state. Per this chapter note's connection to Chapter 1, what underlying tradeoff is this the same instance of?
    - A. CDN caching versus origin fetching
    - B. The same stateless-versus-stateful tradeoff Chapter 1 introduces for web servers and session data, just applied to a rate-limiting counter instead of a user session
    - C. Vertical versus horizontal database scaling
    - D. Master versus slave database replication

15. Clock drift across distributed nodes is flagged in the community research as a sharper real-world problem for one specific algorithm. Which one, and why?
    - A. Fixed window counter, because window boundaries are defined by wall-clock time
    - B. Token bucket, because refill timing depends on elapsed time since the last refill, and clock skew across nodes can distort the effective rate
    - C. Sliding window log, because it never references time at all
    - D. Leaking bucket, because its queue size is measured in bytes, not time
