---
title: "Chapter 9 - Exercises - Answers"
tags: [book-notes, practice, exercises, answers]
---

# Chapter 9 - Exercises - Answers

Worked answers for [[Chapter 9 - Exercises]].

## 1. A Transformer encoder is not limited to text
A Transformer encoder only ever processes a sequence of numerical vectors. It has no built-in sense of whether those vectors started out as text tokens or something else entirely. ViT exploits exactly this: it cuts an image into fixed-size patches, linearly projects each patch into a numerical vector, and feeds these vectors to an unmodified Transformer encoder. From the encoder's perspective, these patch embeddings look exactly like token embeddings. The claim fails because it confuses what the Transformer was first applied to with what the architecture is actually capable of processing.

## 2. Training CLIP with no negative pairs
Contrastive learning needs both positive and negative examples to learn a useful notion of similarity. Training only on positive, matched pairs teaches the model to pull every image and every caption closer together, with nothing pushing mismatched pairs apart. The resulting embedding space collapses toward one region where almost everything looks similar to almost everything else, since the model never learns what dissimilarity looks like. A useful comparison needs to separate unrelated pairs just as much as it needs to group related pairs.

## 3. BLIP-2's bridge strategy
BLIP-2 keeps a pretrained vision encoder and a pretrained LLM entirely frozen, changing none of their existing weights. It trains only a small connector module between them, the Querying Transformer (Q-Former), to translate the frozen vision encoder's image representations into a form the frozen LLM can read as a soft visual prompt. This needs vastly less compute and data than training a full multimodal model from scratch, since gradients only ever need to update the small Q-Former, never the two large frozen models.

## 4. Why the Rorschach caption is unsurprising
BLIP-2 trained on large datasets of real-world images paired with literal, descriptive captions, for example photographs with captions describing what is visibly in them. An inkblot pattern most closely resembles the kind of abstract, high-contrast shape the model has seen labeled with concrete visual descriptions before, so it produces a literal, plausible caption, "a black and white ink drawing of a bat." The model has no training signal at all about the Rorschach test's psychological purpose, since the test's intended meaning, what the viewer projects onto the inkblot, is not a visual property of the image itself. A correct, literal caption says nothing about understanding the test's actual function.

## 5. Preprocessing a very tall, narrow image
The processor resizes any input image to a fixed square, 224 by 224 pixels, regardless of its original shape. A very tall, narrow image of a bookshelf gets compressed and stretched into that square, distorting its original proportions. This risks losing fine detail, for example squeezing many shelves into a smaller vertical space than they originally occupied, or merging details that were originally far apart vertically into a visually compressed, less legible region of the resized image.

## 6. Why CLIP's two embeddings must match in length
Comparing two vectors with cosine similarity, or with a dot product, requires both vectors to have the same number of values, since the comparison works position by position across the two vectors. CLIP's image encoder and text encoder output vectors of the same fixed length specifically so an image embedding and a text embedding become directly comparable. If the two encoders output vectors of different lengths, no valid cosine similarity or dot product calculation between them is even possible, breaking CLIP's entire cross-modal comparison capability.
