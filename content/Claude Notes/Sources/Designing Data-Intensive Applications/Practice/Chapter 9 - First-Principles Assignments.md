---
title: "Chapter 9 - First-Principles Assignments"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 9
tags: [book-notes, first-principles, ddia]
status: done
---

# Chapter 9 - First-Principles Assignments

Formal assignments. Each asks you to decompose a claim from [[Chapter 9 - The Trouble with Distributed Systems]] into its underlying mechanism, rather than restate the book's own framing. Write your own answer before checking [[Chapter 9 - First-Principles Assignments - Answers]].

## Assignment 1 - Decompose: "A timeout detects node failure"

State precisely what a timeout actually measures, as opposed to what engineers commonly assume it measures. Then enumerate the distinct underlying causes a single timeout event is compatible with, and explain why no timeout duration, however carefully tuned, can fully eliminate the ambiguity between them.

## Assignment 2 - Decompose: "Synchronized clocks let you order events correctly"

Derive, from first principles, the exact condition that must hold for a timestamp comparison between two events to reliably reflect their true order. Then explain why this condition has a hard lower bound tied to network round-trip time, not merely a practical one that better engineering could remove.

## Assignment 3 - Decompose: "Fencing tokens solve the distributed locking problem"

Fencing tokens are often described as "the fix" for distributed locks. Break the claim down: what specific failure mode do fencing tokens prevent, and what do they not prevent? Construct one scenario (not from the book) where a correctly implemented fencing-token scheme would still fail to prevent data corruption, and explain exactly which assumption that scenario violates.

## Assignment 4 - Decompose: "Safety properties are more important than liveness properties"

This framing is common but imprecise. Restate the actual distinction between safety and liveness using only the concept of reversibility (can a violation be undone), without using the words "safety" or "liveness." Then explain why a system can be simultaneously described as "never violating safety" and "completely useless," and what that tells you about why both kinds of properties are specified together.
