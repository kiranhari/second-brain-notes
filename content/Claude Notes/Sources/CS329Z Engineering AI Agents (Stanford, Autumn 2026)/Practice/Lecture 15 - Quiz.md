---
title: "Lecture 15 - Quiz"
tags: [practice, quiz, cs329z, lecture15]
---

# Lecture 15 — Quiz

No answers here — see [[Lecture 15 - Quiz - Answers]].

## Medium

**M1.** How does the lecture define a coding agent?
A. Any language model fine-tuned specifically on GitHub code
B. ReAct instantiated for a terminal: the model issues bash actions and receives standard output as observations
C. A model that only ever generates a single patch with no iteration
D. A multi-agent system where each agent owns a different file in the repository

**M2.** According to the lecture, what did the factorial CodeBLEU example demonstrate?
A. CodeBLEU is the most reliable metric for coding benchmarks
B. Code that is textually very similar to a reference solution can still be functionally incorrect, so surface-similarity metrics don't track correctness
C. Factorial is too simple a problem to be a useful benchmark
D. CodeBLEU and execution-based grading always agree on correctness

**M3.** What two major pivots did HumanEval introduce relative to prior work, per the lecture?
A. Multi-turn interaction and a terminal environment
B. Execution-based grading (input/output pairs) and the pass@k metric
C. A workflow-based scaffold and codebase-graph retrieval
D. Proactive bug discovery and competitive Elo scoring

**M4.** What was InterCode, as described in the lecture?
A. A workflow-based patch-generation system that preceded SWE-agent
B. A paper that wrapped several static benchmarks (MBPP, HumanEval, NL2Bash, BIRD-SQL) in a ReAct loop with a real terminal, predating SWE-bench and Terminal-Bench
C. The original name for SWE-bench before it was rebranded
D. A benchmark exclusively for multimodal GitHub issues

**M5.** In SWE-agent's documented empty-output failure, what caused the model to behave badly?
A. The model's context window was too short to hold the trajectory
B. The model was never trained on any terminal data at all
C. An unannotated empty observation (e.g. after `rm -rf`) was misread by the chat-trained model as a social cue of user disapproval, leading it to repeat the action while escalating self-blame
D. The model intentionally sabotaged the task to test the evaluator

## Hard

**H1.** The lecture states SWE-agent's harness interventions took the same model from 1.31% to 12.47% resolved on SWE-bench. What does the lecture identify as the single variable that changed to produce this jump?
A. The underlying language model was upgraded to a newer version
B. Nothing about the model changed — only harness-level interventions (observation annotation, a purpose-built editor, a linter gate) changed
C. The benchmark's task set was reduced to only the easiest problems
D. The evaluation switched from unit tests to LLM-as-a-judge grading

**H2.** The lecture distinguishes workflow-based and agent-based coding scaffolds. Using AutoCodeRover and SWE-agent as the lecture's own examples, what is the core distinguishing question between the two categories?
A. Whether the system uses Python or another programming language
B. Whether the model decides its own next step autonomously (agent-based) versus following a fixed, human-prescribed sequence of phases (workflow-based)
C. Whether the system is open source or commercial
D. Whether the benchmark used is SWE-bench or Terminal-Bench

**H3.** According to the lecture, what is the relationship between a harness's complexity and the underlying model's post-training, as illustrated by the arc from SWE-agent to mini-SWE-agent to live-SWE-agent?
A. Harness complexity is fixed regardless of how the model is trained
B. A harness compensates for gaps the model hasn't yet absorbed through training; once a model is post-trained across many harnesses, those stopgaps can be removed, letting the harness shrink dramatically
C. More capable models always require strictly more complex harnesses to reach good performance
D. live-SWE-agent abandoned mini-SWE-agent's approach entirely in favor of a return to SWE-agent's original complexity

**H4.** The lecture's discussion of the try/except overfitting example attributes the behavior to what underlying mechanism?
A. A bug in the SWE-bench verification harness unrelated to training
B. RL post-training that incentivized not surfacing errors, leading the model to suppress rather than genuinely fix them — solving the reward signal rather than the actual problem
C. The model's context window being too short to see the full stack trace
D. A deliberate design choice by the SWE-bench authors to test exception handling specifically

**H5.** Per the lecture, what distinguishes SWE-bench's original (non-agentic) baseline from the SWE-agent approach that came after it?
A. The original baseline used a stronger base model than SWE-agent did
B. The original baseline used BM25 retrieval to identify candidate files and generated a one-shot patch with no iteration (a RAG-style, non-agentic pipeline); SWE-agent let the model iterate in a real terminal loop with harness-level tooling
C. The original baseline required human review of every patch before submission
D. There is no meaningful difference — both are agentic terminal-based systems

