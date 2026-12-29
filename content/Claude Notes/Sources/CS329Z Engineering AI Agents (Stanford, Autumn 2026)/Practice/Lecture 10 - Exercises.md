---
title: "Lecture 10 - Exercises"
tags: [practice, exercises, cs329z, lecture10]
---

# Lecture 10 — Exercises

No answers here — see [[Lecture 10 - Exercises - Answers]].

1. Explain, in your own words, why the lecture argues that pretraining on GitHub's surface-form code is not sufficient to produce a good coding agent, using the "textbook vs. lab" analogy.
2. A dataset provider claims their new trajectory dataset is high quality because it has "10x more tasks than SWE-bench." List two other factors from the lecture's cost/quality framework you would need to know before agreeing the dataset is actually better to train on.
3. Trace through SWE-smith's bug-injection approach step by step: starting from a working repository, what has to happen before a usable training task exists? Name at least one way the injected bug could end up being a bad training example despite technically breaking a test.
4. Design a toy "reward hacking" scenario (not SWE-bench's future-commit exploit — invent a different one) for a web-shopping agent whose verifier only checks "was an item added to the cart?" What shortcut could a lazy agent exploit, and how would you fix the verifier?
5. The lecture describes both "instruction-first" and "interaction-first" trajectory synthesis. Pick a non-coding, non-web domain (e.g. scheduling, customer support, spreadsheet editing) and describe what each approach would concretely look like there.
6. Synatra's trajectories are never executed against a real environment, yet models trained on them still performed well on real websites. Explain why this result is surprising given the lecture's own opening argument for why environments matter — and propose one explanation for why it still worked.
</content>
