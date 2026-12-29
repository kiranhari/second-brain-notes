---
title: "Chapter 1.3 — Bags, Queues, and Stacks"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 1.3
tags: [book-notes, algorithms, java, data-structures]
status: done
---

# Chapter 1.3 — Bags, Queues, and Stacks

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 1 "Fundamentals," Section 1.3 "Bags, Queues, and Stacks," pp. 120–171. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Bags (unordered), queues (FIFO), and stacks (LIFO) are the three fundamental collection ADTs, each implementable either as a resizing array or a linked list; the linked-list version achieves optimal performance (constant time per operation, space proportional to size) and is the template the book reuses for every more advanced data structure that follows.

## Why this matters
This section introduces three Java mechanisms used throughout the rest of the book — generics (parameterized types), iterable collections (the `foreach` construct), and linked lists — and shows, in full working code, the canonical implementation pattern (array-based vs. linked-list-based) that recurs for every later data structure.

## Direct quotes from the source
> [!quote] On the three types' defining difference
> "It is interesting to note that the only differences between the APIs for Stack and Queue are their names and the names of the methods... the true specification has to do with the English-language descriptions that specify the rules by which an item is chosen to be removed."

> [!quote] On generics
> "Without generics, we would have to define (and implement) different APIs for each type of data we might need to collect; with generics, we can use one API (and one implementation) for all types of data, even types that are implemented in the future."

> [!quote] On linked lists
> "A linked list is a recursive data structure that is either empty (null) or a reference to a node having a generic item and a reference to a linked list."

> [!quote] On wide interfaces
> "We use data types not just as libraries of all the operations we can imagine, but also as a mechanism to precisely specify the operations we need. The prime benefit of doing so is that the system can prevent us from performing operations that we do not actually want."

> [!quote] On the optimum design goals
> "Each operation should require time independent of the collection size. The space used should always be within a constant factor of the collection size."

## The chapter in full (so you never need to go back to the source)

### 1. The three collection ADTs and their APIs
All three share: a no-arg constructor, `isEmpty()`, `size()`; `Stack`/`Queue` also support removing a specific item.
```java
public class Bag<Item> implements Iterable<Item>
    Bag(); void add(Item item); boolean isEmpty(); int size();

public class Queue<Item> implements Iterable<Item>
    Queue(); void enqueue(Item item); Item dequeue(); boolean isEmpty(); int size();

public class Stack<Item> implements Iterable<Item>
    Stack(); void push(Item item); Item pop(); boolean isEmpty(); int size();
```
**Bag**: no removal at all — only `add()` and iteration. Order of iteration is unspecified and should not matter to the client (e.g. computing a mean/stddev of values, where summation order is irrelevant).
**Queue (FIFO)**: first-in-first-out — "fairness," like people waiting in line. `enqueue` adds, `dequeue` removes the longest-waiting item.
**Stack (LIFO)**: last-in-first-out — like a pile of mail, or a browser's back button. `push` adds, `pop` removes the most recently added item.

### 2. Generics (parameterized types)
`<Item>` after the class name declares `Item` as a **type parameter** — a placeholder for a concrete type the *client* supplies at creation time: `Stack<String> stack = new Stack<String>();`. Without generics, the book would need a separately-coded implementation per data type; with them, one implementation serves every type, including types defined after the implementation was written. Mixing types (pushing a `Date` onto a `Stack<String>`) is a **compile-time** error, not a runtime one — a major advantage over the pre-generics alternative of using `Object` and casting in client code (which defers type mismatches to runtime).

**Autoboxing/auto-unboxing**: type parameters must be reference types, so Java automatically converts primitives to/from their wrapper types (`int`↔`Integer`, etc.) wherever a generic collection is used with primitive-like data: `stack.push(17)` autoboxes `17` to `Integer`; `int i = stack.pop()` auto-unboxes back.

### 3. Iterable collections and the `foreach` statement
`for (Transaction t : collection) { ... }` is shorthand for:
```java
Iterator<String> i = collection.iterator();
while (i.hasNext()) { String s = i.next(); ... }
```
To make a class iterable: (1) `implements Iterable<Item>` (the `java.lang.Iterable<Item>` interface requires an `iterator()` method returning `Iterator<Item>`); (2) that returned object implements `java.util.Iterator<Item>`'s `hasNext()` and `next()` (the book always leaves `remove()` as a no-op, deliberately avoiding mutation-during-iteration). This lets client code process every item "without needing to know anything about the representation or the implementation of the collection."

