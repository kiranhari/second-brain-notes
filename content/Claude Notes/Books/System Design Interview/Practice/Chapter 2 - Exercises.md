---
title: "Chapter 2 Exercises"
tags: [book-notes, exercises, system-design]
---

# Chapter 2 exercises

Applied, open-ended questions. No answers here, see [[Chapter 2 - Exercises - Answers]].

1. An interviewer asks you to estimate the daily storage needed for a photo-sharing app with 20 million DAU, where each user uploads 1 photo per day averaging 2 MB. Walk through the five-step estimation template from this chapter and produce a number, showing your rounding choices explicitly.

2. A candidate spends 8 minutes of a 45-minute interview computing an extremely precise QPS figure (using a calculator app on their phone) instead of rounding. Using this chapter's own framing, explain what signal this sends to the interviewer, independent of whether the final number was correct.

3. You estimate a system needs 500 GB of storage, but you are not sure if your assumption about average item size (did you mean 5 KB or 5 MB per item?) was labeled correctly. Explain, using this chapter's own reasoning, why this ambiguity is a bigger risk than being off by 20% on the actual math.

4. A system's availability improves from 99.9% to 99.99%. Using the book's own availability table, state the actual downtime-per-year difference this represents, and explain in your own words why the jump from three nines to four nines is harder to engineer than the raw downtime numbers might suggest.

5. The book's latency numbers table is from 2010. Pick two entries from that table and explain, using modern hardware knowledge (SSD, NVMe, faster networks), whether you would expect the entry's relative ranking (not its exact nanosecond value) to have changed since then.
