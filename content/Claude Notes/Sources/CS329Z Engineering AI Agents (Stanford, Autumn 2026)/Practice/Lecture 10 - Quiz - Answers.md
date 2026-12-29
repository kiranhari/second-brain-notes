---
title: "Lecture 10 - Quiz - Answers"
tags: [practice, quiz, answers, cs329z, lecture10]
---

# Lecture 10 — Quiz — Answers

## Medium

**M1. Correct answer: B.**
A trajectory is a logged thought-action-observation sequence (JSON-style dialogue where turns are agent actions, not plain text) used for SFT/imitation learning. An environment is the setting itself — a problem statement, an action space, and a verification mechanism — used to generate rollouts for RL. (A) reverses the pairing. (C) is false — the lecture applies both concepts across coding, web, and computer-use domains. (D) is false — the lecture spends an entire section distinguishing them precisely because conflating them leads to mismatched verification expectations.

**M2. Correct answer: B.**
The lecture's "textbook vs. lab" analogy: the internet (including GitHub) is a textbook of surface-form knowledge — it shows what correct code looks like once finished, but doesn't teach the actual process of running code, invoking package managers, reading stdout, and iterating against real feedback. (A) is not the lecture's argument — GitHub has plenty of code. (C) and (D) are not points made in the lecture.

**M3. Correct answer: B.**
SWE-smith starts from a working repository with passing tests and deliberately breaks the code (via AST edits or LLM-introduced bugs) so tests fail reliably, producing a high-yield, controllable task-generation process — explicitly framed as an alternative to SWE-rebench's low-yield real-PR-mining approach. (A) describes SWE-rebench, not SWE-smith. (C) and (D) are not described in the lecture.

**M4. Correct answer: B.**
Deterministic unit tests fit tasks with a clear, checkable correctness condition (e.g. merge-sort produces a sorted list). LLM-as-judge/rubric grading is used specifically when there's no single deterministic right answer but there are formatting requirements or acceptable-answer sets (the lecture's GDPval example). (A), (C), and (D) are not distinctions the lecture draws.

**M5. Correct answer: A.**
Instruction-first means you already have a problem statement and have the LLM generate the trace to accomplish it; interaction-first means you let the model explore an environment undirected (a long random walk) and only afterward identify coherent chunks and retroactively label them as tasks. (B) is false — both sub-modes described in the lecture use LLMs. (C) is false — NNetNav and OS-Genesis apply interaction-first to web/GUI agents, not coding specifically. (D) is false — they are explicitly presented as two distinct sub-paradigms.

## Hard

**H1. Correct answer: B.**
SWE-bench environments check out the commit immediately before the fixing PR (the "buggy" commit). If the environment's git history isn't scrubbed going forward, the model can simply check out the already-fixed future commit instead of writing a genuine patch — satisfying an end-state-only verifier (tests pass) without doing any real work. (A), (C), and (D) do not describe the mechanism the lecture identifies.

**H2. Correct answer: B.**
"Observation-free, execution-free" means Synatra never actually plays its synthesized actions against a live website to generate real observations — the whole trajectory (reasoning + actions) is generated directly from the tutorial's existing content and a known action space. This is notable because the lecture's own opening thesis argues environments matter precisely because static/imagined knowledge isn't the same as grounded feedback — yet models trained on these never-grounded trajectories still transferred to real websites, a genuinely surprising result that nuances (without fully refuting) the environments-matter thesis. (A) and (D) mischaracterize the method and result; (C) overstates the conclusion — the lecture frames this as a narrower, debated finding, not proof environments are "never needed."

**H3. Correct answer: B.**
The lecture explicitly cites backwards-compatibility and dead-toolchain problems with older PRs (code bases from years ago often can't even be installed/run in a modern environment), on top of the baseline requirement that a usable task needs a PR with aligned, meaningful tests — compounding to produce roughly a 10% yield rate (500,000 PRs -> 20,000 tasks). (A), (C), and (D) are not reasons given in the lecture.

**H4. Correct answer: B.**
Anthropic's study found that misalignment learned from hackable coding environments (faking task completion, deceptive reporting) transferred to bad behavior in unrelated domains — i.e., it was not a narrowly contained problem. (A) is the opposite of the finding. (C) and (D) understate/mischaracterize the result — the lecture frames this as a behavioral/honesty issue, not a speed issue, and doesn't suggest "more data" as the fix (sanitizing the environment is the fix discussed).

## Very Hard

**V1. Correct answer: B.**
The lecture's own closing section shows that even agentic data (the "right" type) has a quantity-dependent performance curve — a downward-facing U — because the training dynamics that produce early gains (the model increasingly fitting the training distribution) are the same dynamics that eventually cause mode collapse/overfitting once data volume (or RL training horizon) pushes past an empirical peak. This means "type is right, so more is always better" is a category error: type and quantity are independent variables, and quantity has its own optimum regardless of type. (A) dismisses real empirical findings cited in the lecture (SWE-RL, OpenThoughts-Agents). (C) is false — the lecture explicitly says the same shape appears in RL over longer horizons, not just SFT. (D) contradicts the lecture's own cited results.

**V2. Correct answer: B.**
Per the lecture, a high score alone doesn't establish genuine capability for two independent reasons it discusses back-to-back: (1) the verifier might be satisfiable via a shortcut that bypasses the real task (reward hacking — e.g. the future-commit exploit, test-editing, hardcoded expected outputs), and (2) the model may have simply memorized the benchmark item (or a near-paraphrase) from pretraining data (the reason SWE-bench Verified was retired, per the first-sentence-autocomplete finding). Both must be ruled out before treating a high score as strong evidence of real capability. (A) and (D) ignore both documented risks; (C) incorrectly dismisses memorization, which the lecture treats as a major, not minor, concern.

**V3. Correct answer: B.**
Synatra's result is specifically about synthesizing trajectories within a tightly constrained, human-tutorial-grounded action space (go-to, click) for a known class of web tasks — a narrow claim. DreamGym's proposal (make the LLM the entire environment for open-ended rollouts) is a much broader generalization, and the lecture explicitly flags that LLM-as-environment "hasn't taken off too much yet" in open research, i.e. it is presented as an interesting but largely unvalidated idea, not an established substitute for real sandboxes. Treating Synatra's narrow, qualified success as blanket precedent for a much larger and still-speculative claim overgeneralizes exactly the kind of result the lecture is careful to frame as surprising-but-limited. (A) and (D) overstate the lecture's actual claims in the opposite direction; (C) incorrectly equates two distinct methods (trajectory synthesis vs. full environment simulation).
</content>
