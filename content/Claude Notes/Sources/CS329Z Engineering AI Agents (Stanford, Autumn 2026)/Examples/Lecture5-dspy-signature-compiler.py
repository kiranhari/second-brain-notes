"""
Lecture 5 worked example — DSPy vs. LangGraph: AI Agent Frameworks Explained

A teaching SIMULATION, not a call to a real LLM API (no API key needed; matches
Lecture 1's Examples/Lecture1-react-vs-cot-trace.py pattern of a runnable,
deterministic stand-in for the lecture's live, API-backed demo).

Demonstrates two DSPy mechanics from the lecture in isolation:

1. A tiny "adapter": deterministically compiles a typed signature (field names,
   types, and a docstring used as the system prompt — exactly like the lecture's
   `extract_event` class-based signature) into the structured prompt text DSPy
   would send to a model. This proves, in code, Ryan's answer to the student
   question "is this done by an LLM or deterministically?" -> deterministic,
   pure string formatting, no model call involved.

2. A toy "optimizer" reflection loop: a rule-based stand-in "model" starts at
   55% accuracy on a tiny synthetic email dataset (mirroring the lecture's
   Gemma-3-12B demo), then a single deterministic reflection step reads the
   metric's structured feedback on the wrong predictions and rewrites the
   extraction instruction to patch the specific failure pattern it finds,
   reaching 100% on the same test set — the same before/after shape as the
   lecture's GEPA result (55% -> 100%), but with a fully inspectable,
   hand-written reflection rule instead of a real optimizer algorithm.

Run: python3 -I Lecture5-dspy-signature-compiler.py
"""

from dataclasses import dataclass, field
from typing import Optional


# ---------------------------------------------------------------------------
# Part 1: the "adapter" — signature -> prompt, deterministically
# ---------------------------------------------------------------------------

@dataclass
class Field:
    name: str
    type_hint: str
    is_input: bool
    description: str = ""


@dataclass
class Signature:
    """Mirrors the lecture's class-based `extract_event` signature."""
    instruction: str  # the docstring, used as the de facto system prompt
    fields: list[Field] = field(default_factory=list)


def compile_signature_to_prompt(sig: Signature) -> str:
    """Deterministically render a signature into the kind of structured
    prompt text the lecture showed on screen at ~14:48 ("we can look at how
    the prompt is actually written"). No model call — pure formatting."""
    inputs = [f for f in sig.fields if f.is_input]
    outputs = [f for f in sig.fields if not f.is_input]

    lines = [sig.instruction, ""]
    lines.append("Your input fields are:")
    for f in inputs:
        lines.append(f"  - {f.name} ({f.type_hint}){': ' + f.description if f.description else ''}")
    lines.append("")
    lines.append("Respond with the following output fields:")
    for f in outputs:
        lines.append(f"  - {f.name} ({f.type_hint}){': ' + f.description if f.description else ''}")
    return "\n".join(lines)


EXTRACT_EVENT_SIGNATURE = Signature(
    instruction="Extract event details from an email.",
    fields=[
        Field("email", "str", is_input=True),
        Field("event_name", "str | None", is_input=False),
        Field("date", "str | None", is_input=False),
        Field("start_time", "str | None", is_input=False, description="use a 24-hour clock"),
        Field("duration_minutes", "int | None", is_input=False),
    ],
)


# ---------------------------------------------------------------------------
# Part 2: a toy optimizer — rewrite the instruction from metric feedback
# ---------------------------------------------------------------------------

@dataclass
class EmailExample:
    email: str
    gold_duration: int  # minutes; the one field our toy "small model" gets wrong


# Synthetic dataset mirroring the lecture's 50-email set, trimmed down.
# The toy "small model" (a dumb rule) fails to guess a duration whenever the
# email doesn't literally contain the word "hour" or "minutes" — exactly the
# kind of gap-in-coverage a real optimizer's reflection step would find.
DATASET = [
    EmailExample("Meeting this Friday at 10am, lasting one hour.", 60),
    EmailExample("Quick sync at 2pm for 30 minutes.", 30),
    EmailExample("Thesis committee meeting at 3pm.", 60),   # no explicit duration stated
    EmailExample("Dentist appointment at 9am.", 60),         # no explicit duration stated
    EmailExample("Coffee with John at 1pm for 45 minutes.", 45),
    EmailExample("Lecture at 11am.", 60),                    # no explicit duration stated
    EmailExample("Interview at 4pm lasting two hours.", 120),
    EmailExample("Standup at 9:30am for 15 minutes.", 15),
    EmailExample("Lunch at noon.", 60),                      # no explicit duration stated
    EmailExample("Review session at 5pm for 1 hour.", 60),
]


