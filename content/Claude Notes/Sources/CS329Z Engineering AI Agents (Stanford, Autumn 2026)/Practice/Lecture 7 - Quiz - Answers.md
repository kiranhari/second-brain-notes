---
title: "Lecture 7 - Quiz - Answers"
tags: [practice, quiz, answers, cs329z, lecture7]
---

# Lecture 7 — Quiz — Answers

## Medium

**M1. B.** Ryan directly answers a student's question on this: working memory is essentially the context window — what the agent currently sees and reasons/acts over. A, C, and D each describe something structurally different (a separate database, a trained module, or conflating it with long-term memory).

**M2. C.** Episodic memory stores raw logs of past behaviors/trajectories, verbatim. Semantic memory (A) stores facts; procedural memory (B) stores skills; working memory (D) is the active context, not a log of the past.

**M3. B.** Evicted FIFO messages move to recall storage, which supports exact string lookup (the Six Flags example). They are not deleted (A), not auto-summarized (C), and recall storage is a separate tier from working context (D), which is edited directly via tool calls, not populated by eviction.

**M4. C.** Ryan states directly: "I would actually not distinguish memory from RAG... the underlying system for memory is often RAG." A, B, and D all mischaracterize this as opposition or irrelevance, which the lecture explicitly rejects.

**M5. D.** The file system gets hierarchy "for free" via folders/subdirectories and is navigated with ordinary bash commands (`ls`, `grep`). Vector databases (A) and SQLite (C) require embedding/SQL queries rather than bash navigation; knowledge graphs (B) require graph-traversal, not plain file commands.

## Hard

**H1. A.** Voyager only prevents exact name duplicates, so semantically similar skills under different names can still proliferate — a limitation Ryan acknowledges came up for him too when reading the paper. B, C, and D are not issues the lecture raises; embeddings are in fact used for retrieval (contradicting C).

**H2. B.** LoCoMo found that searching over more observations (e.g., ~50) could lower downstream accuracy, because the model struggled to effectively use the larger retrieved context — a direct illustration that recall accuracy and end-task accuracy are distinct properties. A overstates a simple positive correlation the data doesn't show; C and D misstate what the benchmark measures.

**H3. B.** Ryan's stated rule: context generally overrides parametric memory, "however, if something is very, very deeply fine tuned into the model, that may not be the case." A inverts this; C denies a real tension the lecture explicitly discusses; D invents a recency-based rule not stated in the lecture.

**H4. C.** The lecture draws this distinction explicitly: MemGPT's promotion/eviction decisions are made by the LLM itself via tool calls, while MemoryOS uses a separate background system that analyzes access frequency to decide what gets promoted. A and B misstate tier counts/origins; D fabricates a storage-substrate restriction neither paper states.

## Very Hard

**V1. B.** Ryan explicitly cautions that the result "can't fully be attributed to the memory" alone since other task failures are possible, while still reading it as a sign of real headroom left in memory system design — a careful, hedged conclusion. A and D overstate the finding into a blanket ranking claim the lecture doesn't make; C dismisses a real, useful result without justification.

**V2. C.** The lecture itself presents the override rule as an empirical rule of thumb ("I think typically...") with an acknowledged exception (deep fine-tuning), not a provable architectural guarantee — so a credible counter-claim from practitioner experience should prompt verification, not blind deference (A) or blind dismissal (B), and the source (a YouTube comment) doesn't disqualify the underlying empirical claim from being worth checking (contra D) — it just means it needs independent verification before being relied on.

**V3. B.** The "small wins" example shows the agent correctly retrieved a true stored memory about the user, but applied it in an inappropriate, non-sequitur way to an unrelated civic question — illustrating that successful retrieval alone doesn't guarantee appropriate use. A is wrong because retrieval did succeed; C is wrong because the memory wasn't fabricated, just misapplied; D confuses this with the separate memory-poisoning example discussed earlier in the same section.
