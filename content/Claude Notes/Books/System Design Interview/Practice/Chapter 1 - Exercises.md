---
title: "Chapter 1 Exercises"
tags: [book-notes, exercises, system-design]
---

# Chapter 1 exercises

Applied, open-ended questions. No answers here, see [[Chapter 1 - Exercises - Answers]].

1. A startup runs its entire product on one server. Traffic triples overnight after a product launch goes viral. Walk through, in order, which of this chapter's techniques you would apply first, second, and third, and explain why that order and not another.

2. A team adds a cache in front of their database, but users start seeing other users' data for a few seconds after someone updates their profile. Diagnose what is most likely wrong, using this chapter's own cache-consistency discussion.

3. You are asked to add a second data center for a product that currently runs in one region. Before writing any code, what two technical problems does this chapter say you must solve, and what breaks if you only solve one of them?

4. A system shards its user data by `user_id % 8`. After adding two more shards (10 total) using the same modulo approach, the team is surprised that almost all existing data needs to move, not just a small fraction. Explain why, using this chapter's own description of the resharding problem, and name the chapter's one-sentence pointer to the actual fix.

5. Design a decision rule, in your own words, for when a team should still be using sticky sessions and when they should have already moved to a stateless web tier. Ground it in the specific tradeoffs this chapter names, not a vague "statelessness is always better."

6. Trace what happens, step by step, when a request for a new user's profile picture arrives at a system that has a CDN, a cache, a load balancer, and a sharded database all in place (the chapter's final architecture). Name every component the request touches, in order, for a CDN cache miss.
