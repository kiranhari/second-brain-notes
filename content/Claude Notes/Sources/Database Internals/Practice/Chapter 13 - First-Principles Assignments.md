---
title: "Chapter 13 - First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 13 — First-Principles Assignments

No answers here — see [[Chapter 13 - First-Principles Assignments - Answers]].

### Assignment 1 — "3PC is strictly better than 2PC because it avoids blocking"
1. Restate this claim in one sentence, without using the word "blocking."
2. Name the assumption about network reliability this claim depends on.
3. What are the ground truths about partitions that make this claim false in practice, even though it's true on paper under 3PC's own stated assumptions?
4. Rebuild a more precise version of the claim: under what specific conditions is 3PC actually preferable to 2PC?
5. Find the boundary: describe a real deployment environment where 3PC's synchronous-network assumption might actually be reasonable to make.

### Assignment 2 — "Spanner's TrueTime and Calvin's deterministic ordering are two different solutions to the same underlying problem"
1. Restate this claim plainly, in one sentence.
2. Name the assumption about what "the same underlying problem" actually is.
3. What are the ground truths about transaction ordering that both approaches need to establish, despite using completely different mechanisms?
4. Rebuild the argument for why these are two genuinely different strategies rather than variations on one idea.
5. Find the boundary: describe one problem Spanner's approach solves that Calvin's cannot, and vice versa.
