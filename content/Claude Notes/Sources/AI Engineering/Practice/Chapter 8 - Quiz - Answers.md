---
title: "Chapter 8 — Quiz — Answers"
tags: [book-notes, ai-engineering, practice, answers]
---

# Chapter 8 — Quiz — Answers

Quiz: [[Chapter 8 - Quiz]]

## Medium

**M1. B.** The chapter states directly: "data curation follows the three criteria: data quality, data coverage, and data quantity." (A), (C), and (D) are fabricated and unrelated to the chapter's actual framework.

**M2. A.** The chapter's exact distinction: "Data augmentation creates new data from existing data (which is real)... Data synthesis generates data to mimic the properties of real data" without being derived from a real instance. (B), (C), and (D) are fabricated and contradicted.

**M3. B.** The chapter cites Shumailov et al.'s definition directly: recursive training on generated data "causes irreversible defects in the resulting models, degrading their performance over time," naming this "model collapse." (A), (C), and (D) describe unrelated concepts.

**M4. B.** The chapter defines reverse instruction exactly this way: "take existing long-form, high-quality content like stories, books, and Wikipedia articles and use AI to generate prompts that would elicit such content." (A), (C), and (D) are fabricated and unrelated.

**M5. B.** The chapter's definition: "a small model (student) is trained to mimic a larger model (teacher)." (A), (C), and (D) describe unrelated techniques (data cleaning, long-context finetuning, and quantization, respectively).

**M6. B.** The chapter lists these exact harms: duplicated data "can skew the data distribution and introduce biases," "can cause test set contamination," and "can waste your time and compute" even when not harming performance. (A), (C), and (D) are fabricated and contradicted.

## Hard

**H1. B.** The chapter cites this exact finding: "repeating 0.1% of the data 100 times can cause an 800M parameter model's performance to degrade to that of a 400M parameter model despite the other 90% of the training tokens remaining unique." (A), (C), and (D) are fabricated and directly contradicted by the cited finding.

**H2. B.** The chapter explains: if a teacher can solve complex problems but the student cannot, training the student on the teacher's solution-shaped outputs "effectively teaches it to produce answers that look like solutions, even if the student model isn't capable of solving these questions" — directly described as teaching the student to hallucinate. (A), (C), and (D) are fabricated and contradicted — the chapter explicitly discusses this risk for language models, not just images, and explicitly frames teacher outputs as potentially leading students astray.

**H3. B.** The chapter states the lower math/code percentage during preference finetuning is "likely because the goal is to reflect the real distribution of user preferences" rather than to maximize reasoning-skill exposure (the pre-training/SFT goal). (A), (C), and (D) are fabricated and unsupported by the chapter's actual explanation.

**H4. B.** The chapter describes NVIDIA's exact technique: querying the AI judge twice with response order swapped and keeping only triplets where "the AI judge picked the same winner both times," specifically to guard against "first-position bias, where the model is more likely to prefer the first option." (A), (C), and (D) are fabricated and unrelated to the chapter's actual stated purpose.

## Very Hard

**V1. B.** The chapter explicitly states "smaller models are more susceptible to ossification than larger models," where ossification causes pre-trained weights to resist adapting well to finetuning data — combined with the chapter's own prompt ("if I have millions of examples, shouldn't I just train a model from scratch?") and its answer that finetuning "can be worse, especially when you have a lot of training data" in exactly this scenario. (A), (C), and (D) are fabricated overstatements the chapter does not make — ossification is a risk factor under specific conditions (small model, lots of data), not an absolute rule.

**V2. B.** This combines two chapter concepts correctly: first-position bias (Chapter 3, reinforced here via NVIDIA's swap-and-check mitigation) can silently mislabel preference data if uncorrected, and the chapter's model-collapse discussion shows how recursively training on a system's own (now bias-contaminated) generated outputs, across multiple generations, compounds errors rather than averaging them out — the same structural risk (uncorrected signal degradation accumulating across generations) applies whether the compounding error originates from a known AI-generation bias (over/under-representing probable events) or an uncorrected judge bias (first-position preference), making this pipeline doubly risky without correction at either stage. (A), (C), and (D) are fabricated and dismiss real, chapter-documented risks the pipeline as described would plausibly compound.
