---
title: "Chapter 1 First-Principles Assignments"
tags: [book-notes, first-principles, system-design]
---

# Chapter 1 first-principles assignments

No answers here — see [[Chapter 1 - First-Principles Assignments - Answers]]. Each assignment follows: restate the claim, name an assumption, identify the ground truths, rebuild the argument, find the boundary.

## Assignment 1: redundancy

The chapter's implicit claim: adding a second server, slave database, or data center makes a system more reliable.

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on.
3. What more basic, ground-truth facts about hardware, networks, or software would have to be true for this claim to actually hold?
4. Rebuild the argument in your own words, from those ground truths, without using the words "redundancy," "replication," or "failover."
5. Find one realistic situation where adding a second server or database copy would NOT actually improve reliability.

## Assignment 2: caching

The chapter's implicit claim: adding a cache in front of a database improves system performance.

1. Restate the claim in one sentence.
2. Name one assumption it depends on (think about the relationship between how often data is read versus written).
3. What ground truths about memory speed, disk speed, and access patterns make this claim true in the cases where it is true?
4. Rebuild the argument in your own words.
5. Find the boundary: describe a realistic workload where adding a cache would make things worse, not better.

## Assignment 3: statelessness and autoscaling

The chapter's implicit claim: moving session state out of web servers and into a shared store is what makes autoscaling possible.

1. Restate the claim in one sentence.
2. Name one assumption this depends on (think about what has to be true of the shared store itself).
3. What ground truths about servers, memory, and load balancing make statelessness necessary for safe autoscaling?
4. Rebuild the argument from those ground truths, in your own words.
5. Find the boundary: is there a kind of system where statelessness genuinely does not matter, or matters much less? What would have to be true of it?

## Assignment 4: sharding and the celebrity problem

The chapter's implicit claim: a sharding scheme that evenly distributes storage is a good sharding scheme.

1. Restate the claim in one sentence.
2. Name the hidden assumption buried inside "evenly distributes storage."
3. What is the actual ground-truth property a sharding scheme needs to guarantee, if storage balance alone is insufficient?
4. Rebuild, in your own words, why storage balance and load balance are not the same thing.
5. Find the boundary: describe a realistic sharding key choice where storage balance and load balance would happen to coincide (so the naive approach would actually work fine).
