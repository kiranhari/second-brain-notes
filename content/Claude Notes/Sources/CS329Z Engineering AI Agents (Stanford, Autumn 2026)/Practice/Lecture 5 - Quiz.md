---
title: "Lecture 5 - Quiz"
tags: [practice, quiz, cs329z, lecture5]
---

# Lecture 5 — Quiz

No answers here — see [[Lecture 5 - Quiz - Answers]].

## Medium

**M1.** According to the lecture's spectrum of agency, what is the defining difference between a workflow and an agent?
A. Workflows use smaller models than agents
B. Whether the control flow lives in your program's code or inside the model's own decisions
C. Agents never call external tools, while workflows always do
D. Workflows cannot be optimized, while agents can

**M2.** In DSPy, what does a "signature" define?
A. A cryptographic hash used to verify the model's output
B. The strict input/output contract — what the language model sees and must produce
C. The specific GPU hardware the model runs on
D. The order in which optimizers are applied to a program

**M3.** What is the role of a DSPy "adapter," as described in the lecture?
A. It converts a signature into a prompt and parses the model's response back into a structured prediction, deterministically
B. It uses a second LLM call to rewrite the user's signature into better English
C. It stores the optimized weights of a fine-tuned model
D. It renders the LangGraph visualization diagram

**M4.** In LangGraph, what is "state," as defined in the lecture?
A. A log file written only after the graph finishes running
B. The name of the current node being executed
C. A shared object that nodes read from and write to throughout the graph's execution
D. A separate database that only the end node can access

**M5.** What does Temporal use to automatically recover from a failing step in a workflow, per the lecture's live demo?
A. It restarts the entire workflow from the very first activity every time
B. It automatically retries the failed activity a set number of times before continuing
C. It emails the developer and waits for manual approval before continuing
D. It silently skips the failed activity and marks the workflow complete

## Hard

**H1.** The lecture's DSPy demo shows a small open-weights model (Gemma 3 12B) improving from 55% to 100% accuracy on the email-extraction task after running the GEPA optimizer. What actually changed between the two runs?
A. The underlying model weights were fine-tuned on the training set
B. Only the instruction/prompt text was rewritten; no weights were changed and no in-context examples were added in this run
C. The test set was replaced with easier examples
D. The metric was changed to be more lenient

**H2.** A student asks why a signature can't tell the user about a second date mentioned in an email when the signature only has one "date" field. What is the lecture's actual explanation for this limitation?
A. DSPy signatures are hard-capped at exactly three fields per signature
B. The model is only shown the field's name and type; it has no mechanism to surface information that doesn't correspond to a declared field
C. This only happens when using the ChainOfThought module, not Predict
D. DSPy automatically creates a second field whenever it detects ambiguity

**H3.** According to the lecture, what is the key structural difference between mini-SWE-agent and OpenHands in how they handle tool execution?
A. Mini-SWE-agent uses a persistent, stateful shell, while OpenHands starts a fresh terminal for every call
B. Both use the exact same subprocess execution model with no real difference
C. Mini-SWE-agent starts a fresh terminal for every call (via subprocess.run), while OpenHands maintains a persistent terminal across calls
D. OpenHands does not execute any shell commands at all, only API calls

**H4.** Ryan draws a distinction between "observability" and "reliability" tooling early in the lecture. Based on that distinction, which best characterizes the difference?
A. Observability tools surface problems to a human to fix; reliability tools additionally self-heal the system automatically
B. Reliability tools only work with LangGraph, while observability tools only work with DSPy
C. Observability tools are always more expensive to run than reliability tools
D. Reliability tools replace the need for any human review entirely, with no exceptions

**H5.** In the LangGraph conditional-edge demo, how does the graph decide whether to route to the "pick_emoji" node or straight to "end"?
A. A random coin flip embedded in the graph compiler
B. A routing function checks whether the state contains a complete event (name, date, start time); if so it routes to pick_emoji, otherwise straight to end
C. It always routes to pick_emoji first and only reaches end afterward
D. The user manually selects the next node every time

## Very Hard

**V1.** A team builds a DSPy metric that scores extraction accuracy by checking whether the model's raw output text contains the same date-related substrings as the input email, rather than checking the extracted structured fields against gold values. Based on the lecture's discussion of optimizer behavior and metric design, what is the most likely failure mode of optimizing against this metric?
A. The optimizer will refuse to run because the metric is syntactically invalid
B. The optimizer may learn to make the model echo input substrings verbatim to satisfy the metric, without actually producing correct structured output — a Goodhart-style exploit of the metric rather than a genuine improvement
C. This metric is actually safer than exact-match because it is more lenient
D. GEPA specifically is immune to this kind of metric exploitation, unlike other optimizers

**V2.** The lecture shows AlphaCode2 (cited back to Lecture 1) as a workflow-style system reaching ~87% of human competitive-programming performance. Why is this example relevant to the lecture's best-practice advice to "keep it simple" and not default to building an agent?
A. It proves agents are strictly obsolete and should never be used
B. It shows that a fixed workflow, with no model-driven decision-making about next steps, can achieve very high performance — undercutting the assumption that more "agentic" control automatically means better results
C. It shows that workflows are only useful for programming competitions, not real tasks
D. It demonstrates that DSPy outperforms LangGraph on all coding benchmarks

**V3.** Ryan notes that comparing Meta-Harness's TerminalBench-2 results against general-purpose harnesses like Claude Code is "a little unfair." What is the specific reason given for this caveat?
A. Meta-Harness uses a larger underlying model than Claude Code
B. Meta-Harness was optimized specifically for TerminalBench tasks, while Claude Code is designed for general-purpose use across many different tasks, not tuned to one benchmark
C. TerminalBench-2 has not been peer reviewed
D. Claude Code does not support any form of tool use, making the comparison meaningless

**V4.** Suppose you adopt Temporal to orchestrate an LLM agent's workflow, and one of your activities internally spawns a background thread pool to process a callback. Based on the lecture's description of Temporal's architecture (activities, workflows, workers, and persisted execution history) and the known determinism requirements such durable-execution systems depend on, what is the most likely consequence?
A. Temporal automatically detects and serializes any non-deterministic code, with no risk
B. There is no risk — Temporal's retries only apply to network calls, not local threading
C. The non-deterministic, thread-pool-based execution can violate the replay/determinism guarantees the system relies on, risking silent hangs or inconsistent replay behavior rather than a clean error
D. This would only be a problem if the activity also called an external API

**V5.** A student asks whether DSPy's signature-to-prompt conversion is done "in an LLM way or a deterministic way." Based on the lecture's answer, and reasoning about why this matters for reproducibility, which statement is most accurate?
A. It is done by a separate, smaller LLM call that is cached, making it only "effectively" deterministic
B. It alternates between deterministic and LLM-based conversion depending on signature complexity
C. It is done deterministically — meaning the prompt text for a given signature is fully reproducible and auditable without needing to re-run any model, which is precisely what lets you "show me the prompt" and debug exactly what was sent
D. It is nondeterministic by design, to encourage prompt diversity during optimization
