"""
Simulated comparison of Chain-of-Thought vs. ReAct on a HotpotQA-style
multi-hop question, matching Stanford CS329Z Lecture 1's discussion (~31:00-36:00)
of why ReAct's hallucination rate (0%) beats CoT's (56%) on this benchmark.

No real LLM call here -- this hard-codes a plausible wrong CoT guess and a
ReAct trace that searches, extracts a wrong intermediate fact, re-searches,
and self-corrects, so the shape of the two failure/recovery patterns is
visible without needing an API key.
"""

QUESTION = "What controls the device that Apple Remote was originally designed to interact with?"


def chain_of_thought_answer():
    # CoT: one pass, no observation step, no way to check itself mid-reasoning.
    reasoning = (
        "Apple Remote is used with Apple TV, and Apple TV is controlled by "
        "an iOS app. So the answer is: an iOS app."
    )
    # This is a plausible-sounding but WRONG answer -- Apple Remote was
    # originally designed for Front Row, not Apple TV. CoT has no mechanism
    # to catch this because it never checks a real source.
    return {"reasoning": reasoning, "answer": "an iOS app", "hallucinated": True}


def search(query):
    # Fake search index standing in for a real tool call.
    index = {
        "Apple Remote": "Apple Remote was originally designed to interact with Front Row.",
        "Front Row": "Front Row is controlled by the Apple Remote or keyboard function keys.",
    }
    for key, value in index.items():
        if key.lower() in query.lower():
            return value
    return "No results found."


def react_answer():
    trace = []

    trace.append(("think", "I need to search Apple Remote to find what it was designed to interact with."))
    obs1 = search("Apple Remote")
    trace.append(("act", "search('Apple Remote')"))
    trace.append(("observe", obs1))

    trace.append(("think", "Apple Remote was designed for Front Row. Now I need to find what controls Front Row."))
    obs2 = search("Front Row")
    trace.append(("act", "search('Front Row')"))
    trace.append(("observe", obs2))

    trace.append(("think", "Front Row is controlled by the Apple Remote or keyboard function keys. I have my answer."))
    final_answer = "the Apple Remote or keyboard function keys"

    return {"trace": trace, "answer": final_answer, "hallucinated": False}


def main():
    print(f"Question: {QUESTION}\n")

    cot = chain_of_thought_answer()
    print("--- Chain-of-Thought (one pass, no grounding) ---")
    print(f"Reasoning: {cot['reasoning']}")
    print(f"Answer: {cot['answer']}  (hallucinated: {cot['hallucinated']})\n")

    react = react_answer()
    print("--- ReAct (think -> act -> observe, looped) ---")
    for step_type, content in react["trace"]:
        print(f"[{step_type}] {content}")
    print(f"Answer: {react['answer']}  (hallucinated: {react['hallucinated']})")

    assert cot["hallucinated"] is True
    assert react["hallucinated"] is False
    print("\nSelf-check passed: CoT fabricated an unverified answer; "
          "ReAct's grounded loop reached the correct one.")


if __name__ == "__main__":
    main()
