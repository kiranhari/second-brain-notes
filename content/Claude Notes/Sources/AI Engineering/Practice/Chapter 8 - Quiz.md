---
title: "Chapter 8 — Quiz"
tags: [book-notes, ai-engineering, practice, quiz]
---

# Chapter 8 — Quiz

Back to [[Chapter 8 - Dataset Engineering]]. Answers: [[Chapter 8 - Quiz - Answers]]

## Medium

**M1.** What are the three core criteria of data curation, per the chapter?
A. Speed, cost, and scalability
B. Data quality, data coverage, and data quantity
C. Accuracy, precision, and recall
D. Tokenization, embedding, and indexing

**M2.** What is the difference between data augmentation and data synthesis, per the chapter?
A. Augmentation creates new data from existing real data; synthesis generates data mimicking real data's properties without deriving from a specific real instance
B. Augmentation only applies to images; synthesis only applies to text
C. There is no meaningful difference between the two
D. Synthesis always requires human annotators; augmentation never does

**M3.** What is model collapse?
A. A model crashing due to insufficient GPU memory
B. Irreversible degradation in model quality from recursively training on (especially uncurated) AI-generated data
C. A technique for compressing model weights
D. The process of merging two models together

**M4.** What is reverse instruction, as a data synthesis technique?
A. Translating an instruction into a different language
B. Taking existing high-quality content and using AI to generate the instruction that would elicit it, rather than generating the response
C. Asking a model to refuse to follow an instruction
D. A technique only used for image generation

**M5.** What is model distillation?
A. Removing noise from a dataset
B. Training a smaller student model to mimic the behavior of a larger teacher model
C. A technique for increasing a model's context length
D. The process of quantizing a model's weights

**M6.** Why does the chapter recommend deduplicating training data?
A. Duplicated data always improves model performance
B. Duplicates can skew data distribution, introduce bias, waste compute, and cause train/test contamination
C. Deduplication is required by law in all jurisdictions
D. Duplicated data has no measurable effect on model performance

## Hard

**H1.** Per the chapter's citation of Hernandez et al. (2022), what was notable about the impact of repeating 0.1% of training data 100 times?
A. It had no measurable effect on model performance
B. It degraded an 800M-parameter model's performance to roughly that of a 400M-parameter model, despite 90% of training tokens remaining unique
C. It improved the model's performance significantly
D. It only affected the model's inference speed, not its quality

**H2.** Why does the chapter argue that "superficial imitation" is a risk specific to training a student model on a teacher model's outputs?
A. Imitation models always perform better than their teachers
B. A student can learn to mimic a teacher's response style (e.g., solution-shaped text) without actually having the underlying capability, effectively being taught to hallucinate
C. Superficial imitation only affects image generation models
D. Teacher models never make mistakes, so imitation is always safe

**H3.** Per the chapter's discussion of the Llama 3 data mix (Table 8-1), why might the percentage of math and code data be much lower during preference finetuning than during pre-training or supervised finetuning?
A. Math and code data is not available in sufficient quantity for preference finetuning
B. Preference finetuning aims to reflect the real distribution of user preferences, which includes much less math/code content than pre-training's knowledge-building goal requires
C. Preference finetuning cannot use any technical data under any circumstances
D. Math and code data causes preference finetuning to fail completely

**H4.** Why does the chapter recommend verifying an AI judge's preference-data labeling by swapping response order and checking for agreement (NVIDIA's approach)?
A. To increase the speed of data generation
B. To detect and filter out cases affected by first-position bias, where the judge might prefer whichever response appears first regardless of actual quality
C. Swapping order is required to compute TF-IDF scores
D. This technique only applies to image classification tasks

## Very Hard

**V1.** Combining the chapter's ossification concept with its data-quantity guidance (full finetuning vs. PEFT), what would be the most defensible prediction for a small model finetuned with millions of high-quality examples?
A. Ossification makes finetuning always impossible regardless of model size
B. Smaller models are more susceptible to ossification, so a small model finetuned on a very large dataset might underperform compared to training a right-sized model from scratch, despite finetuning typically being more efficient
C. Larger datasets always eliminate ossification risk entirely
D. Ossification only affects models that have never been pre-trained

**V2.** A team generates synthetic preference data using a single AI judge with no order-swapping check, then uses this data to train a reward model, which is then used to select "best of N" outputs that are fed back into the next round of instruction data generation. Combining the chapter's model collapse and first-position-bias discussions, what compounding risk does this pipeline create?
A. No additional risk exists beyond standard training variance
B. Uncorrected first-position bias in the judge could systematically mislabel preference data, and feeding this biased signal recursively into subsequent generation rounds compounds the error similarly to how uncurated recursive training causes model collapse — both are forms of uncorrected bias accumulating across generations
C. First-position bias and model collapse are entirely unrelated phenomena with no compounding risk
D. This pipeline is guaranteed to improve model quality regardless of bias correction

