---
title: "Chapter 9 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 9 — Exercises

No answers here — see [[Chapter 9 - Exercises - Answers]].

1. Explain why a failure detector that uses a very short timeout is more "efficient" but less "accurate," and vice versa for a very long timeout, tracing both back to the ambiguity of silence from Chapter 8.

2. Walk through a scenario where SWIM's outsourced heartbeats correctly avoid a false positive that a plain direct-ping detector would have produced.

3. A phi-accrual failure detector has observed heartbeats arriving reliably every ~1 second for the last hour. Explain qualitatively (no formulas needed) why a heartbeat arriving at 1.1 seconds produces a low suspicion score, while one arriving at 10 seconds produces a high one.

4. Explain why gossip-style failure detection can correctly avoid falsely marking a process dead when only the direct link between two specific processes has failed.

5. Walk through the FUSE algorithm for a 3-process group (P1, P2, P3) where P2 crashes, explaining exactly how the failure propagates to P1 and P3.

6. Explain why Chandra and Toueg's result (consensus is solvable even with a failure detector that makes infinitely many mistakes) does not contradict the chapter's claim that no failure detector can be perfectly accurate.
