"""
Lecture15-rdd-lineage-sim.py

A small, self-contained sketch simulating the Spark/RDD ideas from
Lecture 15 (Big Data: Spark):

  1. Transformations are LAZY — calling .map()/.distinct()/.reduce_by_key()
     only appends a node to a lineage graph; nothing actually runs.
  2. An ACTION (collect()) is what finally forces the lineage graph to
     execute, partition by partition.
  3. Transformations are classified NARROW (per-record, no shuffle) or
     WIDE (needs a shuffle: records with the same key may live on any
     partition).
  4. Fault tolerance = recompute a lost partition by replaying the
     lineage graph, optionally resuming from the nearest upstream
     checkpoint instead of the very beginning (exactly the §6 problem
     the lecture describes: a failure after a WIDE transformation is
     expensive to recover *unless* something upstream was checkpointed).

This is a teaching toy, not a real execution engine: everything still
runs on one machine, "partitions" are just python lists, and "network
shuffle" is a plain dict regrouping. But the lineage graph, the lazy/
action distinction, and the two recovery paths are modeled for real so
you can see *why* checkpointing matters, not just read about it.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Optional
import copy


# ---------------------------------------------------------------------------
# Lineage graph nodes
# ---------------------------------------------------------------------------

@dataclass
class RDD:
    """A node in the lineage graph. Holds NO data until computed."""
    name: str
    kind: str  # "narrow" or "wide" or "source"
    parents: list["RDD"] = field(default_factory=list)
    op: Optional[Callable[..., list[list[Any]]]] = None  # takes parent partitions -> new partitions
    checkpointed: Optional[list[list[Any]]] = None  # set if persist(..., to_hdfs=True) was called
    cached: Optional[list[list[Any]]] = None        # set if cache()/persist(memory) was called

    def lineage_str(self, depth: int = 0) -> str:
        pad = "  " * depth
        tag = "[CHECKPOINTED]" if self.checkpointed is not None else ""
        tag += "[CACHED]" if self.cached is not None else ""
        lines = [f"{pad}{self.name} ({self.kind}){tag}"]
        for p in self.parents:
            lines.append(p.lineage_str(depth + 1))
        return "\n".join(lines)


class SparkContext:
    """Tracks recompute cost (number of partition-ops run) for the demo."""

    def __init__(self):
        self.ops_executed = 0

    # ---- "transformations" (lazy: just build graph nodes) ----

    def text_file(self, partitions: list[list[str]]) -> RDD:
        node = RDD(name="textFile", kind="source")
        node.cached = copy.deepcopy(partitions)  # source data is "durably in HDFS"
        return node

    def map(self, parent: RDD, fn: Callable[[Any], Any], name="map") -> RDD:
        def op(parent_partitions):
            self.ops_executed += 1
            return [[fn(rec) for rec in part] for part in parent_partitions]
        return RDD(name=name, kind="narrow", parents=[parent], op=op)

    def distinct(self, parent: RDD, name="distinct") -> RDD:
        def op(parent_partitions):
            self.ops_executed += 1
            # WIDE: must shuffle by value before dedup can happen per-partition
            flat = [rec for part in parent_partitions for rec in part]
            seen, out = set(), []
            for rec in flat:
                key = tuple(rec) if isinstance(rec, (list, tuple)) else rec
                if key not in seen:
                    seen.add(key)
                    out.append(rec)
            # re-shuffle back into N partitions by hash(key)
            n = max(1, len(parent_partitions))
            buckets: list[list[Any]] = [[] for _ in range(n)]
            for rec in out:
                key = tuple(rec) if isinstance(rec, (list, tuple)) else rec
                buckets[hash(key) % n].append(rec)
            return buckets
        return RDD(name=name, kind="wide", parents=[parent], op=op)

    def reduce_by_key(self, parent: RDD, fn: Callable[[Any, Any], Any], name="reduceByKey") -> RDD:
        def op(parent_partitions):
            self.ops_executed += 1
            # WIDE: shuffle all (k, v) pairs together by key, then reduce
            flat = [rec for part in parent_partitions for rec in part]
            acc: dict[Any, Any] = {}
            for k, v in flat:
                acc[k] = fn(acc[k], v) if k in acc else v
            n = max(1, len(parent_partitions))
            buckets: list[list[Any]] = [[] for _ in range(n)]
            for k, v in acc.items():
                buckets[hash(k) % n].append((k, v))
            return buckets
        return RDD(name=name, kind="wide", parents=[parent], op=op)

    def cache(self, node: RDD) -> RDD:
        """Mark node for in-memory reuse (best-effort, per the lecture's
        own caveat about cache() possibly being merely advisory)."""
        node.cached = None  # populated lazily the first time it's computed
        node._wants_cache = True  # type: ignore[attr-defined]
        return node

    def persist_to_hdfs(self, node: RDD) -> RDD:
        """Mark node for a durable checkpoint — the lecture's fix for the
        'wide dependency after discard' recovery problem."""
        node._wants_checkpoint = True  # type: ignore[attr-defined]
        return node

    # ---- "actions" (eager: force the whole lineage graph to run) ----

    def collect(self, node: RDD) -> list[Any]:
        partitions = self._compute(node)
        return [rec for part in partitions for rec in part]

    def _compute(self, node: RDD) -> list[list[Any]]:
        if node.checkpointed is not None:
            return node.checkpointed
        if node.cached is not None:
            return node.cached
        if node.kind == "source":
            raise RuntimeError("source RDD lost and not checkpointed — cannot recover!")

        parent_partitions = [self._compute(p) for p in node.parents]
        # a transformation with one parent: op takes that parent's partitions
        result = node.op(parent_partitions[0] if len(parent_partitions) == 1 else parent_partitions)

        if getattr(node, "_wants_checkpoint", False):
            node.checkpointed = copy.deepcopy(result)
        if getattr(node, "_wants_cache", False):
            node.cached = copy.deepcopy(result)
        return result


# ---------------------------------------------------------------------------
# Demo: a miniature PageRank-link-processing chain, modeled on the lecture
# ---------------------------------------------------------------------------

def build_chain(sc: SparkContext, raw_partitions: list[list[str]]):
    lines = sc.text_file(raw_partitions)                                   # source
    pairs = sc.map(lines, lambda s: tuple(s.split()), name="map(split)")   # narrow
    links = sc.distinct(pairs, name="distinct")                            # wide (shuffle)
    links_cached = sc.cache(links)                                        # cache: reused every "iteration"

    # one "loop iteration": count outgoing-link contributions per source page
    contribs = sc.map(links_cached, lambda kv: (kv[0], 1), name="map(contrib=1)")  # narrow
    ranks = sc.reduce_by_key(contribs, lambda a, b: a + b, name="reduceByKey(sum)")  # wide (shuffle)
    ranks_checkpointed = sc.persist_to_hdfs(ranks)  # checkpoint: bounds recovery cost past this wide stage
    return lines, links_cached, ranks_checkpointed


def simulate_failure_naive(sc: SparkContext, ranks_node: RDD):
    """Lose everything cached/checkpointed and replay from the very start —
    models a failure with NO checkpoint available, i.e. the lecture's
    'might have to recompute the entire lineage graph on every worker'
    worst case (§6)."""
    snapshot = copy.deepcopy(ranks_node)

    def clear(n: RDD):
        n.cached = None if n.kind != "source" else n.cached  # keep HDFS source durable
        n.checkpointed = None
        for p in n.parents:
            clear(p)
    clear(snapshot)

    sc.ops_executed = 0
    result = sc.collect(snapshot)
    return result, sc.ops_executed


def simulate_failure_with_checkpoint(sc: SparkContext, ranks_node: RDD):
    """Lose the in-memory cache but keep the HDFS checkpoint — models the
    lecture's fix: resume from the nearest upstream checkpoint instead of
    the beginning."""
    snapshot = copy.deepcopy(ranks_node)
    # checkpointed data on ranks_node itself survives (that's the point of
    # persist_to_hdfs); nothing needs to be cleared for this scenario — the
    # checkpoint on ranks_node is exactly what makes recompute free here.
    sc.ops_executed = 0
    result = sc.collect(snapshot)
    return result, sc.ops_executed


def main():
    raw = [
        ["u1 u3", "u1 u1"],
        ["u2 u3", "u2 u2"],
        ["u3 u1"],
    ]

    sc = SparkContext()
    lines, links_cached, ranks = build_chain(sc, raw)

    print("=== Lineage graph (built lazily — nothing has executed yet) ===")
    print(ranks.lineage_str())

    print("\n=== First collect() — an ACTION, forces real execution ===")
    sc.ops_executed = 0
    result = sc.collect(ranks)
    print("result:", sorted(result))
    print("partition-ops executed:", sc.ops_executed)

    print("\n=== Second collect() on the SAME node — cache/checkpoint reused, cheap ===")
    sc.ops_executed = 0
    result2 = sc.collect(ranks)
    print("result:", sorted(result2))
    print("partition-ops executed (should be 0 — nothing to recompute):", sc.ops_executed)

    print("\n=== Simulated worker failure, NO checkpoint available ===")
    result3, ops3 = simulate_failure_naive(sc, ranks)
    print("result:", sorted(result3))
    print("partition-ops needed to recover (replays from the very start):", ops3)

    print("\n=== Simulated worker failure, WITH the HDFS checkpoint on ranks ===")
    result4, ops4 = simulate_failure_with_checkpoint(sc, ranks)
    print("result:", sorted(result4))
    print("partition-ops needed to recover (checkpoint hit, nothing to redo):", ops4)

    assert sorted(result) == sorted(result3) == sorted(result4), "recovery changed the result!"
    print("\nAll three paths agree on the result — determinism + immutability "
          "is exactly what makes that safe to assert.")


if __name__ == "__main__":
    main()
