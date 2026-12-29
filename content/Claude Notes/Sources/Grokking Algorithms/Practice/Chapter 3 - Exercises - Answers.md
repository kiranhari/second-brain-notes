---
title: "Chapter 3 - Exercises - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 3 — Exercises — Answers

Full worked answers for [[Chapter 3 - Exercises]].

### 1. Trace of `fact(4)`
Frames pushed (bottom to top): `fact(4)` → `fact(3)` → `fact(2)` → `fact(1)`.
- `fact(4)`: `x=4`, not base case, calls `fact(3)` — paused.
- `fact(3)`: `x=3`, not base case, calls `fact(2)` — paused.
- `fact(2)`: `x=2`, not base case, calls `fact(1)` — paused.
- `fact(1)`: `x=1` — **base case hit**, returns `1` immediately (no further call).

Frames pop (top to bottom) and multiply as they resume:
- `fact(2)` resumes with `fact(1)`'s `1`, computes `2 * 1 = 2`, returns `2`.
- `fact(3)` resumes with `fact(2)`'s `2`, computes `3 * 2 = 6`, returns `6`.
- `fact(4)` resumes with `fact(3)`'s `6`, computes `4 * 6 = 24`, returns `24`.

Final result: `fact(4) == 24`, consistent with `4! = 4*3*2*1 = 24`. Exactly as the book notes for `fact(3)`, each frame holds its own independent copy of `x` (4, 3, 2, and 1 respectively) — none of them share or overwrite each other's value.

### 2. Does `sum_list` terminate?
No — it has **no base case at all**. `arr[1:]` on a list keeps shrinking by one element each call, which looks promising, but there's nothing that stops the recursion once the list is empty: `sum_list([])` would try to evaluate `arr[0]`, which raises `IndexError: list index out of range` rather than recursing forever, but functionally this is the same class of bug the chapter warns about — a missing base case, just surfaced as a different error (`IndexError` instead of `RecursionError`) because indexing fails before the recursion itself could run away. Fix:
```python
def sum_list(arr):
    if len(arr) == 0:      # base case
        return 0
    else:                   # recursive case
        return arr[0] + sum_list(arr[1:])
```

### 3. Where does the "pile" tracking actually live?
It lives **in the call stack's own frames** — specifically, in the *local state of each paused call* to `look_for_key`. Each still-running (but paused) call is partway through its own `for item in box:` loop, which means the language runtime is already remembering exactly which items in that specific box have been checked and which haven't, as part of that frame's loop position. There's no separate data structure because the stack frames collectively *are* the bookkeeping. This would be "lost" only if those frames were discarded before the function returns — which doesn't happen under normal execution, but is exactly why a crash (stack overflow, or the process being killed) mid-recursion loses all of that in-progress state, unlike an explicit `pile` list, which a program could in principle persist to disk mid-search.

### 4. Iterative `countdown`
```python
def countdown_iterative(i):
    while i > 1:
        print(i)
        i -= 1
    print(i)   # prints the final 1 (or the starting value if it was already <= 1)
```
One-sentence memory difference: the recursive version allocates a new stack frame for every single count (so its memory use grows proportionally to `i`, i.e., O(i)), while the iterative version reuses the same `i` variable and loop context on every pass, using a constant, O(1) amount of memory regardless of how large `i` is.

### 5. Recursing over a list of unknown size (10 to 10,000,000 items)
At the small end (10 items), one recursive call per item works fine — only 10 frames. But Python's default recursion limit (`sys.getrecursionlimit()`) is 1000; once the list approaches and exceeds that size (anywhere from ~1,000 items upward, well before 10,000,000), the function would raise `RecursionError: maximum recursion depth exceeded` partway through, having done no useful partial work you could easily recover (the exception unwinds the whole call chain). What to change: rewrite the per-item processing as an explicit `for`/`while` loop instead of one-recursive-call-per-item — this is exactly the "rewrite your code to use a loop instead" option the chapter names, and the fact that list length is attacker/user-controlled (not bounded by you) is precisely the situation this note's "real-world implementation guide" flags as the trigger for making that switch *before* shipping, rather than discovering it in production.

### 6. When clarity would beat performance deliberately
Example: writing a one-off script to recursively walk a small, shallow configuration-file directory tree (at most a handful of nested folders deep) to collect all `.yaml` files. A loop-based, explicit-stack version would work and might be marginally faster, but the recursive version reads almost identically to how you'd describe the task in English ("for each file: if it's a directory, do the same thing again inside it; if it's a config file, collect it") — and since the realistic maximum depth here is tiny (a handful of levels, nowhere near Python's 1000-frame limit), the performance cost is negligible while the readability and maintenance benefit (this script will likely be read and modified by someone else later) is real. This matches the chapter's own framing precisely: recursion earns its keep when it buys clarity *and* the depth is bounded comfortably below where its costs would bite.
