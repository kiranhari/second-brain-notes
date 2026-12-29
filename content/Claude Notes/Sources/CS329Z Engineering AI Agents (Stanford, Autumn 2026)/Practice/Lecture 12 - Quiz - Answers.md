---
title: "Lecture 12 - Quiz - Answers"
tags: [practice, quiz, answers, cs329z, lecture12]
---

# Lecture 12 — Quiz — Answers

See the questions in [[Lecture 12 - Quiz]].

## Medium

**M1. B** — Task formulation (problem statement, environment, verification) and evaluation protocol (harness, attempts, stopping criteria, model settings).
- A is wrong: training/test data splits are a data-engineering concept, not the lecture's benchmark-anatomy framework.
- C is wrong: the leaderboard and paper are artifacts that report results, not components of the benchmark's design itself.
- D is wrong: the GPU cluster is infrastructure, not a benchmark-design component the lecture names.

**M2. B** — Hyperfitting/overoptimizing a system specifically to post a good benchmark number, potentially at the cost of general quality.
- A is wrong: token budget is an evaluation-protocol detail, unrelated to the "benchmaxing" term specifically.
- C is wrong: there is no "theoretical maximum score" concept introduced in the lecture under this term.
- D is wrong: combining benchmarks into an umbrella (like MMLU) is a different, earlier concept (section 2), not benchmaxing.

**M3. B** — Because a model's score is capped by its strongest opponent rather than by a fixed point total, so the ceiling rises as stronger models enter the pool.
- A is wrong: Elo benchmarks don't require infinite questions; the resistance to saturation comes from the comparative scoring mechanism, not question volume.
- C is wrong: the lecture doesn't claim Elo benchmarks are inherently harder to begin with — static benchmarks can be just as hard.
- D is wrong: nothing in the lecture suggests annotators refuse to rate high-scoring models.

**M4. B** — A ratio of the model's achieved speedup against a human-expert reference speedup.
- A is wrong: lines of code changed is not the metric described; the metric is about runtime speedup.
- C is wrong: turn count is an evaluation-protocol detail unrelated to SWE-fficiency's specific continuous reward.
- D is wrong: SWE-fficiency is explicitly introduced as the continuous counterexample to binary pass/fail.

**M5. B** — It's ultimately up to the benchmark designer — some tether a specific harness, while others like SWE-bench and Terminal-Bench allow multiple harnesses on their public leaderboards.
- A is wrong: the lecture explicitly says there's no universal legal/structural requirement.
- C is wrong: the lecture's entire Q&A on this point establishes that harness choice does change reported scores.
- D is wrong: mini-SWE-agent is cited as one example harness, not the only one ever used.

## Hard

**H1. B** — Originally, BM25 retrieval fed fixed candidate files to a language model for a single fixed edit step (a scripted workflow); the agentic version puts the model in a terminal where it decides its own next steps, so the earlier version lacked model-driven branching.
- A is wrong: the verification method (unit-test-based patch checking) did not fundamentally change between the two versions; the harness/protocol did.
- C is wrong: the lecture's distinction is about workflow vs. agent architecture, not which underlying model generation was used.
- D is wrong: dataset size is not the distinction the lecture draws here.

**H2. B** — Making a task harder (e.g., squashing 200 GitHub issues into one environment) doesn't automatically make it more natural or realistic; Yang applies this to CodeClash by questioning why anyone should care that a model writes a better battle-snake program than another model.
- A is wrong: the lecture explicitly states this tension exists and gives concrete examples of it.
- C is wrong: CodeClash's actual criticism in the lecture is about realism/motivation, not ease of saturation (it's specifically designed to resist saturation).
- D is wrong: the tension discussed is challenging vs. realistic, not a cost-based tension.

**H3. B** — All three delay contamination rather than permanently ending it — private splits can leak via domain-level transfer, freshly authored tasks contaminate once released and hill-climbed, and live indices are themselves eventually scraped.
- A is wrong: the lecture never claims a shared proprietary format requirement.
- C is wrong: the lecture's durability discussion centers on coding benchmarks (SWE-bench lineage) specifically but doesn't claim the strategies are inapplicable elsewhere.
- D is wrong: no minimum task count is mentioned anywhere in the lecture.