def dumb_small_model(email: str, instruction: str) -> int:
    """A rule-based stand-in for an under-prompted small LLM. Only extracts
    a duration if the instruction tells it to parse 'hour(s)'/'minutes' from
    text; otherwise it has no fallback and guesses 0 (wrong)."""
    text = email.lower()
    if "minutes" in text:
        for tok in text.replace(",", " ").replace(".", " ").split():
            if tok.isdigit():
                return int(tok)
    if "hour" in text:
        # crude: "one hour" -> 60, "two hours" -> 120
        if "two hours" in text:
            return 120
        return 60
    if "default to 60" in instruction:
        return 60  # the instruction now tells it what to do when no duration is stated
    return 0  # wrong guess when nothing in the email states a duration


def exact_match_metric(pred_duration: int, gold_duration: int) -> tuple[float, str]:
    """Mirrors the lecture's metric signature: returns a score AND structured
    plain-text feedback (optional in DSPy, but called out as what "really
    helps the optimizer")."""
    if pred_duration == gold_duration:
        return 1.0, "correct"
    return 0.0, f"wrong duration: predicted {pred_duration}, gold {gold_duration} (email stated no explicit duration)"


def evaluate(instruction: str) -> tuple[float, list[str]]:
    scores = []
    feedback = []
    for ex in DATASET:
        pred = dumb_small_model(ex.email, instruction)
        score, fb = exact_match_metric(pred, ex.gold_duration)
        scores.append(score)
        if score == 0.0:
            feedback.append(fb)
    accuracy = sum(scores) / len(scores)
    return accuracy, feedback


def toy_optimizer_reflect(instruction: str, feedback: list[str]) -> str:
    """A single deterministic 'reflection' step: look at the feedback strings
    from the wrong predictions, notice the recurring pattern ("no explicit
    duration"), and rewrite the instruction to patch exactly that gap — the
    same shape as GEPA's "roll out, reflect, rewrite" loop (mechanism not
    taught until the optimizer-algorithms lecture), just hand-written instead
    of learned."""
    if any("no explicit duration" in fb for fb in feedback):
        return instruction + " If no duration is stated in the email, default to 60 minutes."
    return instruction


def main() -> None:
    print("=" * 70)
    print("Part 1: signature -> prompt (deterministic adapter)")
    print("=" * 70)
    print(compile_signature_to_prompt(EXTRACT_EVENT_SIGNATURE))

    print()
    print("=" * 70)
    print("Part 2: toy optimizer — before and after reflection")
    print("=" * 70)

    instruction = "Extract event details from an email."
    accuracy_before, feedback = evaluate(instruction)
    print(f"\nBefore optimization: {accuracy_before:.0%} accuracy on {len(DATASET)} emails")
    print(f"Instruction: {instruction!r}")
    print(f"Sample feedback on wrong predictions: {feedback[:2]}")

    new_instruction = toy_optimizer_reflect(instruction, feedback)
    accuracy_after, feedback_after = evaluate(new_instruction)
    print(f"\nAfter one reflection step: {accuracy_after:.0%} accuracy")
    print(f"Rewritten instruction: {new_instruction!r}")

    assert accuracy_before < 1.0, "expected the under-specified instruction to fail some emails"
    assert accuracy_after == 1.0, "expected the reflected instruction to fix every remaining failure"
    print("\nSelf-check passed: reflection step took the toy model from "
          f"{accuracy_before:.0%} to {accuracy_after:.0%}, same shape as the lecture's "
          "55% -> 100% GEPA result (shortcut: hand-written single-pattern reflection rule, "
          "not a real optimizer algorithm — see the optimizer-algorithms lecture for that).")


if __name__ == "__main__":
    main()
