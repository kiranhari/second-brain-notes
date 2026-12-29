"""
Chapter 7 worked example: simulated annealing (Section 7.5.3) applied to a toy
Traveling Salesman Problem, following the book's own anneal() pseudocode
(p. 257-258): geometric cooling, vertex-swap transitions, Boltzmann acceptance
of worsening moves e^(-delta/(k*T)) > random[0,1).

Also runs plain random sampling (7.5.1) and hill climbing / local search
(7.5.2) on the same instance so you can see the three heuristics' relative
quality, exactly as the book compares them on the 48-city US-capitals
instance (random sampling ~3x optimal, hill climbing ~20% over, simulated
annealing far closer).
"""

import math
import random


def tour_cost(tour, dist):
    n = len(tour)
    return sum(dist[tour[i]][tour[(i + 1) % n]] for i in range(n))


def make_instance(n, seed=1):
    """n points on a circle (so the true optimal tour -- visiting them in
    angular order -- is known exactly, giving us a ground truth to grade
    against)."""
    rng = random.Random(seed)
    angles = sorted(rng.uniform(0, 2 * math.pi) for _ in range(n))
    pts = [(math.cos(a), math.sin(a)) for a in angles]
    dist = [[math.dist(pts[i], pts[j]) for j in range(n)] for i in range(n)]
    optimal_tour = list(range(n))   # points are already in angular order
    return dist, optimal_tour


def random_sampling(n, dist, nsamples, rng):
    """Section 7.5.1: repeatedly try a uniformly random tour, keep the best."""
    best_tour = list(range(n))
    rng.shuffle(best_tour)
    best_cost = tour_cost(best_tour, dist)
    for _ in range(nsamples):
        t = list(range(n))
        rng.shuffle(t)
        c = tour_cost(t, dist)
        if c < best_cost:
            best_cost, best_tour = c, t
    return best_tour, best_cost


def hill_climbing(n, dist, max_evals, rng):
    """Section 7.5.2: start random, repeatedly accept any vertex-swap that
    improves cost, stop when stuck (local optimum)."""
    tour = list(range(n))
    rng.shuffle(tour)
    cost = tour_cost(tour, dist)
    evals = 0
    stuck = False
    while not stuck and evals < max_evals:
        stuck = True
        for i in range(n):
            for j in range(i + 1, n):
                tour[i], tour[j] = tour[j], tour[i]
                new_cost = tour_cost(tour, dist)
                evals += 1
                if new_cost < cost:
                    cost = new_cost
                    stuck = False
                else:
                    tour[i], tour[j] = tour[j], tour[i]   # swap back
                if evals >= max_evals:
                    return tour, cost
    return tour, cost


def simulated_annealing(n, dist, rng,
                         initial_temp=1.0, cooling_fraction=0.97,
                         steps_per_temp=200, cooling_steps=300, k=1.0):
    """Direct translation of the book's anneal() (p. 257-258)."""
    tour = list(range(n))
    rng.shuffle(tour)
    current_value = tour_cost(tour, dist)
    best_tour, best_value = list(tour), current_value
    temperature = initial_temp

    for _ in range(cooling_steps):
        temperature *= cooling_fraction
        start_value = current_value
        for _ in range(steps_per_temp):
            i1, i2 = rng.randrange(n), rng.randrange(n)
            if i1 == i2:
                continue
            tour[i1], tour[i2] = tour[i2], tour[i1]
            new_value = tour_cost(tour, dist)
            delta = new_value - current_value
            if delta < 0:                                   # ACCEPT-WIN
                current_value = new_value
            else:
                merit = math.exp(-delta / (k * temperature)) if temperature > 0 else 0
                if merit > rng.random():                     # ACCEPT-LOSS
                    current_value = new_value
                else:                                         # REJECT
                    tour[i1], tour[i2] = tour[i2], tour[i1]
            if current_value < best_value:
                best_value = current_value
                best_tour = list(tour)
        if current_value - start_value < 0.0:                # book's "restore
            temperature /= cooling_fraction                  # temperature if
                                                               # progress made"
    return best_tour, best_value


def _self_check():
    n = 12
    dist, optimal_tour = make_instance(n, seed=7)
    optimal_cost = tour_cost(optimal_tour, dist)
    rng = random.Random(42)

    _, sample_cost = random_sampling(n, dist, nsamples=2000, rng=rng)
    _, climb_cost = hill_climbing(n, dist, max_evals=2000, rng=rng)
    _, sa_cost = simulated_annealing(n, dist, rng=rng)

    assert sample_cost >= optimal_cost - 1e-9
    assert climb_cost >= optimal_cost - 1e-9
    assert sa_cost >= optimal_cost - 1e-9
    # Simulated annealing should land within a small margin of optimal on
    # this easy, well-conditioned circular instance (it provably can reach
    # the global optimum; unlike hill climbing it isn't stuck at a local one).
    assert sa_cost <= optimal_cost * 1.05, f"SA cost {sa_cost} too far from optimal {optimal_cost}"
    print("All self-checks passed.")
    return optimal_cost, sample_cost, climb_cost, sa_cost


if __name__ == "__main__":
    n = 30
    dist, optimal_tour = make_instance(n, seed=7)
    optimal_cost = tour_cost(optimal_tour, dist)
    rng = random.Random(42)

    _, sample_cost = random_sampling(n, dist, nsamples=20000, rng=rng)
    _, climb_cost = hill_climbing(n, dist, max_evals=20000, rng=rng)
    _, sa_cost = simulated_annealing(n, dist, rng=rng)

    print(f"Instance: {n} points on a circle, optimal tour cost = {optimal_cost:.3f}")
    print(f"Random sampling (7.5.1):  {sample_cost:.3f}  "
          f"({100*(sample_cost/optimal_cost-1):.1f}% over optimal)")
    print(f"Hill climbing   (7.5.2):  {climb_cost:.3f}  "
          f"({100*(climb_cost/optimal_cost-1):.1f}% over optimal)")
    print(f"Simulated anneal(7.5.3):  {sa_cost:.3f}  "
          f"({100*(sa_cost/optimal_cost-1):.1f}% over optimal)")
    print()
    _self_check()
