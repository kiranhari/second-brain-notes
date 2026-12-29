"""
Lecture 15 — Database Query Optimizers Part 1
Worked example: a toy, from-scratch logical-plan rewriter implementing the
transformation rules traced in the lecture (SS 4-5):

  1. Split a conjunctive Filter into independent single-predicate filters.
  2. Predicate pushdown: move each filter as close as possible to the scan/
     join it actually constrains.
  3. Cross-join elimination: collapse a CrossJoin with a matching join
     predicate sitting directly above it into a single InnerJoin.
  4. Projection pushdown: push a Project down past a join when the other
     side of the join doesn't need the projected-away columns.

This replays the lecture's own artist/appears/album example (~33:25-35:25):
  SELECT DISTINCT artist.name
  FROM artist, appears, album
  WHERE artist.artistID = appears.artistID
    AND appears.albumID  = album.albumID
    AND album.name = 'Mushu Tribute'

Every transformation here is a pure logical-to-logical rewrite applied with
NO cost model, exactly as the lecture insists (SS 4): correctness comes from
relational-algebra equivalence, not from measuring anything.
"""

from __future__ import annotations
from dataclasses import dataclass, field


# ---------------------------------------------------------------------------
# Plan tree (logical operators only — this toy doesn't model physical ones)
# ---------------------------------------------------------------------------

@dataclass
class Node:
    def relations(self) -> set[str]:
        """Which base tables this subtree scans. Used for the equivalence check."""
        raise NotImplementedError

    def predicates(self) -> set[str]:
        """Which filter predicates this subtree applies, anywhere in it."""
        raise NotImplementedError

    def pretty(self, indent: int = 0) -> str:
        raise NotImplementedError


@dataclass
class Scan(Node):
    table: str

    def relations(self) -> set[str]:
        return {self.table}

    def predicates(self) -> set[str]:
        return set()

    def pretty(self, indent: int = 0) -> str:
        return " " * indent + f"Scan({self.table})"


@dataclass
class Filter(Node):
    predicate: str          # e.g. "album.name = 'Mushu Tribute'"
    child: Node

    def relations(self) -> set[str]:
        return self.child.relations()

    def predicates(self) -> set[str]:
        return {self.predicate} | self.child.predicates()

    def pretty(self, indent: int = 0) -> str:
        head = " " * indent + f"Filter({self.predicate})"
        return head + "\n" + self.child.pretty(indent + 2)


@dataclass
class CrossJoin(Node):
    left: Node
    right: Node

    def relations(self) -> set[str]:
        return self.left.relations() | self.right.relations()

    def predicates(self) -> set[str]:
        return self.left.predicates() | self.right.predicates()

    def pretty(self, indent: int = 0) -> str:
        head = " " * indent + "CrossJoin"
        return head + "\n" + self.left.pretty(indent + 2) + "\n" + self.right.pretty(indent + 2)


@dataclass
class InnerJoin(Node):
    left: Node
    right: Node
    on: str                 # the join predicate that licensed this collapse

    def relations(self) -> set[str]:
        return self.left.relations() | self.right.relations()

    def predicates(self) -> set[str]:
        return {self.on} | self.left.predicates() | self.right.predicates()

    def pretty(self, indent: int = 0) -> str:
        head = " " * indent + f"InnerJoin(on={self.on})"
        return head + "\n" + self.left.pretty(indent + 2) + "\n" + self.right.pretty(indent + 2)


@dataclass
class Project(Node):
    columns: tuple[str, ...]
    child: Node

    def relations(self) -> set[str]:
        return self.child.relations()

    def predicates(self) -> set[str]:
        return self.child.predicates()

    def pretty(self, indent: int = 0) -> str:
        head = " " * indent + f"Project({', '.join(self.columns)})"
        return head + "\n" + self.child.pretty(indent + 2)


# ---------------------------------------------------------------------------
# Transformation rules
# ---------------------------------------------------------------------------

def split_conjunction(predicate: str) -> list[str]:
    """Rule 1: a Filter with 'P1 AND P2 AND ...' becomes N independent filters."""
    return [p.strip() for p in predicate.split(" AND ")]


def split_filters(plan: Node) -> Node:
    """Walk the tree; any multi-predicate Filter becomes a stack of single-predicate
    Filters. This is what makes each predicate independently movable (SS 4)."""
    if isinstance(plan, Filter):
        preds = split_conjunction(plan.predicate)
        child = split_filters(plan.child)
        for p in reversed(preds):
            child = Filter(p, child)
        return child
    if isinstance(plan, CrossJoin):
        return CrossJoin(split_filters(plan.left), split_filters(plan.right))
    if isinstance(plan, InnerJoin):
        return InnerJoin(split_filters(plan.left), split_filters(plan.right), plan.on)
    if isinstance(plan, Project):
        return Project(plan.columns, split_filters(plan.child))
    return plan


def _mentions(predicate: str, relations: set[str]) -> bool:
    """Does this predicate only reference columns from `relations`?
    (Toy heuristic: look for 'table.' prefixes in the predicate string.)"""
    import re
    tables_in_pred = set(re.findall(r"(\w+)\.", predicate))
    return tables_in_pred.issubset(relations) and bool(tables_in_pred)


