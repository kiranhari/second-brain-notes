---
title: "Chapter 8 First-Principles Assignments — Answers"
tags: [book-notes, first-principles, answers, system-design]
---

# Chapter 8 first-principles assignments — answers

Assignments: [[Chapter 8 - First-Principles Assignments]].

## Assignment 1: base62 conversion eliminates collisions

1. **Restated claim:** If you give every long address a different serial number first, and then just rewrite that number in a different alphabet, two different addresses can never end up with the same short code.
2. **Assumption:** The ID generator genuinely never produces the same ID twice (true global uniqueness), since base62 encoding itself is just a representation change, not a source of uniqueness.
3. **Ground truth:** A function that maps distinct inputs to distinct outputs (an injective function) cannot produce the same output for two different inputs, by definition; base62 encoding is exactly this kind of function (every distinct integer has exactly one base62 representation, and no two distinct integers share one).
4. **Rebuilt argument:** Uniqueness has to come from somewhere. If you guarantee it once, upstream (a counter or generator that never repeats a number), and then only change how that already-unique number is written down (its alphabet), you never lose the uniqueness, because rewriting a number in a different base is a one-to-one operation. The real work was done before the base62 step; base62 itself just makes the unique number shorter to type.
5. **Boundary:** If the ID generator itself has a bug and produces the same ID twice (for example, Chapter 7's own flagged risk: a clock synchronization failure across machines), base62 conversion will faithfully encode that duplicate ID into the identical short code, because base62 conversion has no way to detect or prevent a problem that happened one step earlier, upstream of it.

## Assignment 2: 301 versus 302 as a business tradeoff

1. **Restated claim:** Picking a redirect type is really picking between saving server cost and being able to see how your links get used.
2. **Assumption:** The business genuinely cares about at least one of these two things enough to make the tradeoff matter (a system nobody monitors and that gets minimal traffic would not feel this tradeoff at all).
3. **Ground truth:** Browsers, by the HTTP specification, are permitted to cache a 301 (permanent) response and are not expected to cache a 302 (temporary) response; this is a real, standardized behavioral difference, not a database or application-level choice.
4. **Rebuilt argument:** Once you accept that browsers behave differently for these two status codes, a chain of consequences follows automatically: caching means fewer future requests reach your server (lower cost, but fewer events to observe); not caching means every click is visible to you (full analytics, but higher server load). The protocol-level caching difference is the root cause; the business tradeoff is just its downstream consequence.
5. **Boundary:** For an internal company tool with a handful of users and no interest in click analytics at all, the choice barely matters either way, since server load from a handful of users is negligible regardless of caching, and nobody is asking for click data in the first place; the tradeoff only becomes real at meaningful scale or when analytics genuinely matter to someone.

## Assignment 3: reusing Chapter 7 is correct, not just convenient

1. **Restated claim:** Using an already-built, already-tested solution to a hard sub-problem is the right engineering choice, not laziness.
2. **Assumption:** Chapter 7's ID generator genuinely satisfies the specific properties this chapter needs (global uniqueness, and a format compatible with base62 encoding), not just that it exists.
3. **Ground truth:** Re-solving an already-solved, genuinely hard problem (safe, coordination-free uniqueness across distributed machines) costs real engineering time and introduces real risk of reintroducing bugs the original solution already worked through; reuse amortizes that cost and risk across every system that reuses it.
4. **Rebuilt argument:** Hard problems, once correctly solved, become building blocks. Treating "distributed unique ID generation" as a solved building block (rather than a problem to solve again for every new system) is exactly how real software is built in layers, each layer trusting the ones below it instead of re-deriving them from scratch.
5. **Boundary:** Reuse would be the wrong choice if this chapter's actual needs diverged from what Chapter 7's generator provides, for example if URL shortening needed IDs shorter than 64 bits for some constrained storage reason, or needed a guarantee Chapter 7's design does not make (say, strict sequential ordering with no gaps). In that mismatch case, forcing reuse would be cargo-culting a solution shaped for a different problem, rather than genuine engineering reuse.
