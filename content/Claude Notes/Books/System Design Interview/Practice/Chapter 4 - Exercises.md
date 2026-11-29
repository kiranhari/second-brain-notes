---
title: "Chapter 4 Exercises"
tags: [book-notes, exercises, system-design]
---

# Chapter 4 exercises

Applied, open-ended questions. No answers here, see [[Chapter 4 - Exercises - Answers]].

1. A mobile app's photo-upload feature needs to tolerate occasional bursts (a user uploading 20 photos at once after being offline), but should average no more than 2 uploads per minute over time. Which of the five algorithms fits this traffic shape best, and why, using this chapter's own pros/cons?

2. A fixed window counter allows 100 requests per hour. Construct a concrete timestamp example, modeled on the book's own 5-requests-per-minute example, showing how a client could get nearly 200 requests through in a span straddling one window boundary.

3. Walk through, step by step, why a naive "read counter, check against limit, write counter + 1" implementation is unsafe with two concurrent requests, using the book's own counter-value trace as a model but with a starting counter value of 7 instead of 3.

4. A company runs rate limiter instances in 3 separate regions, each with its own local Redis cache, not synchronized with the others. Explain, using this chapter's synchronization section, exactly what goes wrong for a single user whose requests get routed to different regions over time.

5. You are asked, in an interview, "what's the difference between hard and soft rate limiting, and when would you use soft?" Write a concise answer grounded in this chapter's own definitions.

6. A flash sale causes traffic to spike 50x for 10 minutes. The system's rate limiter uses sliding window log, calibrated for normal traffic. Explain, using the book's own monitoring guidance, what signal would reveal a problem, and what specific algorithm change the book recommends.
