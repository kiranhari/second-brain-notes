"""
Lecture 5 - Query Execution and Processing, Part 2
Worked example: naive tree-walk vs. compiled/batched expression evaluation,
plus Velox's own adaptive fast paths (Section 14 and Section 16 of the note).

Toy query (mirrors the lecture's WHERE s_val = 1 example, extended to strings):
    SELECT s FROM batch WHERE UPPER(s) LIKE 'A%'

Four variants, in the same progression the Velox paper benchmarks:
  1. naive_tree_walk      - per-tuple recursive "expression tree" walk via
                             function-object indirection (stand-in for the
                             virtual-function-table dispatch Pavlo describes).
  2. compiled_batch       - flatten to one pre-compiled function, invoked
                             once per batch instead of walked once per tuple.
  3. compiled_ascii       - adds the "not-all-null"/ASCII fast path: skip the
                             general-purpose unicode-aware uppercase logic
                             when the batch is known to be all-ASCII.
  4. compiled_ascii_reuse - adds in-place buffer reuse: UPPER() never changes
                             a string's length, so overwrite the input list
                             in place instead of allocating a fresh output list.

shortcut: "operation count" is a proxy for the indirection/allocation cost
each variant avoids (dispatch calls, allocations), not a wall-clock
benchmark -- Python's own interpreter overhead would drown out the effect
this demo is trying to make visible. Upgrade to a real timeit benchmark (or
a C-extension version) only if you need actual wall-clock numbers.
"""

from dataclasses import dataclass
from typing import Callable


# ---------------------------------------------------------------------------
# Toy "expression tree" node types, used only by the naive variant, to stand
# in for the virtual-dispatch indirection Pavlo describes in Section 14.
# ---------------------------------------------------------------------------
@dataclass
class ExprNode:
    op: Callable
    children: list


def eval_tree(node: ExprNode, tuple_value, counters: dict) -> bool:
    """Recursively walk the tree for ONE tuple -- one dispatch per node."""
    counters["dispatches"] += 1
    child_results = [eval_tree(c, tuple_value, counters) for c in node.children]
    return node.op(tuple_value, *child_results)


def _op_upper_startswith_a(s, *_children):
    return s.upper().startswith("A")


def make_expr_tree() -> ExprNode:
    # A single-node "tree" is enough to demonstrate per-tuple dispatch cost;
    # a real WHERE clause would have AND/OR/comparison nodes above this.
    return ExprNode(op=_op_upper_startswith_a, children=[])


def naive_tree_walk(batch: list[str]) -> tuple[list[bool], dict]:
    tree = make_expr_tree()
    counters = {"dispatches": 0, "allocations": 0}
    out = []
    for s in batch:
        out.append(eval_tree(tree, s, counters))
    counters["allocations"] += 1  # one fresh output list
    return out, counters


# ---------------------------------------------------------------------------
# Compiled variants: the expression is "flattened" into one pre-compiled
# function selected once, then invoked per BATCH (looping internally) rather
# than walked node-by-node per tuple. This mirrors Velox's default path:
# flatten the tree, dispatch to a pre-compiled primitive, operate on vectors.
# ---------------------------------------------------------------------------
def compiled_batch(batch: list[str]) -> tuple[list[bool], dict]:
    counters = {"dispatches": 1, "allocations": 1}  # ONE dispatch for the whole batch
    out = [s.upper().startswith("A") for s in batch]
    return out, counters


def compiled_ascii(batch: list[str]) -> tuple[list[bool], dict]:
    """Adds the no-null/ASCII fast path: skip the general unicode-aware
    upper() when we've already confirmed (via a cheap scan) the batch is
    all-ASCII, and use a cheaper ASCII-only uppercase check instead."""
    counters = {"dispatches": 1, "allocations": 1, "ascii_checks": 0}
    counters["ascii_checks"] += 1
    is_all_ascii = all(ord(c) < 128 for s in batch for c in s)  # the "popcount" check
    if is_all_ascii:
        # Cheap ASCII-only path: no general Unicode case-folding needed.
        out = [(s[:1].upper() == "A") if s else False for s in batch]
    else:
        out = [s.upper().startswith("A") for s in batch]
    return out, counters


def compiled_ascii_reuse(batch: list[str]) -> tuple[list[bool], dict]:
    """Adds in-place buffer reuse: since UPPER() of a single leading
    character doesn't change batch length or need a new container shape,
    overwrite the existing list in place instead of allocating a new one."""
    counters = {"dispatches": 1, "allocations": 0, "ascii_checks": 1}
    is_all_ascii = all(ord(c) < 128 for s in batch for c in s)
    out = batch  # reuse caller's list object -- no fresh allocation
    for i, s in enumerate(out):
        out[i] = (s[:1].upper() == "A") if (is_all_ascii and s) else (
            s.upper().startswith("A")
        )
    return out, counters


def _make_test_batch(n: int) -> list[str]:
    words = ["apple", "banana", "avocado", "cherry", "apricot", "date"]
    return [words[i % len(words)] for i in range(n)]


def main() -> None:
    n = 20
    expected = [w.upper().startswith("A") for w in _make_test_batch(n)]

    results = {}
    for name, fn in [
        ("naive_tree_walk", naive_tree_walk),
        ("compiled_batch", compiled_batch),
        ("compiled_ascii", compiled_ascii),
        ("compiled_ascii_reuse", compiled_ascii_reuse),
    ]:
        batch = _make_test_batch(n)  # fresh batch per variant (ascii_reuse mutates it)
        out, counters = fn(batch)
        assert out == expected, f"{name} produced a different logical result!"
        results[name] = counters

    print(f"Batch size: {n}\n")
    print(f"{'variant':<22} {'dispatches':<12} {'allocations':<12} {'ascii_checks'}")
    for name, c in results.items():
        print(
            f"{name:<22} {c.get('dispatches', 0):<12} "
            f"{c.get('allocations', 0):<12} {c.get('ascii_checks', 0)}"
        )

    print(
        "\nAll four variants agree on the logical result. The dispatch/allocation\n"
        "counts fall monotonically naive -> compiled -> +ascii -> +buffer-reuse,\n"
        "mirroring the Velox paper's own UTF-8 -> ASCII -> ASCII+buffer-reuse\n"
        "progression (Section 16 of the companion note)."
    )


if __name__ == "__main__":
    main()
