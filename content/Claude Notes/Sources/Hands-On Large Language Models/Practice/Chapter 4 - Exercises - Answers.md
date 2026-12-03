---
title: "Chapter 4 - Exercises - Answers"
tags: [book-notes, practice, exercises, answers]
---

# Chapter 4 - Exercises - Answers

Worked answers for [[Chapter 4 - Exercises]].

## 1. Precision and recall calculation
Precision asks: of the 100 items flagged positive, how many are truly positive. That is 70 divided by 100, a precision of 0.70. Recall asks: of the 90 truly positive reviews, how many did the model actually find. That is 70 divided by 90, a recall of about 0.78.

## 2. Zero-shot ticket classification
Write a short description for each label, for example "a billing-related support ticket" and "a technical support ticket." Embed both descriptions with a text-embedding model, and embed every incoming support ticket the same way. For each ticket, compute cosine similarity against both label descriptions, and assign whichever label scores higher. This setup needs zero labeled training tickets, only the two label descriptions.

## 3. Domain mismatch and performance
A model fine-tuned on tweets learns patterns specific to that domain: short length, informal language, hashtags, and emoji. Movie reviews differ in length, structure, and vocabulary, so some of the model's learned specificity transfers imperfectly to the new domain. Both tasks are sentiment classification in a broad sense, but the training domain and the deployment domain differ enough to cost real accuracy, which is exactly what the chapter's 0.80 F1 score, lower than the frozen-embedding approach's 0.85, demonstrates.

## 4. Why GPT-3.5 evaluation is harder to interpret
Flan-T5 is open source, so its training data and process are known and inspectable. GPT-3.5's training data is not public. This means nobody outside OpenAI can confirm whether the exact test set, or something very close to it, appeared in GPT-3.5's training data. If it did, the reported F1 score reflects memorization rather than genuine generalization, a possibility that cannot be ruled out for a closed model the way it can for an open one.

## 5. Ranking approaches by cost, no GPU, small budget
From cheapest to most expensive: zero-shot classification with embeddings costs the least, needing no labeled data and only a lightweight embedding step (which this chapter's tip notes can even run through a CPU-only external API). The frozen-embedding-plus-classifier approach costs a bit more, since it needs labeled training data plus a quick classifier training step, though the classifier itself trains on CPU. A task-specific pretrained model costs about the same to run as the frozen-embedding approach, but gives no obvious room for easy improvement, unlike the frozen-embedding approach, where adding more labeled data improves the classifier directly. Prompting a closed API model like GPT-3.5 costs real money per request and scales with how much data you process. For a small budget with no GPU, zero-shot classification with embeddings is the strongest starting recommendation.

## 6. Preference data versus instruction data
Instruction data is a manually written set of prompt-and-output pairs, teaching a model to produce one correct-looking output per prompt. Preference data goes a step further: humans look at several outputs the model already generates for one prompt, and rank them from best to worst. This captures something instruction data cannot, the difference between a good output and a genuinely better one, since ranking requires comparing multiple real outputs against each other rather than matching a single fixed target.
