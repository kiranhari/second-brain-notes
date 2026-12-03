---
title: "Chapter 1 — Quiz — Answers"
tags: [book-notes, ai-engineering, practice, answers]
---

# Chapter 1 — Quiz — Answers

Quiz: [[Chapter 1 - Quiz]]

## Medium

**M1. C — A token.** The chapter states the basic unit of a language model is the token, which can be a character, a word, or part of a word. (A) is wrong because tokens are often sub-word, not whole words. (B) is wrong because characters are only one possible kind of token, not the universal unit. (D) is wrong; sentences are far too coarse a unit for a language model's vocabulary.

**M2. B — Masked language model.** The chapter defines masked language models as predicting missing tokens using context from both before and after (BERT is the example). (A) autoregressive models use only preceding tokens. (C) embedding models produce vector representations, not next-token predictions. (D) diffusion models aren't discussed in this chapter as a language-modeling category.

**M3. B — Labels are inferred automatically from the structure of the input itself.** The chapter's example: "I love street food." supplies both the context and the label (next token) for each training sample without any human labeling. (A) is wrong — self-supervision still needs data, just not labeled data. (C) describes something closer to traditional supervision. (D) describes distillation, a separate concept from self-supervision.

**M4. C — That they can be built upon for many different needs.** The chapter states explicitly: "The word foundation signifies both the importance of these models in AI applications and the fact that they can be built upon for different needs." (A) is the opposite of the chapter's point about general-purpose capability. (B) is factually wrong — language models predate foundation models by decades. (D) confuses "foundation" with "from scratch"; foundation models are themselves adapted, not only trained from scratch by users.

**M5. B — An embedding model trained to produce joint embeddings of text and images.** The chapter explicitly says "Note that CLIP isn't a generative model... CLIP is an embedding model." (A) describes a different kind of model (e.g., DALL-E), not CLIP itself. (C) confuses CLIP's modality (multimodal) with a masked LM's modality (text only). (D) is unrelated to anything in the chapter.

**M6. D — Regulatory compliance.** The chapter's three layers are application development, model development, and infrastructure (Figure 1-14); regulatory compliance is discussed elsewhere (under "Maintenance") but isn't one of the three stack layers. (A), (B), (C) are each explicitly named layers.

## Hard

**H1. C — Prompt engineering.** The chapter defines prompt engineering as adapting a model via instructions and context without changing weights — exactly the scenario described. (A) finetuning requires weight updates, which the scenario explicitly rules out. (B) pre-training means training from scratch, not adapting an existing model. (D) post-training is done by model developers before release, not by application teams crafting prompts.

**H2. C.** The chapter states the two terms describe the same underlying process but are typically used to signify who is doing it and when: post-training by model developers before release, finetuning by application developers afterward. (A) is not a distinction the chapter makes (compute amount isn't the differentiator given). (B) is fabricated — nothing restricts post-training to masked LMs. (D) is false; both change model weights by definition of being training processes.

**H3. C — AI providing background support for human decision-making.** The chapter's own chatbot example lists exactly this configuration ("AI shows several responses that human agents can reference") as one point on the human-in-the-loop spectrum, prior to AI responding directly. (A) is wrong since humans still choose/edit responses. (B) is wrong — "Run" per Crawl-Walk-Run implies more automation, potentially direct AI-to-external-user interaction, which this setup explicitly avoids. (D) conflates a separate axis (dynamic/static) with human-in-the-loop, and nothing in the scenario says it's non-personalized.

**H4. B.** The chapter explains that because foundation models are autoregressive (generating tokens sequentially), a fixed per-token latency compounds directly with output length, making the ~100ms total-latency bar expected of typical internet apps hard to hit — this is why inference optimization is an active, harder subfield than before. (A) is false — inference doesn't require labeled data. (C) is false; GPUs are exactly where these models run. (D) is unrelated and false — evaluation remains necessary.

**H5. B.** The chapter states proactive features "can be precomputed and shown opportunistically, so latency is less important," but because users didn't ask for them, low quality reads as "intrusive or annoying," giving them a higher quality bar. (A) inverts the chapter's actual claim (reactive, not proactive, features usually need to be fast). (C) is wrong — the chapter says the quality bar is *higher*, not absent. (D) is an unsupported claim; the chapter doesn't tie proactive features to a required adaptation technique.

## Very Hard

**V1. B.** This is the chapter's own worked example (Table 1-5): identical underlying capability comparisons can diverge wildly depending on prompting technique (CoT@32 vs. 5-shot), which is precisely why the chapter treats evaluation as uniquely hard for foundation models — benchmark numbers conflate model capability with prompting technique. (A) overreaches; the scenario shows a confounded comparison, not a conclusive capability ranking. (C) is too strong — the chapter doesn't dismiss MMLU outright, just flags technique sensitivity. (D) overgeneralizes a single data point into a universal rule the chapter never asserts.

**V2. B.** Combining both sections: per "AI product defensibility," a thin layer on commodity model capability has weak technology differentiation if the underlying model could absorb the feature; per "build vs. buy" and the three competitive-advantage types (technology, data, distribution), with technology converging across competitors, the startup needs a genuine data moat, a distribution advantage, or a defensible niche to survive. (A) is wrong; shipping first alone isn't described as a durable moat in the chapter. (C) contradicts the chapter's own "OpenAI or Claude wrapper" cautionary framing. (D) is wrong given finetuning is explicitly absent from this scenario.

**V3. B.** The chapter is explicit that an impressive demo reflects deceptively little of the total effort — "the journey from 0 to 60 is easy, whereas progressing from 60 to 100 becomes exceedingly challenging" — and the LinkedIn case shows the final stretch (80%→95%) taking four times as long as the first 80%. A demo that "looks like" 90% complete is the exact trap the chapter warns against. (A) directly contradicts the chapter's thesis. (C) misreads the chapter — evaluation and the last-mile challenge are tightly linked throughout. (D) overcorrects in the opposite, equally unsupported direction.

**V4. B.** The chapter's three growth factors explain why barriers fell broadly (capability, investment, accessibility), but its separate competitive-advantage framework specifically singles out technology as the advantage that erodes when many teams share access to similar foundation models, while distribution (an incumbent's existing reach to users) is a largely separate asset that falling model-access costs don't touch or transfer to challengers — hence the VC anecdote about a three-engineer-in-two-weeks replication risk being about distribution, not technology. (A) overstates the claim; the chapter never says distribution advantages vanish. (C) is a fabricated oversimplification — GPUs are mentioned as a skills/infrastructure point, not framed as "the sole remaining moat." (D) is unsupported; the three-layer stack describes functional layers of building, not a claim about who controls infrastructure.
