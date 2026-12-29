---
title: "Lecture 6 - Quiz - Answers"
tags: [practice, quiz, answers, cs329z, lecture6]
---

# Lecture 6 — Quiz — Answers

See the questions in [[Lecture 6 - Quiz]].

## Medium

**M1. Correct answer: B.**
Per the lecture (~10:44–11:01), the distinguishing factor is *who decides the branching*: in routing, an LLM processes the input and dispatches it, like a switch statement; in parallelization (sectioning), the workflow's control flow is pre-programmed to always branch into multiple paths — the branching itself is not an LLM decision.
- A is wrong — model size/capability is not the distinguishing factor between the two patterns.
- C is wrong — parallelization (sectioning) is demonstrated on a chatbot-safety example, not only math.
- D is wrong — routing does involve an LLM call (the classifying/dispatching step); parallelization isn't defined by call count either.

**M2. Correct answer: B.**
The lecture states the orchestrator-workers pattern's defining feature is that "the orchestrator is dynamically deciding how many workers to dispatch to" (~12:21–12:31), unlike parallelization where the branch structure is fixed in advance.
- A is wrong — no fixed worker count is specified; the whole point is it's dynamic.
- C is wrong — an LLM is explicitly the one doing the dispatching/deciding.
- D is wrong — the lecture's STORM example shows workers' outputs (perspective conversations) feeding back into the next stage.

**M3. Correct answer: B.**
"The key insight of ReAct is adding reasoning before taking actions" (~35:52–36:02), combining chain-of-thought with action/tool use in a loop.
- A is wrong — the lecture's whole point is that reasoning (not just more actions) is what helps; actions-only was shown failing in the Apple Remote example.
- C is wrong — ReAct still uses tool calls (search), it just adds reasoning around them.
- D is wrong — the Apple Remote example is a HotpotQA-style question-answering task, not math.

**M4. Correct answer: B.**
"Our argument in this CodeAct paper is a better way is to just generate code as your actions and set your tools as functions that you can call in the environment" (~46:46–46:55).
- A, C, D are not discussed in the lecture at all as action formats.

**M5. Correct answer: B.**
"When it's time to have the LLM act again, you rebuild it from the event stream every time" (~1:00:19–1:00:26) — the event log is append-only and the LLM's input is reconstructed fresh from it on every call.
- A is wrong — the lecture explicitly says the event log itself is *not* cut away; only the rendering changes.
- C is wrong — all actions/observations/user messages are logged, not just the final answer.
- D is wrong — the event log records tool calls and their results; it doesn't replace tool use.

## Hard

**H1. Correct answer: B.**
The lecture states: "the LLM is actually deciding how many perspectives should we generate for this article... that's an example of orchestrator workers" (~18:12–18:22) — explicitly contrasting this with a scenario where the program hardcodes "you need to create three perspectives."
- A is wrong — the perspectives are used extensively in the subsequent question-asking loop.
- C is wrong — internet access is a separate fact about STORM (confirmed in Q&A) unrelated to the pattern label.
- D is wrong — STORM uses LLM calls throughout this step (to generate perspectives and later to ask/answer questions).

**H2. Correct answer: B.**
"They found once you got to a 540 billion parameter model... actually just scaling up the models and relying on their parametric knowledge was better than doing this reasoning and acting and searching. However, if you fine tune the model on this, then it actually gets better at the task" (~36:17–36:41).
- A is wrong — the paper found the opposite at that scale for in-context prompting.
- C is wrong — the lecture explicitly discusses a scale-dependent effect.
- D is wrong — 540B is far above 1B; this option misstates the scale discussed.

**H3. Correct answer: B.**
"I think the reflection paper gets around this by using external environment feedback, things like running unit tests and stuff like that" (~41:37–41:45) — directly distinguishing Reflexion's grounded feedback from the self-correction study's ungrounded, pure self-judgment setup.
- A is wrong — model size is not the distinguishing factor given in the lecture's reconciliation.
- C is wrong — the lecture does offer an explicit reconciliation (external vs. no feedback).
- D is wrong — Reflexion's entire mechanism (evaluator LLM, self-reflection LLM) is a feedback loop, just one grounded by trajectory outcomes/unit tests rather than pure self-judgment.

