---
title: "Lecture 12 - Exercises"
tags: [practice, exercises, cs329z, lecture12]
---

# Lecture 12 — Exercises

No answers here — see [[Lecture 12 - Exercises - Answers]].

1. Using the lecture's two-component framework (task formulation vs. evaluation protocol, section 8), decompose a benchmark you're already familiar with from this course (SWE-bench, τ-bench, or WebArena) into its problem statement, environment, verification, and then separately its harness, attempts, and stopping criteria. For at least one of those six items, identify a specific alternative choice the benchmark's authors could have made instead, and explain how it would have changed reported scores.

2. The lecture's SWE-fficiency example (section 9) shows a benchmark deliberately choosing continuous reward (ratio against a reference speedup) over binary pass/fail. Design a binary version of SWE-fficiency (state the exact threshold rule you'd use) and a continuous version of a benchmark you know that currently uses binary grading (state exactly how you'd compute the continuous score). For each conversion, name one capability signal you gain and one you lose.

3. Section 14's seven properties include an explicit tension: challenging/discriminative can pull against realistic. Apply this tension to a benchmark idea of your own (any domain — not necessarily coding or web agents): describe one way to make your idea harder that would also make it less realistic, and one way to make it harder that would preserve realism.

4. The lecture names three durability strategies against contamination (section 14): private test split, freshly human-authored tasks, and a constantly refreshed live index. For each strategy, describe one way a sufficiently well-resourced benchmark participant could still partially circumvent it, and explain why Yang's framing ("delays contamination, doesn't end it") anticipates exactly this.

5. A classmate argues: "If Model A scores 90% on Benchmark X and Model B scores 75% on the same Benchmark X, Model A is definitively the better model." Using section 10's harness-discussion Q&A and section 11's evaluation-protocol list, construct a concrete scenario where this conclusion would be unjustified even though both numbers are accurately reported and not fabricated.

6. Pick one of the lecture's case-study benchmarks (text games, WebShop, τ-bench, Terminal-Bench, OSWorld, or CodeClash) and explain, using the problem-statement spectrum from section 9 (WebShop's tight constraints vs. CodeClash's open-endedness), where it sits on that spectrum and why its verification method (section 9's binary/continuous, static/relative framing) is the natural fit for that position on the spectrum.
