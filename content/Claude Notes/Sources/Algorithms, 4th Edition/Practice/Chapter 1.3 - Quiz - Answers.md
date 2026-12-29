---
title: "Chapter 1.3 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 1.3 — Quiz — Answers
Questions: [[Chapter 1.3 - Quiz]]

## Medium
**M1. C.** A `Bag` only supports `add()` and iteration — no removal operation exists in its API at all, since the whole point is unordered collection and later processing, not retrieval of specific items. (A)/(B) both support removal (`pop`/`dequeue`). (D) (deque) supports removal from both ends.

**M2. B.** `<Item>` is a type parameter — a placeholder the client fills in with a concrete reference type (e.g. `Stack<String>`) when creating an instance. (A), (C), (D) all describe things unrelated to what a generic type parameter actually is.

**M3. B.** Autoboxing automatically converts a primitive value to its wrapper type (e.g. `int` → `Integer`) so it can be used where a generic type parameter (which must be a reference type) is expected — exactly what happens in `stack.push(17)`. (A), (C), (D) describe unrelated mechanisms.

**M4. B.** The book shows this explicitly: `foreach` is shorthand for obtaining an `Iterator` via `iterator()` and looping with `hasNext()`/`next()` in a `while` statement. (A), (C), (D) are all fabricated mechanisms.

**M5. B.** The book's exact definition: `private class Node { Item item; Node next; }` — one data field and one reference to the next node. (A) omits the link entirely (would just be a single value, not a list). (C) describes something array-like, not a linked-list node. (D) describes something closer to the enclosing `Queue` class's own `first`/`last` fields, not an individual node.

## Hard
**H1. B.** The book's own Q&A attributes this to Java's handling of type erasure and covariant arrays — genuinely subtle enough that the book says "experts still debate this point." (A), (C), (D) are fabricated reasons not given by the source.

**H2. B.** If the shrink threshold were set at exactly the same point the grow threshold triggers from the other direction (half full), then one more push right after a shrink-to-half-full would immediately trigger another grow, and one more pop after that grow could immediately trigger another shrink — a repeating, costly resize cycle right at that boundary. Setting the shrink threshold at one-quarter full means that after shrinking, the array is about half full, leaving substantial headroom for pushes and pops before the next resize of either kind is needed. (A), (C), (D) are fabricated.

**H3. B.** Loitering means the stale reference left behind in the unused array slot after a `pop()` still technically "points at" the popped object, which prevents Java's garbage collector from reclaiming that object's memory until the slot eventually gets overwritten by some future push — even though the client is logically done with the popped item entirely. Setting `a[N] = null` immediately removes that stale reference, making the object eligible for collection right away. (A), (C), (D) all mischaracterize what loitering actually is.

**H4. A.** To remove an arbitrary node, you must update the `next` field of whichever node currently points *to* the node being removed — but a singly-linked list's nodes only know their *successor*, never their predecessor, so the only way to find that predecessor is to walk the list from `first` until you reach it, which costs O(N) in the worst case. (C) is false — removing the first node specifically is O(1) (that's a special, easy case); the question is about an *arbitrary* node elsewhere in the list. (B)/(D) are fabricated.

**H5. B.** The book explicitly calls `java.util.Stack`'s interface too wide — it permits operations (indexed access, insertion at the bottom, effectively letting it double as a queue) that go beyond what a disciplined stack API should allow, undermining the whole point of using a narrow, intention-revealing type. (A), (C), (D) are all false statements about the actual class.

## Very Hard
**V1. B.** Java generics use type erasure: generic type parameters exist only at compile time for type-checking purposes and are discarded before runtime, so at runtime `new Stack[N]` genuinely creates an array whose component type is the raw `Stack` class (equivalent to `Stack<Object>[]`) — there is no `Stack<String>[]` type at runtime at all. The cast `(Stack<String>[])` is needed to tell the compiler to treat that erased array as the more specific generic type the client actually wants to work with, producing an unchecked-cast warning but no runtime array-creation error (unlike trying `new Item[cap]` for an unbound type parameter directly, discussed in H1). (A), (C), (D) all misstate how type erasure and array creation actually interact in Java.

**V2. B.** Without a `last` reference, the only way to reach the final node is to start at `first` and follow `next` references all the way to the end — an O(N) traversal that must happen on *every single* `enqueue()` call, destroying the O(1)-per-operation goal that motivated maintaining `last` as a second instance variable in the book's actual `Queue` implementation. (A) is false — `first` alone is sufficient for `Stack` (which only ever touches the front) but not for efficient `Queue` end-insertion. (C)/(D) overstate or misstate the actual consequence; `enqueue()` is still *possible* with just `first`, only inefficient.

**V3. A.** `sqrt` is pushed onto the operator stack exactly like `+`/`-`/`*`/`/` are — the distinguishing behavior happens only when it's later *applied*, at a `)`: the code's conditional branches pop one operand for `sqrt` versus popping two (and combining them) for the binary operators, reflecting that `sqrt` is a unary operation. (B), (C), (D) all describe mechanisms the algorithm doesn't actually use — there's no special-casing at the point `sqrt` is first read, only at the point it's applied.

**V4. B.** `ResizingArrayStack`'s push/pop operations are O(1) when amortized over a long sequence of operations (the cost of occasional resizes, spread across many operations, averages out to a small constant), but any *individual* push or pop that happens to trigger a resize must copy every existing element into the new array — an O(N) cost for that one specific call, which violates "each operation requires time independent of collection size" taken literally, for that one operation. The linked-list `Stack` implementation never has this issue: every single push or pop, with no exceptions, touches only a small, fixed number of references regardless of how many items are already in the stack. (C) and (D) are both false mischaracterizations of the actual stated flaw, which is about amortized-vs-worst-case timing, not memory usage or generics support.
