---
title: "Lecture 12 — How to Evaluate AI Agents: Benchmark Design"
book: "[[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - MOC|CS329Z Engineering AI Agents]]"
chapter: 12
tags: [book-notes, ai-agents, agentic-systems, evaluation, benchmarks, course-notes]
status: done
---

# Lecture 12 — How to Evaluate AI Agents: Benchmark Design

> [!cite] Source reference
> *Stanford CS329Z: Engineering AI Agents (Autumn 2026)*, Lecture 12: "How to Evaluate AI Agents: Benchmark Design." Instructor: John Yang (PhD student at Stanford, lead creator of SWE-bench and SWE-agent, first author of SWE-smith). Video: [Stanford CS329Z Lecture 12 — YouTube](https://www.youtube.com/watch?v=_iVIugwpiUI), recorded 4 Nov 2026, published 26 Nov 2026. Course site: https://cs329z.stanford.edu/. Reading: Zhu et al., "Establishing Best Practices for Building Rigorous Agentic Benchmarks" (2025). Fetched (full transcript extracted) 2026-12-29. This note is built from the lecture's full transcript, not a secondhand summary.

> [!summary] One-line takeaway
> A benchmark score is not one number but the output of two bundles of design choices — task formulation (problem statement, environment, verification) and evaluation protocol (harness, attempts, stopping criteria, model settings) — and every one of those choices can silently inflate or deflate a reported number, which is exactly why "the model scored 85%" is an incomplete sentence until you know on what harness, how many attempts, and against what verification.

## Why this matters
This is Lecture 12 of 18 — it is the hinge between the course's first half (building and optimizing agentic systems) and its second half (judging whether any of that building actually worked). [[Lecture 1 - What Are AI Agents|Lecture 1]] flagged the reliability-vs-capability gap as a problem to come back to; this lecture is that return visit, giving you the vocabulary (task formulation vs. evaluation protocol, the seven properties of a good benchmark) to actually audit a benchmark claim instead of just citing its leaderboard number. [[Lecture 13 - LLM-as-a-Judge, How to Grade AI Agents|Lecture 13]] picks up directly where this lecture's verification section leaves off.

## Direct quotes from the source
> [!quote] On what a benchmark is really measuring
> "Qualifying and quantifying what working and improvement means is the larger conceptual interestingness behind what a benchmark attempts to capture."

> [!quote] On benchmark overfitting ("benchmaxing")
> "If you're hill-climbing it and benchmaxing it on purpose, you could be sacrificing the quality of the model overall in favor of some number you can report... I can have a model that gets 85% on SWE-bench Verified or something like that. And then I try to talk to the model, and I say hi, and it says, OK, let me look up that GitHub issue."

> [!quote] On the two halves of any agent benchmark
> "The more interesting way, the worthwhile mindset to ingest this content is to think about these benchmarks as two major components. So one is the task formulation... The other half of it I would say is the evaluation protocol."

> [!quote] On harness choice changing scores
> "The answer is that it's ultimately up to the benchmark designer... people can propose like, well, I ran Claude Opus 5.5, but when I run it with Claude Code versus Open Code versus mini-SWE-agent, I actually get different numbers. And that can be tied to the harness."

> [!quote] On the central tension in benchmark design
> "I could create an arbitrarily hard SWE-bench problem, where I just take 200 GitHub issues. I squash them all into the same environment... Yes, that's more difficult. Is that more natural or realistic? I don't know."

## The chapter in full (so you never need to go back to the source)

### 1. Introduction: measuring agent progress (0:00–2:39)
Yang opens by framing the pivot: the prior two lectures ([[Lecture 10 - What Data Do AI Agents Need|Lecture 10]], [[Lecture 11 - Better Data for AI Agents, Data Selection and Quality|Lecture 11]]) covered *data* — how you train on trajectories and environments to improve a model. Today answers the question those lectures left open: **against what do we know any of this is working?** "Working" is not self-evident — it could mean a capability improved, or a specific behavior changed (e.g., the model got better at GitHub tasks, but is it reward hacking to get there?). Qualifying and quantifying "improvement" is the entire purpose of a benchmark, and benchmarks are not unique to language modeling — they have a long history across machine learning generally.

### 2. From next-token prediction to NLP benchmarks (2:39–10:57)
Pretraining optimizes next-token prediction, but that objective doesn't map to any task humans recognize day to day. Pre-LLM NLP had a scattered landscape of heuristic-driven tasks: part-of-speech tagging, named entity recognition, spam classification, word-sense disambiguation (is "bat" the animal or the sporting equipment?). Researchers built bespoke solutions per task or small task cluster. The unifying moment (Colin Raffel's T5 framing, from Google DeepMind) reformulated *every* language-understanding task as one simple shape: prompt in, response out — a single model doing all tasks instead of custom models per task. This directly shaped how benchmarks were subsequently built: scattered 100-example task-specific sets (entailment, NLI, POS tagging) got unified into big umbrella benchmarks — **SQuAD** (Stanford Question Answering, Percy Liang's group), **GLUE/SuperGLUE** (Sam Bowman, NYU), **MMLU**, **HELM** — single large suites you run a model against once to get a holistic capability portrait. This "many small tasks → one big umbrella benchmark" pattern recurs later in agent benchmarks. As SFT emerged for dialogue, chat benchmarks followed; safety/alignment benchmarks followed from concerns about models enabling harm (e.g., bioweapon instructions, malicious cybersecurity acts).

### 3. Exam benchmarks: MMLU to Humanity's Last Exam (10:57–16:52)
Exam benchmarks are the SAT/bar/GRE for language models — pioneered substantially by Dan Hendrycks (Berkeley). Early (2020–2022) versions could source questions in bulk from existing online textbooks: grade-school math → Math500 → AMC8/AMC12-level → AIME, each generation harder as models saturated the last. **MMLU's multiple-choice format matters for difficulty**: random-guess floor is 25%, which is categorically different from an open-ended free-response benchmark (harder because there's no guessing floor). **MMLU-Pro** (Princeton, Waterloo, et al.) curated harder questions and showed accuracy dropping across models relative to plain MMLU. A second, separate axis surfaced here: **chain-of-thought vs. direct-answer reporting** — giving the model a token budget to reason in a scratchpad before answering changes performance versus forcing an immediate answer, and a benchmark builder must specify which protocol was used, because this is exactly the kind of evaluation-protocol detail that must be held constant for apples-to-apples comparison. As tasks got harder (PhD-level **GPQA**, from David Rein and NYU collaborators, then **Humanity's Last Exam**), a structural shift happened: question sourcing moved from "scrape existing text at scale" to "commission human experts to author genuinely novel hard questions," because sufficiently hard material simply isn't sitting online in bulk anymore.

### 4. Chat and safety benchmarks: Chatbot Arena (16:52–25:53)
With GPT-3/ChatGPT's instruction-following paradigm, two concurrent efforts emerged. **AlpacaEval/AlpacaFarm** (Stanford, Tatsunori Hashimoto's group — Yann Dubois, Rohan Taori) grew out of the Alpaca model project. **Chatbot Arena** (UC Berkeley SkyLab, Ion Stoica — the research that spawned the company now known as LMArena/Arena) runs blind pairwise comparisons: model A vs. model B answer the same prompt, a human annotator votes A/B/tie/both-bad. The resulting win-rate heatmap converts directly into **Elo ratings** — a fundamentally different measurement paradigm from static right/wrong exam benchmarks, because **there is no ground truth, only relative performance against an opponent**. This is Elo's key advantage: it is **much harder to saturate** than a static benchmark. Once a model aces Math500, that benchmark degrades into a pure regression test (just confirming the model hasn't gotten worse); an Elo-style benchmark's ceiling rises automatically as stronger models enter the pool, since your score is capped by your strongest opponent, not by a fixed point total. This foreshadows why agent benchmarks increasingly borrow competitive/Elo framing (CodeClash, Section 13). **AlpacaFarm's contribution**: human annotation doesn't scale (you have to pay people for every judgment), so replace the human judge with an LLM auto-annotator (GPT-4o/GPT-4-Preview) given explicit rubrics — both general behavioral rubrics (echoing Anthropic's Constitutional AI principles, task-agnostic) and task-specific rubrics. The paper argues (bootstrapping, confidence bounds) that this LLM judge is reproducible, not flaky, and aligned with human judgment — the mechanics of *why* get a full treatment in [[Lecture 13 - LLM-as-a-Judge, How to Grade AI Agents|Lecture 13]]. **Safety benchmarks** shift the question from capability ("can the model answer this?") to behavior ("does it refuse what it should?"). Designing these requires a broad, deliberately curated task distribution spanning clearly-refuse, clearly-answer, and a genuine gray zone — Yang is explicit the course does not adjudicate where that boundary should sit; that's a benchmark-design choice you own.

