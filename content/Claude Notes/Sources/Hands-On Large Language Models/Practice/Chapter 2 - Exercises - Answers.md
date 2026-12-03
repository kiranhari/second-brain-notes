---
title: "Chapter 2 - Exercises - Answers"
tags: [book-notes, practice, exercises, answers]
---

# Chapter 2 - Exercises - Answers

Worked answers for [[Chapter 2 - Exercises]].

## 1. Tokenizing "ChatGPT" for the first time
A subword tokenizer never truly fails on a new word. It breaks "ChatGPT" into smaller known pieces from its existing vocabulary, for example "Chat" and "G" and "PT," or a similar split based on its trained merge rules. The tokenizer does not need the exact word in its vocabulary. It only needs the word's pieces to already exist there.

## 2. A general-text tokenizer on code
A general-text BPE tokenizer often represents each whitespace character as its own token, or groups them inconsistently. Four spaces used for indentation can turn into two, three, or four separate tokens depending on the tokenizer. This forces the model to track indentation level token by token instead of reading it as one clear signal. The chapter's note states this directly: inconsistent whitespace tokenization makes the model's job harder and tends to lower its performance on code tasks.

## 3. Same method, different training data
Byte pair encoding builds its vocabulary by merging the most frequent pairs of characters or word pieces in its training data. Wikipedia text and Python code have very different frequent patterns, for example common English words versus common code symbols and indentation runs. The merge process locks in whatever pairs are frequent in the specific dataset it trains on, so two tokenizers with identical settings end up with different vocabularies once they train on different data.

## 4. Static versus contextualized embeddings
A static embedding, like word2vec's, assigns one fixed vector to each vocabulary entry, set once during training and never updated again at use time. A contextualized embedding model, like BERT or DeBERTa, processes the whole input sentence through its layers before producing a vector for any one token. Since attention lets every token's representation draw on every other token in the sentence, the word "bank" ends up with a different output vector depending on whether "river" or "loan" appears nearby.

## 5. A grocery-item embedding setup
Treat each grocery item as a token and each shopping cart as a sentence. A positive example pairs two items that showed up in the same real cart, for example "bread" and "butter." A negative example pairs two items picked at random, for example "bread" and "motor oil," which rarely appear in the same cart. Training this setup the word2vec way teaches the model to predict "yes, these belong together" for real co-purchases and "no" for random pairs, producing embeddings where frequently co-purchased items end up close together.

## 6. Subword versus character tokens in a 1,024-token context
Subword tokens average about 3 characters each, per the chapter. A character tokenizer needs one token per character, so it needs roughly 3 times as many tokens to represent the same text. A 1,024-token context under subword tokenization holds roughly 3,000 characters of text. The same context under character tokenization holds only about 1,024 characters, roughly a third as much.
