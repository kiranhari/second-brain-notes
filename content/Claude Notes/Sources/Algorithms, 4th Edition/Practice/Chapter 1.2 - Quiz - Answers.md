---
title: "Chapter 1.2 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 1.2 — Quiz — Answers
Questions: [[Chapter 1.2 - Quiz]]

## Medium
**M1. B.** A constructor shares the class's exact name and has no declared return type (it implicitly returns a reference to the new object). (A) is backwards — constructors are never `static`. (C) is false — constructors can be overloaded with any number of arguments. (D) is false — constructors are routinely `public`.

**M2. B.** State (its current value), identity (what distinguishes it from other objects), and behavior (the effect of its operations) — the book's explicit three-part definition. The other options list unrelated or invented terms.

**M3. B.** Assignment of a reference-type variable copies the reference, not the object — this is the aliasing behavior central to the whole section. (A) describes what a copy constructor or `clone()` would do, not plain assignment. (C)/(D) are both fabricated — this is completely ordinary, legal Java with no implicit cloning.

**M4. B.** This is the book's explicit convention: always `private` (hide representation), additionally `final` for fields that never change after construction. (A) directly contradicts the whole point of encapsulation. (C) is the key trap covered in this section — `final` on a reference-type field only fixes the reference, not the referenced object's contents. (D) is false; `private final` is an extremely common combination.

**M5. B.** A defensive copy protects an ADT's hidden state either by copying a mutable argument on the way in (so the caller can't later mutate what the ADT stored) or by copying before returning internal state (so the caller can't mutate the ADT's own copy). (A), (C), (D) are unrelated fabricated definitions.

## Hard
**H1. B.** The book explicitly names the fragile base class problem: subclasses are completely dependent on superclass internals, so the superclass cannot be safely changed in isolation — the opposite of the independence modular programming is trying to achieve. (A) is false, Java fully supports subclassing. (C)/(D) are invented and not the book's stated reasoning.

**H2. C.** `final` only prevents the field *itself* from being reassigned to a different array reference — it does nothing to stop the contents of the array at that reference from changing. If the constructor stores the caller's exact array object rather than a copy, the caller retains a live reference and can mutate it, silently changing the class's internal state. (A) is the precise misconception this section (the `Vector` example) exists to correct.

**H3. A.** If `equals()` just blindly cast its argument to the expected type, calling it with an argument of some unrelated class would throw an unchecked `ClassCastException` at runtime instead of correctly returning `false` as the contract requires. Checking `getClass()` first lets the method safely return `false` for any non-matching type before attempting the cast. (B)–(D) are fabricated — nothing about this is a language requirement, a performance optimization, or purely stylistic; it's a correctness necessity.

**H4. A.** Interface inheritance supplies only a method *contract*, checked by the compiler, with each implementing class providing its own completely independent code; subclassing shares actual inherited implementation code and instance variables, which is exactly why it creates the tighter (and more fragile) coupling discussed in H1. (B) is false — the two mechanisms are functionally quite different in Java, not just syntactically. (C)/(D) are fabricated constraints.

**H5. A.** `StaticSETofInts`'s constructor must sort its internal copy of the array to enable binary search, but the client passed in their own array that they may still be using elsewhere and never asked to have reordered — copying first means the ADT can freely sort its *own* copy without any surprising side effect on the caller's array. (B)–(D) are fabricated; `Arrays.sort()` works perfectly well in-place on any array, and nothing about Java requires defensive copying generally.

## Very Hard
**V1. B.** Even though the constructor properly defensively copies the input list on the way *in*, `getDates()` still hands out a direct reference to the class's own internal `List` object on the way *out* — any caller can call `.add()`, `.remove()`, or `.clear()` on the returned list, directly mutating the `Schedule`'s actual internal state, completely bypassing any notion of immutability. Immutability requires defending both directions: copying mutable state in, and never leaking a direct mutable reference out (return an unmodifiable view or another defensive copy instead). (A) misses the asymmetric leak via the getter. (C) is a common but incorrect assumption — immutability of the elements doesn't make the *container* immutable, since the container's membership itself can still change. (D) is false; `ArrayList` can be used safely inside immutable types as long as it's never exposed directly.

**V2. B.** This mirrors the identical reasoning from Section 1.1's array pass-by-value discussion (see Chapter 1.1's note, Quiz H2): Java passes a copy of the reference value into the parameter `c`; reassigning the local parameter `c` to point at a new object only changes what the local copy points to, with zero effect on the caller's own variable `myCounter`, which still refers to the original object it always did. (A) is the common misconception that object arguments are passed "by reference" in the C++ sense, which Java does not do. (C)/(D) are both false — reassigning a parameter is completely legal and has no such side effect.

**V3. B.** The book cites the specification problem from theoretical computer science: formally verifying that an arbitrary implementation satisfies an arbitrary formal specification reduces to determining whether two programs compute the same function, which is undecidable in general (a consequence related to Rice's theorem). This is why the book's own APIs are deliberately informal English-language descriptions rather than attempts at a fully formal, machine-checkable specification. (A), (C), (D) all mischaracterize the actual stated reason, which is a fundamental mathematical limit, not a practical inconvenience of English or Java or writing order.

**V4. B.** With no validation, an invalid `month` value of 13 (needing 4 bits, since `15` is the documented max in a 4-bit-ish field, but `13` still technically fits numerically) multiplied by 32 can still shift bits into territory the encoding scheme reserved for the year field once month genuinely exceeds the designed range (the book's own stated constraint is month ≤ 15, day ≤ 31) — producing an internally consistent-looking but semantically wrong date, with no exception, no crash, and no visible sign anything went wrong at the moment of corruption. This is exactly the kind of implicit, undocumented assumption the book flags as a known weakness of API design in this section ("we rarely fully specify implementation requirements in an API"). (A), (C), (D) all describe defensive behaviors this unvalidated version of the code does not actually have.
