"""
GA Assignment - Genetic Algorithm for Delivery Route Optimisation
Student: Fadili Hamza (26010527) - Artificial Intelligence, UTP

The depot is A. The driver must visit B, C, D, E, F and G exactly once
and come back to A. A Genetic Algorithm searches for the shortest tour.
"""
import random
from itertools import permutations

# ---------------------------------------------------------------------------
# 1. Dataset: symmetric distance matrix in kilometres
# ---------------------------------------------------------------------------
DEPOT = "A"
STOPS = ["B", "C", "D", "E", "F", "G"]
DIST = {
    "A": {"A": 0, "B": 4, "C": 8, "D": 6, "E": 7, "F": 9, "G": 5},
    "B": {"A": 4, "B": 0, "C": 5, "D": 7, "E": 3, "F": 8, "G": 6},
    "C": {"A": 8, "B": 5, "C": 0, "D": 4, "E": 6, "F": 3, "G": 7},
    "D": {"A": 6, "B": 7, "C": 4, "D": 0, "E": 5, "F": 6, "G": 8},
    "E": {"A": 7, "B": 3, "C": 6, "D": 5, "E": 0, "F": 4, "G": 6},
    "F": {"A": 9, "B": 8, "C": 3, "D": 6, "E": 4, "F": 0, "G": 5},
    "G": {"A": 5, "B": 6, "C": 7, "D": 8, "E": 6, "F": 5, "G": 0},
}

# ---------------------------------------------------------------------------
# 2. GA parameters (fixed seed -> reproducible experiment)
# ---------------------------------------------------------------------------
SEED = 2026
POPULATION_SIZE = 40
GENERATIONS = 60
TOURNAMENT_SIZE = 3
CROSSOVER_RATE = 0.9
MUTATION_RATE = 0.2
ELITE_COUNT = 2


def route_distance(chromosome):
    """Total distance of A -> chromosome -> A (return journey included)."""
    tour = [DEPOT] + list(chromosome) + [DEPOT]
    return sum(DIST[a][b] for a, b in zip(tour, tour[1:]))


def fitness(chromosome):
    """Higher fitness = shorter route."""
    return 1.0 / route_distance(chromosome)


def random_route(rng):
    """A valid chromosome: a random permutation of the six delivery stops."""
    route = STOPS[:]
    rng.shuffle(route)
    return route


def tournament_selection(population, rng):
    """Pick TOURNAMENT_SIZE random routes and return the shortest one."""
    contestants = rng.sample(population, TOURNAMENT_SIZE)
    return min(contestants, key=route_distance)


def order_crossover(parent1, parent2, rng):
    """Order Crossover (OX): keep a slice of parent1, fill the rest in
    parent2's order, so no stop is repeated or missing."""
    size = len(parent1)
    start, end = sorted(rng.sample(range(size), 2))
    child = [None] * size
    child[start:end + 1] = parent1[start:end + 1]
    remaining = [stop for stop in parent2 if stop not in child]
    for i in range(size):
        if child[i] is None:
            child[i] = remaining.pop(0)
    return child


def inversion_mutation(route, rng):
    """Reverse a random segment of the route (the result is still valid)."""
    route = route[:]
    i, j = sorted(rng.sample(range(len(route)), 2))
    route[i:j + 1] = reversed(route[i:j + 1])
    return route


def run_ga():
    rng = random.Random(SEED)

    # Initial population of valid routes
    population = [random_route(rng) for _ in range(POPULATION_SIZE)]
    best = min(population, key=route_distance)
    print(f"Generation   0 | best distance = {route_distance(best)} km")

    for generation in range(1, GENERATIONS + 1):
        # Elitism: copy the best routes unchanged
        population.sort(key=route_distance)
        next_population = [route[:] for route in population[:ELITE_COUNT]]

        # Fill the rest with selection + crossover + mutation
        while len(next_population) < POPULATION_SIZE:
            parent1 = tournament_selection(population, rng)
            parent2 = tournament_selection(population, rng)
            if rng.random() < CROSSOVER_RATE:
                child = order_crossover(parent1, parent2, rng)
            else:
                child = parent1[:]
            if rng.random() < MUTATION_RATE:
                child = inversion_mutation(child, rng)
            next_population.append(child)

        population = next_population
        generation_best = min(population, key=route_distance)
        if route_distance(generation_best) < route_distance(best):
            best = generation_best[:]
        if generation % 10 == 0:
            print(f"Generation {generation:3d} | best distance = {route_distance(best)} km")

    return best


if __name__ == "__main__":
    print(f"Seed={SEED}, population={POPULATION_SIZE}, generations={GENERATIONS}")
    best_route = run_ga()
    tour = " -> ".join([DEPOT] + best_route + [DEPOT])
    print("\nBest route found :", tour)
    print("Total distance   :", route_distance(best_route), "km")

    # Check against brute force (only 6! = 720 possible routes)
    optimum = min(route_distance(list(p)) for p in permutations(STOPS))
    print("Brute-force optimum:", optimum, "km")
