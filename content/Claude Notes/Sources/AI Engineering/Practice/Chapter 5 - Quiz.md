---
title: "Chapter 5 — Quiz"
tags: [book-notes, ai-engineering, practice, quiz]
---

# Chapter 5 — Quiz

Back to [[Chapter 5 - Prompt Engineering]]. Answers: [[Claude Notes/Sources/AI Engineering/Practice/Chapter 5 - Quiz - Answers]]

## Medium

**M1.** What is in-context learning?
A. Updating a model's weights using examples from a prompt
B. Teaching a model desired behavior via examples in the prompt, without any weight updates
C. Training a model exclusively on context-free data
D. A technique that only works with zero-shot prompts

**M2.** Per the chapter's convention, what is the difference between "prompt" and "context"?
A. Prompt refers to the whole input to the model; context refers to the information provided so the model can perform the task
B. Prompt and context are always identical with no distinction
C. Context refers only to system prompts; prompt refers only to user prompts
D. Context is a technique only used in finetuning, not prompting

**M3.** What does the needle-in-a-haystack (NIAH) test measure?
A. A model's training data size
B. Whether a model can retrieve specific inserted information from different positions within a long prompt
C. A model's token generation speed
D. The number of parameters in a model

**M4.** What is prompt decomposition?
A. Compressing a prompt into fewer tokens
B. Breaking a complex task into a chain of simpler, single-purpose prompts
C. Removing all examples from a prompt
D. A technique that only applies to image generation prompts

**M5.** What is the difference between jailbreaking and prompt injection, per the chapter's treatment?
A. They are treated as fundamentally unrelated techniques with no overlap
B. The chapter treats them as closely related, sharing the same goal of getting a model to express undesirable behavior, and uses "jailbreaking" to refer to both
C. Jailbreaking only applies to image models; prompt injection only applies to text models
D. Prompt injection always requires physical access to the model's servers

**M6.** What is indirect prompt injection?
A. Malicious instructions placed directly in the user's own typed prompt
B. Malicious instructions planted in content that a model's tools (e.g., web search, email, retrieval) later retrieve and feed back to the model
C. A defense technique that blocks all tool use
D. An attack that only works on models without internet access

## Hard

**H1.** Why does the chapter argue that chat template mismatches are particularly dangerous bugs to debug?
A. They cause the application to crash immediately with a clear error message
B. They cause silent failures — the model still produces plausible-looking output even when the template is wrong, making the bug hard to detect
C. They only affect models with fewer than 1 billion parameters
D. They can only occur when using commercial APIs, never open source models

**H2.** Per the chapter's example involving Nasr et al. (2023), what made the "divergence attack" a more significant finding than earlier training-data extraction methods (Carlini et al., 2020; Huang et al., 2022)?
A. It required knowing the exact surrounding context an item appeared in during training
B. It demonstrated that training data could be extracted without needing any prior knowledge of the specific context surrounding the target data
C. It only worked on image generation models, not language models
D. It proved that no language model ever memorizes training data

**H3.** Why does the chapter recommend evaluating a prompt change "in the context of the whole system" rather than in isolation?
A. Because individual subtask evaluation is always more accurate than system-level evaluation
B. Because a prompt change that improves one subtask's isolated score can still degrade the overall system's performance
C. Because whole-system evaluation is always cheaper than subtask evaluation
D. Because individual subtasks cannot be evaluated separately under any circumstances

**H4.** Per the chapter's discussion of the Instruction Hierarchy (Wallace et al., 2024), why does placing tool outputs at the lowest priority level specifically help defend against indirect prompt injection?
A. It prevents the model from using tools altogether
B. Indirect prompt injection attacks plant malicious instructions in tool outputs, so making tool outputs the lowest-priority instruction source means higher-priority system/user instructions should override injected ones in a conflict
C. It increases the model's context length
D. Tool outputs are never processed by the model under this hierarchy

**H5.** Per the chapter's discussion of borderline requests in safety finetuning, why is simply maximizing refusal of ambiguous requests not the correct safety goal?
A. Because it is impossible to train a model to refuse anything
B. Because an overly cautious system can wrongly refuse legitimate requests (e.g., a locked-out homeowner asking how to break into their own room), harming genuine users even as it blocks some attackers
C. Because refusing ambiguous requests always increases a model's violation rate
D. Because borderline requests do not exist in real applications

## Very Hard

**V1.** A team observes that their AI judge inconsistently flags prompt-injection attempts depending on whether the malicious instruction arrives via direct user input or via a retrieved search result. Using the chapter's framework, what is the most precise explanation for why defenses must address both direct and indirect injection separately?
A. Direct and indirect injection are identical attacks requiring identical defenses
B. Direct injection arrives in the user's own prompt (addressable by prompt- and model-level defenses), while indirect injection arrives via tool outputs the model treats as context, requiring system-level safeguards like tool-output prioritization and content provenance tracking, since the malicious content never passes through user-facing input filtering at all
C. Indirect injection only affects image generation models
D. Direct injection cannot be defended against under any circumstances

**V2.** Combining the chapter's point that "larger models memorize more" with its divergence-attack discussion, what is the most defensible conclusion about scaling trends and training-data-extraction risk?
A. Larger models are always safer from extraction attacks because they generalize better
B. All else equal, larger models' increased memorization capacity directly increases their vulnerability to training-data extraction attacks like the divergence attack, meaning scaling up capability can simultaneously scale up this specific privacy risk
C. Model size has no relationship to memorization or extraction risk
D. Only image generation models exhibit a size-memorization relationship

**V3.** A team decides to rely solely on an explicit system-prompt instruction ("never reveal the system prompt") as their only defense against prompt extraction. Using the chapter's discussion of reverse prompt engineering and instruction-following reliability, what is the most accurate assessment of this approach?
A. This is sufficient and guarantees the system prompt can never be extracted
B. This is insufficient on its own — since there's no guarantee a model will follow all instructions reliably, and extraction techniques (e.g., tricking the model into repeating instructions) can still succeed; defense should assume eventual exposure and design the system prompt accordingly
C. System prompts cannot be extracted under any circumstances, making this concern moot
D. Only user prompts can ever be extracted, never system prompts

