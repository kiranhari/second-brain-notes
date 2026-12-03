---
title: "Chapter 5 Exercises"
tags: [book-notes, exercises, system-design]
---

# Chapter 5 exercises

Applied, open-ended questions. No answers here, see [[Claude Notes/Books/System Design Interview/Practice/Chapter 5 - Exercises - Answers]].

1. A system has 6 servers on a consistent-hashing ring, no virtual nodes. One server is removed. Describe exactly which keys move and which do not, and explain why using the chapter's own lookup rule.

2. A team implements the ring correctly but notices one server consistently handles about 40% of all traffic while five others split the rest. Diagnose the likely cause and name the chapter's fix.

3. Explain why consistent hashing specifically helps with the celebrity/hotspot problem from Chapter 1, and also explain one way it does NOT fully solve that problem on its own.

4. A system currently uses 100 virtual nodes per server and sees roughly 10% load imbalance. The team wants to cut that imbalance in half. What change does the chapter's own cited research suggest, and what does that change cost?

5. Walk through, step by step, how you would find the exact set of keys affected when a brand-new server joins a ring that already has 5 servers and no virtual nodes.

6. A colleague argues that consistent hashing is strictly better than modulo hashing in every situation, with no tradeoffs at all. Push back on this, using this chapter's own content.