### 4. Worked clients for each type
- **Bag** (`Stats`): collects `double` values from standard input into a `Bag<Double>`, then iterates it twice (once for the mean, once for the variance sum) — the fact that iteration order is irrelevant to these calculations is exactly why `Bag` (not `Stack`/`Queue`) is the right tool.
- **Queue** (`readInts()`): enqueues integers read from a file, then dequeues them into an array in the *same order* they appeared in the file — demonstrating that queues preserve relative order, letting a client build an array from a stream of unknown length without knowing the size ahead of time.
- **Stack** (`Reverse`): pushes all input integers, then iterates (which, for `Stack`, visits items in reverse insertion order) to reverse the entire sequence.
- **Dijkstra's two-stack algorithm** (`Evaluate`): evaluates fully-parenthesized arithmetic expressions like `( 1 + ( ( 2 + 3 ) * ( 4 * 5 ) ) )` using one `Stack<String>` for operators and one `Stack<Double>` for operands. Rule: push operands; push operators; ignore `(`; on `)`, pop one operator and the needed operand(s), apply the operator, push the result. After the last `)`, one value remains — the answer. This is an **interpreter**: a program that interprets a string as a computation and executes it. The book includes a worked page-131 trace showing the stacks' contents collapsing step by step: `(1+((2+3)*(4*5))) → (1+(5*(4*5))) → (1+(5*20)) → (1+100) → 101`.

### 5. Implementing collections: the array-based approach
**`FixedCapacityStackOfStrings`**: an array `a[]` plus a count `N`. Push: `a[N++] = item`. Pop: `return a[--N]`. Invariants: items are stored in insertion order; empty iff `N==0`; top (if any) is `a[N-1]`. Drawback: fixed capacity chosen up front by the client — wastes memory if too large, overflows if too small.

