---
title: "Chapter 10 First-Principles Assignments"
tags: [book-notes, first-principles, system-design]
---

# Chapter 10 first-principles assignments

No answers here — see [[Chapter 10 - First-Principles Assignments - Answers]]. Each assignment follows: restate the claim, name an assumption, identify the ground truths, rebuild the argument, find the boundary.

## Assignment 1: per-channel queues isolate failure

The chapter's implicit claim: giving each notification type its own message queue prevents one channel's failure from affecting the others.

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on (think about what else, besides the queue, might still be shared between channels).
3. What more basic fact about shared versus isolated resources makes this claim true in the cases where it holds?
4. Rebuild the argument in your own words, without using the words "queue" or "channel."
5. Find the boundary: name one resource in this chapter's design that, if still shared across channels despite separate queues, would undermine the isolation this claim promises.

## Assignment 2: exactly-once delivery is unachievable

The chapter's implicit claim: a distributed notification system cannot guarantee exactly-once delivery, only at-least-once plus deduplication.

1. Restate the claim in one sentence.
2. Name the assumption this depends on (think about what specifically makes the "exactly" part impossible to guarantee).
3. What ground truth about crashes, networks, and timing makes this an unavoidable structural limit, not just a current engineering gap?
4. Rebuild the argument in your own words.
5. Find the boundary: is there any system, even outside notifications, where exactly-once delivery genuinely can be guaranteed, and if so, what would have to be true of it?

## Assignment 3: check settings before sending, not after

The chapter's implicit claim: checking a user's opt-in/opt-out settings should happen before a notification enters the send pipeline, not after.

1. Restate the claim in one sentence.
2. Name the assumption this depends on (think about what resources get consumed between "settings checked" and "notification sent").
3. What ground truth about wasted work and resource cost supports checking as early as possible?
4. Rebuild the argument in your own words.
5. Find the boundary: describe a reasonable system design where checking settings slightly later in the pipeline would not actually cost anything meaningful.
