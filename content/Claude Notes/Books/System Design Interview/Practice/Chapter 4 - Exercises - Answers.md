---
title: "Chapter 4 Exercises — Answers"
tags: [book-notes, exercises, answers, system-design]
---

# Chapter 4 exercises — answers

Questions: [[Chapter 4 - Exercises]].

## 1. Bursty photo uploads

Token bucket fits best. The chapter names "allows a burst of traffic for short periods, a request can go through as long as there are tokens left" as a direct pro of token bucket, which matches exactly the described scenario: a user who has been offline accumulates the right to burst (tokens refilled at the 2-per-minute rate during their offline period, up to the bucket's capacity), then can spend that saved-up allowance all at once on reconnecting. Sliding window counter would smooth out bursts rather than permit them, and fixed window counter and leaking bucket would either allow a different edge-case burst pattern or actively reject the legitimate burst, since leaking bucket specifically enforces a strictly fixed outflow rate incompatible with bursting.

## 2. Fixed window counter, 100 requests per hour, edge example

Following the book's own 5-per-minute pattern scaled to 100-per-hour: assume 100 requests arrive between 2:00:00 and 3:00:00 (fully within quota), and another 100 requests arrive between 3:00:00 and 4:00:00 (also fully within quota). Looking instead at the 1-hour window from 2:30:00 to 3:30:00, which straddles the boundary, up to 100 requests from the tail of the first window (say, all 100 arriving between 2:30:00 and 3:00:00) plus up to 100 from the head of the second window (all 100 arriving between 3:00:00 and 3:30:00) could both fall inside this single real 1-hour span, letting 200 requests through in one actual hour, double the allowed rate, exactly the same structural flaw the book's own 5-per-minute example demonstrates, just at a different scale.

## 3. Race condition trace starting at counter value 7

Two requests arrive concurrently. Request A reads the counter: value is 7. Request B reads the counter before A has written back: value is also 7 (since A has not yet updated it). Both A and B independently compute "7 + 1 = 8" as the new value they intend to write. Both write 8 back to Redis. The final stored value is 8. But two separate requests were actually processed, so the correct final value should have been 9 (7, then +1 for request A, then +1 again for request B). This is exactly the book's own trace pattern (starting at 3, ending incorrectly at 4 instead of correctly at 5), reproduced with a different starting number: the mechanism, two reads before either write completes, is identical regardless of the specific starting value.

## 4. Three unsynchronized regional rate limiters

A single user's requests get routed, over time, to different regional rate limiter instances (for example due to geoDNS routing them to whichever region is currently nearest, or due to normal load-balancing). Since each region's Redis cache holds its own local count with no synchronization to the other regions, each region only ever sees a fraction of that user's total request volume, specifically only the requests that happened to land in that particular region. The user could, in principle, send up to 3 times the intended global limit (their allowed quota independently in each of the 3 regions) without any single region's local counter ever exceeding its own local threshold, since no component in this design has visibility into the user's true, combined, cross-region total. This is precisely the failure mode the book's own synchronization section warns against, and precisely why it recommends a single centralized data store that every instance shares, rather thanindependent, unsynchronized local stores.

## 5. Hard versus soft rate limiting

Hard rate limiting never allows the configured threshold to be exceeded under any circumstance; every request past the limit is rejected, with no exceptions. Soft rate limiting tolerates a brief overage past the threshold, for a limited time or limited amount, before actually rejecting requests. You would reach for soft limiting specifically when occasionally allowing a small overage causes less harm than the cost of a false rejection, for example a legitimate user who is one request over their limit due to a UI double-click; a brief grace window avoids frustrating them for a borderline, low-risk case, while hard limiting is the right choice when the limit itself exists for a hard business or security reason (for example, protecting a metered, pay-per-call third-party API where every single overage directly costs real money).

## 6. Flash sale, 50x spike, sliding window log

The book's own monitoring guidance says to track whether the rate limiting algorithm remains effective; a sudden, sustained spike like a 50x flash sale surge is exactly the scenario it names as revealing an algorithm becoming ineffective under a sudden increase in traffic. The signal that would reveal the problem: a sharp, sudden jump in the volume of legitimate-looking requests being rejected, or in memory consumption of the rate limiter itself (since sliding window log's memory cost scales directly with request volume, a 50x spike in traffic means roughly a 50x spike in stored timestamps, a real operational risk the chapter flags as sliding window log's core weakness). The book's specific recommended fix: swap to token bucket for this kind of burst-heavy scenario, since it explicitly names token bucket as "a good fit" for absorbing burst traffic like a flash sale, rather than continuing to run an algorithm whose memory cost scales badly with exactly this kind of spike.
