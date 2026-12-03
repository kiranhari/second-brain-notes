---
title: "Chapter 2 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 2 - First-Principles Assignments - Answers

Model answers for [[Chapter 2 - First-Principles Assignments]].

## Assignment 1: Restate the claim
Splitting text into common full-word chunks, plus a small set of reusable smaller pieces for everything else, handles new or rare words well while still keeping token counts low for common text.

## Assignment 2: Challenge an assumption
One assumption: the pieces a tokenizer learns during training cover most of the pieces a new word will need later. If the training data and the real-world text differ sharply in alphabet or structure, for example switching from English prose to a language with a different script, this assumption breaks. The tokenizer then falls back to much smaller, less useful pieces, close to character-level granularity, and loses most of its efficiency advantage.

## Assignment 3: Name the ground truths
First, a Transformer's attention cost grows with the square of the token count, so fewer tokens per unit of text lowers compute cost directly. Second, a finite, fixed vocabulary can never cover every possible word in advance, since new words, names, and typos appear constantly in real text. Third, a vocabulary built from whole words wastes capacity on many near-duplicate entries that share a common root, for example "run," "running," and "runner."

## Assignment 4: Rebuild the argument
A system with a fixed menu of pieces to choose from works best when it can combine common full items with a small set of flexible leftover parts, instead of needing one new entry for every possible full item. This keeps the menu small while still letting the system handle items it has never seen as a whole, by combining pieces it already knows. A system limited to whole items alone either grows an enormous menu or fails outright on anything new. A system broken down to the smallest possible pieces avoids ever failing, but needs far more of them to say the same thing, which costs more computation per item of real content.

## Assignment 5: Find the boundary
Subword tokenization performs worse in domains where the training data's statistical patterns differ sharply from the real deployment data, for example running a general-text tokenizer on source code or on a DNA sequence. In these domains, a tokenizer built for one kind of text, for example natural language prose, produces an inefficient split on a very different kind of text, since its learned merge rules never saw that domain's real patterns. This is exactly why the chapter shows StarCoder2 and Galactica training their own domain-specific tokenizers instead of reusing a general one.
