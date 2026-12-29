"""
Lecture 4 worked example — AST-based tool-call validation vs. naive string matching.

Context (from the lecture, ~1:00:00-1:01:57): Gorilla (Berkeley) argues that checking a
model-generated tool call by exact string comparison is "very strict, very hard" because
two calls can be semantically identical but textually different (different kwarg order,
different quoting, a version string like "1.1" vs "10.1"). Instead, Gorilla parses the
generated call into a syntax tree and checks whether it is a *subtree* of a tree built
from the real API database. A non-matching subtree indicates a hallucinated API (the
model invented something not in the database); a matching function name with a wrong
argument indicates a plain error (not a hallucination).

This script reproduces that idea with Python's own `ast` module (a real syntax tree,
not a metaphor) against a tiny toy "API database" of three real tools, and shows a
case where naive string matching gets the wrong answer that AST matching gets right.

This is a teaching simulation: the "model calls" below are hard-coded strings standing
in for what an LLM might emit, not a live call to any model.
"""

import ast
from dataclasses import dataclass, field


@dataclass
class ToolSchema:
    name: str
    required_args: set
    optional_args: set = field(default_factory=set)

    def allowed_args(self):
        return self.required_args | self.optional_args


# The "real API database" (what Gorilla calls the ground-truth tree of valid APIs).
API_DATABASE = {
    "get_weather": ToolSchema("get_weather", required_args={"city"}, optional_args={"unit"}),
    "search_flights": ToolSchema("search_flights", required_args={"origin", "destination", "date"}),
    "stable_diffusion_pipeline": ToolSchema("stable_diffusion_pipeline", required_args={"prompt"}),
}


def parse_call_to_ast(call_str: str):
    """Parse a model-emitted call string into a real Python syntax tree and pull out
    the function name + keyword-argument names, the same structural extraction Gorilla
    performs before comparing against the API database's tree."""
    tree = ast.parse(call_str, mode="eval")
    if not isinstance(tree.body, ast.Call):
        raise ValueError(f"Not a function call: {call_str!r}")
    call_node = tree.body
    func_name = call_node.func.id
    kwarg_names = {kw.arg for kw in call_node.keywords}
    return func_name, kwarg_names


def ast_validate(call_str: str):
    """Gorilla-style validation: is this call's (name, args) a valid subtree of the
    real API database? Returns one of: 'valid', 'hallucination' (name not in DB),
    or 'error' (name in DB, but an argument doesn't belong to it)."""
    func_name, kwarg_names = parse_call_to_ast(call_str)
    schema = API_DATABASE.get(func_name)
    if schema is None:
        return "hallucination", f"'{func_name}' does not exist in the API database"
    unknown_args = kwarg_names - schema.allowed_args()
    missing_required = schema.required_args - kwarg_names
    if unknown_args:
        return "error", f"'{func_name}' has no argument(s) {sorted(unknown_args)}"
    if missing_required:
        return "error", f"'{func_name}' call is missing required argument(s) {sorted(missing_required)}"
    return "valid", f"'{func_name}' call matches a real subtree of the API database"


def naive_string_validate(call_str: str, ground_truth_str: str):
    """The lecture's 'string matching' baseline — exact text equality. Brittle to
    kwarg reordering, whitespace, or quote style even when the call is semantically
    identical to the ground truth."""
    return call_str.strip() == ground_truth_str.strip()


if __name__ == "__main__":
    # Case 1: semantically correct call, but kwargs are reordered and quoted
    # differently than the "canonical" ground-truth string a naive checker expects.
    ground_truth = "get_weather(city='Stanford', unit='F')"
    model_call_1 = 'get_weather(unit="F", city="Stanford")'  # same meaning, different text

    ast_result_1 = ast_validate(model_call_1)
    string_result_1 = naive_string_validate(model_call_1, ground_truth)
    print(f"Case 1 — reordered/re-quoted but equivalent call: {model_call_1!r}")
    print(f"  Naive string match vs. ground truth -> {string_result_1} (WRONG: flags a valid call as mismatched)")
    print(f"  AST-based database check            -> {ast_result_1}")
    assert ast_result_1[0] == "valid", "AST check should accept a semantically valid, reordered call"
    assert string_result_1 is False, "This demonstrates string matching's brittleness, per the lecture"

    # Case 2: a hallucinated API — the model invents a function that was never in the
    # database (e.g. it confused a speech-to-text request with a translation module,
    # the exact failure the lecture describes at ~56:39-57:02).
    model_call_2 = "speech_to_translation(model='whisper-large')"
    ast_result_2 = ast_validate(model_call_2)
    print(f"\nCase 2 — hallucinated/wrong tool: {model_call_2!r}")
    print(f"  AST-based database check -> {ast_result_2}")
    assert ast_result_2[0] == "hallucination"

    # Case 3: real tool, but a wrong/unsupported argument — an *error*, not a
    # hallucination (the lecture's explicit distinction between the two failure types).
    model_call_3 = "get_weather(city='Palo Alto', temperature_scale='F')"
    ast_result_3 = ast_validate(model_call_3)
    print(f"\nCase 3 — real tool, wrong argument name: {model_call_3!r}")
    print(f"  AST-based database check -> {ast_result_3}")
    assert ast_result_3[0] == "error"

    print("\nAll checks passed: AST-based matching (Gorilla's approach) correctly accepts a "
          "reordered-but-equivalent call that naive string matching rejects, and correctly "
          "distinguishes a hallucinated tool from a real tool called with a bad argument.")
