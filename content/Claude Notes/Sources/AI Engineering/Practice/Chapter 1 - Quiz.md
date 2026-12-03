---
title: "Chapter 1 — Quiz"
tags: [book-notes, ai-engineering, practice, quiz]
---

# Chapter 1 — Quiz

Back to [[Chapter 1 - Introduction to Building AI Applications with Foundation Models]]. Answers: [[Chapter 1 - Quiz - Answers]]

## Medium

**M1.** What is the basic unit a language model operates on?
A. A word
B. A character
C. A token
D. A sentence

**M2.** Which type of language model predicts a missing token using context from both before and after it?
A. Autoregressive language model
B. Masked language model
C. Embedding model
D. Diffusion model

**M3.** What does "self-supervision" mean in the context of language modeling?
A. The model trains without any data at all
B. Labels are inferred automatically from the structure of the input itself
C. A human manually supervises every training step in real time
D. The model supervises other, smaller models during distillation

**M4.** According to the chapter, what does the word "foundation" signal about foundation models?
A. That they are only usable for foundational, simple tasks
B. That they were the first models ever trained on text
C. That they can be built upon for many different needs
D. That they require foundational (from-scratch) training only

**M5.** What is CLIP, as described in the chapter?
A. A generative multimodal model that produces images from text
B. An embedding model trained to produce joint embeddings of text and images
C. A masked language model used for sentiment analysis
D. A reinforcement-learning agent for robotics

**M6.** Which of these is NOT one of the three layers of the AI engineering stack described in the chapter?
A. Application development
B. Model development
C. Infrastructure
D. Regulatory compliance

## Hard

**H1.** A team wants to adapt a general-purpose foundation model to generate on-brand marketing copy without updating any model weights, using only instructions and examples in the prompt. Which adaptation technique are they using?
A. Finetuning
B. Pre-training
C. Prompt engineering
D. Post-training

**H2.** Per the chapter, what is the key practical difference between "finetuning" and "post-training," given that both are conceptually the same training process?
A. Finetuning always uses more compute than post-training
B. Post-training only applies to masked language models
C. "Post-training" is typically used for what model developers do before release; "finetuning" for what application developers do afterward
D. Finetuning never changes model weights, while post-training does

**H3.** A customer support feature shows several draft responses that human agents can choose from and edit, rather than responding to customers directly. Per the chapter's human-in-the-loop framing, what best describes this setup?
A. Fully autonomous AI response, no human involvement
B. A "Run" stage under the Crawl-Walk-Run framework
C. AI providing background support for human decision-making
D. A static, non-personalized feature

**H4.** Why does the chapter argue that inference optimization is "even more important" for foundation models than it was for traditional ML models?
A. Foundation models require labeled data for every inference call
B. Foundation models are autoregressive, generating tokens sequentially, which compounds latency for longer outputs
C. Foundation models cannot be deployed on GPUs
D. Foundation models eliminate the need for evaluation

**H5.** A company builds a chatbot feature that only activates when AI detects the user is about to make an error (unprompted). Per the "reactive or proactive" framework, what follows from this feature being proactive?
A. It must always respond within 100ms because it is time-critical
B. It can be precomputed, but low-quality output risks feeling intrusive since users didn't request it
C. It requires no quality bar at all since users aren't actively engaging
D. It must always use a finetuned model rather than prompting

## Very Hard

**V1.** Google's Gemini Ultra scored 90.04% on MMLU using CoT@32, while ChatGPT scored 86.4% using 5-shot CoT. When both were evaluated with 5-shot prompting, ChatGPT outperformed Gemini Ultra. What does this scenario most precisely illustrate?
A. Gemini Ultra is a strictly worse model than GPT-4 in all conditions
B. Benchmark comparisons across foundation models can be confounded by differing prompting/adaptation techniques, not just differing model capability
C. MMLU is not a valid benchmark for any foundation model
D. Chain-of-thought prompting always produces inflated benchmark scores regardless of model

**V2.** A startup's entire product is a thin UI layer that calls GPT-4 directly with no proprietary data and no finetuning, targeting a feature that could plausibly be added natively to ChatGPT. Combining the chapter's "AI product defensibility" and "build vs. buy" discussions, what is the most accurate assessment of this startup's position?
A. It has a strong distribution moat because it shipped first
B. Its core technology differentiation is weak since the same capability is available to any competitor via the same API; it needs a data, distribution, or niche-integration moat to survive a provider absorbing the feature
C. It is safe because foundation model providers never build features that compete with their API customers
D. Its finetuning investment protects it from being subsumed by the underlying model

**V3.** A team believes their AI feature's working demo represents roughly 90% of the total effort needed to ship a production-quality product, based on how good the demo already looks. Per the chapter's "last mile" discussion (UltraChat quote and the LinkedIn case), what is the most likely flaw in this belief?
A. The belief is accurate; demos reliably represent 90% of total effort
B. The demo's apparent quality likely overstates completion — going from an impressive initial demo to a reliable production product (the "60 to 100" stretch) is typically far more effort than the initial demo took, not less
C. The flaw is irrelevant because evaluation only matters after the demo stage
D. The belief understates progress; demos typically represent under 10% of total effort

**V4.** Combining the chapter's three-factor explanation for AI engineering's growth (general-purpose capabilities, increased investment, low entrance barrier) with its "three types of competitive advantage" (technology, data, distribution), which conclusion follows about why big, well-distributed incumbents are structurally favored even though the entrance barrier for AI applications has fallen?
A. Low barriers to entry eliminate distribution advantages entirely, so incumbents have no edge
B. A falling technology barrier mainly neutralizes the *technology* advantage (since model capability converges across competitors), leaving the *distribution* advantage — which is largely unaffected by model-access costs — disproportionately in incumbents' favor
C. Incumbents are only favored because they have more GPUs, which the chapter identifies as the sole remaining moat
D. The three-layer AI stack guarantees infrastructure-layer control to incumbents by default
