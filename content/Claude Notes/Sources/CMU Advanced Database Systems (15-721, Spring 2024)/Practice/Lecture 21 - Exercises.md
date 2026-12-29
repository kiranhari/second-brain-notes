---
tags: [practice, exercises, cmu-adb, lec21]
---

# Lecture 21 — Exercises

Companion note: [[Lecture 21 - Yellowbrick Data Warehouse System]]. Answers: [[Lecture 21 - Exercises - Answers]].

1. Pavlo argues the Yellowbrick paper's own "shared-nothing" self-description is likely incorrect for the cloud version. Explain, in your own words, the specific architectural evidence (cache behavior, data-at-rest location) he uses to make that argument, and describe what the system would have to do differently for the "shared-nothing" label to actually be accurate.

2. Yellowbrick's compiler service splits a query plan into fragments specifically to work around a constraint in LLVM. Explain what that constraint is, why simply running separate compiler processes in parallel wouldn't make the constraint disappear, and how "dynamic linking" solves the problem of stitching the separately-compiled fragments back into one executable plan.

3. Design a short argument for *when* Rendezvous hashing is the better choice over consistent hashing for a new distributed storage system you're architecting, and a short argument for when the reverse is true. Use the lecture's own criteria (lookup cost, implementation complexity, topology volatility) explicitly in your answer.

4. Trace through what happens, step by step, when a query touches a 2MB chunk that is NOT already in a worker's local cache, from the moment the worker realizes it needs the data to the moment the data chunk is available for processing in L3 cache. Name every custom (non-default-OS) component involved along the way.

5. Pavlo says the custom network protocol's measured ~20% improvement over TCP is "not mind-blowingly" large, yet still worth building. Construct the strongest argument you can for why a 20% improvement would still justify the engineering investment for a company like Yellowbrick, and the strongest argument for why it might not have been worth it — using details from the lecture (team size, when it was built, what else competes for engineering time).

6. The lecture closes by saying none of the low-level OS-avoidance engineering matters if the query optimizer picks a bad plan. Yet Yellowbrick is also described as mostly relying on the stock Postgres optimizer plus ad hoc, per-customer hardcoded rules rather than building a more sophisticated optimizer. Is this internally consistent with the closing thesis, or does it create tension? Explain your reasoning.
