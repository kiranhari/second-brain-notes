---
title: "Chapter 2 — Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 2 — Exercises

Applied, open-ended questions. Answers: [[Chapter 2 - Exercises - Answers]]

1. Explain why the "Nearby Friends" problem cannot reuse Chapter 1's Proximity Service architecture directly, even though both involve "find things near a location."
2. Walk through the fan-out calculation (location update QPS × average friends × fraction online) for a hypothetical app with 5 million concurrent users, 200 friends/user average, and 15% assumed online+nearby. What is the resulting pushes/sec number?
3. A pub/sub server in the cluster needs to be resized (2 servers added). Trace through what happens to existing subscriptions, step by step, and explain why this is riskier than simply replacing one dead server.
4. Design an alternative to the "subscribe to every friend's channel whether active or not" approach from client initialization. What would you have to build instead, and what new complexity does it introduce?
5. Explain why the chapter treats the Redis pub/sub cluster as "stateful" even though individual pub/sub messages are never persisted anywhere.
6. The chapter proposes Erlang as an alternative architecture. Explain, in your own words, what specific property of Erlang processes makes this alternative plausible for 10 million concurrent users, and why that property doesn't exist for ordinary OS threads/processes.
