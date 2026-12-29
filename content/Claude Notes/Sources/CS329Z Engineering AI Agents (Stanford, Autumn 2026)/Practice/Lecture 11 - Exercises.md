---
title: "Lecture 11 - Exercises"
tags: [practice, exercises, cs329z, lecture11]
---

# Lecture 11 — Exercises

No answers here — see [[Lecture 11 - Exercises - Answers]].

1. You're told a coding-agent training pipeline measures 62% accuracy on its internal eval set. A teammate proposes removing all tasks with exposed Git history or hard-coded error-message checks, and the accuracy drops to 54%. Using the lecture's SWE-Prime discussion (section 10), explain why a *drop* in this situation is actually good news, not bad news, and what it would mean if the score had instead stayed the same after removing those tasks.

2. Design a RL task-filtering check (in plain English, not code) that would catch the exact scikit-learn SWE-bench Verified failure mode (section 4) — a unit test expecting a specific, unspecified error-message string — *before* a human annotator ever sees the task. What information would your check need access to, and what would it flag?

3. A team has 10,000 agentic coding tasks and wants to train a model with 8 rollouts per task. After the first RL checkpoint, 7,200 tasks show 0/8 successes and 400 show 8/8 successes. Using the lecture's learnability framework (section 7), what should the team do with each of these three groups (the 7,200, the 400, and the remaining 2,400), and why might the composition of these groups look different after another 10 training steps?

4. Your team has a limited budget: only 150 rollouts from an expensive teacher model, and quality filtering leaves only 12 genuinely clean successful trajectories. Using the lecture's "learning from failed trajectories" section (section 12), propose two different ways to use the 138 discarded trajectories instead of throwing them away, and explain the tradeoff between the two approaches.

5. The lecture's SWE-smith example shows that success-only trajectory filtering collapses coverage from 128 repos to 40. Suppose instead your success-only filter kept exactly 128 repos but still trained a worse model than a coverage-aware filter. Using first-principles reasoning (not just citing the lecture), explain what *other* dimension of coverage (besides "which repos are represented at all") a success-only filter could still be silently narrowing.

6. A student argues: "If my task pool is already perfectly valid (clean verifiers, well-specified problems) and I have infinite compute, I should just train on all of it — selection and learnability don't matter anymore." Using the lecture's own distinction between validity and learnability (section 3), evaluate whether infinite compute actually resolves the learnability problem, or whether a different issue remains even then.