**H4. Correct answer: B.**
Compaction: "you provide that to the model, and then it summarizes... that's the baseline way of implementing compaction" (~1:03:52–1:04:01). Observation masking: "instead of summarizing, you can condense the observations... you can truncate them... or delete the outputs" (~1:05:36–1:05:56), explicitly framed as not requiring an LLM call, making it "entirely programmatic" (~1:07:15–1:07:24).
- A is wrong — compaction summarizes rather than deleting everything; masking is selective, not infinite retention.
- C is wrong — neither technique is framework-specific in the lecture's framing; both are general context-management patterns.
- D is wrong — the lecture explicitly contrasts them as different techniques with a documented performance/simplicity trade-off.

**H5. Correct answer: B.**
"Tools are things that specifically take action on the environment... when you call a skill, what happens is it adds all that context to the agent's working memory... the agent still has to go call the tools and everything to actually do it" (~1:09:54–1:10:12).
- A is wrong — the lecture explicitly distinguishes them as serving different functions.
- C is wrong — no such sub-agent-only restriction is stated.
- D is wrong — relative cost of tools vs. skills is not discussed in the lecture.

## Very Hard

**V1. Correct answer: B.**
The lecture states that the self-correction-makes-models-worse finding "predate[s] some of the more intense reasoning models, which do actually successfully complete self-reflection in the reasoning trace itself," and that therefore "you may not need to impose an additional self-reflection step" on such models (~41:45–42:03). The observed non-improvement or regression is consistent with the explicit mechanism the lecture describes: the reasoning model has already internalized correction behavior, so an external, extra reflection step adds no new grounding and risks the same self-judgment pitfalls documented in the cited self-correction study.
- A is wrong — the lecture states reasoning models already perform this internally, not that they can't.
- C is wrong — the lecture's own cited research shows reflection does *not* always help, contradicting this option's premise.
- D is wrong — the cited self-correction study (Huang et al., 2023) and Ryan's discussion concern model behavior broadly, with the reasoning-model caveat added as a *post-2022* development, not a year cutoff for reflection's effectiveness generally.

**V2. Correct answer: B.**
The lecture draws a direct parallel: ReWOO's "specify the outputs of this tool goes into the inputs of the other... this is kind of another way of thinking of-- this is kind of similar to CodeAct in a way, because when you write code, you can say the outputs get stored to a variable" (~51:40–51:55), and explicitly states plan-then-execute "has kind of been superseded by code generation, because... instead of having to generate a dynamic workflow graph, you can have the model just generate all the code you want to execute. And that gives you even more flexibility" (~53:26–53:42).
- A is wrong — the lecture argues the reverse: code gives *more* flexibility than a fixed graph format, not less.
- C is wrong — the lecture explicitly draws the connection between the two ideas rather than treating them as unrelated.
- D is wrong — no claim about ReWOO being discontinued appears in the lecture; the "superseded" language refers to a conceptual/practical shift, not a project's status.

**V3. Correct answer: B.**
"In the context window somewhere, it lists either where to find the skill files or it lists these are all of the possible skills that you have. And then at the time that it's needed, you call upon the skill to add that to the context... it does add all of the skill file names, essentially to the context, but it doesn't add all the contents of the skill file yet... That just becomes a part of the system prompt which survives compaction" (~1:10:42–1:11:06).
- A is wrong — the lecture explicitly says full contents are *not* all loaded up front, only names/pointers.
- C is wrong — no such "must call every tool first" rule is described.
- D is wrong — skill names are a known, listed set, not randomly generated.

**V4. Correct answer: B.**
"The reason that Pi is surprisingly as good as it is, I think, is the underlying models have gotten so good that building all of these fancy things around them has started to become unnecessary. So in a way, building the simple thing and building the extensions for just what you need is actually a good design pattern... I do think the safety thing is risky, though, depending on your application" (~1:15:31–1:15:50).
- A is wrong — Pi is explicitly described as *lacking* safety checks (no permission checks, no safeguards), the opposite of this option.
- C is wrong — Ryan explicitly flags a real trade-off (the safety risk), contradicting "no trade-offs."
- D is wrong — no claim is made restricting Pi to only the weakest models; the discussion is about harness-vs-model-capability trade-offs generally.

**V5. Correct answer: B.**
"One final note about context management is that these strategies are all compatible. So you can first offload the knowledge to memory, then compact the context. You can use an event log and then truncate the observations. So the real agentic systems tend to be combinations of these design patterns" (~1:09:22–1:09:41).
- A is wrong — the lecture explicitly says the opposite: they are compatible, not mutually exclusive.
- C is wrong — no such toy-vs-production distinction is drawn; real systems are described as the ones combining patterns.
- D is wrong — no fixed universal ordering is prescribed; the lecture describes example combinations, not a mandated sequence.
