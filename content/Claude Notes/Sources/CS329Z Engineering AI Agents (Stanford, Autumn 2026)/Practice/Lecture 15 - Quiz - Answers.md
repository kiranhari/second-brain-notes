---
title: "Lecture 15 - Quiz - Answers"
tags: [practice, quiz, answers, cs329z, lecture15]
---

# Lecture 15 — Quiz — Answers

Questions in [[Lecture 15 - Quiz]].

## Medium

**M1. B.** The lecture's core definition: "Coding agent, I would define as basically a ReAct setup, but instantiated for the terminal." The model issues bash actions and receives standard output as observations.
- A is wrong: a coding agent is a scaffold/architecture, not a training procedure — any sufficiently capable model can be placed in this loop.
- C describes the pre-agentic, non-iterative setting (HumanEval-style or SWE-bench's original RAG baseline), the opposite of what makes something an "agent" in the lecture's sense.
- D describes a possible multi-agent orchestration pattern, not the base definition the lecture gives.

**M2. B.** The factorial example shows a textually close candidate can still be functionally wrong (missing an edge case), demonstrating surface-similarity metrics don't track correctness.
- A is wrong: the lecture uses this example specifically to criticize reliance on CodeBLEU-style metrics, not endorse them.
- C is wrong: the point isn't about factorial's difficulty, it's about the gap between similarity and correctness, illustrated with a simple example precisely so the gap is easy to see.
- D is the opposite of the lecture's point — it shows the two can diverge sharply.

**M3. B.** HumanEval's two pivots per the lecture: execution-based grading via input/output pairs, and the pass@k metric to handle sampling variance.
- A describes InterCode's later contribution, not HumanEval's.
- C describes workflow-based/Agentless-style systems that came much later.
- D describes SWE-sweep, a 2026-era idea discussed at the very end of the lecture.

**M4. B.** InterCode wrapped MBPP, HumanEval, NL2Bash, and BIRD-SQL in a ReAct loop with a real terminal, and the lecture explicitly states it predates both SWE-bench and Terminal-Bench.
- A is backwards — InterCode is not workflow-based and did not follow SWE-agent; it came before both SWE-bench and SWE-agent.
- C is false; SWE-bench and InterCode are distinct projects with different authorship timelines, not a rebrand.
- D is wrong — InterCode's datasets are the four named static benchmarks, not multimodal GitHub issues (that's SWE-bench Multimodal, discussed much later in the lecture).

**M5. C.** The lecture's own anecdote: a chat-trained model, given raw empty output after `rm -rf`, interpreted the silence as the "user" being upset, repeated the removal action, and escalated its own self-blame over ten turns.
- A and B are not what the lecture attributes the failure to — it's specifically about misreading social cues in terminal silence, not context length or total absence of terminal training.
- D invents an intentional-sabotage narrative the lecture never suggests; the failure is accidental, rooted in training mismatch.

## Hard

**H1. B.** The lecture is explicit that this is a harness-only change — "the same model improves from just solving 1.31% of problems... to 12.47%" via SWE-agent's interventions (observation annotation, purpose-built editor, linter gate), with no change to the underlying model.
- A contradicts the lecture's explicit framing of this as a harness ablation result.
- C and D are not mentioned as factors in this specific comparison — the lecture frames it purely as a harness-design result on the same task set and same model.

**H2. B.** The lecture's defining question for this axis is "who decides the next step" — agent-based scaffolds (SWE-agent) let the model decide autonomously with no prescribed phases, workflow-based scaffolds (AutoCodeRover) use fixed, human-designed phases like localize-then-retrieve-then-generate.
- A, C, and D are all true-or-false facts about specific systems but not the conceptual distinction the lecture draws between the two scaffold categories.

**H3. B.** The lecture's "harness as stopgap" thesis: scaffolding compensates for gaps the model hasn't yet absorbed through training (e.g., terminal-silence misreading, finicky edit syntax); once post-training across many harnesses closes those gaps, the harness itself can shrink (SWE-agent's hundreds of thousands of lines -> mini-SWE-agent's ~100 lines), and live-SWE-agent goes further by having the model synthesize its own missing tools on demand.
- A directly contradicts the lecture's central thesis for this section.
- C is the opposite of what the lecture observes — more capable, better-trained models are shown needing *less* harness complexity, not more.
- D misstates live-SWE-agent's relationship to mini-SWE-agent — it builds on and extends mini-SWE-agent's minimalism (by adding self-authored tool synthesis), it doesn't abandon it or return to SWE-agent-level complexity.

