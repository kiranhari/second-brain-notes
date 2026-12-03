---
title: "Chapter 5 - First-Principles Assignments"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 5
tags: [book-notes, first-principles, assignments, ddia]
status: done
---

# Chapter 5 - First-Principles Assignments

Derive these yourself before checking [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 5 - First-Principles Assignments - Answers]]. Chapter note: [[Chapter 5 - Encoding and Evolution]].

## Assignment 1 - "Forward compatibility is harder to achieve than backward compatibility"

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on.
3. Identify the underlying fact about what old code's author could and couldn't have known that would have to be true for this claim to hold.
4. Rebuild the argument in your own words, without using the words "forward" or "backward."
5. Find one realistic situation where backward compatibility would actually be the harder direction to achieve instead.

## Assignment 2 - "RPC's attempt to make network calls look like local calls is fundamentally flawed"

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on.
3. Identify the underlying differences between a local call's and a network call's possible outcomes that would have to be true for this claim to hold.
4. Rebuild the argument in your own words, without using the term "location transparency."
5. Find a realistic situation where disguising a remote call as a local one would cause genuinely less harm than usual, sharpening the boundary of this claim.

## Assignment 3 - "Data outlives code"

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on.
3. Identify the underlying fact about how databases and application deploys each actually get updated that would have to be true for this claim to hold.
4. Rebuild the argument in your own words.
5. Find a realistic situation where this principle would NOT hold, where code effectively does outlive the data it was written to handle.
