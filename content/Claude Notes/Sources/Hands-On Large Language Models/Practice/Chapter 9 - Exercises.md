---
title: "Chapter 9 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 9 - Exercises

Applied questions. Answers live in a separate file: [[Chapter 9 - Exercises - Answers]].

1. A colleague says a Transformer encoder can only process text, since it was originally built for language. Using ViT's patch-embedding trick, explain why this claim is wrong.

2. You train CLIP's text encoder and image encoder with only positive image-caption pairs, never any negative, mismatched pairs. Trace through why this training setup likely fails to produce a useful embedding space.

3. A team wants multimodal generation without training a model from scratch. Design, at a high level, how BLIP-2's bridge strategy solves this, and name which component actually gets trained.

4. BLIP-2 captions a Rorschach inkblot as "a black and white ink drawing of a bat." Explain why this answer is unsurprising given how the model was trained, and why it says nothing about the model understanding the psychological test.

5. A user feeds BLIP-2 a very tall, narrow image of a bookshelf. Explain what the preprocessing step does to this image, and what information this risks losing.

6. Explain why CLIP's image embedding and text embedding both need to be the same length (for example, 512 values each), and what breaks if they were different lengths.
