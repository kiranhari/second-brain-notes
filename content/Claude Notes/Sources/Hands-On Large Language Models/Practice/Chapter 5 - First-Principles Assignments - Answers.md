---
title: "Chapter 5 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 5 - First-Principles Assignments - Answers

Model answers for [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 5 - First-Principles Assignments]].

## Assignment 1: Restate the claim
A pipeline that first represents each document by its meaning, then compresses that representation, then groups similar representations together, finds more genuine topical groups than a pipeline that only counts shared words.

## Assignment 2: Challenge an assumption
One assumption: embedding similarity in vector space lines up with topical similarity as a human judges it. If this breaks down, for example on a specialist domain the embedding model never saw much of during training, then documents that a human reader sees as closely related can sit far apart in embedding space, and the clustering step inherits that error. The whole pipeline is only as good as this one link between vector distance and real meaning.

## Assignment 3: Name the ground truths
First, a meaning-aware representation (an embedding) separates topically different documents better than a representation based only on shared vocabulary, since two documents about the same topic often use different specific words. Second, clustering algorithms lose accuracy as dimensionality grows, a general property of distance-based methods, not specific to text. Third, a method that can decline to group a document, rather than forcing it somewhere, produces a more honest result on messy, real-world data, where some documents genuinely fit no group well.

## Assignment 4: Rebuild the argument
Picture sorting a pile of letters into groups by what they are about, instead of by which exact words appear in them. If you only check for shared words, two letters about the same event written in different words end up in different piles. If you instead judge each letter by its overall meaning, those two letters land together. Before you sort a huge pile, you first boil each letter down to a short description, since working with full-length letters directly makes sorting harder and slower. Finally, you let a letter sit aside, unsorted, rather than forcing it into a pile it barely fits, since a forced, wrong pile hurts the overall sorting more than one letter sitting alone.

## Assignment 5: Find the boundary
LLM-based topic labeling breaks the pipeline's reproducibility. A plain c-TF-IDF keyword list gives the same answer every time you rerun it, since it is a fixed calculation. An LLM-generated label can differ between runs, since the model generates text rather than computing a fixed value. This matters most in a setting that needs an identical, auditable result every time, for example a regulated compliance report, where the chapter's own more impressive GPT-3.5 labels become a liability rather than an improvement.
