---
title: "Chapter 3 - Quiz - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 3 — Quiz — Answers

Answer key and explanations for [[Chapter 3 - Quiz]].

## Medium

**M1. B — A function that calls itself.**
This is the chapter's exact definition: "Recursion is where a function calls itself." A describes a loop, not recursion. C describes ordinary function composition, not recursion specifically. D describes the stack data structure, a separate (related) concept covered later in the chapter.

**M2. C — A base case and a recursive case.**
Stated directly: "every recursive function has two parts: the base case and the recursive case." A and B describe general programming concepts, not the specific recursive-function structure. D describes stack operations, not the parts of a recursive function itself.

**M3. C — It keeps calling itself with smaller and smaller values indefinitely.**
The chapter shows exactly this: without a base case, `countdown(3)` produces `3...2...1...0...-1...-2...` with no stopping point. A describes the *fixed* version's behavior. B is false — the code is syntactically valid. D doesn't match the described behavior at all.

**M4. C — Recursion can make a solution clearer, even without a performance benefit.**
Directly stated: "There's no performance benefit to using recursion... Recursion may achieve a performance gain for your programmer." A and B are explicitly contradicted by the text. D is false — functions can call other functions without any recursion being involved.

**M5. B — Push and pop.**
Explicitly named: "your to-do list has only two actions: push (insert) and pop (remove and read)." A, C, and D name real operations from other data structures (general lists, queues, files) but not the stack's two operations as defined in this chapter.

## Hard

**H1. B — `greet` is paused in a partially completed state, with its variables still stored on the call stack.**
This is the chapter's own stated "big idea": "when you call a function from another function, the calling function is paused in a partially completed state. All the values of the variables for that function are still stored on the call stack." A is false — `greet`'s box isn't discarded, just paused. C is false — these are not concurrent/parallel; execution fully pauses `greet`. D is false — variables aren't "passed into" `greet2`; each function's frame stays separate.

**H2. B — Each call has its own separate copy of `x`, stored in its own stack frame.**
Directly stated: "each call to fact has its own copy of x. You can't access a different function's copy of x." A is exactly the misconception this statement rules out. C is false — all three calls have their own `x`. D is false — the variable persists in its frame for as long as that call remains paused on the stack.

**H3. B — The tracking happens implicitly via the paused, half-completed calls sitting on the call stack.**
The chapter's own conclusion: "The 'pile of boxes' is saved on the stack! This is a stack of half-completed function calls, each with its own half-complete list of boxes to look through." A is false — the tracking is real, not luck. C and D describe mechanisms the book never introduces; there's no global pile or auto-generated pile object.

**H4. C — A very tall stack means the computer is saving memory for many unfinished function calls simultaneously, which can use a lot of memory.**
Directly stated: "saving all that info can take up a lot of memory... when your stack is too tall, that means your computer is saving information for many function calls." A is false — recursive functions return values normally (as `fact` demonstrates). B is a fabricated, arbitrary limit not stated anywhere in the chapter. D is false and contradicted by the chapter's own correct `fact(3)` trace.

**H5. B — Rewrite the code to use a loop instead, or use tail recursion.**
These are the chapter's own stated two options verbatim. A, C, and D describe plausible-sounding but unstated "fixes" that don't appear in the text and don't logically address a too-tall stack the way the book's two real options do.

## Very Hard

**V1. B — The function behaves identically to having no base case at all — it recurses until some resource limit is hit.**
A base case that exists in the source code but is never actually satisfied by any input the function receives provides no practical protection — the recursion proceeds exactly as if there were no base case, until it's stopped externally (a `RecursionError` in Python, or another resource exhaustion). A is false — Python doesn't perform this kind of static reachability analysis. C and D describe automatic behaviors Python doesn't have.

**V2. B — Recursion's primary advantage is code clarity for the person writing/reading it, not raw execution speed.**
This is exactly how the chapter frames and uses the quote — right after stating "there's no performance benefit to using recursion; in fact, loops are sometimes better for performance." A overstates the claim (the quote doesn't say "always slower in every language"). C misreads the quote as claiming identical performance, which isn't what it says. D is a nonsensical literalization of a metaphorical quote.

**V3. B — Python does not perform tail-call optimization; a tail-recursive function still allocates a new stack frame per call.**
This is the key gap this note's "community perspective" section fills in: the chapter names tail recursion as an option but doesn't say Python lacks it. Standard CPython allocates a frame for every call regardless of whether it's in tail position. A is the opposite of the actual, well-documented behavior. C and D are both fabricated and don't correspond to anything real about Python's execution model.

**V4. B — The function risks hitting Python's recursion depth limit and raising a `RecursionError` before completing, for sufficiently large input.**
This is the direct, concrete version of the chapter's abstract "the stack can get very large" warning, applied to Python's specific default limit (1000 frames). A is false — the issue is a crash/exception, not silent wrong output. C is false — Python does not auto-convert recursion to loops. D is false and directly contradicted by the chapter's own "cost" section and Python's documented recursion limit.

**V5. B — Each function call gets its own independent stack frame with its own storage for `x`, so same-named local variables across different calls never collide.**
This is exactly the mechanism the chapter demonstrates with its `fact(3)` trace and states explicitly ("each call to fact has its own copy of x"). A, C, and D all propose mechanisms (automatic renaming, separate processes, a shared global) that the book never describes and that don't match how Python's call stack actually isolates local variables per frame.
