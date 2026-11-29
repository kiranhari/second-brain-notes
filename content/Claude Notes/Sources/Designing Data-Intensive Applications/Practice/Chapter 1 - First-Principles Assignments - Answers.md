---
title: "Chapter 1 - First-Principles Assignments - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 1
tags: [book-notes, first-principles, assignments, answers, ddia]
status: done
---

# Chapter 1 - First-Principles Assignments - Answers

Model answers to [[Chapter 1 - First-Principles Assignments]]. Try each assignment yourself first.

## Assignment 1 - "No one data-system approach is fundamentally better than another"

1. **Restated plainly**: every way of storing and querying data is good at some kinds of questions and bad at others, so picking one always means accepting weaknesses somewhere.
2. **One assumption**: this assumes your actual workload is genuinely mixed or uncertain, you don't yet know for certain exactly what shape of questions you'll need to answer forever.
3. **Ground truth**: a system's physical data layout (how it arranges bytes on disk, what it indexes) can only be optimized for one access pattern at a time, optimizing the layout for fast single-record lookups makes it structurally worse at scanning millions of records, and vice versa, this is a real, physical constraint, not a design choice someone could simply avoid with more effort.
4. **Rebuilt in plain words**: if you arrange your filing cabinet so you can instantly grab any one folder by name, that same arrangement makes it slow to flip through every folder in order; arranging it for fast flipping-through makes grabbing one folder by name slower. You cannot have both arrangements at once in one cabinet.
5. **Boundary case**: this claim stops being useful advice once you can prove, with real confidence, exactly what your workload will always look like, for example a tiny internal tool that only ever does simple lookups at low volume forever. There, "it depends" is just noise, the single-node point-lookup system is simply the correct, final answer, and spending more time weighing trade-offs is itself a form of waste (this directly matches the note's own first-principles breakdown).

## Assignment 2 - "Microservices are a people problem, not a technical one"

1. **Restated plainly**: splitting a system into microservices exists to let separate teams work without constantly having to coordinate with each other, not to make the software itself run better.
2. **One assumption**: this assumes there are actually multiple teams working on the system who would otherwise need to coordinate heavily.
3. **Ground truth**: an enforced API boundary converts a coordination cost (agreeing on a shared internal structure, shipping in lockstep) into a contract cost (agreeing only on external behavior, paid in network calls, deployment infrastructure, and monitoring). That exchange of one cost for another only nets out positive when the coordination cost it removes is larger than the contract cost it adds.
4. **Rebuilt in plain words**: it's splitting one big group project into solo assignments graded on a shared rubric, so nobody has to wait on a groupmate, but now each person has to maintain their own submission separately, which only pays off if there really were several people in the group to begin with.
5. **Boundary case the claim doesn't cover**: a single team might still split a monolith into separate services for a genuinely *technical*, not organizational, reason, for example one part needs GPUs and another needs cheap disk-heavy machines (the chapter's own "specialized hardware" distributed-systems reason), and that justification has nothing to do with team coordination at all, so "microservices are a people problem" is true of the *most common* justification, not of every possible one.

## Assignment 3 - "Cloud services save you time and money"

1. **The book's actual, careful claim**: whether cloud is cheaper depends heavily on whether you already know how to run the equivalent system yourself, and on how predictable your load is, it is not a blanket truth.
2. **One assumption**: this assumes the team either lacks the specific operational skill already, or faces genuinely unpredictable, spiky load.
3. **Ground truth**: cloud pricing is built around a vendor averaging cost across many customers and reselling spare capacity at a markup, in exchange for not requiring you to own or learn to run the hardware yourself. That markup is the real price of outsourcing both the skill and the idle-capacity risk.
4. **Rebuilt in plain words**: a taxi is more expensive per mile than owning a car, but if you drive rarely, don't know how to maintain a car, or need a different-sized vehicle every trip, paying the taxi markup is genuinely cheaper overall than owning and maintaining a car you barely use.
5. **Boundary condition where self-hosting wins**: a team that already has the operational skill in-house and runs at a large, steady, predictable load (the chapter's own named condition) will typically find buying and running their own hardware cheaper over time than paying a cloud markup on that same steady capacity indefinitely.
