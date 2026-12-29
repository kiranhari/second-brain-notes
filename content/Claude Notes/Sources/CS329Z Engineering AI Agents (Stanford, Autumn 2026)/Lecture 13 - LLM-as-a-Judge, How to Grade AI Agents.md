---
title: "Lecture 13 — LLM-as-a-Judge: How to Grade AI Agents"
book: "[[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - MOC|CS329Z Engineering AI Agents]]"
chapter: 13
tags: [book-notes, ai-agents, agentic-systems, evaluation, llm-as-judge, course-notes]
status: done
---

# Lecture 13 — LLM-as-a-Judge: How to Grade AI Agents

> [!cite] Source reference
> *Stanford CS329Z: Engineering AI Agents (Autumn 2026)*, Lecture 13: "LLM-as-a-Judge: How to Grade AI Agents." Instructor: John Yang (PhD student at Stanford, lead creator of SWE-bench and SWE-agent, first author of SWE-smith). Video: [Stanford CS329Z Lecture 13 — YouTube](https://www.youtube.com/watch?v=J61-q-mk9y0), recorded 11 Nov 2026, published 28 Nov 2026. Course site: https://cs329z.stanford.edu/. Readings: Grace et al., "Demystifying Evals for AI Agents" (Anthropic, 2026); Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena" (NeurIPS 2023); Ryan et al., "AutoMetrics: Approximate Human Judgements with Automatically Generated Evaluators" (ICLR 2026). Fetched (full transcript extracted) 2026-12-29. This note is built from the lecture's full transcript, not a secondhand summary.

> [!summary] One-line takeaway
> Verification is the make-or-break layer of any benchmark, and the three grader types — unit tests, humans, and LLMs-as-judges — trade cost and speed against flexibility and nuance in a strict hierarchy, but the LLM judge inherits the biases of the human preferences it was built to mimic (position, length, self-preference) and is still, out of the box, surprisingly bad at the one thing agent evaluation most needs it for: telling whether a trajectory actually succeeded.

## Why this matters
This is Lecture 13 of 18 — the direct continuation of [[Lecture 12 - How to Evaluate AI Agents, Benchmark Design|Lecture 12]]'s task-formulation/evaluation-protocol split. Lecture 12 named verification as one of the three building blocks of a benchmark; this lecture zooms all the way into that one block and asks the question Lecture 12 deferred: once you've decided *what* to check, who or what actually does the checking, and how much can you trust it? The lecture's second half (biases, trajectory judging, pass@k vs. pass^k) is also the direct intellectual ancestor of [[Lecture 14 - AI Agent Safety, Prompt Injection and Guardrails|Lecture 14]]'s safety material — a judge that systematically prefers longer or first-shown answers is a small-scale preview of the kind of unintended optimization target the course keeps returning to.

## Direct quotes from the source
> [!quote] On why verification quality is not a solved problem
> "You want your verification to ultimately grade things that are actually correct to be marked as correct and the things that are wrong to be actually marked as wrong. Conceptually, this sounds very, very simple. In practice, it is important to pay attention to this."

> [!quote] On unit tests as "fossil fuel"
> "Once those tests are used, it's not going to give you RL signal anymore. In benchmark land, it's not going to give you the discriminatory signal you're looking for anymore."

> [!quote] On the tug-of-war between prescriptiveness and comprehensiveness
> "By virtue of making the verification for unit testing work, your problem statement suddenly become super prescriptive... you can break out of it by having a human judge in the loop, because human grading, we're treating it essentially as we're the oracles of what we want done. But then, of course, we're very expensive."

> [!quote] On "unnatural text" as a mild form of reward hacking
> "The model could just say, OK, I'm learning to generate a summarization where I just repeat the same sentence over and over again... for some reason, the LLM judge is going to grade something repeated three times better than that single sentence."

> [!quote] On the current state of agent-trajectory judging
> "Models are actually not particularly good out of the box at determining, given a trajectory, did the model succeed at the task? So this judgment against trajectory stuff did not work as well as we thought immediately."

> [!quote] On there being no universally correct nondeterminism metric
> "At the end of the day, the point of this is to communicate there's not actually one right answer for which metric to report. It's very catered to the type of task that you're evaluating the model on."

## The chapter in full (so you never need to go back to the source)

### 1. Introduction and lecture overview (0:00–4:10)
Yang recaps Lecture 12's three building blocks of a benchmark — environment, problem statement, verification — and announces today's focus: zooming all the way into verification. The lecture's roadmap, in order: (1) why verification matters at all; (2) the three grader types (unit tests, human annotation, LLM-as-a-judge) and their cost/speed/flexibility trade-offs; (3) thirty minutes tracing LLM-as-a-judge's lineage — from a stand-in for BLEU/ROUGE, to a stand-in for human preference (which feeds RLHF), to a stand-in for human *action* (agent-as-a-judge evaluating trajectories); (4) known biases in LLM judges and how to validate against them; (5) nondeterminism — once you've run a model multiple times on a task, how do you report the result (pass@k vs. pass^k)?

### 2. Why verification quality matters (4:10–11:04)
Homework 2 (Harbor tasks across HumanEval, SWE-bench, and Terminal-Bench) motivates the section directly: these three benchmarks represent the broader lineage of coding benchmarks since 2021, and almost all of them verify with unit tests, because coding is naturally test-driven and unit tests are deterministic — once generated, you never have to pay a human or a model again to regrade. Tau-bench's simulated-user tasks and BrowseComp's exact-match tasks both reduce cleanly to unit-test-style checks (e.g., check the database row's final status).

But unit tests are not comprehensive, for two structural reasons: (1) **many tasks have no single reference solution** — instruction-following and open-ended Chatbot-Arena-style questions are grading-fickle by nature; (2) **the "correct" answer can itself drift over time** — a web-browsing action run today returns different results than the same action run years ago, so grading needs to be robust to non-deterministic, evolving ground truth, not just to model output.

Verification quality is also a genuine, demonstrated failure point, echoing the earlier reward-hacking theme: the paper "The SWE-Bench Illusion" found that a model-proposed solution can pass SWE-bench's partial test suite while actually failing when run against the repository's full test suite — because some repos have slow, flaky, or overfit native tests, a grader that only runs a subset can mark a wrong solution as correct. The opposite failure also happens: Anthropic's Opus 4.5 release blog reported a case on Tau²-bench where the model found a genuinely good solution that the verification simply hadn't anticipated and so marked as a fail. Yang's framing: none of these evaluation concepts are individually hard, but they require constant checklist discipline.

### 3. Run-to-run variance and choosing a metric (11:04–15:02)
Even at temperature zero, long-horizon agentic tasks show real run-to-run nondeterminism (the underlying math is covered in more canonical language-modeling courses; here it's taken as a given abstraction). If you run a model 5 times on a task and get a mix of successes and failures, there are three ways to report that:
- **Average** — works cleanly for binary (0/1) rewards, but for continuous rewards it obscures whether every run scored 40% or two runs scored 100% and three scored 0%.
- **pass@k** — did the model solve the task *at least once* in k attempts? Appropriate for extremely hard, low-stakes-on-reliability tasks (Yang's example: a Millennium Prize-level math problem — solving it once, ever, is already remarkable; nobody cares about the 60% of attempts that fail). This is what HumanEval originally introduced pass@k for.
- **pass^k** — did the model solve the task *in every one* of k attempts? Appropriate when reliability, not peak capability, is what matters — Yang's example is customer service, where succeeding once out of five tries on the same user query is a bad outcome, not a good one. This is the metric τ-bench pilots.
As k grows, pass@k trends upward (more chances to succeed at least once) while pass^k trends downward (more chances to fail at least once) — plotting both against a fixed per-run success rate makes the gap concrete. There is no universally correct choice; it depends entirely on whether the task's real-world cost structure rewards occasional brilliance or demands consistent reliability.

### 4. Three grader types and unit-test graders (15:02–23:55)
The lecture's central table: **unit tests**, **human annotation**, and **LLM-as-a-judge**, compared on cost and speed (left as an exercise for students to fill in the remaining dimensions — flexibility and nuance are the two Yang develops in depth).

Unit tests, developed further: code is highly expressive, so a creative verification designer can get a surprising amount of task variety out of pure unit testing. Two concrete illustrations of *where* verification sits in the abstraction hierarchy:
- **Function-level constraint**: write a unit test asserting a specific function/class/method signature behaves a given way (e.g., implement Fibonacci with this exact method header) — this constrains the *implementation*, not just the output.
- **ProgramBench's compiled-executable constraint**: the model implements something like FFmpeg, jq, or grep from scratch; verification compiles the model's codebase into an executable and asserts on the executable's *behavior* (invocation + flags + output), not on the source code's shape. This is "one level of abstraction up" — a way to loosen prescriptiveness when a task's verification feels too implementation-constraining, without abandoning unit testing altogether.

Unit testing's two core weaknesses, independent of how cleverly it's designed:
- **Staticness / lack of flexibility**: once models saturate a benchmark's unit tests, those tests stop providing useful signal — in RL training, they stop giving reward signal; in benchmarking, they stop discriminating between models. SWE-bench Verified, SWE-bench Multilingual, Terminal-Bench 1.0, and WebArena are all now fully saturated, largely *because* they all use coding-style unit-test grading. Yang's analogy: unit tests are "fossil fuel" — cheap and abundant up front, but a non-renewable resource once consumed.
- **Reductiveness / incomplete coverage**: a finite test suite rarely covers a solution's entire space. Yang's toy example: testing a Fibonacci implementation against the first 1,000 numbers says nothing about the 1,001st; more generally, prescriptive, formally-verified correctness is often infeasible, so unit-test coverage is always to some degree incomplete.

### 5. Human graders: flexibility vs. cost (23:55–27:49)
When unit tests can't cleanly express what "correct" means, the flip side is putting a human in the loop — essentially treating the human as the oracle of intent. Examples given: **GDPval** (OpenAI's suite of economically useful white-collar tasks — spreadsheets, slide decks — graded by human experts, because "is this a good PowerPoint slide" resists unit-testing); **Co-Gym** (from Diyi Yang's group, by Yijia — a human collaborates with an agent and rates how well the collaboration went). The underlying commonality: these solution spaces are too large and too execution-dependent on the specific worker to encode as tests, short of making the problem statement itself absurdly prescriptive (e.g., "name your Excel file exactly this; columns A–D must look exactly like this") — which just relocates the flexibility problem into the task design instead of solving it.

Human grading's costs are twofold: literal payment cost, and **disagreement** — human graders are not deterministic code; the same grader can interpret the same rubric differently on different days, so using human graders responsibly requires confidence-interval / statistical-reliability testing, which is itself costly and hard to rerun at scale. This expense is exactly what motivates asking whether a language model can stand in for a human grader.

### 6. LLM-as-a-judge: rubric vs. pairwise setups (27:49–30:47)
Two basic instantiations of LLM-as-a-judge, which recur for the rest of the lecture:
- **Reference-based / rubric scoring**: give the model a rubric or checklist and a single solution; the model applies the rubric and produces a score.
- **Pairwise comparison**: give the model two solutions; it picks the preferred one or produces a ranking (this is the Chatbot Arena pattern — "here's A, here's B, pick the one you like more," optionally with a rubric embedded in the comparison).
LLM-as-a-judge is explicitly framed as covering the *full spectrum* between unit-test-style exactness (e.g., verifying a tax form includes a required field — no ambiguity, the judge should enforce it like a test) and fully open-ended human-style preference (e.g., judging whether a tax filing applied deductions well, where no single right answer exists). Benchmarks that use LLM-as-a-judge span this whole range, and the right design depends on where a given task actually sits on it.

### 7. LLM judges replacing BLEU and ROUGE: G-Eval and GPTScore (30:47–42:06)
Pre-2018/2019, "AI judging text" existed in a different, pre-transformer form that the lecture skips over; the focus here is the post-BERT/ELMo era, broken into three phases — replacing n-gram metrics, replacing human preference, replacing human action — starting with phase one.

**G-Eval**: before LLM judges, summarization was graded by n-gram overlap (BLEU/ROUGE) between a generated summary and a human reference — a method with the same blind spot as BM25 retrieval (discussed in [[Lecture 3 - RAG Explained, From BM25 to Agentic RAG|Lecture 3]]'s homework): no token overlap between "queen" and "empress" means no match, even though they're near-synonyms. G-Eval's intervention: have a *language model*, not n-gram overlap, grade the summary against the reference, scored on a 1–5 scale across explicit quality dimensions. Critically, G-Eval was also one of the first papers to notice that a language-model judge does **not** return the same score every time on the identical (summary, reference) pair — an early, concrete sighting of the pass@k-style variance problem, which they handled by running multiple rollouts and averaging the resulting score distribution. G-Eval's headline result: the model-based judge correlates with human quality ratings far better than n-gram overlap does, across both summarization and dialogue-generation tasks — evidence that "throw away the hand-built heuristics, the model is just better at this" generalizes.

**GPTScore**: generalizes the same idea the way T5 generalized disparate NLP tasks into one input→output shape — instead of one reference-comparison setup, GPTScore spans four generation tasks (summarization, dialogue, machine translation, and others) and 22 distinct evaluation aspects/dimensions, scored via natural-language instructions rather than hand-coded formulas. Yang notes the recurring historical pattern: research in this era tends to first get maximally granular and exhaustive about what makes text "good" for one task type, and then — once the aggregation pattern repeats (the same arc as separate linguistics benchmarks merging into SuperGLUE and MMLU) — people realize verification itself can be unified the same way models and tasks were. Chatbot Arena and MT-Bench later represent the opposite move: instead of granular dimension-by-dimension scoring, just let a human (or judge) represent the whole evaluation as a single holistic preference.

### 8. Learning judges from human preferences; "unnatural text" Q&A; reward models, RLHF, and InstructGPT (42:06–52:58)
The section pivots to phase two: can a language model not just *replace* a metric, but *learn to resemble* human preference directly, well enough to supply reward signal for training? Three sub-questions frame the rest of the lecture: can we learn a judge from human preferences; can a prompted LLM stand in for human raters; and how reliable is that stand-in?

A student's question about "unnatural text" (a phrase the lecture flags will recur) surfaces a concrete early reward-hacking example: if a summarization judge's rubric doesn't penalize length, a model can learn to repeat the same sentence three times and score *higher* than a single clean sentence — a simple but real exploit of the judge's blind spot, and everybody's intuitive agreement that "repeat the same sentence 10 times" is weird is the only ground truth the authors appeal to.

**Learning to summarize from human feedback** (the lineage work directly prefacing RLHF): rather than only checking whether a judge's *score* resembles a human's score (G-Eval's framing), this work trains a model to *predict which of two outputs a human prefers* — a subtly different, more direct target (modeling preference, not mimicking a scalar). Mechanically: collect (output A, output B, human preference) tuples at scale — essentially Chatbot-Arena-style data — then train a **reward model** on those tuples to predict the preferred output. Once trained, the reward model entirely replaces the human in the training loop: a policy model generates candidate outputs (e.g., multiple summaries), the reward model picks the best, and that signal trains the policy — the human is needed only once, to build the reward model, not per training step. This is explicitly presented as a stand-in for an (infeasible) alternative: an army of 10,000 human annotators rating every model generation live.

**InstructGPT**: applies the identical reward-model recipe, but generalized from one task (summarization) to a broad suite of open-ended text-generation tasks — the paper most people associate with "RLHF" by name, though Yang notes the two papers' diagrams are spiritually the same pipeline (collect preference annotations → train reward model → use it as a training signal).

### 9. MT-Bench, Chatbot Arena, and Prometheus (52:58–1:00:16)
**Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena** (Zheng et al.): explores the space of LLM-as-a-judge variants concretely — explicit pairwise voting, single-answer grading, and whether giving the judge model a reference answer improves its grading — and contributes rigorous confidence-bound/statistical-reliability analysis showing LLM judges can represent human judgment well across a very broad range of question categories (math, coding, extraction, open-ended chat), which Yang notes wasn't obviously going to generalize to practitioners at the time. The paper's other major contribution, which sets up the rest of the lecture: it documents concrete **biases** — most prominently **position bias** (the judge's preference changes depending on whether a given answer is shown as "A" or "B," measured by how often the verdict flips when you swap A/B) and flags length bias as a related phenomenon. The practical fix the field converged on: generate paired data where answer order is deliberately randomized/mixed, and use that data to train the bias back out — "whack-a-mole" by data augmentation rather than by architecture change.

**Prometheus** (CMU): operationalizes the RLHF-style reward-model recipe into an explicit, open-source, rubric-conditioned evaluator LM, trained with user-defined score rubrics rather than OpenAI's internal, non-open recipe. Validated via correlation heatmaps against human judgment and rubrics across multiple instruction-following benchmarks, demonstrating the training paradigm generalizes rather than overfitting to one dataset. The lecture also notes that two presentation formats for collecting judgments — score-per-item-then-compare (pointwise) vs. direct pairwise voting — are both common in this literature, and **no paper clearly shows one format is superior**; the choice mainly reflects the kind of downstream training data you want (preferences in different forms), not a performance difference.

### 10. Agent-as-a-judge for agent trajectories (1:00:16–1:10:50)
Phase three: the models producing the artifacts being graded are now agentic (clicking buttons, navigating environments), so the "why not make the judge agentic too" question arises naturally — motivated concretely by trying to grade something like a Minecraft reproduction, where dumping the entire artifact into a judge's context window is infeasible, but letting a judge *agent* click around and inspect it is not.

Two genuinely new questions this section introduces (distinct from the scalar-judgment questions above): (a) can a language model tell, from an agent's full **trajectory**, whether the agent's task actually succeeded, without being shown the unit test; and (b) can the judge grade against the *problem-solving sequence itself*, not only the environment's final end-state?

**WebVoyager**: motivates agent-as-a-judge for web tasks where no reference source code exists (e.g., recreate airbnb.com — you can't unit-test against Airbnb's real codebase, because you don't have it). The fix: have a language-model agent do a random walk on the real target site, logging a clickable/replayable trajectory (clicking login, then booking, then toggling price); that logged trajectory becomes the verification artifact, replayed against the model's attempted recreation, with a judge model scoring the final result using the full trajectory, screenshots, and answer. Ablations in the paper show that stripping out visual/screenshot information and giving the judge only text changes grading accuracy — meaning *which artifacts you hand the judge* is itself a real design decision, not an afterthought.

**Trajectory-reward judging for GUI/OS agents** (extending from web to computer use, motivated by OSWorld-style settings where all verification has historically been hand-written by humans): asks whether a model can look at an arbitrary trajectory and directly produce a reward signal, skipping human-authored unit tests entirely. Two architectures are described: **caption-then-reason** (a weaker vision-language model captions each screenshot; a separate language model reasons over the text captions to judge success) and **direct vision-judging** (a single strong vision model evaluates the trajectory's screenses directly, with no intermediate captioning step). A concrete worked example shown in lecture: a trajectory that ends in an exception is still correctly judged *successful*, because the judge reasons that the user's actual intent (post "LGTM") was already satisfied before the exception occurred — a case where a naive "did it crash" unit test would have failed the task but the judge got it right. The sobering finding, repeated with emphasis: **models are not, out of the box, particularly good at this** — trajectory-success judgment underperformed initial expectations, a finding echoed in coding-agent trajectory judging as well. This is presented as the frontier's actual state, not a solved problem.

**Agent-as-a-Judge** (Zhuge et al.): generalizes the idea across domains beyond web/GUI, including coding, with a dedicated benchmark (DevAI) of realistic development tasks, each paired with detailed rubrics. As with every paper in this lineage, agent-as-a-judge outperforms the prior (non-agentic LLM) judging method and aligns well with human preference — but Yang flags that consistency issues persist, consistent with the broader theme that every improvement in this area still leaves open reliability questions.

### 11. Validating judges: position and length bias (1:10:50–1:15:39)
Returning to the two concrete, well-studied bias case studies: **position bias** is examined directly via the swap-and-check-consistency method described above (does the verdict flip when A/B order is swapped?) — models are shown to be inconsistent, and the literature develops formal corrections (left as further reading). **Length bias**, via the **AlpacaEval / AlpacaFarm** lineage: Yann Dubois (an original Alpaca-project member) found that if summarization length isn't constrained, a reward model trained on unconstrained preference data learns to prefer longer completions regardless of actual quality. The fix (**Length-Controlled AlpacaEval**) applies an explicit length penalty both to the benchmark's scoring and to the post-training objective; controlling for length un-inflates the scores of concise completions that were previously scored artificially low purely for being short.

**AutoMetrics** (Michael Ryan's own paper, presented by his co-instructor): targets a different, more practical problem — many new, subjective, open-ended tasks don't have an established judging setup, and collecting enough fresh human preference data to build one from scratch is expensive. AutoMetrics bootstraps from a small number of human labels (what the lecture calls a pre-"few-shot-learning"-era framing of the same idea) against a curated bank of candidate metrics, filtering down to the subset of metrics that best track that small human-labeled sample for a given task and population — in effect, rapidly customizing a judge to a specific task and specific group of human graders rather than assuming one universal judge works everywhere.

### 12. pass@k vs. pass^k for multiple rollouts (1:15:39–end)
Returning to the nondeterminism question raised early in the lecture, now worked through explicitly with the combinatorics. **pass@k**, introduced for HumanEval: given n total rollouts, pass@k computes — in an order-agnostic way (hence the combinatorial/expected-value formula rather than a naive count) — the probability that at least one success appears among any k of those n rollouts. Concretely: with n=5 rollouts, pass@3 asks "if we ran 3 of these 5, how often would at least one succeed?", computed to be independent of which 3 you happened to pick. Yang recommends pass@k for homework 2's own grading, specifically for tasks that are fundamentally hard and where the goal is just confirming the model *can* solve it at all.

**pass^k** is the structural inverse: given n rollouts, it asks for the probability that *every one* of k rollouts succeeds — appropriate exactly where τ-bench-style reliability (e.g., customer service) is the actual goal, since a model that solves a task 9 times out of 10 is still unacceptable if the 1-in-10 failure reaches a real customer. As k increases, pass@k rises (more chances to hit at least one success) while pass^k falls (more chances for at least one failure) — the two metrics tell structurally opposite stories from the same raw data, and a plain **average** can mask the difference entirely: two agents with wildly different success patterns (e.g., consistently mediocre vs. occasionally brilliant/occasionally terrible) can post an identical average while scoring very differently on pass@k and pass^k. Yang's closing framing, consistent with the rest of the lecture: there is no universally correct metric — the right one is a direct function of what the task's real-world failure mode actually costs you. The lecture, and the term, end here; the next session is a guest lecture from the original SWE-bench team on agent safety, followed by the coding-agents lecture after Thanksgiving.

## Core concepts (quick-scan version)

| Concept | One-line definition | Where it recurs later in the course |
|---|---|---|
| Three grader types | Unit tests (cheap, fast, rigid) / human annotation (flexible, expensive, inconsistent) / LLM-as-a-judge (spans both) | Threaded through [[Lecture 14 - AI Agent Safety, Prompt Injection and Guardrails\|Lecture 14]]'s evaluation of safety behaviors |
| Unit-test staticness ("fossil fuel") | Once models saturate a test suite, it stops providing discriminative or RL signal | [[Lecture 12 - How to Evaluate AI Agents, Benchmark Design\|Lecture 12]]'s benchmark-saturation discussion |
| Prescriptiveness vs. comprehensiveness tug-of-war | Making a problem statement test-friendly tends to over-constrain it; human grading breaks the tension at the cost of expense and disagreement | [[Lecture 12 - How to Evaluate AI Agents, Benchmark Design\|Lecture 12]] |
| LLM-as-a-judge (rubric / pairwise) | A model applies a rubric to one solution, or compares two solutions head-to-head | [[Lecture 14 - AI Agent Safety, Prompt Injection and Guardrails\|Lecture 14]] |
| G-Eval / GPTScore | LLM judges replacing BLEU/ROUGE n-gram overlap for text-generation quality | — |
| Reward model (RLHF lineage) | A model trained on human preference tuples to predict which of two outputs a human prefers, then used as a training reward | [[Lecture 9 - Optimizing AI Agents, Prompts vs. Weights (GEPA, GRPO)\|Lecture 9]]'s RL training material |
| Position / length / self-preference bias | Systematic, documented LLM-judge biases: favoring the first-shown answer, longer answers, or its own model family's outputs | Directly analogous to reward hacking, discussed across [[Lecture 10 - What Data Do AI Agents Need\|Lecture 10]] |
| Agent-as-a-judge | An agentic system evaluates another agentic system's trajectory, not just its final artifact | [[Lecture 15 - How Coding Agents Work, SWE-agent and Claude Code\|Lecture 15]] |
| pass@k vs. pass^k | At-least-one-success vs. every-rollout-succeeds metrics for reporting nondeterministic multi-rollout results | Homework 2's own grading design |

## Explain it simply (the Feynman test)
Imagine you've written an essay and you want it graded. A **unit test** is a strict teacher's assistant with an answer key: fast, free after the first setup, completely consistent — but it can only check things that have one right shape, like spelling or whether you cited exactly five sources. It can't tell you whether your argument is actually persuasive, and once you've learned to satisfy the answer key, the TA stops teaching you anything new.

A **human grader** is a real professor: flexible enough to judge persuasiveness, originality, and nuance that no checklist captures — but professors are expensive, there's a limited supply of them, and two different professors (or the same professor on two different days) might grade the identical essay differently.

An **LLM judge** is meant to be a tireless TA trained to grade *like* the professor would — fast and cheap like the strict TA, but flexible like the professor. The catch, which is this lecture's whole second half: this TA has picked up some of the professor's unconscious habits along with their judgment. Show the TA the same two essays in reversed order and it sometimes flips its preference (position bias). Make your essay longer for no reason and it scores higher, even with nothing more said (length bias). And if you ask this TA to watch a *video* of you writing the essay — scribbling drafts, crossing things out, trying something and backtracking — rather than just read the final page, it turns out this TA is not yet very good at telling, from the video alone, whether you ultimately got the assignment right. That's the state of agent-trajectory judging today: promising in concept, but still immature as a grading method.

Finally, **pass@k vs. pass^k** is the difference between a lottery and a surgeon. For a lottery ticket, you only care that you won *at least once* across all your tickets — that's pass@k, built for problems so hard that one success is already a triumph. For a surgeon, you don't want them to succeed in "at least 4 out of 5" operations — you want every single one to succeed, which is pass^k, built for tasks where reliability, not occasional brilliance, is the entire point.

## First-principles breakdown

**Claim examined**: "An LLM judge can be trusted the same way a trained reward model can, because both are 'language models evaluating text.'"

1. **Plain restatement**: since G-Eval-style judges, RLHF reward models, and agent-as-a-judge systems are all "a language model producing a judgment," they should be interchangeably trustworthy.
2. **Decomposition into ground truths**: the lecture's own lineage shows these are three progressively different tasks, not one task with different window dressing. G-Eval judges a static artifact against a reference using a fixed rubric — a comparatively narrow, well-scoped task. A reward model is trained end-to-end on tens of thousands of explicit human preference tuples specifically to predict human judgment on a known distribution. Agent-as-a-judge must additionally parse a *dynamic, multi-step process* (a trajectory) with no human-labeled training signal usually available at all, and must reason about intent, partial failure, and recoverable errors (the "LGTM despite the exception" example) rather than a static, final artifact.
3. **Empirical vs. narrative**: the lecture doesn't just assert a gap — it directly reports an empirical negative result: trajectory-judging "did not work as well as we thought immediately," corroborated across both the GUI/OS-agent paper and coding-agent trajectories independently. This is one instance where the lecture explicitly flags its own cutting-edge material as *unresolved*, not merely under-explored.
4. **Rebuilt plainly**: trustworthiness of an LLM-as-judge setup is not a property of "it's an LLM" in general — it's earned per task type, per training data, and per artifact format (text vs. screenshot vs. full multi-step trajectory), and the lecture's own evidence shows trust does *not* transfer cleanly from the easier static-artifact case to the harder trajectory case.
5. **Boundary this reveals**: before deploying any LLM-as-judge system — especially for grading agent trajectories rather than static outputs — validate it against held-out human judgments on *that specific task and artifact type*, the way the position-bias and length-bias sections of this lecture validate against swap-consistency and length-controlled comparisons. A judge validated on text summaries has told you nothing yet about whether it can judge a 50-step agent trajectory.

**Claim examined #2**: "Unit tests are strictly worse than LLM-as-a-judge because they're more rigid."

- **Ground truth**: unit tests are deterministic, re-runnable at zero marginal cost, and immune to any of the biases (position, length, self-preference) documented throughout this lecture — properties no LLM judge currently has.
- **Chain**: this means rigidity is not purely a weakness — it is exactly what buys determinism and bias-immunity. The real trade is rigidity-for-reliability versus flexibility-for-coverage, not "worse" versus "better" in the abstract. ProgramBench's compiled-executable trick (Section 4) shows you can buy back some flexibility from unit testing itself, by moving the abstraction level up, before reaching for a judge at all.
- **Boundary**: the lecture's own grader-selection logic (Section 6) is explicitly a spectrum, not a hierarchy — use unit tests where the task has a checkable invariant (even a loose one, like "the field must be present"), reach for human or LLM judgment only for the genuinely open-ended remainder, and treat "which grader for which sub-part of this task" as its own design decision rather than picking one grader type for an entire benchmark.

## Visual representation

### The three grader types, as a cost/flexibility spectrum
```mermaid
flowchart LR
    UT["Unit tests\ncheap, fast, deterministic\nstatic, prescriptive, reductive"] --> LLMJ["LLM-as-a-judge\nspans the middle\ninherits human biases"]
    LLMJ --> HG["Human graders\nflexible, oracle-like\nexpensive, inconsistent"]
    style UT fill:#2d5,stroke:#333
    style HG fill:#d52,stroke:#333
    style LLMJ fill:#59d,stroke:#333
```

### LLM-as-a-judge's three historical phases
```mermaid
flowchart TD
    P1["Phase 1: replace n-gram metrics\nG-Eval, GPTScore\nreplaces BLEU/ROUGE with a scoring LLM"] --> P2["Phase 2: replace human preference\nreward models, InstructGPT, Chatbot Arena, Prometheus\nlearn to predict/mimic human preference at scale"]
    P2 --> P3["Phase 3: replace human action\nWebVoyager, Agent-as-a-Judge\nan agent judges another agent's trajectory"]
    P3 -->|"still immature"| GAP["Out-of-the-box trajectory-success\njudgment underperforms expectations"]
```

### Validating a judge: the bias-check loop
```mermaid
flowchart TD
    JUDGE[Candidate LLM judge] --> SWAP["Swap answer order (A vs B)\ncheck verdict consistency"]
    JUDGE --> LEN["Control for response length\ncompare scores before/after"]
    SWAP -->|inconsistent| POSBIAS[Position bias detected]
    LEN -->|score drops after control| LENBIAS[Length bias detected]
    POSBIAS --> FIX["Augment training data with\nswapped-order / length-matched pairs"]
    LENBIAS --> FIX
    FIX --> JUDGE
```

### pass@k vs. pass^k on the same raw rollouts
```mermaid
flowchart LR
    ROLLOUTS["n rollouts of one task\ne.g. 5 runs, mixed pass/fail"] --> PK["pass@k:\nP(at least 1 of k rollouts succeeds)\nrises as k grows"]
    ROLLOUTS --> PPK["pass^k:\nP(all k rollouts succeed)\nfalls as k grows"]
    PK -->|good for| HARD["Very hard, one-shot-matters tasks\ne.g. research-grade math"]
    PPK -->|good for| RELIABLE["Reliability-critical tasks\ne.g. customer service"]
```

## Worked example — built directly in your vault
Built `Examples/Lecture13-judge-bias-simulator.py`: a runnable, annotated simulation of the lecture's two core bias case studies — **position bias** and **length bias** — plus a **pass@k vs. pass^k** calculator on a small synthetic rollout set. The script does not call a real LLM API (no API key required); instead it hard-codes a deterministic, rule-based toy "judge" function that intentionally reproduces the two biases described in the lecture (prefers whichever answer is shown first; prefers longer text past a certain length, independent of quality), then measures and reports (1) swap-consistency — how often the toy judge's verdict flips when answer order is swapped, exactly how Chatbot Arena's position-bias methodology works; (2) the length-controlled vs. uncontrolled score gap, mirroring Length-Controlled AlpacaEval's debiasing approach; and (3) pass@k and pass^k computed combinatorially (order-agnostic, per HumanEval's original formulation) over a small set of synthetic pass/fail rollouts, showing how the two metrics diverge from a plain average on identical raw data. This is a teaching simulation of the *mechanics* the lecture describes, not a call to a real LLM-as-judge — it exists so you can see the bias-detection and metric-divergence procedures work end-to-end in code before wiring up a real judge model.

Verified with `python3 -I Examples/Lecture13-judge-bias-simulator.py` — ran clean, printed the position-bias flip rate, the length-bias score delta, and the pass@k/pass^k table, with an internal `assert` confirming pass@k ≥ the plain average ≥ pass^k on the synthetic data (the ordering the lecture's own mixed-rollout example implies).

## Real-world implementation guide
1. **Before picking a grader, locate the task on the spectrum from Section 6**: does it have a checkable invariant (unit test), is it genuinely open-ended with no reference (human or LLM-judge preference), or does it sit in between (LLM-as-a-judge with an explicit rubric)? Don't default to "LLM-as-a-judge because it's available" if a cheap, deterministic unit test already covers the invariant you actually care about.
2. **If you build or adopt an LLM-as-a-judge, run the two validation checks this lecture describes before trusting it**: (a) swap the order of compared items and measure verdict-flip rate (position bias); (b) compare scores with and without a length-matching/length-penalty control (length bias). Treat an unvalidated judge as unverified, the same way you'd treat an unverified unit test.
3. **If you are grading agent trajectories rather than static outputs, do not assume the judge transfers** — this lecture's own frontier material shows out-of-the-box trajectory-success judgment is currently weak. Validate specifically against a held-out set of trajectories with known ground-truth outcomes before relying on judge-only grading for anything consequential (training signal, leaderboard rankings, or regression gating).
4. **Choose your nondeterminism metric by the task's actual failure cost, not by convention**: if occasional brilliant success is the goal (research, hard math, creative generation), report pass@k; if reliability under repetition is the goal (customer-facing systems, anything safety-relevant), report pass^k; never rely on a bare average to communicate which kind of task you have, since it can make two very differently-behaved systems look identical.

Checklist for this week:
- [ ] Run `Examples/Lecture13-judge-bias-simulator.py` and modify the toy judge's length threshold to see how the length-bias score delta changes — confirm you understand why length-controlling moves the delta toward zero.
- [ ] For one AI tool or workflow you use that includes any kind of automated "did this succeed?" check, identify which of the three grader types it actually uses, and whether that choice matches the task's real flexibility/reliability needs per the Section 6 spectrum.
- [ ] Pick one task you'd evaluate with multiple rollouts and decide, in one sentence, whether pass@k or pass^k better reflects what "success" should mean for it — then check whether any tool you use for that task reports either metric, or only an average.

## What the source doesn't tell you — community perspective (2024–2026)
- **Self-preference bias is named in this course's own promotional material but barely developed in the transcript itself.** The video description lists "self-preference (judges favoring their own model's outputs)" as a third documented LLM-judge bias alongside position and length bias, but the lecture's spoken content focuses almost entirely on the latter two. Outside this lecture, self-preference bias is independently well-documented in the broader LLM-as-judge literature (e.g., GPT-4-family judges showing a measurable preference for GPT-4-family outputs over otherwise-comparable alternatives) — treat it as a real, separately-citable bias worth checking for specifically whenever a judge model and a candidate model being judged share a developer or training lineage, even though this lecture doesn't walk through a dedicated case study for it.
- **"Models are not good at trajectory judging yet" is a fast-moving claim, not a permanent ceiling.** The lecture is candid that this is the most actively evolving area it covers, and frames the negative result as a snapshot, not a verdict — community benchmarks for agent-trajectory judging (DevAI/Agent-as-a-Judge and successors) are being iterated on quickly, and the specific accuracy numbers from late-2024/2025-era papers cited here should be expected to shift; the structural caution (validate before trusting, don't assume transfer from static-artifact judging) is the durable takeaway, not any specific percentage.
- **The pairwise-vs-pointwise "no clear winner" claim matches the wider field's own uncertainty.** Yang's statement that he hasn't seen clear evidence either format is better is consistent with published work outside this lecture — multiple LLM-evaluation surveys note both formats remain in active simultaneous use industry-wide (Chatbot Arena is pairwise; most rubric-graded benchmarks are pointwise) without a consensus "pairwise is more reliable" or "pointwise is more reliable" finding emerging as of this writing — this is a genuinely open methodological question, not a gap specific to this lecture.

## Deeper commentary — how this applies to your setup specifically
Every time Claude Code (or any coding agent you use) reports that a task "succeeded" — tests passed, a PR was opened, a file was edited as requested — you are implicitly trusting some combination of these three grader types, usually without seeing which one is actually doing the checking. A tool-return value from a test runner is a unit-test grader; a "did this look right to you?" prompt at the end of a session is effectively asking you to be the human grader; and increasingly, agent harnesses are starting to use a second LLM call to self-assess whether a multi-step task actually completed as intended — which is exactly the agent-as-a-judge pattern this lecture says is still immature. Worth holding onto specifically: if an agent ever reports "I verified this works" without you seeing an actual deterministic check run, that claim is closer to this lecture's weakest, least-validated grading category (an LLM judging its own or another model's trajectory) than to its strongest (a unit test), even though it may be phrased with equal confidence either way.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] For your homework 2 grading design, explicitly decide pass@k vs. pass^k vs. average before you run it, based on whether the task rewards occasional success or demands reliability — don't default to average just because it's the simplest to compute.
- [ ] The next time you see a benchmark or product claim "we use an LLM judge to grade this," ask specifically whether it was validated for position bias (swap test) and length bias (length-controlled comparison) — if neither is mentioned, treat the reported numbers as provisional.
- [ ] Run `Examples/Lecture13-judge-bias-simulator.py` and try feeding it a rollout set where pass@k and pass^k would mislead in opposite directions from each other, to build intuition for when averaging alone would hide the real story.

## Questions / things to decide for your own vault
- Whether to track, going forward in this course, a running list of "which grader type does this benchmark/paper use" as its own cross-cutting tag — this lecture gives you the taxonomy but doesn't mandate recording it systematically.
- Whether the Examples/ folder should eventually wire up a real LLM-as-judge call (with an actual API key) to replace this lecture's rule-based toy judge, once a later lecture's material makes that a more natural fit — flagged as open rather than decided here.

## Practice
- Exercises: [[Lecture 13 - Exercises]] · Answers: [[Lecture 13 - Exercises - Answers]]
- Quiz: [[Lecture 13 - Quiz]] · Answers: [[Lecture 13 - Quiz - Answers]]
- First-principles assignments: [[Lecture 13 - First-Principles Assignments]] · Answers: [[Lecture 13 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cs329z/lecture13` — see [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Flashcards]]

## Sources (external, beyond the original material)
- [Demystifying Evals for AI Agents (Anthropic)](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) — Grace et al., this lecture's assigned reading
- [The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason (arXiv)](https://arxiv.org/abs/2506.12286) — the partial-test-suite verification failure discussed at ~9:26
- [G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment (arXiv)](https://arxiv.org/abs/2303.16634) — the n-gram-overlap replacement discussed at ~32:10
- [GPTScore: Evaluate as You Desire (arXiv)](https://arxiv.org/abs/2302.04166) — the generalized multi-task, multi-aspect judge discussed at ~36:29
- [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena (arXiv)](https://arxiv.org/abs/2306.05685) — Zheng et al., the position-bias documentation and confidence-bound analysis discussed at ~53:02
- [Prometheus: Inducing Fine-grained Evaluation Capability in Language Models (arXiv)](https://arxiv.org/abs/2310.08491) — the open-source rubric-conditioned evaluator LM discussed at ~57:03
- [WebVoyager: Building an End-to-End Web Agent with Large Multimodal Models (arXiv)](https://arxiv.org/abs/2401.13919) — the random-walk trajectory-as-verification method discussed at ~1:03:19
- [Agent-as-a-Judge: Evaluate Agents with Agents (arXiv)](https://arxiv.org/abs/2410.10934) — Zhuge et al., discussed at ~1:10:13
- [Length-Controlled AlpacaEval: A Simple Way to Debias Automatic Evaluators (arXiv)](https://arxiv.org/abs/2404.04475) — Dubois et al., the length-bias correction discussed at ~1:12:14
- [AutoMetrics: Approximate Human Judgements with Automatically Generated Evaluators (arXiv)](https://arxiv.org/abs/2512.17267) — Ryan et al., this lecture's assigned reading, discussed at ~1:13:48
- [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains (arXiv)](https://arxiv.org/abs/2406.12045) — the pass^k-piloting benchmark discussed at ~14:08, re-cited from [[Lecture 12 - How to Evaluate AI Agents, Benchmark Design|Lecture 12]]
- [CS329Z Lecture 13 — YouTube](https://www.youtube.com/watch?v=J61-q-mk9y0) — the lecture video itself

## Footnotes
[^1]: Chen, Mark, et al. "Evaluating Large Language Models Trained on Code" (Codex / HumanEval). 2021 — the paper that introduced pass@k, referenced at ~13:30 and ~1:16:12.
[^2]: Stiennon, Nisan, et al. "Learning to Summarize from Human Feedback." NeurIPS 2020 — the reward-model-from-preference-tuples pipeline discussed at ~45:19.
[^3]: Ouyang, Long, et al. "Training Language Models to Follow Instructions with Human Feedback" (InstructGPT). 2022 — the broadened, multi-task application of the same RLHF recipe discussed at ~51:21.
[^4]: Dubois, Yann, et al. "AlpacaFarm: A Simulation Framework for Methods That Learn from Human Feedback." 2023 — the GPT-4o/GPT-4-mini-as-judge automated instruction-following benchmark referenced at ~1:12:14, predating its length-controlled follow-up.
[^5]: Zhuge, Mingchen, et al. "Agent-as-a-Judge: Evaluate Agents with Agents." 2024 — source of the DevAI benchmark and the agentic-judge-across-domains results discussed at ~1:10:13.

## Claude's pick — what I'd flag as most important
- The candid admission that out-of-the-box trajectory-success judgment "did not work as well as we thought immediately" is the single most load-bearing fact in this lecture for anyone building agent evaluation today — it's a direct warning against assuming agent-as-a-judge is production-ready just because the surrounding research direction looks promising.
- The prescriptiveness-vs-comprehensiveness tug-of-war (Section 5) generalizes far beyond grading: it's the same tension as writing any specification precise enough to check automatically versus flexible enough to actually capture what you want — worth recognizing anywhere you're tempted to over-constrain a task just to make it gradable.
- Position bias and length bias are worth remembering as a *pair*, not individually — together they demonstrate that an LLM judge doesn't fail randomly, it fails in specific, measurable, correctable directions, which is exactly why the swap-test and length-control validation methods in Section 11 are checklist items, not optional extras.

## Related
- Previous: [[Fireside Chat - Andrew Ng on Building AI Agents]]
- Next: [[Lecture 14 - AI Agent Safety, Prompt Injection and Guardrails]]
- MOC: [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - MOC]] *(not yet built — pending remaining lectures)*
