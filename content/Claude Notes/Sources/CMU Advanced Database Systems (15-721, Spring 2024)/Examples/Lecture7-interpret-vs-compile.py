"""
Lecture 7 -- JIT Query Compilation and Code Generation
Toy demo: tree-walking interpretation vs. "compiling" a filter predicate
into generated Python source, mirroring the lecture's Section 4 (naive
tree-walk interpreter) and Section 9 (HIQUE: generate specialized code once,
run it many times).

Query being modeled: SELECT key FROM t WHERE key > LOW AND key < HIGH

shortcut: Python's own compile()/exec() stand in for "code generation +
native compiler" here -- there's no LLVM IR or real JIT involved, so the
magnitude of the speedup is illustrative of the *mechanism* (dispatch-cost
amortization), not a literal proxy for HyPer/HIQUE's actual benchmark
numbers. Upgrade to a real generated-C extension (cffi/ctypes) if you need
a magnitude comparable to the lecture's own figures.
"""
import time

LOW, HIGH = 3, 8

# A predicate expression tree, structurally like the one Section 4 describes
# being walked node-by-node at runtime for every row: AND(>(key, LOW), <(key, HIGH))
PREDICATE_TREE = {
    "op": "AND",
    "left": {"op": ">", "col": "key", "const": LOW},
    "right": {"op": "<", "col": "key", "const": HIGH},
}


def eval_predicate_tree(tree, row):
    """Naive interpreter: walks the expression tree for every single row,
    exactly like Section 4's worked example (post-style direct threading
    is a step up from this, but still pays per-row dispatch cost)."""
    op = tree["op"]
    if op == "AND":
        return eval_predicate_tree(tree["left"], row) and eval_predicate_tree(tree["right"], row)
    if op == ">":
        return row[tree["col"]] > tree["const"]
    if op == "<":
        return row[tree["col"]] < tree["const"]
    raise ValueError(f"unknown op {op}")


def generate_and_compile_filter(tree):
    """'Code generation': bake the tree's constants directly into generated
    Python source (Section 9's HIQUE-style constant-hardcoding), then
    compile() + exec() it ONCE. No tree-walk or dispatch happens per row
    afterward -- this mirrors transpile-to-C-then-GCC, minus the real
    native compiler."""
    assert tree["op"] == "AND"
    low_const = tree["left"]["const"]
    high_const = tree["right"]["const"]
    src = f"""
def generated_filter(row):
    return row['key'] > {low_const} and row['key'] < {high_const}
"""
    namespace = {}
    compiled = compile(src, "<generated_lecture7_filter>", "exec")
    exec(compiled, namespace)
    return namespace["generated_filter"]


def main():
    rows = [{"key": i} for i in range(2000)]

    compiled_filter = generate_and_compile_filter(PREDICATE_TREE)

    # Self-check: both paths must agree on every row before trusting any
    # timing comparison between them.
    interpreted_result = [r["key"] for r in rows if eval_predicate_tree(PREDICATE_TREE, r)]
    compiled_result = [r["key"] for r in rows if compiled_filter(r)]
    assert interpreted_result == compiled_result, "interpreted and compiled paths disagree!"
    print(f"Self-check passed: both paths agree on {len(interpreted_result)} matching rows.")

    reps = 500

    start = time.perf_counter()
    for _ in range(reps):
        [r["key"] for r in rows if eval_predicate_tree(PREDICATE_TREE, r)]
    interpreted_time = time.perf_counter() - start

    start = time.perf_counter()
    for _ in range(reps):
        [r["key"] for r in rows if compiled_filter(r)]
    compiled_time = time.perf_counter() - start

    print(f"\nOver {reps} repetitions scanning {len(rows)} rows each:")
    print(f"  Interpreted (tree-walk per row): {interpreted_time:.4f}s")
    print(f"  'Compiled' (generated + compiled once):   {compiled_time:.4f}s")
    print(f"  Speedup: {interpreted_time / compiled_time:.2f}x")
    print(
        "\nNote the gap is from amortizing dispatch cost (Section 4/9), "
        "not from a real native compiler's optimizations."
    )


if __name__ == "__main__":
    main()
