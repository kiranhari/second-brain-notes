---
title: "Chapter 3 - Quiz"
tags: [book-notes, algorithms, practice]
---

# Chapter 3 — Quiz

Multiple choice, tiered by difficulty, for [[Chapter 3 - Recursion]]. No answers here — see [[Chapter 3 - Quiz - Answers]].

## Medium

**M1.** What is recursion, as defined in the chapter?
A. A loop that runs a fixed number of times
B. A function that calls itself
C. A function that calls a different function
D. A data structure with two operations, push and pop

**M2.** Every recursive function needs which two parts?
A. A loop and a conditional
B. An input and an output
C. A base case and a recursive case
D. A push operation and a pop operation

**M3.** What happens to the original `countdown(i)` function (before a base case is added) when called with `countdown(3)`?
A. It prints `3, 2, 1` and stops cleanly
B. It raises a syntax error immediately
C. It keeps calling itself with smaller and smaller values indefinitely
D. It only runs once and returns `None`

**M4.** According to the chapter, what is the main benefit of using recursion over a loop?
A. Recursion always runs faster than an equivalent loop
B. Recursion uses less memory than a loop
C. Recursion can make a solution clearer, even without a performance benefit
D. Recursion is required for any function to call another function

**M5.** What are the two operations a stack data structure supports?
A. Insert and delete
B. Push and pop
C. Enqueue and dequeue
D. Read and write

## Hard

**H1.** When `greet("maggie")` calls `greet2("maggie")`, what happens to the `greet` function while `greet2` is running?
A. `greet` is discarded and must be called again from scratch afterward
B. `greet` is paused in a partially completed state, with its variables still stored on the call stack
C. `greet` continues running in parallel with `greet2`
D. `greet`'s local variables are passed into `greet2` and no longer exist separately

**H2.** In the trace of `fact(3)`, what is true about the variable `x` across the three active calls (`fact(3)`, `fact(2)`, `fact(1)`)?
A. All three calls share a single `x` variable that gets overwritten each time
B. Each call has its own separate copy of `x`, stored in its own stack frame
C. Only the outermost call (`fact(3)`) actually has a variable named `x`
D. `x` is deleted as soon as a recursive call is made

**H3.** In the chapter's opening example, the recursive version of `look_for_key` has no explicit `pile` variable. How does it still correctly track which boxes remain to be searched?
A. It doesn't track this information; it just gets lucky
B. The tracking happens implicitly via the paused, half-completed calls sitting on the call stack
C. It stores the list of remaining boxes in a global variable
D. Python automatically creates a `pile` object behind the scenes for every recursive function

**H4.** What does the chapter identify as the cost of relying on the call stack for recursion?
A. Recursive functions cannot return a value
B. The call stack cannot hold more than two function calls at once
C. A very tall stack means the computer is saving memory for many unfinished function calls simultaneously, which can use a lot of memory
D. Recursion always produces incorrect results for inputs larger than 10

**H5.** The chapter names two options once a recursive function's stack gets too tall. What are they?
A. Add more base cases, or remove all recursive cases
B. Rewrite the code to use a loop instead, or use tail recursion
C. Increase the input size, or decrease the number of function calls
D. Switch to a different programming language, or restart the program

## Very Hard

**V1.** Suppose a recursive function's base case exists in the code but is never actually reachable for the inputs it's called with (e.g., it checks for `x == 0` but `x` only ever takes negative values). What is the practical consequence?
A. Python will detect this at import time and raise a warning
B. The function behaves identically to having no base case at all — it recurses until some resource limit is hit
C. The function will automatically fall back to an iterative version
D. This has no consequence as long as a base case is present somewhere in the code

**V2.** The chapter quotes Leigh Caldwell: "Loops may achieve a performance gain for your program. Recursion may achieve a performance gain for your programmer." Which statement most accurately reflects what this means in context?
A. Recursion is always slower than loops in every language and situation
B. Recursion's primary advantage is code clarity for the person writing/reading it, not raw execution speed
C. Loops and recursion always produce identical performance, so the quote is about readability only
D. The quote means recursive code is literally executed by a different, slower part of the CPU

**V3.** The chapter names tail recursion as an advanced way to avoid tall-stack memory costs, flagging that it's "only supported by some languages, not all." Which of the following is the most accurate characterization of standard Python (CPython) in this regard?
A. Python fully supports tail-call optimization for any function written in tail-recursive form
B. Python does not perform tail-call optimization; a tail-recursive function still allocates a new stack frame per call
C. Python only supports tail-call optimization inside list comprehensions
D. Tail-call optimization is irrelevant to Python because Python doesn't use a call stack at all

**V4.** A function recurses once per item in a list whose length is controlled by user input, with no length cap. Based on the chapter's own warning about tall stacks, what is the most direct practical risk, specifically in Python?
A. The function will silently return the wrong numeric result for large lists
B. The function risks hitting Python's recursion depth limit and raising a `RecursionError` before completing, for sufficiently large input
C. Python will automatically convert the recursive calls into a loop if the list is too long
D. There is no risk, because Python's call stack has no fixed limit

**V5.** Which of the following best explains why `fact(3)`'s call stack trace correctly produces `6` rather than some corrupted value, given that `fact` calls itself three times using the same local variable name `x` each time?
A. Python renames `x` to a unique name automatically for each call
B. Each function call gets its own independent stack frame with its own storage for `x`, so same-named local variables across different calls never collide
C. The three calls run in three separate Python processes
D. `x` is actually a global variable shared across all calls, and the chapter's explanation about "separate copies" is a simplification that is not really true
