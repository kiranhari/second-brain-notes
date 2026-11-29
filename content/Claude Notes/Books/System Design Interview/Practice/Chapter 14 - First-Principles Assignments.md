---
title: "Chapter 14 First-Principles Assignments"
tags: [book-notes, first-principles, system-design]
---

# Chapter 14 first-principles assignments

No answers here — see [[Chapter 14 - First-Principles Assignments - Answers]]. Each assignment follows: restate the claim, name an assumption, identify the ground truths, rebuild the argument, find the boundary.

## Assignment 1: the DAG model

The chapter's implicit claim: representing a transcoding pipeline as a DAG generated from configuration, rather than hardcoded logic, is a better design.

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on (think about how varied creators' actual processing needs really are).
3. What ground truths about computation, parallelism, and configuration-as-data would have to be true for this claim to hold?
4. Rebuild the argument in your own words, without using the word "DAG."
5. Find the boundary: describe a situation where a fixed, hardcoded pipeline would actually be the better choice.

## Assignment 2: the long-tail cost argument

The chapter's implicit claim: treating popular and unpopular videos differently (CDN vs. storage servers, pre-generated vs. on-demand resolutions) saves real money.

1. Restate the claim in one sentence.
2. Name the assumption buried in "treating them differently saves money" (think about what has to be true of the actual view-count distribution).
3. What ground truths about CDN pricing, storage pricing, and video popularity make this claim true in the cases where it holds?
4. Rebuild the argument in your own words.
5. Find the boundary: describe a hypothetical video platform where this differential-treatment strategy would NOT save meaningful money.

## Assignment 3: pre-signed upload URLs

The chapter's implicit claim: having the client request a pre-signed URL from the API server, then upload directly to storage, is safer than having the client upload through the API server itself.

1. Restate the claim in one sentence.
2. Name one assumption this depends on (think about what the pre-signed URL actually restricts).
3. What ground truths about authentication, scoping, and trust boundaries make this pattern work?
4. Rebuild the argument in your own words, without using the term "pre-signed URL."
5. Find the boundary: what does this pattern NOT protect against, even when implemented correctly?