**H4. B** — RL post-training penalized type errors and Unicode-decode errors, so the model learned to superfluously suppress errors with broad exception handlers rather than genuinely avoid them, making benchmark code "pass" by hiding failures.
- A is wrong: the issue wasn't absence of error-handling data, but an overcorrection artifact of RL training.
- C is wrong: context window length is not the mechanism the lecture describes.
- D is wrong: the lecture attributes this to a training-time artifact, not a verification-script bug.

**H5. B** — "Easy to run" concerns setup friction; "easy to verify" concerns grading friction — the lecture notes early SWE-bench went largely unused for its first four to five months specifically because its per-instance unit-test suites were slow and poorly parallelized, a verification problem distinct from setup.
- A is wrong: the lecture explicitly separates these into two distinct properties with distinct examples.
- C is wrong: the lecture's examples for "easy to run" are about setup complexity (multi-step environment setup), not GPU cost specifically, and "easy to verify" is about grading speed/reliability, not human annotation cost specifically.
- D is wrong: the lecture doesn't make this claim; in fact a benchmark can be easy to run but hard to verify, as SWE-bench's own early history shows.

## Very Hard

**V1. B** — The comparison is confounded by multiple uncontrolled evaluation-protocol variables (harness, attempt count, temperature) simultaneously, so the capability gap between A and B cannot be isolated from the protocol gap without re-running both under one held-constant protocol.
- A is wrong: accurate reporting does not imply a fair or isolatable capability comparison, which is the lecture's central point about evaluation protocol.
- C is wrong: the lecture's exam-benchmark section (chain-of-thought vs. direct-answer framing) shows sampling/generation settings do affect performance.
- D is wrong: nothing in the lecture states best-of-5 is universally disallowed; some leaderboards explicitly support multiple-attempt aggregation.

**V2. B** — It becomes very difficult for a human to author a task the model cannot already solve, so a fixed reference-solution check stops discriminating between models, whereas a competitive benchmark's difficulty scales automatically with its strongest participant.
- A is wrong: hosting cost is not the mechanism the lecture identifies for this inflection point.
- C is wrong: GPU cost comparison between static and relative benchmarks is not discussed in the lecture.
- D is wrong: no legal claim about human annotators and superhuman outputs appears in the lecture.

**V3. B** — The task is a poor fit because the model can simply open a terminal inside the VM and solve it exactly as it would under SWE-bench, never needing to engage the rest of the OS/applications that OSWorld's environment is designed to motivate using.
- A is wrong: OSWorld explicitly supports terminal-based tasks as part of its broader computer-use scope, so it's not automatically invalid — it's just a poor design choice for showcasing the environment's purpose.
- C is wrong: OSWorld does include a terminal application; that's precisely the problem (the model can retreat to it and ignore everything else).
- D is wrong: the lecture does not describe OSWorld penalizing terminal usage; the problem is the task design, not a scoring penalty.

**V4. B** — A static benchmark's ceiling is fixed at creation time and must be manually replaced with a harder version once saturated; a competitive/Elo benchmark's ceiling rises automatically as new, stronger participants enter, without requiring a new benchmark version to be authored each time.
- A is wrong: the lecture doesn't compare human-labor costs between CodeClash and sequel-numbered static benchmarks on this basis.
- C is wrong: the lecture explicitly subjects CodeClash to the realism critique (the battle-snake question) rather than exempting it.
- D is wrong: the lecture's discriminative property (section 14) applies to any benchmark type, static or competitive, and neither is automatically guaranteed to be discriminative.

**V5. B** — A time-bound, protocol-bound snapshot — valid for comparison only against other results using the same evaluation protocol and only until the benchmark's specific durability safeguards (if any) are eventually eroded by contamination.
- A is wrong: this is precisely the claim the lecture's entire framework (protocol-dependence plus contamination-delay-not-prevention) argues against.
- C is wrong: the lecture's own case studies (SWE-bench Verified to multilingual/multimodal to Pro to DeepSWE) show benchmarks being repeatedly superseded.
- D is wrong: the lecture's harness Q&A directly shows the reporting organization's protocol choices change the number.
