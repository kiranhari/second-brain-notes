---
title: "Chapter 7 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 7 - First-Principles Assignments - Answers

Model answers for [[Chapter 7 - First-Principles Assignments]].

## Assignment 1: Restate the claim
Feeding past conversation or a tool's result back into a model's next prompt lets a model with no built-in memory behave as if it remembers and as if it can act, since the model only ever reacts to whatever text sits in front of it right now.

## Assignment 2: Challenge an assumption
One assumption: the model reliably reads and correctly acts on whatever text gets placed in its context, instead of ignoring or misreading it. If this breaks down, a memory system can feed in the right history and still get a wrong answer, and an agent can receive a correct tool result and still draw the wrong conclusion from it, since nothing in the architecture guarantees the model actually uses the context correctly.

## Assignment 3: Name the ground truths
First, a model call takes some input text and returns some output text, with nothing carried over automatically to the next call. Second, a model that only generates text has no direct way to search, calculate, or access anything outside its own training, so any real-world action must happen through a separate system that reads the model's text output and performs the action itself. Third, every piece of text placed into a prompt, whether conversation history or a tool's result, shares the same fixed space, so adding one kind of content reduces the room left for everything else.

## Assignment 4: Rebuild the argument
Picture someone who can only communicate by passing notes under a door, with no other way to interact with the world outside that room. If that person wants someone outside to look something up for them, they cannot do it themselves. They can only write a note asking for it, wait for a note back with the answer, then write their next note based on what came back. The note-passer outside the room is doing the actual looking up. The person inside is only ever reading and writing notes. A model that generates only text works the same way: it cannot directly act on anything outside itself, so it can only produce a note (its text output) that some other system reads and acts on, then feeds the result back in as a new note for the model to read.

## Assignment 5: Find the boundary
Agentic tool access stops being a clear improvement once a wrong intermediate step can compound silently, with no human reviewing it, exactly the risk the chapter raises directly about its own ReAct example. This matters most in a high-stakes setting, for example a financial or medical use case, where an early wrong Thought or misread Observation can lead to a confidently stated, but wrong, final answer, with nobody positioned to catch it before it reaches the end user.
