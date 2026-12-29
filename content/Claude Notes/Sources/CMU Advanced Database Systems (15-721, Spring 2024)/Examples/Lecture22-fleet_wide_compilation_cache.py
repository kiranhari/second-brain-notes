"""
Lecture 22 (Amazon Redshift) worked example — fleet-wide compilation caching.

The lecture's §8 (Compilation and caching) claims, from the paper/CTO Q&A:
  - a LOCAL (per-cluster) cache of pre-compiled query-plan fragments
  - a GLOBAL cache shared across Redshift's entire multi-tenant fleet, which a
    cluster can fall back to on a local miss, reusing another customer's compiled
    fragment whenever the underlying physical column types/layout match (table
    names don't matter — "a column of data is a column of data")
  - quoted combined numbers: ~99.95% effective hit rate across all queries fleet-wide,
    and of the local-cache misses, 87% are found in the global cache.

This script builds a tiny two-tier cache simulation and checks that layering a
shared global cache on top of per-cluster local caches reproduces the lecture's
qualitative claim: the EFFECTIVE (combined) hit rate is far higher than any single
cluster's local-only hit rate, because many distinct customers' queries compile
down to the same small set of physical fragment shapes.

shortcut: fragment "shapes" are modelled as a small fixed vocabulary of ints drawn
from a Zipf-like distribution (a few hot shapes, many rare ones) rather than a real
query-plan fragment-splitting/transpilation pipeline; good enough to demonstrate the
local-vs-global hit-rate dynamic the lecture describes, not a real compiler cache.
"""
import random

NUM_CLUSTERS = 50          # independent customer clusters (tenants)
QUERIES_PER_CLUSTER = 400  # compiled fragments requested per cluster
NUM_SHAPES = 300           # distinct possible compiled-fragment "shapes" fleet-wide
ZIPF_EXPONENT = 1.3        # skew: a few shapes (common column types/predicates) are hot


def zipf_weights(n: int, exponent: float) -> list[float]:
    weights = [1.0 / (rank ** exponent) for rank in range(1, n + 1)]
    total = sum(weights)
    return [w / total for w in weights]


def simulate(seed: int = 42):
    random.seed(seed)
    weights = zipf_weights(NUM_SHAPES, ZIPF_EXPONENT)
    shape_ids = list(range(NUM_SHAPES))

    global_cache: set[int] = set()  # fleet-wide compiled-fragment cache (shared)
    local_hits = 0
    global_hits = 0   # local miss, but found in the global fleet cache
    full_misses = 0   # miss everywhere -> must actually compile
    total = 0

    per_cluster_local_hit_rates = []

    for _ in range(NUM_CLUSTERS):
        local_cache: set[int] = set()
        cluster_local_hits = 0
        for _ in range(QUERIES_PER_CLUSTER):
            shape = random.choices(shape_ids, weights=weights, k=1)[0]
            total += 1
            if shape in local_cache:
                local_hits += 1
                cluster_local_hits += 1
            elif shape in global_cache:
                global_hits += 1
                local_cache.add(shape)  # populate local cache from global hit
            else:
                full_misses += 1
                local_cache.add(shape)
                global_cache.add(shape)  # first compile anywhere populates the fleet cache
        per_cluster_local_hit_rates.append(cluster_local_hits / QUERIES_PER_CLUSTER)

    effective_hit_rate = (local_hits + global_hits) / total
    miss_rate_of_local_misses_caught_by_global = global_hits / (global_hits + full_misses)
    avg_local_only_hit_rate = sum(per_cluster_local_hit_rates) / len(per_cluster_local_hit_rates)

    return {
        "total_requests": total,
        "local_hits": local_hits,
        "global_hits": global_hits,
        "full_misses": full_misses,
        "effective_hit_rate": effective_hit_rate,
        "avg_local_only_hit_rate": avg_local_only_hit_rate,
        "global_catch_rate_of_local_misses": miss_rate_of_local_misses_caught_by_global,
    }


def self_check(result: dict) -> None:
    # The lecture's own point: the global, cross-tenant cache must catch a large
    # majority of local-cache misses, and the combined (effective) hit rate must be
    # dramatically higher than any single cluster's local-only hit rate would be
    # with the same traffic, in the same spirit as the 99.95% fleet-wide / 87%
    # global-catch figures Pavlo quotes from the paper/CTO Q&A.
    assert result["global_catch_rate_of_local_misses"] > 0.5, (
        "global cache should catch the majority of local-cache misses"
    )
    assert result["effective_hit_rate"] > result["avg_local_only_hit_rate"], (
        "fleet-wide caching should beat local-only caching"
    )
    assert result["effective_hit_rate"] > 0.9, (
        "with a shared fleet cache, effective hit rate should be very high"
    )


if __name__ == "__main__":
    result = simulate()
    print(f"clusters = {NUM_CLUSTERS}, queries/cluster = {QUERIES_PER_CLUSTER}, "
          f"distinct fragment shapes = {NUM_SHAPES}")
    print(f"avg local-only hit rate (no fleet cache):      {result['avg_local_only_hit_rate']:.1%}")
    print(f"effective hit rate (local + global fleet cache): {result['effective_hit_rate']:.1%}")
    print(f"of local-cache misses, caught by global cache:   {result['global_catch_rate_of_local_misses']:.1%}")
    print(f"full misses (first-ever compile of a shape):     {result['full_misses']} / {result['total_requests']}")
    self_check(result)
    print("\nSelf-check passed: a shared fleet-wide compilation cache catches the large majority")
    print("of local-cache misses and lifts the effective hit rate far above any single")
    print("cluster's local-only rate -- the same qualitative effect the lecture describes")
    print("(quoted at ~99.95% effective / 87% global-catch in the real system).")
