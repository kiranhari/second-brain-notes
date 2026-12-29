---
title: "Chapter 1.3 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 1.3 — Quiz
Unit note: [[Chapter 1.3 - Bags, Queues, and Stacks]] · Answers: [[Chapter 1.3 - Quiz - Answers]]

## Medium

**M1.** Which collection ADT provides no way to remove items at all, only to add and iterate?
A. `Stack`
B. `Queue`
C. `Bag`
D. `Deque`

**M2.** In `Stack<Item>`, what does the type parameter `<Item>` represent?
A. The maximum number of items the stack can hold
B. A placeholder for a concrete type supplied by the client when the stack is created
C. A required superclass that `Item` must extend
D. The name of the internal array field

**M3.** What is "autoboxing"?
A. Automatically wrapping an array inside a generic collection
B. Automatically converting a primitive value (like `int`) to its corresponding wrapper type (like `Integer`) when needed for generic code
C. Automatically resizing an array when it becomes full
D. Automatically catching exceptions thrown by generic methods

**M4.** A `foreach` loop like `for (Transaction t : collection) { ... }` is shorthand for which underlying construct?
A. A recursive method call
B. A `while` loop using `collection.iterator()`, `hasNext()`, and `next()`
C. A `switch` statement over the collection's type
D. A call to `collection.toArray()`

**M5.** What does a linked list's `Node` class typically contain?
A. Only an `Item` field
B. An `Item` field and a reference to the next `Node`
C. A fixed-size array of `Item` values
D. A reference to both the first and last node in the entire list

## Hard

**H1.** Why does `new Item[cap]` fail to compile in a generic Java class, requiring the `(Item[]) new Object[cap]` idiom instead?
A. Because `Item` arrays are always slower than `Object` arrays
B. Java disallows generic array creation for reasons related to type erasure and covariant arrays
C. Because `cap` must always be a compile-time constant
D. Because arrays cannot hold generic types under any circumstances

**H2.** In a resizing array stack, why does the implementation shrink the array only when the stack drops to one-quarter full, rather than one-half full?
A. One-quarter is an arbitrary stylistic choice with no functional benefit
B. Shrinking at one-half full would mean the array is immediately at the grow threshold again after the very next push, causing repeated costly resizing ("thrashing") right at that boundary
C. Java requires array sizes to always be powers of four
D. One-quarter full guarantees the array is sorted

**H3.** What is "loitering" in the context of an array-based stack's `pop()` operation, and why does the book fix it with `a[N] = null`?
A. Loitering refers to a memory leak caused by infinite recursion; `null` resets the recursion
B. Loitering means a stale reference in the now-unused array slot keeps the popped object reachable, preventing garbage collection until the slot is overwritten; setting it to `null` removes that stale reference
C. Loitering is a compiler warning with no runtime effect
D. Loitering only occurs in linked-list implementations, never in array-based ones

**H4.** Why can a singly-linked list support O(1) insertion/removal at the front, but not O(1) removal of an arbitrary given node?
A. Removing an arbitrary node requires finding and updating the *predecessor* node's `next` reference, but a singly-linked list provides no backward reference, forcing an O(N) traversal to find it
B. Singly-linked lists do not support removal of any kind
C. Removing an arbitrary node is O(1) in a singly-linked list, identical to removing the first node
D. Arbitrary-node removal requires resizing the entire list

**H5.** Why does the book recommend against using `java.util.Stack` in real Java code, despite it being a built-in standard library class?
A. It is deprecated and will be removed in a future Java version
B. It has a "wide interface" with extra operations (like indexed access, or inserting at the bottom) beyond what a stack should allow, undermining the benefit of a narrow, intention-revealing API
C. It does not support generics
D. It is significantly slower than any custom implementation

## Very Hard

**V1.** Combine generics and the array-creation restriction: a client writes `Stack<String>[] a = (Stack<String>[]) new Stack[N];` to create an array of generic stacks. Why does this cast use `Stack` (not `Object`) as the array's actual runtime type, unlike the single-stack case which casts from `Object[]`?
A. It is a typo; `Object` should always be used
B. Due to type erasure, generic type information is discarded at runtime, so the runtime array type ends up as the raw `Stack[]` (equivalent to `Stack<Object>[]`), which must then be cast to the more specific `Stack<String>[]` the client wants to use
C. Arrays of generic types are always created directly without any cast
D. `Stack[]` and `Object[]` are completely interchangeable in Java with no cast needed either way

**V2.** A client implements a `Queue` using a linked list with only a `first` reference (no `last`). What specifically breaks, and why, when trying to implement `enqueue()` (which must add to the end) efficiently?
A. Nothing breaks — `first` alone is always sufficient for any linked-list operation
B. Without a `last` reference, adding to the end requires traversing the entire list from `first` to find the final node every time, making `enqueue()` take O(N) time instead of O(1)
C. `enqueue()` becomes impossible to implement at all without `last`
D. The list would need to be circular to support `enqueue()` in this case

**V3.** Dijkstra's two-stack algorithm evaluates `( ( 1 + sqrt ( 5.0 ) ) / 2.0 )` using an operator stack and an operand stack. At the moment `sqrt` is encountered as a token, what happens, and why does `sqrt` need special handling distinct from `+`, `-`, `*`, `/` when it is later applied on a `)`?
A. `sqrt` is pushed onto the operator stack just like any binary operator; when later applied, it pops only ONE operand (not two, like the binary operators do) before pushing the result — because `sqrt` is unary, not binary
B. `sqrt` is evaluated immediately upon being read, bypassing the stack entirely
C. `sqrt` requires a third stack dedicated to unary operators
D. `sqrt` cannot be handled by this algorithm at all without modification

**V4.** Why does the book claim a `ResizingArrayStack` achieves the two optimum collection-design goals only "almost," while the linked-list `Stack` achieves them exactly?
A. There is no real difference; the book's wording is purely stylistic
B. `ResizingArrayStack`'s individual push/pop operations are O(1) *amortized*, but any single operation that triggers a resize costs O(N) for that one call, briefly violating "time independent of collection size" — the linked-list version never has any operation cost more than O(1), even in the single worst case
C. The linked-list version uses more total memory than the array version, which is why it is described as "almost" optimal instead
D. `ResizingArrayStack` cannot support generics, which is the actual flaw referenced
