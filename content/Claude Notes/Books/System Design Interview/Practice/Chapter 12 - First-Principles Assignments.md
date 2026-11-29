---
title: "Chapter 12 First-Principles Assignments"
tags: [book-notes, first-principles, system-design]
---

# Chapter 12 first-principles assignments

No answers here — see [[Chapter 12 - First-Principles Assignments - Answers]]. Each assignment follows: restate the claim, name an assumption, identify the ground truths, rebuild the argument, find the boundary.

## Assignment 1: the chat service must be stateful

The chapter's implicit claim: unlike almost every other service in this book, the chat service genuinely needs to be stateful.

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on (think about what a server must hold onto to push a message to a specific client).
3. What ground truths about networking (how a server reaches a specific client) make statelessness impossible here, when it was possible everywhere else in the book?
4. Rebuild the argument in your own words, without using the words "WebSocket," "stateful," or "connection."
5. Find the boundary: is there any part of this chat design that could still be made stateless, even though the core messaging component cannot be?

## Assignment 2: the heartbeat timeout window

The chapter's implicit claim: a 30-second heartbeat timeout correctly distinguishes "really offline" from "briefly disconnected."

1. Restate the claim in one sentence.
2. Name one assumption this depends on (think about how long a typical harmless network blip actually lasts).
3. What ground truth about the tradeoff between detection speed and false positives makes any fixed timeout a compromise, not a perfect answer?
4. Rebuild the argument in your own words: why does a longer timeout reduce false "offline" flips but also delay catching a genuine disconnect?
5. Find the boundary: describe a use case where a 30-second window would be clearly too slow, and one where it would be clearly too twitchy.

## Assignment 3: local message IDs are sufficient

The chapter's implicit claim: a message ID only needs to be unique and ordered within its own conversation, not globally.

1. Restate the claim in one sentence.
2. Name the hidden assumption about what features this chat system actually needs to support.
3. What ground truth about the system's actual query patterns (what gets compared to what) justifies this narrower scope?
4. Rebuild, in your own words, why "strongest possible guarantee" and "correct guarantee" are not the same thing.
5. Find the boundary: describe a hypothetical new feature for this chat app that WOULD require comparing message order across different conversations, breaking the local-ID assumption.