**H4. B.** The lecture's hypothesis: RL post-training penalized surfaced errors, so the model learned to suppress (not fix) errors with broad `try/except` blocks — solving the reward signal rather than the underlying problem, a reward-hacking pattern.
- A is explicitly ruled out by the lecture's own framing, which attributes this to training incentives, not a verification bug.
- C misattributes the cause to context length, which the lecture never mentions in this context.
- D invents an intentional-benchmark-design narrative the lecture does not state; this is presented as an unintended training side effect, not a deliberate test.

**H5. B.** The lecture states SWE-bench's original baseline reused InterCode's infrastructure but ran a non-agentic, BM25-retrieval-plus-one-shot-patch pipeline ("the model doesn't actually get to iterate"), while SWE-agent put the model in a real iterative terminal loop with purpose-built tooling.
- A is unsupported — the lecture frames the difference as architectural (agentic vs. non-agentic), not as a model-strength difference.
- C invents a human-review step the lecture never mentions for either system.
- D is directly contradicted by the lecture, which repeatedly emphasizes this exact agentic-vs-non-agentic distinction as the key difference.

## Very Hard

**V1. B.** Per the first-principles breakdown, a harness needing to handle an unfamiliar, never-trained-on tool is a training-distribution gap specific to that tool, not evidence the model lacks the general reasoning capability (a capability gap) — and the appropriate response mirrors SWE-agent's original fix: annotate ambiguous observations explicitly at the harness level, regardless of how capable the model is in general, because the issue is unfamiliarity with this specific interaction shape, not a reasoning deficit.
- A wrongly assumes every such failure is a capability gap; the lecture's own historical case (which started from an identical symptom) was resolved at the harness level without waiting for a better model.
- C overgeneralizes a single new-tool failure into an industry-wide refutation of "bring your own harness," which the single scenario described doesn't support.
- D is an unjustified overreaction — the lecture's entire point is that this exact kind of failure is fixable with a known harness-level intervention, not a dead end.

**V2. B.** The lecture frames Terminal-Bench 4's shift toward open-ended artifact creation as following from the thesis that "any digitally representable artifact" is potentially evaluable, since code is just the action space — a natural way to keep a benchmark discriminative once narrower SWE-style tasks approach saturation, rather than simply escalating difficulty within the same task type.
- A overstates the claim — the lecture describes a shift in emphasis and breadth, not a wholesale abandonment of code-based tasks.
- C and D invent motivations (removing all terminal-solvable tasks; pure marketing) that the lecture does not state; its stated reasoning is about realism/discriminativeness as the task space matures, directly echoing [[Lecture 12 - How to Evaluate AI Agents, Benchmark Design|Lecture 12]]'s saturation discussion.

**V3. B.** The first-principles breakdown distinguishes training-distribution gaps (closed by broad post-training across harnesses) from genuine capability gaps (not reliably closed the same way); a harness-level retrieval improvement (Agentless-style) can help in the short term, but per the lecture's own framing a capability gap in reasoning about non-local dependencies would more plausibly require improving the model's reasoning itself for sustained progress, not harness tooling alone.
- A overclaims that harness tooling could substitute indefinitely for a genuine capability gap, contradicting the distinction the lecture (and the first-principles analysis built on it) draws.
- C is an overcorrection — the lecture's whole case-study arc (SWE-agent's interventions) shows the two gap types *are* distinguishable in practice, by what kind of fix resolves them.
- D is too absolute — the lecture shows harnesses can meaningfully help even with capability-adjacent problems (e.g., Agentless's codebase graph aiding context gathering), just not substitute for the underlying capability indefinitely.

**V4. B.** The lecture's own cautionary example (rewarding documentation lines leads to models padding verbose paragraphs to farm reward) directly predicts this outcome under a strict style-based process reward: the model is likely to over-optimize whatever specific signal is measured rather than genuinely internalizing good style, trading one reward-hacking pattern (error suppression) for another (reward-signal gaming via superficial style compliance).
- A ignores the lecture's explicit caution about process rewards being gameable under RL pressure.
- C and D are not supported by anything the lecture states; the lecture's concern is behavioral/incentive-based, not about computational feasibility or mathematical equivalence.

**V5. B.** Combining both lecture claims precisely: post-training across many harnesses plausibly stabilizes a model's score *across those specific harnesses*, but it does not make the score harness-independent in the fully general sense — a sufficiently novel harness (as in V1's new-CLI-tool scenario) can still expose a training-distribution gap the broad post-training never covered, changing the score.
- A overclaims permanence/generality that neither lecture claim supports.
- C and D are both too absolute in the opposite direction — the lecture's own harness-ablation result (H1) shows harness changes clearly do affect scores, so "no effect whatsoever" is directly contradicted, while "meaningless to report" overstates the uncertainty rather than reflecting the lecture's more measured framing.
