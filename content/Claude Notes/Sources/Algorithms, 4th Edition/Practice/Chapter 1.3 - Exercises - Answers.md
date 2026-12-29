---
title: "Chapter 1.3 — Exercises — Answers"
tags: [book-notes, algorithms, exercises, answers]
---

# Chapter 1.3 — Exercises — Answers
Questions: [[Chapter 1.3 - Exercises]]

1. **Stack trace.** Tracing token by token (push everything except `-`, which pops and prints): `was best times of the was the it` with **1 item left on stack** (the final remaining `it`).

2. **Valid pop sequences.** `4 3 2 1 0 9 8 7 6 5` **is achievable**: push 0,1,2,3,4, then pop 4,3,2,1,0 (reverse order of the last 5 pushes — valid LIFO behavior), then push 5,6,7,8,9, then pop 9,8,7,6,5. `2 0 1 3 4 5 6 7 8 9` is **impossible**: to output `2` first you must push 0,1,2 then pop 2, leaving the stack as `[0,1]` (bottom to top). The *next* required output is `0`, but the stack's top is `1`, not `0` — you cannot pop `0` without first popping `1` (which would incorrectly print `1`). No valid sequence of pushes/pops can produce `0` as the next output here, so the whole sequence is unreachable regardless of what follows.

3. **Array resize trace.** Starting at capacity 1:
   | Op | Action | Capacity after | N after |
   |---|---|---|---|
   | push | no resize | 1 | 1 |
   | push | resize to 2 | 2 | 2 |
   | push | resize to 4 | 4 | 3 |
   | pop | N=2, no resize (2 ≠ 4/4=1) | 4 | 2 |
   | push | no resize | 4 | 3 |
   | push | no resize | 4 | 4 |
   | push | resize to 8 | 8 | 5 |
   | push | no resize | 8 | 6 |
   | pop | N=5, no resize (5 ≠ 8/4=2) | 8 | 5 |
   | pop | N=4, no resize (4 ≠ 2) | 8 | 4 |
   | pop | N=3, no resize (3 ≠ 2) | 8 | 3 |

   Final state: capacity 8, holding 3 items — the array never shrinks back down in this trace because `N` never happens to land exactly on the one-quarter-full threshold at a pop.

4. **Reverse a linked list.** In the actual algorithm, the critical ordering is saving `second = first.next` *before* overwriting `first.next`, not the order between `first.next = reverse` and `first = second` as literally asked — but reasoning about that pair still matters: if `first = second` ran *before* `first.next = reverse`, then by the time `first.next = reverse` executes, the variable `first` would already refer to the *next* node in the original list (since it was reassigned), so you'd be corrupting that next node's `next` field instead of linking the intended node into the reversed list — breaking the chain and losing track of the node that was actually supposed to be linked to `reverse` at this step. The safe order is: save what you need next (`second`), relink the *current* node (`first.next = reverse`), update `reverse`, and only then advance `first`.

5. **Balanced parentheses.** Scan the string left to right. Maintain a stack of opening brackets seen so far. On any opening bracket (`(`, `[`, `{`), push it. On any closing bracket, check the stack is non-empty and its top is the matching opener (e.g. `)` must match a popped `(`) — if so, pop it; if the stack is empty or the popped opener doesn't match, the string is unbalanced. After processing the whole string, it's balanced if and only if the stack ends up empty (every opener was matched and nothing is left unclosed).

6. **Queue via two stacks.** It **reverses the order** of the items in the queue. Dequeuing everything into a stack reverses the order once (FIFO → LIFO); popping everything from that stack back into the queue via `enqueue` reverses it a second time relative to the stack's pop order — but since the *first* reversal already flipped the original order, the net effect after both loops is a queue holding the exact same items in the *opposite* order from how they started.
