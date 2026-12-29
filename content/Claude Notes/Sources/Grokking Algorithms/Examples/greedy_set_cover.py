# Examples/greedy_set_cover.py
# Reproduces the book's own greedy set-covering algorithm (chapter 10):
# repeatedly pick the station that covers the most not-yet-covered states.
# shortcut: demo only, no input validation on malformed station dicts.


def greedy_set_cover(states_needed, stations):
    """Book's exact algorithm: pick the station covering the most
    uncovered states each round, until every needed state is covered.

    states_needed: set of states that must be covered.
    stations: dict of {station_name: set(states_covered)}.
    Returns the set of chosen station names (NOT guaranteed optimal).
    """
    states_needed = set(states_needed)  # don't mutate the caller's set
    final_stations = set()

    while states_needed:
        best_station = None
        states_covered = set()
        for station, states_for_station in stations.items():
            covered = states_needed & states_for_station
            if len(covered) > len(states_covered):
                best_station = station
                states_covered = covered

        if best_station is None:
            # No remaining station covers any needed state -> no full cover exists.
            break

        states_needed -= states_covered
        final_stations.add(best_station)

    return final_stations


def brute_force_min_set_cover(states_needed, stations):
    """O(2^n) exact solution: try every subset of stations, keep the
    smallest one that covers everything. Only for the correctness check
    below (and only feasible because this example has 5 stations)."""
    from itertools import combinations

    station_names = list(stations.keys())
    for size in range(1, len(station_names) + 1):
        for combo in combinations(station_names, size):
            covered = set()
            for name in combo:
                covered |= stations[name]
            if states_needed <= covered:
                return set(combo)
    return None


if __name__ == "__main__":
    # The book's own worked example (chapter 10, "The set-covering problem").
    states_needed = set(["mt", "wa", "or", "id", "nv", "ut", "ca", "az"])
    stations = {
        "kone": set(["id", "nv", "ut"]),
        "ktwo": set(["wa", "id", "mt"]),
        "kthree": set(["or", "nv", "ca"]),
        "kfour": set(["nv", "ut"]),
        "kfive": set(["ca", "az"]),
    }

    result = greedy_set_cover(states_needed, stations)
    print("Greedy picked:", result)

    # The book's own printed answer, reproduced exactly.
    assert result == {"ktwo", "kthree", "kone", "kfive"}, (
        f"Expected the book's own result, got {result}"
    )

    # Every state must actually be covered by the greedy pick.
    covered_all = set()
    for name in result:
        covered_all |= stations[name]
    assert states_needed <= covered_all, "Greedy result failed to cover all states!"

    # Correctness self-check: compare greedy's station COUNT against the
    # known-optimal (brute-force) station count on this small, hand-verifiable
    # example. The book notes an equally-good 4-station alternative exists
    # (stations 2, 3, 4, 5) -- so the optimum here is also 4 stations, same
    # size as greedy's pick, even though the exact station names can differ.
    optimal = brute_force_min_set_cover(states_needed, stations)
    assert optimal is not None, "Brute force found no valid cover at all"
    assert len(result) == len(optimal), (
        f"Greedy used {len(result)} stations but optimal uses {len(optimal)} "
        f"-- on this particular instance they should tie"
    )
    print("Optimal (brute force) size:", len(optimal), "-", optimal)

    # A harder instance (from Wikipedia's "greedy can be suboptimal" example)
    # where greedy's station COUNT is strictly worse than brute force's,
    # demonstrating the approximation gap the chapter mentions but doesn't
    # construct numerically.
    universe = set(range(1, 9))  # {1..8}
    gap_stations = {
        "s1": {1, 2, 3, 4},
        "s2": {5, 6, 7, 8},
        "s3": {1, 2, 3, 4, 5},
        "s4": {5, 6, 7, 8},
    }
    # Greedy's tie-breaking (dict iteration order) can pick s3 first (size 5,
    # the single largest set), leaving {6,7,8} needing one more set -> 2 total.
    # Here greedy still matches optimal (2), so instead show the case where
    # picking the single biggest set first is *not* part of any 2-set optimum:
    gap_universe = set(range(1, 11))
    gap_stations_2 = {
        "big": set(range(1, 7)),       # covers 1-6 (size 6, greedy picks this first)
        "a": set(range(1, 4)) | {7, 8},  # 1,2,3,7,8
        "b": set(range(4, 7)) | {9, 10},  # 4,5,6,9,10
    }
    greedy_gap = greedy_set_cover(gap_universe, gap_stations_2)
    optimal_gap = brute_force_min_set_cover(gap_universe, gap_stations_2)
    print("Gap example -- greedy:", greedy_gap, "optimal:", optimal_gap)
    assert len(greedy_gap) >= len(optimal_gap), (
        "Greedy should never beat the true optimum in station count"
    )

    print("All greedy_set_cover checks passed.")
