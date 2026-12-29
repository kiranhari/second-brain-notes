---
title: "Lecture 13 - Quiz"
tags: [practice, quiz, cs329z, lecture13]
---

# Lecture 13 — Quiz

No answers here — see [[Lecture 13 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what is the main reason unit tests are described as behaving like "fossil fuel" in benchmark and RL settings?
A. They are expensive to generate the first time
B. Once models saturate them, they stop providing discriminative or RL signal
C. They require constant human supervision to run
D. They cannot be run more than once per model

**M2.** Which pair of grader types does the lecture say the main cost/flexibility table compares, alongside LLM-as-a-judge?
A. Unit tests and human annotation
B. Reward models and reinforcement learning
C. BLEU score and ROUGE score
D. Position bias and length bias

**M3.** What does pass@k measure, as defined in the lecture?
A. The probability that every one of k rollouts succeeds
B. The probability that at least one of k rollouts succeeds
C. The average score across all rollouts
D. The number of rollouts needed to guarantee success

**M4.** What specific example does the lecture give of "unnatural text" as a mild form of reward hacking?
A. A model refusing to answer a question at all
B. A model generating a summary that repeats the same sentence multiple times, scored higher than a single clean sentence
C. A model writing code with no comments
D. A model translating a sentence incorrectly

**M5.** What is the main limitation of unit tests that the lecture calls "reductive"?
A. They run too slowly to be practical
B. They may not cover the full solution space a correct answer could take
C. They always require a human to write them
D. They cannot be used for coding tasks

## Hard

**H1.** The lecture describes ProgramBench's approach to verification for implementing tools like FFmpeg or jq. What specifically distinguishes its unit tests from a more constraining, function-level unit test?
A. ProgramBench doesn't use unit tests at all, only human graders
B. ProgramBench verifies against the compiled executable's invocation behavior, not the source code's internal structure
C. ProgramBench only checks whether the code compiles, not whether it behaves correctly
D. ProgramBench requires the model to use a specific programming language

**H2.** According to the lecture's discussion of GDPval and Co-Gym, why do these benchmarks use human graders instead of unit tests?
A. Human graders are cheaper than writing unit tests for these tasks
B. The solution space is too large and subject to individual worker execution to encode as deterministic checks, short of making the problem statement itself overly prescriptive
C. Unit tests cannot be run on spreadsheets or slide decks for technical reasons
D. The tasks require real-time grading, which only humans can provide

**H3.** What did the paper "The SWE-Bench Illusion," as discussed in the lecture, find about verification on SWE-bench tasks?
A. Models always fail SWE-bench tasks regardless of verification quality
B. A model-proposed solution can pass a partial test suite while actually failing when run against the repository's full test suite
C. SWE-bench's verification is too strict and rejects all correct solutions
D. Human graders disagree with unit test results on SWE-bench more often than models do

**H4.** In the lecture's discussion of position bias (via the Chatbot Arena/MT-Bench paper), how is "consistency" specifically measured?
A. By checking if the judge gives the same score on the exact same input twice
B. By the percentage of cases where swapping which answer is shown as A vs. B still results in the same preferred answer being chosen
C. By how often the judge agrees with a majority vote of five other judges
D. By whether the judge's score correlates with the length of the response

## Very Hard

**V1.** The lecture describes two distinct architectures for agent-trajectory judging: caption-then-reason and direct vision-judging. Based on the lecture's description, what is the core structural difference between them?
A. Caption-then-reason uses a weaker VLM to describe screenshots in text, which a separate language model then reasons over; direct vision-judging has one strong vision model evaluate the trajectory's visuals directly, with no intermediate captioning step
B. Caption-then-reason only works for web tasks; direct vision-judging only works for coding tasks
C. Caption-then-reason requires human-written captions; direct vision-judging is fully automated
D. They are the same architecture with different names used by different papers

**V2.** A benchmark reports: Model A averages 60% across 5 rollouts per task (consistently moderate performance on every task), and Model B also averages 60% across 5 rollouts per task (but succeeds dramatically on some tasks and fails completely on others). Based on the lecture's pass@k/pass^k framework, which statement about their relative pass@5 and pass^5 scores is most accurate?
A. Both metrics will be identical for A and B since their averages are identical
B. Model B is likely to show a higher pass@5 (more likely to succeed at least once on tasks where it's capable) and a lower pass^5 (less likely to succeed on every single rollout) compared to Model A, despite the identical average
C. Model A will always have a higher pass@5 than Model B regardless of the distribution of successes
D. pass@5 and pass^5 cannot be computed from rollout data alone; they require knowing the model's training data

**V3.** The lecture's WebVoyager discussion describes using a language-model agent's "random walk" on a real website as the verification mechanism for recreating that website. Based on the lecture's explanation, why is this necessary instead of writing unit tests directly against the original source code?
A. Unit tests are always slower than agent-based verification
B. The original source code (e.g., Airbnb's) is not available/accessible, so the only observable ground truth is the public-facing website itself, which an agent's logged trajectory can capture and make replayable against a model's attempted recreation
C. Websites change too frequently for unit tests to ever be written
D. Random walks are required by law for web-scraping benchmarks
