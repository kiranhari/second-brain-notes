---
title: "Lecture 17 - Exercises"
tags: [book-notes, practice, mit-6824, lecture17]
---

# Lecture 17 — Exercises (COPS, Causal Consistency)

No answers here — see [[Lecture 17 - Exercises - Answers]]. Back to the note: [[Lecture 17 - COPS Causal Consistency]].

1. **Trace the dependency chain.** A client at datacenter 1 does, in order: `get(A)` → returns version 3; `get(B)` → returns version 1; `put(C, "x")` → returns version 9. Explain exactly what dependency list is attached to this `put(C)`, and what a remote shard receiving it must verify before it's allowed to reveal `C` version 9 to any reader at that remote datacenter.

2. **Design a fix.** Suppose, instead of a photo + photo-list, you have a chat application: a `put(message)` followed by a `put(conversation_index)` that appends a pointer to the new message. Walk through what would go wrong under plain eventual consistency (straw man 1), and then explain precisely how COPS's dependency-blocking mechanism prevents it — be specific about which shard holds what, and what it's waiting on.

3. **What would happen if...** the COPS client library had a bug and failed to clear the dependency list after a `put` (i.e., it kept accumulating every `get` and `put` the client had ever done, forever, instead of collapsing to just the latest put's version, per section 9 of the note)? Describe the concrete, measurable consequences for message size and for how long a remote shard might have to wait before applying a write, as the client's session gets longer.

4. **Design/trace through a conflict.** Two different users, in two different datacenters, each add a different item to the same shared shopping cart at nearly the same time, with no causal relationship between the two additions. Trace through what COPS's last-writer-wins policy actually does with these two writes, and explain why the outcome is likely to surprise at least one of the two users. Then describe, in your own words, what a better system would need to do instead (without using the word "transaction" — describe the actual mechanical property it would need).

5. **Explain how you would** modify the photo/access-control-list example from section 10 of the note so that it becomes safe to read under *plain* (non-GT) causal consistency — i.e., propose an application-level redesign (not a change to COPS itself) that avoids needing COPS-GT, and explain why your redesign works.

6. **Trace through a real-world analog.** Explain, step by step, why a user whose requests are routed by a load balancer to a different backend server on every request would lose COPS's causal consistency guarantee entirely, unless something specific is done — and name, concretely, what that "something" has to be (you may look to how MongoDB's causally consistent sessions solve this, mentioned in the note's community-perspective section, as a hint, but explain it in your own words).