**Generics for the array version**: `FixedCapacityStack<Item>` replaces `String` with `Item` everywhere, with one wrinkle — **Java disallows generic array creation** (`new Item[cap]` is a compile error, for reasons related to type erasure and covariant arrays). The idiom used throughout the book instead: `a = (Item[]) new Object[cap];` (producing a compiler warning that's safe to ignore).

**Array resizing** (removing the fixed-capacity limitation): a private `resize(int max)` method allocates a new array of the target size and copies every existing entry over. `push()` doubles the array (`resize(2*a.length)`) when full (`N == a.length`); `pop()` halves it (`resize(a.length/2)`) once the stack drops to one-quarter full (`N == a.length/4`) — the asymmetric 2x-grow / 4x-shrink thresholds specifically prevent "thrashing" (repeatedly resizing back and forth) right at a size boundary, since after halving the array is about half full, giving room for many more operations before the next resize.

**Loitering**: after `pop()`, the old array slot `a[N]` still holds a reference to the popped item, which the Java garbage collector has no way to know is unreachable until that reference is overwritten — "holding a reference to an item that is no longer needed." Fixed by explicitly setting `a[N] = null;` immediately after decrementing, letting the GC reclaim the popped object's memory as soon as the client is done with it.

**`ResizingArrayStack<Item>` (Algorithm 1.1)** combines generics, resizing, and iteration (via a private nested `ReverseArrayIterator` class implementing `Iterator<Item>`, walking the array backward from index `N`). This "almost (but not quite)" achieves the two optimum design goals (constant time per op; space within a constant factor of size) — the flaw being that occasional resizing operations cost `O(N)` time, even though this happens rarely enough that it's cheap *on average* (a concept the book formalizes later, under amortized analysis, in Section 1.4 and 2.4).

### 6. Linked lists: the data structure that fixes the resizing flaw
**Definition**: "a linked list is a recursive data structure that is either empty (`null`) or a reference to a node having a generic item and a reference to a linked list." A **node** (private nested class, not itself an ADT — the book calls it a *record*, since code directly accesses its fields rather than going through methods):
```java
private class Node { Item item; Node next; }
```
Building a 3-item list and the resulting reference chain are both walked through explicitly in the book with "rectangle and arrow" diagrams — each object a box, each reference an arrow.

**Core operations and their cost**:
- **Insert at the beginning**: save `oldfirst = first`; `first = new Node()`; set `first.item`/`first.next = oldfirst`. Constant time, independent of list length.
- **Remove from the beginning**: `first = first.next;` (save the old item first if needed) — also constant time; the old node becomes an orphan for the garbage collector.
- **Insert at the end**: requires maintaining a separate `last` reference (since you must modify the *previous* last node's `next` field) — this is why `Queue` needs both `first` and `last`, while `Stack` (working only at the front) needs just `first`.
- **Remove a given node, or insert before a given node**: *not* easily done with a singly-linked list and only a `first`/`last` reference — would require traversing the whole list to find the predecessor, which is `O(N)`. The standard fix is a **doubly-linked list** (two links per node); the book doesn't need this for its own Bag/Stack/Queue implementations.
- **Traversal**: `for (Node x = first; x != null; x = x.next) { // process x.item }` — the linked-list analog of `for (int i = 0; i < N; i++)` over an array, and the basis for every iterator the book writes over a linked list.

### 7. Stack, Queue, and Bag as linked lists (Algorithms 1.2, 1.3, 1.4)
**`Stack<Item>` (linked-list, Algorithm 1.2)**: `first` is the top of stack. `push()` = insert at beginning; `pop()` = remove from beginning; `size()` tracked in instance variable `N`; `isEmpty()` checks `first == null`.

**`Queue<Item>` (linked-list, Algorithm 1.3)**: maintains both `first` (least recently added) and `last` (most recently added). `enqueue()` = insert at end (with special-case handling when the list was empty, so `first` also gets set); `dequeue()` = remove from beginning (with special-case handling to null out `last` if the queue becomes empty).

**`Bag<Item>` (linked-list, Algorithm 1.4)**: identical to `Stack` except `push()` is renamed `add()` and `pop()` is simply omitted — the simplest of the three, since it never needs to remove anything.

**Iteration** for all three is implemented via a private nested `Iterator` class (`ReverseArrayIterator` for the array version; `ListIterator` for the linked-list `Bag`) that tracks a `current` node reference, with `hasNext()` checking for `null` and `next()` advancing and returning the saved item. `Stack` iterates LIFO (matches pop order); `Queue` iterates FIFO; `Bag`'s order is unspecified (happens to be LIFO in this implementation, but clients shouldn't rely on that).

With the linked-list implementation, all three ADTs achieve the **optimum design goals exactly** (no more "almost"): usable for any data type, space proportional to collection size, time per operation independent of size — the flaw present in `ResizingArrayStack` (occasional O(N) resize cost) is gone entirely.

### 8. Arrays vs. linked lists: the two fundamental data structures
| Data structure | Advantage | Disadvantage |
|---|---|---|
| Array | Index provides immediate access to any item | Need to know size on initialization |
| Linked list | Uses space proportional to size | Need a reference to access an item (no random access) |

These are called **sequential allocation** (array) and **linked allocation** (linked list) — the book notes essentially every data structure in the rest of the book is a variation or combination of these two: binary trees (nodes with two links, Sections 3.2/3.3), hash tables (arrays of linked lists, or arrays of objects, Section 3.4), graphs (arrays of `Bag` objects, Chapter 4), tries (nodes with an array of links, Section 5.2), and more — a table the book gives explicitly connecting each later ADT to its underlying representation.

### 9. The book's general methodology (stated explicitly here, reused throughout)
1. Specify an API.
2. Develop client code against specific applications.
3. Describe a data structure (the representation underlying the instance variables).
4. Describe algorithms (how instance methods implement the operations) based on that data structure.
5. Analyze performance (the subject of Section 1.4, which follows immediately).

### 10. Q&A highlights (selected, non-obvious ones)
- **Generics vs. the pre-generics `Object`-casting alternative**: with generics, pushing a mismatched type is a *compile-time* error; with raw `Object` + casting, the exact same mistake only surfaces at *runtime* — the book calls this "reason enough to use generics."
- **Why generic array creation is disallowed** in Java: related to *covariant arrays* and *type erasure* — genuinely debated even among experts, per the book's own Q&A.
- **Avoid `java.util.Stack`** in real Java code: it has a "wide interface" (extra operations like indexed access, and even letting you add to the *bottom*, effectively letting it double as a queue) — the book explicitly recommends against using it, precisely because a wide interface removes the system's ability to prevent you from doing things you didn't actually want to do.
- **A `foreach` loop works on arrays** even though arrays don't implement `Iterable` (a special-cased language feature) but does **not** work directly on `String` (since `String` doesn't implement `Iterable`).
- **Private nested classes for `Node`**: since `Node` is private and nested, its fields need no visibility modifier — nothing outside the enclosing class can ever see it anyway. Compiling produces a separate `Outer$Node.class` file (Java's naming convention for nested/inner classes).
- **Null items**: this book's implementations (and Java's own stack/queue libraries) permit inserting `null` — worth knowing since some other container designs explicitly forbid it.
- **Fail-fast iteration**: the book notes (but doesn't implement by default) that a "proper" iterator should throw `ConcurrentModificationException` if the underlying collection is mutated (`push()`/`pop()`) during iteration — left as Exercise 1.3.50.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Bag | Add + iterate only; iteration order unspecified/irrelevant |
| Queue (FIFO) | `enqueue`/`dequeue`; preserves insertion order |
| Stack (LIFO) | `push`/`pop`; reverses insertion order |
| Generics | `<Item>` type parameter; mismatches caught at compile time |
| Autoboxing | Automatic primitive ↔ wrapper-type conversion for generic use |
| `Iterable`/`Iterator` | `iterator()` returns an object with `hasNext()`/`next()`; enables `foreach` |
| Generic array creation | Disallowed in Java — use `(Item[]) new Object[n]` idiom |
| Array resize thresholds | Double when full; halve at one-quarter full (prevents thrashing) |
| Loitering | Null out stale array references after removal, to let GC reclaim them |
| Linked list | Recursive: `null`, or a `Node` with an `Item` and a `Node` |
| Node insert/remove at front | `O(1)` — a few reference reassignments |
| Node remove-a-given-node | `O(N)` with a singly-linked list; needs doubly-linked for `O(1)` |
| Optimum collection goals | `O(1)` time per op; space within a constant factor of size |

## Explain it simply (the Feynman test)
A **bag** is a literal bag of marbles — you can dump marbles in, and later tip them all out to look at them, but you never pull out "the one you put in third" specifically, and you don't promise any particular order when you tip them out.

A **queue** is a line at a ticket counter: whoever got in line first gets served first (FIFO) — fair, because waiting longer means you're served sooner.

A **stack** is a pile of plates: you can only easily take the plate on *top* (LIFO) — the last one you put on is the first one you take off. A web browser's back button is a stack: your most recently visited page is the one "on top."

A **linked list** is a treasure hunt: each clue (node) holds one piece of treasure (the item) and a note telling you where the *next* clue is (the `next` reference). To find any particular piece of treasure, you must start at the first clue and follow the trail — unlike an array, there's no way to "jump straight to clue #47" without walking through clues 1 through 46 first.

**Generics** are like a vending machine that can be configured, once, to dispense any single kind of item you choose (sodas, or snacks, or sandwiches) — you pick the kind when you install it, and from then on it only gives out that kind, and the machine itself never needed to be redesigned for each new kind of thing it might dispense.

## First-principles breakdown
**Claim: a linked list achieves genuinely optimal performance (O(1) per op, space proportional to size) where a resizing array only "almost" does.**
1. *Plain statement*: a resizing array sometimes has to pay a one-time, size-proportional cost to grow or shrink; a linked list never pays any cost beyond the single operation itself, because each node is allocated and freed independently rather than all together in one block.
2. *Assumption*: this comparison only holds for operations at the ends the list maintains direct references to (front for `Stack`'s `first`; both ends for `Queue`'s `first`/`last`) — the moment you need to insert/remove in the *middle*, or need random access by index, the linked list loses its advantage entirely (`O(N)` traversal) while an array keeps `O(1)` random access by index.
3. *Ground truth*: this is a tradeoff between **contiguous allocation** (fast random access, but resizing means copying a whole contiguous block) and **scattered allocation with pointers** (no resizing cost ever, but no random access, and each node carries extra per-item overhead for its `next` reference) — a tradeoff that shows up in computer architecture generally (contiguous memory vs. pointer-chasing), not something specific to Java or this book.
4. *Rebuild*: because a linked list's nodes are each separately allocated and connected only by references, adding or removing one node is always a small, fixed number of reference reassignments — no other node is ever touched, so the cost can never scale with the list's total size, in a way that's structurally impossible for a design (the array) where all N items live in one single contiguous block that occasionally must be fully re-copied elsewhere.
5. *Boundary*: the array-based version doesn't disappear from use just because it's "only almost optimal" — the book itself notes several later ADTs still choose array representations (binary heaps for priority queues, hash tables with linear probing) precisely because they need the random-access property a linked list can't offer; "optimal for this specific API" doesn't mean "always the better choice for every related problem."

## Visual representation

```mermaid
flowchart LR
    first(("first")) --> N1["item: 'or'<br/>next →"]
    N1 --> N2["item: 'be'<br/>next →"]
    N2 --> N3["item: 'to'<br/>next: null"]
```

```mermaid
flowchart TD
    subgraph Stack_push_pop["Stack: push/pop at 'first' (top)"]
        direction LR
        S1(("first")) --> SN1["new item"] --> SN2["..."]
    end
    subgraph Queue_enqueue_dequeue["Queue: enqueue at 'last', dequeue at 'first'"]
        direction LR
        Q1(("first")) --> QN1["oldest"] --> QN2["..."] --> QN3["newest"] --> Q2(("last"))
    end
```

```mermaid
flowchart TD
    A["push(item): N == a.length?"] -->|yes| B["resize(2 * a.length)<br/>(grow)"]
    A -->|no| C["a[N++] = item"]
    B --> C
    D["pop(): item removed, N decremented"] --> E["N == a.length/4 and N > 0?"]
    E -->|yes| F["resize(a.length/2)<br/>(shrink, now ~half full)"]
    E -->|no| G["done"]
```

## Worked example — built directly in your vault
Implemented a generic linked-list `MyStack<Item>` and `MyQueue<Item>` (named to avoid colliding with `java.util.Stack`/`Queue` if these files are ever used alongside standard library imports) matching the book's Algorithms 1.2/1.3 exactly, including iteration, plus a small demo client exercising both — all in `Examples/`:
- `Examples/MyStack.java` — linked-list `Stack<Item>` (push/pop/iterate, LIFO order).
- `Examples/MyQueue.java` — linked-list `Queue<Item>` (enqueue/dequeue/iterate, FIFO order).
- `Examples/Evaluate.java` — Dijkstra's two-stack arithmetic expression evaluator, using Java's own `java.util.Stack` (fine for this standalone demo) to keep the file dependency-free.
- `Examples/StackQueueDemo.java` — demo client pushing/popping and enqueueing/dequeueing the same sequence of strings through both, printing each to show LIFO vs. FIFO order side by side.

Run:
```bash
javac MyStack.java MyQueue.java StackQueueDemo.java StdOut.java && java StackQueueDemo
javac Evaluate.java StdIn.java StdOut.java
echo "( 1 + ( ( 2 + 3 ) * ( 4 * 5 ) ) )" | java Evaluate
```

## Real-world implementation guide
1. When designing your own API, ask whether a `Bag` (no ordering guarantee needed), `Queue` (fairness/order-preservation matters), or `Stack` (most-recent-first matters, e.g. undo history, back buttons, call stacks) best matches the actual requirement — don't reach for a general-purpose `List`/`ArrayList` by default when one of these narrower, self-documenting types says more about your intent.
2. If you're implementing a resizable array-backed structure yourself, remember the asymmetric grow/shrink thresholds (double on full, halve only at one-quarter, not one-half) — this specific asymmetry is what prevents repeated resizing right at a boundary.
3. If you ever null out array-based stale references after removal (avoiding "loitering"), this matters most for collections holding large objects or running inside long-lived programs where GC pressure is a real concern.
4. Favor narrow, purpose-specific interfaces (`Stack`, `Queue`) over "do everything" container APIs in your own designs — the book's own critique of `java.util.Stack`'s wide interface is a transferable API-design lesson, not just historical trivia.

Checklist:
- [ ] Identify a container in your own code currently modeled as a generic `List`/`ArrayList` that's actually only ever used as a stack or queue; consider narrowing its interface.
- [ ] If you ever hand-implement a resizable array structure, use the double-on-full / quarter-on-shrink thresholds rather than symmetric ones.
- [ ] Practice tracing a few lines of raw `Node` pointer manipulation by hand (as in Exercise 5) until the aliasing-of-references behavior feels automatic, since this is the hardest part of linked-list code to get right the first few times.

## What the source doesn't tell you — community perspective (2024–2025)
- **Modern Java's `java.util.ArrayDeque`** is the standard library's recommended general-purpose replacement for both stack and queue use cases in contemporary code — the official Java docs explicitly recommend it over `java.util.Stack` (which this book also independently warns against) and even over `LinkedList` for most stack/queue/deque needs, due to better cache locality and lower per-element overhead than a linked structure.
- **Cache locality is a major reason modern engineers often still prefer array-backed structures over linked lists** even when both offer the same asymptotic (Big-O) complexity — contiguous array memory plays much better with CPU cache prefetching than linked lists' scattered node allocations, a performance consideration this 2011-edition chapter doesn't discuss (Big-O analysis alone doesn't capture it).
- **The specific singly-linked-list limitation flagged here (can't efficiently remove/insert at an arbitrary node)** is exactly why real-world general-purpose list implementations (e.g. `java.util.LinkedList`) are doubly-linked, trading a bit of extra per-node memory for `O(1)` removal given a node reference.
- **On Stack Overflow and in interview-prep communities**, implementing a generic linked-list-based stack/queue from scratch (as this section does) remains one of the most common technical interview questions precisely because it exercises the exact reference-manipulation skills this section is building.

## Deeper commentary — how this applies to your setup specifically
If you're writing Java day-to-day, the most immediately transferable habit from this section is reaching for `ArrayDeque` (or this book's own hand-rolled equivalents, for learning purposes) instead of `java.util.Stack`/`Vector`-family classes, which carry legacy baggage (synchronization overhead, wide interfaces) this section's own Q&A flags as a reason to avoid the "obvious" built-in choice.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Choose `Bag`/`Queue`/`Stack` deliberately based on the ordering guarantee your use case actually needs, rather than reaching for a generic list by default.
- [ ] Use the `(Item[]) new Object[n]` idiom (with the understood compiler warning) whenever you need a generic array in Java.
- [ ] Remember the double-on-full / quarter-on-shrink asymmetric resize thresholds if implementing a resizable array structure.
- [ ] Null out stale array references after removal to avoid loitering in long-lived, large-object collections.
- [ ] Prefer `ArrayDeque` over `java.util.Stack` in real modern Java code.

## Questions / things to decide for your own vault
- Do you want a dedicated "linked-list pointer manipulation" drill note, given how error-prone this style of code is noted to be, separate from this chapter's own exercises?
- Should the `MyStack`/`MyQueue` examples built here be extended later into a doubly-linked `Deque` (per Exercise 1.3.33), since several later chapters' data structures build on similar linked structures?

## Practice
- Exercises: [[Chapter 1.3 - Exercises]] · Answers: [[Chapter 1.3 - Exercises - Answers]]
- Quiz: [[Chapter 1.3 - Quiz]] · Answers: [[Chapter 1.3 - Quiz - Answers]]
- First-principles assignments: [[Chapter 1.3 - First-Principles Assignments]] · Answers: [[Chapter 1.3 - First-Principles Assignments - Answers]]
- Flashcards: tagged `#flashcards/algorithms-4e/ch1-3` in [[Algorithms, 4th Edition - Flashcards]]

## Sources (external, beyond the original material)
- [java.util.ArrayDeque (Java SE documentation)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/ArrayDeque.html) — the modern standard-library recommendation over `java.util.Stack`, confirming this section's own warning about `Stack`'s wide interface.

## Footnotes
No numbered endnotes in the book's own back-matter "Notes" section correspond specifically to this section's collection-ADT material.

## Claude's pick — what I'd flag as most important
- The **linked-list vs. resizing-array tradeoff table** (sequential vs. linked allocation) is the single most reusable mental model from this section — nearly every later data structure in the book is explicitly built as a variation or combination of these two.
- **Dijkstra's two-stack algorithm** is a genuinely elegant, surprising result worth remembering on its own merits — two stacks are sufficient to correctly evaluate arbitrarily nested parenthesized arithmetic, with no explicit operator-precedence logic needed at all (because full parenthesization already encodes it).
- The **narrow-interface design philosophy** (avoid `java.util.Stack`'s "wide interface") is a transferable API design principle independent of data structures specifically.

## Related
- Previous: [[Chapter 1.2 - Data Abstraction]]
- Next: [[Chapter 1.4 - Analysis of Algorithms]]
- MOC: [[Algorithms, 4th Edition - MOC]]
