---
title: "Lecture 4 - Exercises"
tags: [practice, exercises, mit-6824, lecture4]
---

# Lecture 4 — Exercises

Applied, open-ended questions. No answers here — see [[Lecture 4 - Exercises - Answers]].

1. **Explain how you would** classify each of the following events as fail-stop, a non-fail-stop failure replication can't handle, or "turned into" fail-stop by a lower layer, per the lecture's taxonomy: (a) a disk controller silently returns a corrupted block that fails its checksum, (b) a bug causes the primary's increment logic to add 2 instead of 1, (c) someone trips over the primary's network cable, (d) a cosmic ray flips a bit in the CPU's ALU causing one wrong arithmetic result with no detection.

2. **Trace through** what the backup's VMM must do, step by step, from the moment it stops seeing logging-channel traffic from the primary to the moment it starts accepting new client connections, using only the mechanisms this lecture describes (no inventing new ones).

3. **Design/trace through** a modification to the toy counter-service scenario (section 16/18 of the note) where the *backup* crashes instead of the primary, while the primary is in the middle of waiting for an output-rule acknowledgment. What should the primary do, and why does this case matter less than the primary crashing?

4. **What would happen if** VMware FT's non-determinism catalogue (external inputs, weird instructions, multi-core interleaving) omitted the "get current time-of-day" instruction specifically — i.e., the designers assumed it was safe to let both primary and backup execute it independently? Walk through a concrete sequence of guest-OS behavior that would cause the two replicas to diverge.

5. **Explain how you would** extend the split-brain/test-and-set mechanism to handle a *three*-way replica scenario (primary + two backups), where any pair might lose contact with any other pair. What would need to change about the test-and-set service's semantics, if anything?

6. **Design/trace through** what the output rule requires if a single client request requires the primary to make *two* sequential non-deterministic instruction calls (e.g., get a random number, then get the time of day) before producing its final output. At what point(s) must the primary forward log entries to the backup, and when is output finally allowed to be released?
