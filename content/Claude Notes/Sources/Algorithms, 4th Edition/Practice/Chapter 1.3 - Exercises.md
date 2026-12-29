---
title: "Chapter 1.3 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 1.3 — Exercises
Unit note: [[Chapter 1.3 - Bags, Queues, and Stacks]] · Answers: [[Chapter 1.3 - Exercises - Answers]]

1. **Stack trace.** What does `java Stack` print for the input `it was - the best - of times - - - it was - the - -` (`-` pops and prints; everything else pushes)?

2. **Valid pop sequences.** A client pushes the integers 0 through 9, in order, intermixed with pop operations that print the popped value. Which of these output sequences is *impossible* to produce from any valid intermixing, and why: `4 3 2 1 0 9 8 7 6 5` or `2 0 1 3 4 5 6 7 8 9`?

3. **Array resize trace.** Starting from an empty `ResizingArrayStack` (initial array size 1), trace the array's capacity after each of these operations, in order: push, push, push, pop, push, push, push, push, pop, pop, pop.

4. **Reverse a linked list.** Explain, in your own words, why the iterative reversal algorithm (`reverse`, `first`, `second` pointers) must update `first.next = reverse;` *before* advancing `first = second;` — what would go wrong if the order were swapped?

5. **Balanced parentheses.** Describe, at a high level (no full code required), the stack-based algorithm you'd use to check whether a string like `[()]{}{[()()]()}` has properly balanced/nested brackets.

6. **Queue via two stacks.** What does the following code fragment do to a queue `q`?
   ```java
   Stack<String> stack = new Stack<String>();
   while (!q.isEmpty()) stack.push(q.dequeue());
   while (!stack.isEmpty()) q.enqueue(stack.pop());
   ```
