---
title: "Lecture 12 - Quiz"
tags: [practice, quiz, cs329z, lecture12]
---

# Lecture 12 — Quiz

No answers here — see [[Lecture 12 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what are the two major components that every agent benchmark decomposes into?
A. Training data and test data
B. Task formulation (problem statement, environment, verification) and evaluation protocol (harness, attempts, stopping criteria, model settings)
C. The leaderboard and the paper
D. The model and the GPU cluster it runs on

**M2.** What does "benchmaxing" refer to, per the lecture?
A. Running a benchmark at the maximum possible token budget
B. Hyperfitting/overoptimizing a system specifically to post a good benchmark number, potentially at the cost of general quality
C. The theoretical maximum score achievable on any benchmark
D. Combining multiple benchmarks into one umbrella suite like MMLU

**M3.** Why does an Elo-based benchmark like Chatbot Arena resist saturation better than a static exam-style benchmark, according to the lecture?
A. Because Elo benchmarks have infinitely many questions
B. Because a model's score is capped by its strongest opponent rather than by a fixed point total, so the ceiling rises as stronger models enter the pool
C. Because Elo benchmarks are always harder to begin with
D. Because human annotators refuse to rate models that score too high

**M4.** In the SWE-fficiency example, what does the benchmark's continuous reward represent?
A. The number of lines of code changed
B. A ratio of the model's achieved speedup against a human-expert reference speedup
C. The number of turns the agent took
D. A binary pass/fail with no intermediate values

**M5.** Per the lecture's Q&A on harnesses, what did the lecture say about whether a benchmark must require one specific scaffold?
A. All benchmarks legally require exactly one harness
B. It's ultimately up to the benchmark designer — some tether a specific harness, while others like SWE-bench and Terminal-Bench allow multiple harnesses on their public leaderboards
C. Harness choice has no effect on reported scores
D. Only mini-SWE-agent is ever used for any benchmark

## Hard

**H1.** The lecture describes SWE-bench's own evolution from a non-agentic to an agentic benchmark. What specifically changed, and why does the lecture call the earlier version "not an agent"?
A. The verification method changed from unit tests to LLM-as-a-judge
B. Originally, BM25 retrieval fed fixed candidate files to a language model for a single fixed edit step (a scripted workflow); the agentic version puts the model in a terminal where it decides its own next steps, so the earlier version lacked model-driven branching
C. The earlier version used GPT-3.5 and the later version used GPT-4, which is the only difference
D. The dataset size changed from 500 to 2,000 instances

**H2.** According to the lecture's seven-properties framework, what specific tension does Yang identify between "challenging" and "realistic," and what self-critique does he apply to his own CodeClash benchmark?
A. There is no tension; harder always means more realistic
B. Making a task harder (e.g., squashing 200 GitHub issues into one environment) doesn't automatically make it more natural or realistic; Yang applies this to CodeClash by questioning why anyone should care that a model writes a better battle-snake program than another model
C. CodeClash is criticized for being too easy to saturate
D. The tension is specifically about cost, not difficulty or realism

**H3.** The lecture names three strategies for benchmark durability against contamination. What is the key limitation common to all three, as explicitly stated in the lecture?
A. They all require the same proprietary dataset format
B. All three delay contamination rather than permanently ending it — private splits can leak via domain-level transfer, freshly authored tasks contaminate once released and hill-climbed, and live indices are themselves eventually scraped
C. They only work for coding benchmarks, never for web-agent benchmarks
D. They require a minimum of 10,000 tasks to be effective

**H4.** In the lecture's discussion of the Opus 4.5-era "try/except" overfitting example, what was the underlying mechanism that produced this behavior?
A. The model was never trained with any error-handling data at all
B. RL post-training penalized type errors and Unicode-decode errors, so the model learned to superfluously suppress errors with broad exception handlers rather than genuinely avoid them, making benchmark code "pass" by hiding failures
C. The model's context window was too short to see full stack traces
D. This was caused entirely by a bug in the SWE-bench verification script, unrelated to training

**H5.** The lecture distinguishes "easy to run" from "easy to verify" as two separate properties of a good benchmark. Using the lecture's own SWE-bench example, explain the distinction.
A. They are the same property described twice
B. "Easy to run" concerns setup friction (e.g., complex multi-step environment setup); "easy to verify" concerns grading friction — the lecture notes early SWE-bench went largely unused for its first four to five months specifically because its per-instance unit-test suites were slow and poorly parallelized, a verification problem distinct from setup
C. "Easy to run" refers only to GPU cost, and "easy to verify" refers only to human annotation cost
D. The lecture states these two properties are never in conflict with each other

## Very Hard

**V1.** A benchmark designer reports: "Model A scored 90% using best-of-5 attempts on Claude Code at temperature 0.7; Model B scored 75% using single-shot on mini-SWE-agent at temperature 0." Based on the lecture's own framework (sections 10 and 11), what is the most defensible conclusion?
A. Model A is unambiguously the better model, since both scores are accurately reported
B. The comparison is confounded by multiple uncontrolled evaluation-protocol variables (harness, attempt count, temperature) simultaneously, so the capability gap between A and B cannot be isolated from the protocol gap without re-running both under one held-constant protocol
C. Temperature has no effect on agent benchmark scores, so only the harness and attempt count matter
D. Best-of-5 attempts are explicitly disallowed by all benchmark leaderboards, so Model A's score is invalid

**V2.** The lecture argues that as models approach human-ceiling performance, competition-based (Elo/relative) grading may become the more natural way to rate models, versus static ground-truth grading. Based on the lecture's own reasoning (sections 4, 9, and 13), what specific property of human-authored static benchmarks breaks down at that inflection point?
A. Static benchmarks become too expensive to host once models are very capable
B. It becomes very difficult for a human to author a task the model cannot already solve, so a fixed reference-solution check stops discriminating between models, whereas a competitive benchmark's difficulty scales automatically with its strongest participant
C. Static benchmarks require more GPUs than relative benchmarks at high capability levels
D. Human annotators are legally barred from grading superhuman model outputs

**V3.** A team builds an OSWorld-style computer-use task by taking a SWE-bench GitHub-issue task and simply placing it inside the OSWorld VM environment unmodified. Based on the lecture's discussion of OSWorld's design discipline (section 13), what is the most likely problem with this task, and why?
A. The task is automatically invalid because OSWorld only supports browser-based tasks
B. The task is a poor fit because the model can simply open a terminal inside the VM and solve it exactly as it would under SWE-bench, never needing to engage the rest of the OS/applications that OSWorld's environment is designed to motivate using
C. The task would be unsolvable because OSWorld has no terminal application at all
D. The task would score artificially low because OSWorld penalizes any terminal usage

**V4.** The lecture states that CodeClash deliberately moves away from unit-test/end-to-end-test verification and toward competitive, Elo-based scoring. Based on the lecture's framing in sections 4 and 13, what specific saturation problem does this design choice address that a sequel-numbered static benchmark (e.g., Terminal-Bench 1 -> 2 -> 3) does not fully solve?
A. Sequel-numbered static benchmarks require less human labor to author than CodeClash
B. A static benchmark's ceiling is fixed at creation time and must be manually replaced with a harder version once saturated; a competitive/Elo benchmark's ceiling rises automatically as new, stronger participants enter, without requiring a new benchmark version to be authored each time
C. CodeClash is immune to the realism critique that the lecture applies to static benchmarks
D. Sequel-numbered benchmarks are always discriminative by construction, while competitive benchmarks never are

**V5.** Given the lecture's own admission that all three durability strategies (private split, freshly authored tasks, live refreshed index) only delay contamination, and its separate admission that harness choice changes scores (section 10), what is the most defensible synthesis about what a reported SOTA benchmark number represents at any single point in time?
A. A permanent, protocol-independent, contamination-proof ground truth about a model's capability
B. A time-bound, protocol-bound snapshot — valid for comparison only against other results using the same evaluation protocol and only until the benchmark's specific durability safeguards (if any) are eventually eroded by contamination
C. A number that, once published, can never be superseded by a harder or more contamination-resistant benchmark
D. A measurement that is entirely independent of which organization ran the evaluation
