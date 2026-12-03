---
title: "Chapter 4 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 4 - Quiz

Multiple choice. No answers here. Answers and explanations: [[Chapter 4 - Quiz - Answers]].

## Medium

**M1.** What does precision measure?
A. Of the items flagged as a class, how many actually are that class
B. Of the true instances of a class, how many the model found
C. Overall correctness across every prediction
D. The balance between precision and recall

**M2.** In the frozen-embedding-plus-classifier approach, what stays frozen?
A. The classifier
B. The labeled dataset
C. The embedding model
D. The test split

**M3.** What does zero-shot classification need, at minimum?
A. Thousands of labeled training examples
B. A description of each label, with no labeled training examples
C. A GPU with at least 24GB of VRAM
D. A closed-source API key

**M4.** What is cosine similarity used for in this chapter's zero-shot approach?
A. Measuring how close a document's embedding is to a label's embedding
B. Counting how many words two documents share
C. Measuring GPU memory usage
D. Scoring grammatical correctness

## Hard

**H1.** A task-specific sentiment model trained on tweets gets a lower F1 score on movie reviews than a frozen-embedding-plus-classifier approach. What is the most likely explanation?
A. The task-specific model has no attention mechanism
B. Domain mismatch between tweets and movie reviews costs some transferable accuracy
C. The embedding model was trained specifically on movie reviews
D. F1 score cannot be computed for task-specific models

**H2.** Why does the book suggest comparing LLM-based classification against a TF-IDF plus logistic regression baseline?
A. TF-IDF always performs better than any LLM approach
B. A simple, classic baseline shows whether the extra complexity of an LLM approach is actually worth it
C. TF-IDF is required by the datasets library
D. LLMs cannot be evaluated without a baseline

**H3.** What specific advantage does preference data add over instruction data when training a model like ChatGPT?
A. It removes the need for any pretraining
B. It teaches the model to distinguish a good output from a genuinely better one, through ranked comparisons
C. It only works for classification tasks
D. It replaces the need for an API

## Very Hard

**V1.** Per the chapter note's first-principles breakdown, what specific detail does the zero-shot classification result's reliability quietly depend on?
A. The exact GPU model used to run inference
B. How carefully someone writes the label descriptions used to represent each class
C. The specific programming language used to load the model
D. Whether the dataset has more than 10,000 rows

**V2.** Why does the chapter flag a specific caveat about evaluating GPT-3.5 on the Rotten Tomatoes test set?
A. GPT-3.5 cannot process movie review text
B. Without visibility into GPT-3.5's training data, nobody can rule out this exact test set having leaked into training
C. GPT-3.5 only supports classification through fine-tuning
D. The Rotten Tomatoes dataset is not publicly available

**V3.** Per the Community perspective section, has the set of top embedding models the book points readers toward (MTEB) stayed stable since the book's writing?
A. Yes, the same models still top every MTEB leaderboard
B. No, by 2026 different models (for example Qwen3-Embedding-8B) lead the rankings, though the advice to consult MTEB remains sound
C. MTEB was discontinued after 2024
D. MTEB only ranks generative models, not embedding models