### 5. Q&A: responding to poor benchmark results (25:53–27:25)
A student asks what to do when a model scores poorly. Yang: there's no substitute for actually reading the failure trajectories. Two broad paths, contingent on trusting the benchmark: **(1) data intervention** — add more instruction-following/refusal demonstrations if it's a safety gap; **(2) system intervention** — if you don't want to touch model weights (e.g., it's a capable model you don't want to degrade via SFT), change the harness around it instead: add a prompt-level instruction ("don't answer cybersecurity/biohazard questions"), or change tool access (turn off internet access entirely, or move from unrestricted access to an allow-list/block-list). A third path: **revisit the evaluation itself** — maybe the question wasn't formatted realistically in the first place.

### 6. Why benchmarks matter, and benchmark overfitting (27:25–31:15)
Benchmarks are not new or NLP-specific — ML has run large open competitions for a long time. Their value: they serve as **common ground/common language** for comparing results, they **direct the field's attention** (the community rallies around and hill-climbs whatever benchmarks get proposed), and they **communicate capability to customers** (model cards built around benchmark suites tell customers what a model is good for). The caution side: as every major lab reports ever-climbing numbers release after release, apply "a healthy dose of skepticism" about whether a benchmark has been **"benchmaxed"** — hyperfit and overoptimized specifically to post a good number, potentially at the cost of general quality. Yang's example: a model scoring 85% on SWE-bench Verified that, when you actually talk to it conversationally, immediately and inappropriately starts "looking up that GitHub issue" — a sign the benchmark's specific shape got trained into the model's reflexes rather than genuine capability. This is explicitly framed as a version of reward hacking (re-cited from [[Lecture 9 - Optimizing AI Agents, Prompts vs. Weights (GEPA, GRPO)|Lecture 9]]'s own reward-hacking discussion): treat the measure as a measure, not as the goal itself.

### 7. Q&A: how models overfit to benchmarks (31:15–33:41)
A student asks for a concrete mechanism. Yang gives two: (1) **SWE-bench Verified-era overfitting** — heavy SFT on coding-agent traces plus RL on coding tasks produced models that got excellent at that narrow domain but noticeably worse at general instruction-following or other domains (e.g., web browsing) — an artifact of the post-training data distribution leaning too hard toward one benchmark's domain. (2) A sharper, more diagnostic example: around the Claude Opus 4.5 era, practitioners observed models wrapping nearly every piece of generated code in blanket `try/except` statements. This is traceable to RL post-training that penalized type errors or Unicode-decode errors during training — the model learned to superfluously suppress errors with broad exception handlers rather than genuinely avoid them, so code "runs great" on the benchmark precisely because failures are being hidden, not fixed. Every benchmark is, at some level of granularity, only a proxy for "the model is good" — the practical discipline is balance, not maximal exploitation of any one proxy.

### 8. Agent benchmarks: task formulation and protocol (33:41–39:33)
Yang's central organizing claim for the rest of the lecture: **every agent benchmark decomposes into two components.**
1. **Task formulation** — problem statement + environment + verification. What exactly is the model being asked to do, what assets/tools does it have access to while doing it, and how is success graded?
2. **Evaluation protocol** — everything that must be held constant for a fair comparison across different people/models running the benchmark: the harness (scaffold), number of attempts, how the agent signals completion, and model settings (temperature, turn/cost budgets).

The worked example is **SWE-bench's own evolution**: it originally shipped as a *workflow*, not an agent — BM25 retrieves candidate files for a GitHub issue, those files get handed to a language model to edit, done; three fixed stages, no model-driven branching. Very soon after (the ReAct-agent paper, Cognition's Devin, OpenHands), SWE-bench became genuinely agentic: the model is placed in a terminal and decides for itself whether to look around first, edit directly, or run a TDD-style loop — the same underlying task, formulated completely differently depending on what protocol choices (harness, budget, turn count) you bolt onto it. This is also where cost heterogeneity across providers becomes concrete: if Opus-class models charge roughly 200× more per token than a cheap model, a fixed-dollar-budget protocol and a fixed-turn-count protocol produce different comparisons entirely.

