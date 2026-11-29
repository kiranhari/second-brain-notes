---
title: "Chapter 12 Exercises"
tags: [book-notes, exercises, system-design]
---

# Chapter 12 exercises

Applied, open-ended questions. No answers here, see [[Chapter 12 - Exercises - Answers]].

1. User A sends a message to User B. Trace every component the message touches, in order, assuming User B is online but on a different chat server than User A.

2. Now trace the same scenario, but User B is offline. What changes, and what happens when User B eventually comes back online?

3. A user has the app open on both a phone and a laptop simultaneously. Explain, using this chapter's own multi-device sync design, how both devices end up showing the exact same set of messages without the devices ever communicating with each other directly.

4. A junior engineer proposes using a single global snowflake ID (Chapter 7's design) for every chat message, arguing "it's more robust." Using this chapter's own first-principles reasoning, explain what that engineer is overlooking, and why the local, per-conversation ID is the better-scoped choice.

5. A product manager asks why the online/offline indicator does not simply update the instant a connection drops. Explain, using this chapter's own reasoning, why that naive approach fails, and what mechanism replaces it.

6. A chat group grows from 50 to 200,000 members over a year. Identify the two specific places in this chapter's design that this growth breaks, and explain, for each, exactly why it breaks at scale.