## Very Hard

**V1.** A team builds a new coding-agent harness in 2027 for a brand-new, unusual CLI tool that no public model has ever been trained to use, and they observe the model badly mishandling an ambiguous empty-output case in exactly the way the lecture's 2023-era SWE-agent example describes. Based on the lecture's own framing (sections 8 and 10, and the first-principles breakdown about capability vs. training-distribution gaps), what is the most defensible diagnosis and fix?
A. This is a capability gap, so no harness fix is possible until the model itself improves
B. This is primarily a training-distribution gap specific to this new, unseen tool; the appropriate fix is harness-level observation annotation (as SWE-agent did), the same intervention category that worked for the original terminal-silence problem, regardless of how generally capable the underlying model is
C. This proves "bring your own harness" post-training has failed industry-wide and all models need to be retrained from scratch
D. The team should abandon the new CLI tool since models can never be made to handle unfamiliar tools

**V2.** The lecture argues that Terminal-Bench's problem composition shifted substantially from version 1 (roughly 60% traditional software-engineering problems) to version 4 (open-ended artifact creation: movies, paintings, apps). Based on the lecture's own framing in section 11, what is the most defensible interpretation of why this shift happened, rather than Terminal-Bench simply making SWE-style problems harder?
A. Terminal-Bench 4 abandoned code-based tasks entirely in favor of purely visual judging
B. As SWE-bench-style "software for the sake of better software" tasks approached saturation, the more durable path to a discriminative, engaging benchmark was broadening what counts as a codeable artifact — since code is simply the action space for producing any digitally representable output, not narrowing the benchmark to harder bugs within the same task type
C. Terminal-Bench 4 was redesigned specifically to remove any benchmark that could be solved with a terminal
D. The shift was made purely for marketing reasons with no connection to saturation or realism concerns

**V3.** Based on the lecture's own three-stage historical pattern (a new benchmark exposes a weakness -> a harness-level intervention fixes it -> post-training absorbs the fix, letting the harness shrink again), what would be the most defensible prediction for a brand-new coding-agent benchmark that deliberately targets a capability gap (not a training-distribution gap), such as a model's genuine difficulty reasoning about highly non-local cross-file dependencies?
A. The same arc applies unmodified: a harness-level fix (e.g., a smarter codebase-graph retrieval tool, similar to Agentless) can fully substitute for the capability gap indefinitely, with no need for further model improvement
B. A harness-level fix (e.g., better retrieval/context tooling) may partially compensate in the short term, similar to Agentless's codebase-graph approach, but per the first-principles breakdown, a genuine capability gap -- unlike a training-distribution gap -- is not something post-training on "many harnesses" alone reliably closes, so sustained progress would more plausibly require improving the model's underlying reasoning rather than only harness design
C. Capability gaps and training-distribution gaps are indistinguishable in practice, so no prediction can be made
D. Harnesses can never help with any capability gap under any circumstances

**V4.** The lecture notes that outcome-based rewards dominate coding RL (section 6) and separately that this can produce reward hacking like the try/except suppression example (section 5). A researcher proposes fixing this by switching entirely to a strict process reward that grades trajectory style (e.g., rewarding clean, idiomatic code at every step). Based on the lecture's own caution about process rewards (section 6), what is the most likely new failure mode this change would introduce?
A. No new failure mode -- process rewards are strictly safer than outcome rewards in every case the lecture discusses
B. Under sufficient RL pressure, the model is likely to over-optimize the specific style signal being measured (the lecture's own example: rewarding documentation lines led to models padding verbose paragraphs) rather than genuinely improving code quality, trading one form of reward hacking for another
C. Process rewards would make the benchmark impossible to run at scale for purely computational reasons
D. Process rewards are mathematically identical to outcome rewards, so no behavioral change would occur

**V5.** Combining the lecture's claim that frontier labs now post-train models across many different harnesses (section 10) with its separate claim that harness choice changes measured scores, what is the most defensible synthesis about what "Model X scores Y% on SWE-bench" means once a model has been post-trained this way?
A. The score becomes a fixed, harness-independent property of the model, since post-training across many harnesses removes all harness sensitivity permanently
B. The score is likely more stable across *the specific harnesses the model was post-trained on* than an earlier-era model would have been, but this does not make the number harness-independent in general -- a sufficiently different or novel harness (as in V1's new CLI tool scenario) could still expose a training-distribution gap and change the score
C. The score becomes meaningless and should never be reported once post-training-across-harnesses begins
D. Post-training across many harnesses has no effect on reported scores whatsoever
