---
title: "Chapter 9 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 9 - Quiz

Multiple choice. No answers here. Answers and explanations: [[Chapter 9 - Quiz - Answers]].

## Medium

**M1.** What problem does ViT's patch-embedding trick solve?
A. It removes the need for an image encoder entirely
B. It converts an image into Transformer-ready input, since images have no natural word-like units to tokenize
C. It trains a Transformer only on text, never on images
D. It deletes pixels the model does not need

**M2.** What makes CLIP's image and text embeddings directly comparable?
A. They are compressed into a single shared file format
B. Both encoders output vectors of the same length, placed in the same vector space
C. CLIP only accepts black-and-white images
D. The image encoder and text encoder share identical weights

**M3.** What is contrastive learning, as CLIP uses it?
A. Training that pulls matched image-caption pairs closer together and pushes mismatched pairs apart
B. A method for compressing images without any training
C. A technique used only for text classification
D. A way to remove the need for an image encoder

**M4.** What does BLIP-2's Q-Former actually get trained, while the vision encoder and LLM stay frozen?
A. Every parameter in the whole pipeline
B. Only the bridge module connecting the frozen vision encoder and the frozen LLM
C. Only the frozen LLM's output layer
D. Nothing, since BLIP-2 needs no training at all

**M5.** What is visual question answering, as demonstrated with BLIP-2?
A. Giving the model only an image, with no question
B. Giving the model both an image and a question about that image, answered together
C. Asking the model a question with no image involved
D. A method for training image encoders from scratch

## Hard

**H1.** Why can ViT's patches not be assigned fixed IDs the way text tokens get assigned vocabulary IDs?
A. Patches are too large to store as numbers
B. Image patches rarely repeat exactly across different images, unlike a fixed vocabulary of words
C. ViT does not use embeddings at all
D. Patches always get randomly reordered before training

**H2.** Why does BLIP-2's bridge strategy need far less compute than training a multimodal model from scratch?
A. It uses a smaller image resolution than other models
B. Gradients only need to update the small, trainable Q-Former, since the large vision encoder and LLM stay frozen
C. It skips training entirely
D. It only works with text, never images

**H3.** A user feeds BLIP-2 a very wide, panoramic image. What does the chapter's own preprocessing warning predict?
A. The model rejects the image outright
B. The image gets resized into a fixed square, risking distortion of its original proportions
C. The model automatically crops the image to preserve its aspect ratio
D. Wide images always produce better captions than square images

**H4.** Why does CLIP's `[CLS]` token not appear in its text tokenizer output, unlike BERT's tokenizer?
A. CLIP does not process text at all
B. In CLIP, the role of a pooled representation belongs to the image embedding side of the model, not a dedicated text token
C. CLIP never needs a pooled representation
D. This is a bug in the tokenizer, not an intentional design choice

## Very Hard

**V1.** Based on the chapter note's first-principles breakdown, why is keeping both the vision encoder and the LLM frozen in BLIP-2 a real trade-off, not a pure win?
A. It saves compute, but it also means a blind spot in either frozen model's own training data cannot get corrected by further learning, since neither model updates
B. Freezing both models always improves caption quality with no downside at all
C. Freezing has no effect on cost or quality
D. BLIP-2 cannot generate captions at all when both models are frozen

**V2.** Per the 2026 community perspective, what architectural shift moved past both CLIP-style bridging and BLIP-2's Q-Former?
A. Models abandoned vision entirely and returned to text-only processing
B. Native multimodal pretraining, where one shared trunk processes text, images, and other modalities from the start, and some newer designs drop the separate vision encoder entirely
C. CLIP and BLIP-2 remain the unchanged state of the art in 2026
D. All multimodal models now require a human to manually label every image

**V3.** A model correctly embeds "a photo of a cat" close to a cat image, but also places "a photo of a kitten" almost equally close to that same image. What does this suggest about the model's learned embedding space?
A. The model failed completely and needs to be discarded
B. The embedding space captures broad semantic similarity well, but can fail to finely separate closely related concepts like "cat" and "kitten" at that same resolution
C. This proves CLIP cannot process the word "kitten"
D. This always means the training data contained zero cat images