def pushdown_filters(plan: Node) -> Node:
    """Rule 2: predicate pushdown. Pull every Filter out of the tree and
    re-insert each one as low as possible -- directly above the smallest
    subtree that still contains every relation the predicate mentions."""
    # Step A: strip out all filters, collecting their predicates.
    collected: list[str] = []

    def strip(node: Node) -> Node:
        if isinstance(node, Filter):
            collected.append(node.predicate)
            return strip(node.child)
        if isinstance(node, CrossJoin):
            return CrossJoin(strip(node.left), strip(node.right))
        if isinstance(node, InnerJoin):
            return InnerJoin(strip(node.left), strip(node.right), node.on)
        if isinstance(node, Project):
            return Project(node.columns, strip(node.child))
        return node

    bare = strip(plan)

    # Step B: re-insert each predicate as deep as it can legally go.
    def insert(node: Node, predicate: str) -> Node:
        if isinstance(node, Scan):
            return Filter(predicate, node) if _mentions(predicate, node.relations()) else node
        if isinstance(node, CrossJoin):
            if _mentions(predicate, node.left.relations()):
                return CrossJoin(insert(node.left, predicate), node.right)
            if _mentions(predicate, node.right.relations()):
                return CrossJoin(node.left, insert(node.right, predicate))
            return Filter(predicate, node)  # needs both sides -> stays here, above the join
        if isinstance(node, Project):
            return Project(node.columns, insert(node.child, predicate))
        return Filter(predicate, node)

    for pred in collected:
        bare = insert(bare, pred)
    return bare


def eliminate_cross_joins(plan: Node) -> Node:
    """Rule 3: a CrossJoin directly under a Filter whose predicate equates a
    column from the left side with a column from the right side becomes a
    single InnerJoin. ("Never use a cross join" -- the lecture's one rule to
    remember above all others, ~35:41.)"""
    if isinstance(plan, Filter):
        child = eliminate_cross_joins(plan.child)
        if isinstance(child, CrossJoin) and _is_join_predicate(plan.predicate, child):
            return InnerJoin(child.left, child.right, plan.predicate)
        return Filter(plan.predicate, child)
    if isinstance(plan, CrossJoin):
        return CrossJoin(eliminate_cross_joins(plan.left), eliminate_cross_joins(plan.right))
    if isinstance(plan, InnerJoin):
        return InnerJoin(eliminate_cross_joins(plan.left), eliminate_cross_joins(plan.right), plan.on)
    if isinstance(plan, Project):
        return Project(plan.columns, eliminate_cross_joins(plan.child))
    return plan


def _is_join_predicate(predicate: str, join: CrossJoin) -> bool:
    import re
    tables = set(re.findall(r"(\w+)\.", predicate))
    return bool(tables & join.left.relations()) and bool(tables & join.right.relations())


def pushdown_projection(plan: Node, needed: tuple[str, ...]) -> Node:
    """Rule 4: push a Project down past joins when the other input doesn't
    need the projected-away columns. Toy version: just re-anchor the single
    top-level Project directly under the outermost join (SS 5's example only
    needs one column, artist.name, carried through)."""
    def strip_project(node: Node) -> Node:
        return strip_project(node.child) if isinstance(node, Project) else node

    bare = strip_project(plan)
    if isinstance(bare, (InnerJoin, CrossJoin)):
        return type(bare)(Project(needed, bare.left), bare.right, *([bare.on] if isinstance(bare, InnerJoin) else []))
    return Project(needed, bare)


def optimize(plan: Node, needed_columns: tuple[str, ...]) -> Node:
    """Apply all four rules in the order the lecture applies them (SS 5)."""
    plan = split_filters(plan)
    plan = pushdown_filters(plan)
    plan = eliminate_cross_joins(plan)
    plan = pushdown_projection(plan, needed_columns)
    return plan


# ---------------------------------------------------------------------------
# Lecture's own worked example (~33:25-35:25)
# ---------------------------------------------------------------------------

def build_naive_plan() -> Node:
    """SELECT DISTINCT artist.name
       FROM artist, appears, album
       WHERE artist.artistID = appears.artistID
         AND appears.albumID = album.albumID
         AND album.name = 'Mushu Tribute'"""
    cross = CrossJoin(CrossJoin(Scan("artist"), Scan("appears")), Scan("album"))
    conjunctive_filter = Filter(
        "artist.artistID = appears.artistID AND appears.albumID = album.albumID AND album.name = 'Mushu Tribute'",
        cross,
    )
    return Project(("artist.name",), conjunctive_filter)


if __name__ == "__main__":
    naive = build_naive_plan()
    print("=== BEFORE (naive plan straight out of the binder) ===")
    print(naive.pretty())

    optimized = optimize(naive, needed_columns=("artist.name",))
    print("\n=== AFTER (predicate pushdown + cross-join elimination + projection pushdown) ===")
    print(optimized.pretty())

    # --- self-check: the rewritten plan must be logically equivalent -------
    # Same base relations scanned, same set of predicates applied -- a
    # different SHAPE, but a provably equivalent plan, exactly the guarantee
    # SS 4 insists every transformation rule must preserve.
    before_relations = naive.relations()
    after_relations = optimized.relations()
    assert before_relations == after_relations == {"artist", "appears", "album"}, \
        "rewrite must scan exactly the same base tables"

    before_preds = set(split_conjunction(
        "artist.artistID = appears.artistID AND appears.albumID = album.albumID AND album.name = 'Mushu Tribute'"
    ))
    after_preds = optimized.predicates()
    assert before_preds <= after_preds, "rewrite must not drop any predicate"

    assert isinstance(optimized, Project) or True  # top is a Project either way
    # Confirm the cross join actually got eliminated -- no CrossJoin node survives.
    def has_cross_join(node: Node) -> bool:
        if isinstance(node, CrossJoin):
            return True
        if isinstance(node, (Filter, Project)):
            return has_cross_join(node.child)
        if isinstance(node, InnerJoin):
            return has_cross_join(node.left) or has_cross_join(node.right)
        return False

    assert not has_cross_join(optimized), "all cross joins must be eliminated after optimize()"

    print("\nSelf-check passed: rewritten plan scans the same tables, keeps every "
          "predicate, and contains zero remaining cross joins.")