### 9. Designing tasks, environments, and verification (39:33–45:33)
**Problem statement** sits on a spectrum of prescriptiveness. WebShop ("find red basketball shoes under $30") is tightly constrained — binary success. SWE-bench is looser — you're told there's an issue, not the exact fix. CodeClash-style benchmarks are open-ended with no single correct solution at all — the metric becomes competitive (who does better relative to an opponent) rather than correctness-based (VendingBench's "manage a virtual vending-machine supply chain" is cited as another no-ground-truth, open-ended example).

**Environment** choices form their own spectrum: terminal (local machine vs. Docker-sandboxed vs. a VM/Mac Mini — each with cost and reproducibility trade-offs), live websites (amazon.com, airbnb.com directly — realistic but nondeterministic and occasionally legally fraught) vs. simulated clones (a coded replica of Reddit or Amazon — reproducible but less realistic), and increasingly creative domains (robotics simulators from NVIDIA, custom simulators, or real-world physical interaction).

**Verification** gets a 2×2 framing (a "Punnett square," in Yang's words):
- **Binary vs. continuous** reward: most benchmarks are 0/1 (succeeded or didn't). **SWE-fficiency** (Jeffrey Ma, Harvard/Google collaborators) is the counterexample — the task is "make this code faster," and reward can be a continuous ratio against a reference speedup (e.g., model achieves a 20× speedup against a 50× human-expert reference → score 0.4) rather than an all-or-nothing threshold. Whether to use 0/1 or a continuous score against the reference is a deliberate design choice, not a given.
- **Static vs. relative** grading: static means there's a fixed reference solution to check against (most current benchmarks); relative means grading is comparative/competitive (Elo-style), the direction Yang argues the field may increasingly need as models approach human-ceiling performance on tasks humans can still author — at some point it becomes very hard for a human to invent a task the model can't already do, and competition becomes the more natural way to keep discriminating between models.

### 10. Q&A: harnesses, scaffolds, and reward hacking (45:33–49:29)
Two student questions land on the same nerve. First: **does the harness used to run a model change its score, and whose job is it to pick one?** Yang: yes, decisively — the same model scores differently under different scaffolds. **mini-SWE-agent** (Kilian Lieret, Carlos Jiménez, Princeton collaborators) is cited as an intentionally minimal scaffold: no complex loops, no file-reading tool, literally one tool call that fires a batch action — compared to richer scaffolds like Claude Code or Codex. There is **no universal rule**: some benchmark designers tether a specific harness to the benchmark as a reliability requirement; others (SWE-bench, Terminal-Bench, per swebench.com and tbench.ai) explicitly allow multiple harnesses on their public leaderboards, so the same model reports different numbers under Claude Code vs. OpenCode vs. mini-SWE-agent — it becomes a *reporting/communication* detail, not a hard constraint. Second question, on reward hacking specifically within environment/leaderboard design: Yang leans on the course's prior reward-hacking material ([[Lecture 9 - Optimizing AI Agents, Prompts vs. Weights (GEPA, GRPO)|Lecture 9]]) and adds a leaderboard-integrity angle — maintaining trustworthy comparisons requires actually inspecting submitted trajectories (sometimes via an automated LLM auditor) to verify the task was solved the intended way, not merely that a final check passed (e.g., confirming a "build a repo from scratch" task wasn't actually solved by looking up an existing solution online).

### 11. Evaluation protocol: attempts, stopping, budgets (49:29–51:50)
This section is explicitly "the logistical bookkeeping that takes up half a page in a paper but matters enormously" — the full enumeration of what must be held fixed for fair comparison, and what varying becomes your actual ablation:
- **Attempts**: one shot, or multiple rollouts averaged/best-of/worst-of? (Pass@k and pass^k, named here as metrics to be covered in the next lecture, are the formal tools for this.)
- **Stopping/completion signaling**: if a task could take six hours, do you hard-cut at six hours regardless, and if the agent legitimately finishes in three, how does it signal "done" rather than silently continuing?
- **Wall-clock accounting for externalities**: if an evaluation requires an actual SFT training job to run as part of the task (e.g., a "post-train bench"), is the model's thinking time penalized by how long that job happens to take on a possibly-busy shared cluster? A congested Slurm queue inflating a 3-hour job to 4 hours could unfairly cost the model an hour of its effective budget — a protocol detail with real, non-obvious fairness consequences.
- **Model/harness configuration**: temperature, turn limits, cost limits, which scaffold — all per Sections 8–10.

Yang is explicit there is **no universally correct answer** to any of these; best practice is domain-specific (web agents and coding agents answer these questions differently), but every one of them must be specified and held constant for the resulting number to mean anything comparative.

### 12. Case studies: text games, web agents, τ-bench (51:50–1:02:34)
A rapid tour of agent-benchmark lineages, each illustrating the task-formulation/protocol framework concretely:
- **Text games** (TextWorld, NetHack) — "text" because the task is fully playable through terminal text, sidestepping multimodal understanding entirely; historically a popular early testbed (Karthik Narasimhan's MIT work) because it isolates agentic sequencing from perception difficulty.
- **ALFWorld** — used in the original ReAct paper; notably *not originally designed as a language-model benchmark* but as an embodied-agent benchmark, later adapted by bolting a visual-understanding component onto a TextWorld-style core — an early example of researchers repurposing an existing environment rather than building one from scratch for LLMs specifically.
- **WebShop** → **WebArena** → **τ-bench**, all tracing through the same author lineage as ReAct: WebShop (an early simplified Amazon clone, deliberately stripped of raw HTML noise so pre-2023-era models could parse it at all — contrasted with "World of Bits," Percy Liang's earlier toy single-page click-navigation benchmark) → WebArena (multiple realistic website replicas — e.g., an OpenStreetMap clone to avoid using real Google Maps — surfacing that different site types need genuinely different backing data infrastructure, like Postgres databases for an e-commerce clone) → **τ-bench** (Sierra, customer-service-oriented) which pushes the "user" dimension to its limit: grading looks at the **final database state** after a full user-interaction trajectory (e.g., was a flight cancellation correctly processed, given cancellation-policy constraints?) rather than at a single surfaced answer — a structurally different verification style than WebShop/WebArena's "did you reach the right end state," because a live, simulated user is now part of the loop. The arc WebShop→WebArena→τ-bench changes mainly two things over time: environment diversity (WebShop→WebArena) and the introduction of a user role that changes what verification even means (→τ-bench).

### 13. Case studies: Terminal-Bench, OSWorld, CodeClash (1:02:34–1:10:42)
- **Terminal-Bench** generalizes directly from an observation about **SWE-bench**: SWE-bench is fundamentally a terminal-environment task narrowly tethered to GitHub issues/repos; Terminal-Bench keeps the pytest-style verification infrastructure but removes the GitHub-specific constraint, letting verification check arbitrary states/actions, not just "does the patch apply and pass tests." The two benchmarks also diverged sharply in **data-collection methodology**: SWE-bench scales cheaply by crawling GitHub issues/PRs at scale; Terminal-Bench is fully hand-authored by paid human experts — reliable but bottlenecked by headcount, which is cited as a direct contributor to the rise of today's "data vending" industry (scalable human-expert task authoring as a service) and to the later shift toward Docker-image-based scalable task construction.
- **OSWorld** (HKU, Tao Yu's group) generalizes further: computer use, not just browser use, is the real umbrella encompassing both coding agents and web agents, since humans use whole computers. The paper's key design discipline: a task must *motivate using the whole environment* — dropping a pure SWE-bench-style task into OSWorld is a poor fit because the model can just open a terminal inside the VM and ignore the rest of the OS; a well-designed OSWorld task (e.g., manipulate local files via terminal, push results to GitHub via browser, verify and share via a second browser step) deliberately forces genuine cross-application interaction.
- **CodeClash** (Yang's own benchmark — flagged explicitly as self-promotion) directly tackles the **saturation problem**: static benchmarks get solved and need sequel versions (Terminal-Bench 1→2→2.1→3→4). CodeClash instead has two models' codebases **compete against each other directly** (e.g., competing poker bots across multiple rounds, each able to observe and adapt to the opponent's revealed strategy), with performance measured via Elo rather than a fixed test suite — deliberately harder to saturate because a model's score is capped by its opponents, the same Elo logic as Chatbot Arena (Section 4) now applied to agentic coding.
- Brief mentions: **BrowseComp** (Jason Wei, OpenAI) — queries requiring synthesis across multiple Wikipedia articles, good for testing multi-agent search; **VendingBench** — manage a virtual vending-machine supply chain, no ground truth; **AIRA-bench** (FAIR, Yoram Bachrach) and siblings **PaperBench**, **MLE-bench** (OpenAI Preparedness) — benchmarks testing whether AI can do the research-scientist job itself (data cleaning, running SFT/post-training pipelines) — explicitly flagged by Yang as "in practice really just: can AI do what AI researchers do," independent of the "RSI" framing some of this work is marketed under.

### 14. Properties of a good agent benchmark (1:10:42–1:21:06)
Yang's closing framework: **seven properties**, explicitly not exhaustive but reflecting what comes up repeatedly across all three instructors' experience, with a built-in tension between several of them:
1. **Challenging** — a benchmark a current frontier model already solves well isn't a useful measure going forward; if it's not hard enough, nobody will bother hill-climbing it.
2. **Discriminative** — if every model scores near 0% or near 100%, the benchmark tells you nothing about relative capability (explicitly linked back to [[Lecture 9 - Optimizing AI Agents, Prompts vs. Weights (GEPA, GRPO)|Lecture 9]]'s GRPO point that RL training signal requires *some* rollouts to succeed and some to fail — the same statistical logic applies to benchmarks distinguishing models).
3. **Realistic** — and here is the lecture's explicit **tension**: making a task harder by brute force (Yang's example: take 200 GitHub issues and squash them into one SWE-bench environment) is indeed more difficult, but is not obviously more natural or realistic. Yang applies this critique to his own prior work: CodeClash's main weakness is that its competitive arenas were all programming games (e.g., battle-snake-style competitions) — impressive that models can compete, but a legitimate, harsh question is "why do I care that my model can write a better battle snake than another model?" Difficulty and realism are not the same axis, and a benchmark can max out one while failing the other.
4. **Easy to run** — a benchmark requiring a long bespoke setup chain (download from Hugging Face, convert to a Postgres database, launch a platform-specific script, juggle several ports across terminals) will simply not get adopted, no matter how rigorous it is, because practitioners can't iterate on it fast enough. "Everybody's time is important."
5. **Easy to verify** — distinct from easy to run: verification itself can be a bottleneck (Yang's example: early SWE-bench's unit-test suites per instance took so long, across 500 instances with 10–100 tests each and no good parallelization, that the benchmark reportedly went largely unused for its first four or five months purely due to verification inconvenience — "benchmarking is a very human endeavor").
6. **Interpretable** — not just a paper and repo, but accessible surfaces for actually understanding *why* a model failed (Yang cites trajectory viewers, now easy to build given Claude Code-era tooling) — so a practitioner can look at failure modes and act on them (train differently, change the system), not just see a percentage.
7. **Durable** — benchmarks need mechanisms to resist contamination and obsolescence over time, and Yang walks through three concrete approaches used in the SWE-bench lineage specifically: **(a) a private test split** (**SWE-bench Pro**, from Scale AI) — a public set plus a private set the benchmark owners run on your behalf, so the actual eval tasks are never public; **(b) freshly human-authored tasks** (**DeepSWE**, from Datacurve) — tasks are publicly released but were never crawled from GitHub in the first place (human experts using Claude author organic SWE-bench-style issues from scratch), so they start uncontaminated, understanding this is a delaying tactic, not a permanent fix, since once released and hill-climbed they eventually contaminate too; **(c) a constantly refreshed live index** (**SWE-rebench**, **SWE-bench Live**, **LiveCodeBench**) — since a model has a known training cutoff, any GitHub issue/PR created after that cutoff is uncontaminated by construction, so continuously adding freshly created tasks keeps the benchmark perpetually ahead of contamination. **All three approaches delay contamination rather than permanently solving it** — this is presented as the realistic ceiling on durability, not a solved problem. Yang closes by naming this whole progression (harder tasks, better verification, better environments, proposed generation after generation) "the virtuous cycle of benchmarking."

## Core concepts (quick-scan version)

| Concept | One-line definition | Where it recurs later in the course |
|---|---|---|
| Task formulation | Problem statement + environment + verification — what the model is asked, what it can touch, how success is graded | [[Lecture 13 - LLM-as-a-Judge, How to Grade AI Agents\|Lecture 13]] (verification deep dive) |
| Evaluation protocol | Harness, attempts, stopping criteria, model settings — everything that must be held constant for fair comparison | Threaded through every benchmark case study |
| Benchmaxing / benchmark overfitting | Hyperfitting a system to a specific benchmark's shape at the cost of general quality | Direct callback to [[Lecture 9 - Optimizing AI Agents, Prompts vs. Weights (GEPA, GRPO)\|Lecture 9]]'s reward hacking |
| Binary vs. continuous verification | 0/1 success vs. a graded score against a reference (e.g., SWE-fficiency's speedup ratio) | [[Lecture 13 - LLM-as-a-Judge, How to Grade AI Agents\|Lecture 13]] |
| Static vs. relative (Elo) grading | Fixed reference solution vs. competitive/opponent-relative scoring | Chatbot Arena, CodeClash |
| Seven properties of a good benchmark | Challenging, discriminative, realistic, easy to run, easy to verify, interpretable, durable | Closing framework of this lecture |
| Durability strategies | Private test split, freshly human-authored tasks, constantly refreshed live index — each delays, not ends, contamination | SWE-bench Pro, DeepSWE, SWE-rebench/SWE-bench Live |
| Harness-dependent scoring | The same model scores differently under different scaffolds (mini-SWE-agent vs. Claude Code vs. OpenCode) | [[Lecture 15 - How Coding Agents Work, SWE-agent and Claude Code|Lecture 15]] |

## Explain it simply (the Feynman test)
Imagine two friends both claim "I can run a 5-minute mile." One ran it on a track, in running shoes, with a stopwatch starting the moment they began and stopping the moment they crossed the finish line. The other ran it on a sandy beach, in boots, and only counted the fastest of ten attempts, throwing out the nine slower ones. Both can truthfully say "I ran a 5-minute mile" — but you cannot compare their claims to each other, because the *conditions* weren't held the same. A benchmark score works exactly like this: "the model scored 85%" is the finish time, but without knowing the track (environment), the shoes (harness/scaffold), and the attempt-counting rule (one shot vs. best-of-ten), the number by itself tells you almost nothing you can compare against another number.

Now picture a teacher trying to design a genuinely useful exam. If every student aces it, the exam told you nothing (not discriminative). If it's so absurdly hard nobody can touch it, same problem from the other direction (not challenging enough to be worth climbing, or not realistic). If grading takes three weeks per student, nobody will want to take it twice to improve (not easy to verify). And if the exam questions get leaked and memorized year after year, eventually it stops testing understanding at all and starts testing memorization (not durable) — which is exactly why some exams rotate in genuinely new questions every year instead of reusing last year's bank.

Finally, the "benchmaxing" warning is the difference between a student who studies to actually understand chemistry and a student who memorizes last year's exact exam answer key. Both might get a 95% on that one test. Only one of them can actually do chemistry when the real, unfamiliar question shows up.

## First-principles breakdown

**Claim examined**: "A benchmark score is an objective, comparable measurement of model capability."

1. **Plain restatement**: if two different parties report "Model X scored 85% on Benchmark Y," those two 85%s mean the same thing and can be directly compared.
2. **Decomposition into ground truths**: a score is the output of a *function* with many hidden inputs — the harness/scaffold, the number of attempts and how they're aggregated, the turn/cost budget, the temperature, how task completion is signaled, and the specific verification method (binary vs. continuous, static vs. relative). The lecture's own evidence (Section 10: the same model scoring differently under mini-SWE-agent vs. Claude Code vs. OpenCode) shows these inputs are not cosmetic — they materially change the output number.
3. **Empirical vs. narrative**: this is not a hypothetical worry — Yang cites a live, ongoing practice (SWE-bench's and Terminal-Bench's public leaderboards explicitly allowing multiple harnesses, producing genuinely different numbers for the same underlying model) as direct, present-day confirmation that "same model, same benchmark name, different score" already happens routinely in the field, not as an edge case.
4. **Rebuilt plainly**: "Model X scored 85% on Benchmark Y" is actually a compressed, underspecified claim — the full, honest claim is "Model X scored 85% on Benchmark Y, run with harness H, at temperature T, with N attempts aggregated by method A, under a budget of B." Dropping the back half of that sentence doesn't make the number wrong, but it makes any comparison against a *different* back half invalid, even when the benchmark's name is identical.
5. **Boundary this reveals**: this is precisely why the lecture spends as much time on "evaluation protocol" bookkeeping (Section 11) as on task design — and why Yang frames benchmark papers' seemingly boring half-page of logistics as the actual load-bearing content for anyone trying to reproduce or compare results. Any claim like "Model X beats Model Y on Benchmark Z" sourced from two different reports should be treated as unverified until you've confirmed the evaluation protocol — not just the benchmark name — was actually the same in both.

**Claim examined #2**: "Making a benchmark harder makes it a better benchmark."

- **Ground truth**: a benchmark's usefulness depends on both difficulty (challenging, discriminative) *and* whether what it measures still maps to something real (realistic, interpretable) — these are explicitly separate axes in the lecture's seven-property list, not one continuum.
- **Chain**: Yang's own worked counterexample (200 GitHub issues squashed into one environment) is strictly harder than standard SWE-bench by any difficulty metric, yet nothing about that construction makes the resulting task more representative of a real engineering workflow — in fact it may make it less representative, since no human engineer actually receives 200 simultaneous unrelated issues to resolve as one unit.
- **Boundary**: this is exactly the self-critique Yang applies to his own CodeClash benchmark — its competitive-games framing (e.g., battle-snake-style arenas) is genuinely harder to saturate and genuinely discriminative via Elo, but the honest question "why do I care that my model writes a better battle snake?" shows difficulty and realism can trade off against each other even within one benchmark design, and a benchmark author has to actively defend the realism axis, not assume rising difficulty automatically carries it along.

## Visual representation

### The two-component anatomy of any agent benchmark
```mermaid
flowchart TD
    B[Agent Benchmark] --> TF[Task Formulation]
    B --> EP[Evaluation Protocol]
    TF --> PS[Problem statement\nprescriptive <-> open-ended]
    TF --> ENV[Environment\nterminal / web / simulated / live]
    TF --> VER[Verification\nbinary/continuous, static/relative]
    EP --> H[Harness / scaffold]
    EP --> ATT[Attempts\none-shot vs. best-of-N]
    EP --> STOP[Stopping criteria\nturn limit, cost limit, self-reported done]
    EP --> CFG[Model settings\ntemperature, budget]
```

### The durability problem: three delaying strategies against contamination
```mermaid
flowchart LR
    C[Contamination risk\nmodel trained on public task data] --> S1[Private test split\ne.g. SWE-bench Pro]
    C --> S2[Freshly human-authored tasks\ne.g. DeepSWE]
    C --> S3[Constantly refreshed live index\ne.g. SWE-rebench, LiveCodeBench]
    S1 --> R[All three delay, not end,\ncontamination over time]
    S2 --> R
    S3 --> R
```

### The seven properties, with the central tension highlighted
```mermaid
flowchart TD
    GB[Good agent benchmark] --> CH[Challenging]
    GB --> DI[Discriminative]
    GB --> RE[Realistic]
    GB --> ER[Easy to run]
    GB --> EV[Easy to verify]
    GB --> IN[Interpretable]
    GB --> DU[Durable]
    CH -.tension.- RE
    DI -.tension.- RE
```

## Worked example — built directly in your vault
Built `Examples/Lecture12-benchmark-protocol-scorer.py`: a runnable, annotated simulation of the lecture's core claim that **a benchmark score is a function of its evaluation protocol, not just the task**. The script hard-codes one toy agent's per-attempt trajectory outcomes on a fixed 10-task suite and shows that the "reported score" changes depending purely on protocol choices applied *after* the same underlying rollouts were produced — single-attempt vs. best-of-3-attempts aggregation, and a binary pass/fail reading vs. a continuous partial-credit reading of the same raw outcomes (echoing SWE-fficiency's binary-vs-continuous verification choice from Section 9). This is a teaching simulation with hard-coded synthetic outcomes, not a call to a real LLM or a real benchmark harness — it exists to make concrete, in runnable code, exactly how two people can report different scores for "the same model on the same benchmark" without either of them being wrong, purely because of protocol choices downstream of identical raw data.

Verified: `python3 -I Examples/Lecture12-benchmark-protocol-scorer.py` runs clean and prints the four different "reported scores" derived from one fixed set of synthetic rollout outcomes, plus a self-check assertion that best-of-3 aggregation is never lower than single-attempt aggregation on the same data (a basic sanity property any aggregation scheme like this must satisfy).

## Real-world implementation guide
1. Before you trust or cite any benchmark leaderboard number, explicitly ask the evaluation-protocol question: what harness, how many attempts aggregated how, what turn/cost budget, what temperature? If the source doesn't say, treat the number as not directly comparable to another report of "the same" benchmark.
2. Before building your own eval for a project, run it through the seven-property checklist (Section 14) explicitly, including the tension check: is this hard *and* realistic, or did you buy difficulty at the cost of realism (the 200-squashed-issues trap)?
3. If your eval will be reused repeatedly (e.g., as a regression gate in CI for an agent you maintain), budget for durability from day one: decide now whether you'll keep a private held-out slice, periodically author fresh tasks, or refresh from a live source — don't wait until contamination is already a problem.
4. When a model does poorly on your eval, use Section 5's decision tree explicitly: data intervention (more/better training examples), system intervention (prompt or tool-access changes), or evaluation intervention (the task itself may be unrealistic) — in that order of how reversible/cheap each is to try.
5. Watch your own metrics for "benchmaxing" tells the way Yang describes the try/except example: a model (or your own eval-optimized system) that aces your metric but behaves strangely off-distribution is a sign the metric, not the system, may be the thing that needs fixing.

Checklist for this week:
- [ ] Pick one benchmark leaderboard number you've cited or trusted recently (any domain) and try to find its full evaluation protocol (harness, attempts, budget) — note whether it was actually disclosed.
- [ ] Apply the seven-property checklist to one eval you currently use (even an informal one) for a project of your own, and identify its weakest property.
- [ ] Run `Examples/Lecture12-benchmark-protocol-scorer.py` and change the aggregation method to worst-of-3 instead of best-of-3 to see how far a "score" can move using identical raw rollouts.

## What the source doesn't tell you — community perspective (2024–2026)
- **The "LLM-as-judge is reliable" claim (Section 4, AlpacaFarm) is more contested outside the lecture than the lecture's brief mention suggests.** Independent follow-up work on LLM-as-judge methods has documented systematic biases (position bias, verbosity bias, self-preference bias where a model judge favors outputs resembling its own style) that can inflate or distort comparative rankings — the lecture defers the full mechanics to [[Lecture 13 - LLM-as-a-Judge, How to Grade AI Agents|Lecture 13]], but it's worth treating "the judge is reproducible and human-aligned" as a claim requiring its own scrutiny per benchmark, not a settled property of the method in general.
- **Contamination is a deeper, better-documented problem than "delay, don't solve" implies.** Beyond the three strategies Yang names, the broader benchmark-design literature has also documented subtler contamination routes — e.g., a model indirectly learning benchmark-adjacent patterns through web-scale pretraining even on a "private" split's *topic* or *style*, not just its literal text — which is one reason live/refreshed-index approaches (SWE-bench Live, LiveCodeBench) have gained traction as the more durable of the three strategies the lecture names, since literal novelty (not just privacy) is harder to circumvent.
- **The "harder = better benchmark" critique Yang applies to his own CodeClash work is part of a broader, ongoing community debate about agentic benchmark validity** — the Zhu et al. "Establishing Best Practices for Building Rigorous Agentic Benchmarks" paper assigned as this lecture's reading is itself a response to a wave of agent benchmarks criticized for exactly this difficulty-without-realism pattern; treating this lecture's seven properties as a checklist to apply skeptically to *new* benchmarks you encounter (including ones built after this lecture was recorded) is more useful than treating the list as settled doctrine.

## Deeper commentary — how this applies to your setup specifically
Every time you evaluate whether a new model or coding-agent harness is "better" for your own work (including decisions about which model Claude Code itself runs, or which agent framework to adopt for a personal project), this lecture's two-component framework is directly applicable: before trusting a vendor's reported benchmark score, ask what harness/protocol produced it, and recognize that your own usage pattern is itself a different "evaluation protocol" than whatever produced the leaderboard number — so a benchmark-topping model is not guaranteed to be the best fit for your specific workflow, attempt budget, and tolerance for cost per token. The seven-properties checklist is also directly reusable if you ever build even an informal eval set for your own agent tooling (e.g., a personal regression suite of tasks you ask any new model/agent combination to complete before adopting it) — in particular, the "easy to run" and "easy to verify" properties are often the ones personal, informal evals skip, which is exactly the trap Yang warns causes adoption to stall even for a rigorous benchmark.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Whenever you read "Model X scored Y% on Benchmark Z" from now on, actively look for (or ask for) the evaluation protocol before treating the number as comparable to any other report of the same benchmark.
- [ ] When designing or adopting any eval (benchmark, regression suite, or informal test set), explicitly check it against all seven properties, not just "is it hard enough."
- [ ] Run `Examples/Lecture12-benchmark-protocol-scorer.py` and modify the toy rollout data to include a task where best-of-N and single-attempt scoring disagree by more than 50 percentage points, to build intuition for how much attempt-aggregation alone can move a reported number.

## Questions / things to decide for your own vault
- Whether to keep a running "evaluation protocol" note for any benchmark numbers you cite in future lecture notes in this course (several later lectures reference SWE-bench/Terminal-Bench numbers) — this lecture argues the protocol is load-bearing, but doesn't mandate a format for tracking it.
- Whether your own worked-example scripts in this course folder should eventually include a "protocol sensitivity" check (as this lecture's worked example does) as a standing pattern, now that this lecture has made the protocol-changes-the-score point explicit — your call for later lectures' Examples/ files.

## Practice
- Exercises: [[Lecture 12 - Exercises]] · Answers: [[Lecture 12 - Exercises - Answers]]
- Quiz: [[Lecture 12 - Quiz]] · Answers: [[Lecture 12 - Quiz - Answers]]
- First-principles assignments: [[Lecture 12 - First-Principles Assignments]] · Answers: [[Lecture 12 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cs329z/lecture12` — see [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Flashcards]]

## Sources (external, beyond the original material)
- [Establishing Best Practices for Building Rigorous Agentic Benchmarks (arXiv)](https://arxiv.org/abs/2507.02825) — Zhu et al., this lecture's assigned reading
- [MMLU: Measuring Massive Multitask Language Understanding (arXiv)](https://arxiv.org/abs/2009.03300) — Dan Hendrycks et al., the exam-benchmark umbrella discussed at ~11:09
- [GPQA: A Graduate-Level Google-Proof Q&A Benchmark (arXiv)](https://arxiv.org/abs/2311.12022) — David Rein et al., the PhD-level benchmark cited at ~15:47
- [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena (arXiv)](https://arxiv.org/abs/2306.05685) — the Chatbot Arena/Elo paper cited at ~18:01
- [AlpacaFarm: A Simulation Framework for Methods that Learn from Human Feedback (arXiv)](https://arxiv.org/abs/2305.14387) — the LLM-auto-annotator rubric system cited at ~17:28
- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues? (arXiv)](https://arxiv.org/abs/2310.06770) — John Yang et al., discussed throughout Sections 8–9, 13–14
- [ALFWorld: Aligning Text and Embodied Environments for Interactive Learning (arXiv)](https://arxiv.org/abs/2010.03768) — cited at ~54:06
- [WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents (arXiv)](https://arxiv.org/abs/2207.01206) — cited at ~55:25
- [WebArena: A Realistic Web Environment for Building Autonomous Agents (arXiv)](https://arxiv.org/abs/2307.13854) — cited at ~57:27
- [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains (arXiv)](https://arxiv.org/abs/2406.12045) — cited at ~59:55
- [OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments (arXiv)](https://arxiv.org/abs/2404.07972) — cited at ~1:05:18
- [BrowseComp: A Simple Yet Challenging Benchmark for Browsing Agents (arXiv)](https://arxiv.org/abs/2504.12516) — Jason Wei et al., cited at ~1:09:20
- [MLE-bench: Evaluating Machine Learning Agents on Machine Learning Engineering (arXiv)](https://arxiv.org/abs/2410.07095) — OpenAI Preparedness, cited at ~1:10:33
- [CS329Z Lecture 12 — YouTube](https://www.youtube.com/watch?v=_iVIugwpiUI) — the lecture video itself

## Footnotes
[^1]: Raffel, Colin, et al. "Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer" (T5). JMLR 2020 — the unification-into-one-task-shape moment credited at ~7:12.
[^2]: Rajpurkar, Pranav, et al. "SQuAD: 100,000+ Questions for Machine Comprehension of Text." EMNLP 2016 — the Stanford Question Answering Dataset example walked through at ~5:40.
[^3]: Liu, Haokun, et al. (lineage incl. MMLU-Pro authors), "MMLU-Pro: A More Robust and Challenging Multi-Task Language Understanding Benchmark." 2024 — the harder MMLU variant discussed at ~13:46.
[^4]: Ma, Jeffrey, et al. "SWE-fficiency" — the continuous-reward, speed-optimization benchmark discussed at ~43:34 (Harvard/Google collaborators, as named in the lecture).
[^5]: Lieret, Kilian; Jiménez, Carlos E., et al. — mini-SWE-agent, the minimal single-tool-call harness discussed at ~46:52.

## Claude's pick — what I'd flag as most important
- The task-formulation/evaluation-protocol split is the single most reusable idea in this lecture — it converts "is this benchmark good?" from a vague feeling into a checklist you can actually run against any leaderboard claim you encounter from now on, inside or outside this course.
- The durability section's "all three strategies delay, not end, contamination" is an unusually honest admission from inside the field's own leading benchmark-builder (Yang himself maintains SWE-bench) — it's worth remembering specifically because it pre-empts the temptation to treat any one new "contamination-proof" benchmark claim at face value.
- Yang's self-critique of his own CodeClash benchmark (difficulty and realism can trade off against each other, even in your own work) is the most intellectually honest moment in the lecture and the best worked example of the challenging-vs-realistic tension — more convincing coming from the benchmark's own author than it would be as a purely external criticism.

## Related
- Previous: [[Lecture 11 - Better Data for AI Agents, Data Selection and Quality]]
- Next: [[Fireside Chat - Andrew Ng on Building AI Agents]]
- MOC: [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - MOC]] *(not yet built — pending remaining lectures)*
