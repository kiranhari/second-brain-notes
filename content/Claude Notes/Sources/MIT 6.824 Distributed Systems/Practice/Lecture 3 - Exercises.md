---
title: "Lecture 3 - Exercises"
tags: [practice, exercises, mit-6824, lecture3]
---

# Lecture 3 — Exercises

Applied, open-ended questions. No answers here — see [[Lecture 3 - Exercises - Answers]].

1. **Trace through** the "deliberately bad" two-server replication design from the start of the lecture (before GFS is even introduced). Client 1 writes Y=10 and client 2 writes Y=20 concurrently to both server A and server B, with no ordering coordination between the servers. Describe a specific message-arrival-order scenario under which a later reader of A and a later reader of B would see different final values, and explain why the "always read from server 1 unless it's down" patch does not fix the underlying problem.

2. **Design/trace through** what the GFS master's two metadata tables (file table, chunk table) would need to contain to serve a read request for byte offset 130,000,000 (130MB) of a file named `"crawl.dat"`. Walk through exactly which table is consulted first, what's computed from the offset, and what the master ultimately returns to the client.

3. **Explain how you would** modify the scenario in `Examples/Lecture3-gfs-master-metadata.md` Scenario B (master reboot) if, instead of just being slow to report in, chunkserver `S7` had permanently lost its disk and would never report holding chunk `H3` again. Walk through what the master can and cannot conclude, and whether `H3` is still safely readable.

4. **What would happen if** GFS's lease duration were set to 6000 seconds (100 minutes) instead of 60 seconds? Trace through the consequence for how long the master would have to wait before safely reassigning a primary it believes has failed, and name one other part of the system's behavior (hinted at in the lecture) that would also be affected by a much longer lease.

5. **Design/trace through** a record-append sequence with three concurrent clients (appending records "P", "Q", "R" respectively) against a chunk with primary + 2 secondaries, where the message carrying "Q" to one secondary is lost on the first attempt. Write out, replica by replica, what each of the three replicas' chunk contents look like after all retries eventually succeed — matching the style of the lecture's own A/B/C example.

6. **Explain how you would** decide, as an application developer building on top of GFS circa 2003, whether your application needs the "GFS should route all reads through the primary" fix the lecture names in Section 7, versus being fine with GFS's default (read from any replica). Give one example application for which the default is fine, and one for which it would not be.
