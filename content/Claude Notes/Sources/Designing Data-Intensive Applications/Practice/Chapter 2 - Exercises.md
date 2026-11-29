---
title: "Chapter 2 - Exercises"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 2
tags: [book-notes, exercises, ddia]
status: done
---

# Chapter 2 - Exercises

Work through these before checking [[Chapter 2 - Exercises - Answers]]. Chapter note: [[Chapter 2 - Defining Nonfunctional Requirements]].

1. A service has a mean response time of 80 ms and a p99 of 4 seconds. A colleague says "80 ms average, we're fine." Explain what information that conclusion is missing, and describe a concrete user-visible symptom this service likely has that the mean would never reveal.

2. Using the chapter's own definitions, explain whether a single database server running out of disk space is a fault or a failure, and explain how the answer could change depending on the rest of the system's architecture.

3. A checkout service calls four backend services in parallel to build its response (inventory, pricing, shipping, fraud-check), and each individual backend has a p99 of 300 ms. Explain, using tail latency amplification, why the checkout service's own end-to-end p99 is likely to be considerably worse than 300 ms.

4. A startup with 200 total users is debating whether to shard their single PostgreSQL database "to be ready to scale." Using the chapter's own framing of scalability and premature optimization, argue for or against this now.

5. After a production outage, the incident report says "the on-call engineer fat-fingered a config value, action item: add a stricter review checklist." Critique this response using the chapter's own view of human error and blameless postmortems, and suggest what a better investigation would have asked instead.

6. Your personal project's single server has no redundancy anywhere, one disk, one process, one region. Using the chapter's reliability concepts, identify the single points of failure, and explain, honestly, whether addressing them is currently worth it for a project at your actual scale.
