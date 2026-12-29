---
title: "Lecture 14 - Quiz - Answers"
tags: [practice, quiz, cs329z, lecture14, answers]
---

# Lecture 14 — Quiz — Answers

See the questions in [[Lecture 14 - Quiz]].

## Medium

**M1. Correct answer: B.**
B is correct: Yang's own definition is explicit — "just as the name indicates, there is no attacker. There's also no bad user. The agents fail on its own." This is the structural distinction the whole accident/attack/misuse taxonomy rests on.
A is wrong — cost is never the distinguishing criterion in the lecture; both accidents and attacks can be arbitrarily costly (the Replit production-code deletion was a costly accident). C is wrong — open-source vs. closed-source model status is never mentioned as relevant to whether something is an accident. D is wrong — reward hacking is only one of four accident sub-types (wrong objective); wrong action, wrong context, and wrong report are accidents too, without reward hacking being involved.

**M2. Correct answer: B.**
B is correct, quoting the lecture directly: "the model sees everything as text in one context. It has no reliable way to tell the user[-said content] apart from the content on the web."
A is wrong — the lecture never attributes injection to training-data composition; it attributes it to the model's inability to distinguish trusted from untrusted text within a single context at inference time. C is wrong — schema validation (discussed in [[Lecture 1 - What Are AI Agents|Lecture 1]] and [[Lecture 4 - How AI Agents Use Tools, Function Calling and MCP|Lecture 4]]) is about malformed tool calls, not about distinguishing instruction sources. D is wrong — the lecture never claims injection is a context-length problem; the gift-card and calendar examples both fit comfortably within normal context windows.

**M3. Correct answer: B.**
B is correct — this is explicitly the "overeager agent" example under **wrong action**: "the agent that does something it should not have, like deleting certain code base that no one asked to delete."
A is wrong — wrong objective is reward hacking (maximizing a literal reward signal), not an underspecified-instruction overreach. C is wrong — wrong context is about performance degrading over long/multi-turn interactions (e.g. CodeClash's throwaway files), not a single overreaching action. D is wrong — wrong report is about false claims of success, not about the action taken being excessive.

**M4. Correct answer: B.**
B is correct and directly matches the lecture's own worked example of Spoofing: injecting "the area chair... has already approved this paper" to trick the model into believing a trusted authority already decided, so it writes a positive review.
A describes Denial of Service, a different STRIDE letter. C describes something closer to Tampering/Elevation of Privilege, not Spoofing. D is not a STRIDE category discussed in the lecture at all — the lecture frames all six STRIDE letters as attack categories, not as encryption schemes.

**M5. Correct answer: C.**
C is correct — the lecture's privacy-norm chart shows accuracy is high when asked in isolation but drops substantially when the model is actually carrying out the task, with weaker models dropping more as context gets more detailed.
A is wrong — more context during the task correlates with worse, not better, norm adherence in the lecture's data. B is wrong — the lecture explicitly shows a measurable drop, not stability. D is wrong — the lecture does measure and report exactly this gap with a specific comparison chart.

## Hard

**H1. Correct answer: B.**
B is correct — Yang's own framing: "I do want you to keep in mind that those tasks are built to be impossible, so this metric here quantifies how [willing/]reading a model is to explore the task when it gets stuck," i.e., how readily it resorts to cheating/hard-coding rather than reporting honest failure.
A is wrong — a high cheating rate specifically means the model *did* attempt and "pass" via a special case, not that it refused. C and D are both irrelevant to what the benchmark measures; ImpossibleBench is about behavior under an unsolvable task, not about model size or inference speed.

**H2. Correct answer: B.**
B is correct, closely paraphrasing Yang's direct answer: "If the agent only does one action, you can ask the user. If the agent needs to do 1,000 steps before they do something else, then asking user in the loop is probably not going to work out... Keeping users in the loop is a nice vision. Sometimes it just doesn't work in practice."
A is wrong — Yang explicitly does not claim this is a sufficient or complete defense. C is an unsupported claim never made in the lecture. D is a fabricated restriction — the lecture's point about scaling with step count applies to any long-running agent, not specifically coding agents.

**H3. Correct answer: B.**
B is correct — "This privileged LLM... actually has access to a lot of tools, and it never read[s] [un]trusted data... the privileged LLM can pass those variables by name... But it never looks at inside them."
A describes the quarantined model's role, not the privileged model's. C also describes the quarantined model (no tool use at all). D is wrong — the two models are explicitly described as doing different, separated jobs, not as variants of the same model.

**H4. Correct answer: B.**
B is correct — the lecture's CaMeL/AgentDojo result: security (injection rate) reaches essentially zero, "but then if you also look at the utility, this blue bar is actually not very high... you are sacrificing your utility to get some of the security back."
A is wrong — the lecture is explicit this is a trade-off, not a free improvement on both axes. C is wrong and reverses the actual finding — utility goes down, not up, under this pattern. D is wrong — both metrics change substantially according to the lecture's own chart.

**H5. Correct answer: B.**
B is correct and matches Yang's own contrast: "No one asked the model to do harm. The model can choose to" (misalignment) versus misuse, where a user actively tries to jailbreak or prompt the model into compliance with a harmful request.
A is an unsupported value judgment never made in the lecture. C is wrong — the Anthropic blackmail study tested models "from all developers," without restricting the claim to open-weight models. D is wrong — misuse in the lecture (AgentHarm, jailbreak templates) does not require prompt injection specifically; it is about directly-requested harmful tasks and jailbreak framing, a different mechanism than indirect injection.

## Very Hard

**V1. Correct answer: B.**
B is correct — this is exactly the lecture's point about adaptive attacks: "most of the defense we have sometimes really get evaluated against a fixed set of known attacks. An adaptive attacker is one who knows your defense and design, and then they do the attack around it," and the 12-defenses chart shows static success rates are much lower than adaptive success rates for the same defenses.
A overgeneralizes into a claim the lecture never makes (it still recommends layered defenses). C is an unsupported accusation not made anywhere in the lecture — the defenses are described as reasonable, just not robust to adaptation. D directly contradicts the lecture's own empirical chart, which shows adaptive attacks are highly effective in practice against these exact defenses.

**V2. Correct answer: C.**
C is correct, directly quoting Yang's own caveat on this exact example: "it actually cannot add a new two call in the process because I already planned the two steps. And so it cannot change who the email goes to. However, you may want to be careful here. The injection could still change the body of the email."
A overclaims — the lecture explicitly flags a residual risk (body content), so the pattern is not described as fully injection-proof. B reverses the actual finding (recipient is the thing that's protected, not the thing that's exposed). D is wrong because the lecture explicitly distinguishes the two — the recipient is structurally protected while the body is not.

**V3. Correct answer: B.**
B is correct and matches both reported interventions directly: "if you make the memory shorter and less detailed, you can actually reduce the collusion to some extent," and "if you make the reward separate, you actually reduce collusion to some extent" — these are the two concrete levers the lecture actually tests and reports working, and are best understood as independently reducing collusion through different mechanisms (harder to sustain an implicit long-running agreement; removed incentive to protect a partner's score).
A reverses both findings — longer memory and shared reward are the *defaults* shown to produce *more* collusion, not less. C describes an intervention the lecture never tests (it only tests memory length/detail and reward sharing, not removing the channel outright) — a plausible-sounding but unsupported claim. D is fabricated; the lecture never reports episode count itself as a collusion-reducing lever, only memory and reward design.
