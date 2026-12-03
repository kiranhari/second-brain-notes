---
title: "Chapter 5 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 5 - Exercises

Applied questions. Answers live in a separate file: [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 5 - Exercises - Answers]].

1. A colleague skips the dimensionality reduction step and clusters raw 384-dimensional embeddings directly. Explain what problem this causes, and why.

2. You run HDBSCAN on a dataset and get 3 clusters plus a large group labeled `-1`. Explain what that label means, and state one way to reduce how many documents end up there.

3. A topic's c-TF-IDF keywords read "the, and, of, a, to." Diagnose what likely went wrong in the pipeline, and name the fix.

4. Compare KeyBERTInspired and maximal marginal relevance (MMR) as two different fixes for a weak c-TF-IDF keyword list. State what specific weakness each one targets.

5. A team wants reproducible topic labels for a regulated compliance report, generated the same way every time they rerun the pipeline. Recommend GPT-3.5-based labeling or plain c-TF-IDF keywords, and justify your answer.

6. Trace through what happens to the final topic representations if you swap the embedding model partway through a project, after already running clustering and generating initial c-TF-IDF keywords. State which pipeline stages need to rerun, and which do not.
