---
title: "Chapter 7 Exercises"
tags: [book-notes, exercises, system-design]
---

# Chapter 7 exercises

Applied, open-ended questions. No answers here, see [[Chapter 7 - Exercises - Answers]].

1. A startup needs unique IDs but only ever runs a single, small database server, with no plans to grow past a few hundred requests per second. Which of the four approaches fits best, and why would reaching for snowflake be overkill here?

2. Two machines in the same datacenter are each assigned machine ID 7 by mistake, due to a deployment bug. Walk through exactly how this produces real ID collisions, using the bit layout.

3. A system's clock jumps backward by 50 milliseconds due to an NTP correction. Using the chapter's own bit layout, explain precisely how this could produce a duplicate ID, step by step.

4. Explain why a 128-bit UUID is "safe" against collisions through sheer randomness, while a 64-bit snowflake ID is "safe" against collisions through structure, and why these are fundamentally different kinds of guarantees.

5. A company wants IDs that are both compact (64 bits) and need zero startup coordination (no machine ID to assign). Is this possible with the four approaches in this chapter? Justify your answer, and name what a company would have to give up to get both properties.

6. Redesign the bit allocation (currently 1/41/5/5/12) for a system that will only ever run on a maximum of 4 machines total, never more, but needs to support bursts of up to 50,000 IDs per second per machine. Justify your new bit allocation.
