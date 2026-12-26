"""Practical exercises for Lessons 6–10. Run with Python 3.9 or later."""

from collections import Counter
from fractions import Fraction
from heapq import heappop, heappush
from itertools import combinations, permutations, product
from math import inf


def accept_record(requested, valid_id, online, valid_copy):
    """Decide whether an inspection record can be accepted."""
    return requested and valid_id and (online or valid_copy)


def earliest_schedule(durations, predecessors):
    """Return {task: (start, finish)} assuming sufficient resources."""
    if set(durations) != set(predecessors):
        raise ValueError("Each task needs a list of predecessors.")
    if any(t < 0 for t in durations.values()):
        raise ValueError("Durations must be non-negative.")
    successors = {task: [] for task in durations}
    remaining = {}
    for task, dependencies in predecessors.items():
        required = set(dependencies)
        if not required <= durations.keys():
            raise ValueError("Unknown predecessor.")
        remaining[task] = len(required)
        for previous in required:
            successors[previous].append(task)

    ready = [task for task in durations if remaining[task] == 0]
    starts = dict.fromkeys(durations, 0)
    schedule = {}
    while ready:
        task = ready.pop()
        finish = starts[task] + durations[task]
        schedule[task] = starts[task], finish
        for successor in successors[task]:
            starts[successor] = max(starts[successor], finish)
            remaining[successor] -= 1
            if remaining[successor] == 0:
                ready.append(successor)
    if len(schedule) != len(durations):
        raise ValueError("The task dependencies contain a cycle.")
    return schedule


def count_flags(a, b, c):
    """Count flagged records in two independent ways using their identifiers."""
    singles = len(a) + len(b) + len(c)
    pairs = len(a & b) + len(a & c) + len(b & c)
    all_three = len(a & b & c)
    union_size = singles - pairs + all_three
    frequencies = Counter()
    for record in a | b | c:
        flags = (record in a) + (record in b) + (record in c)
        frequencies[flags] += 1
    assert union_size == sum(frequencies.values())
    return union_size, dict(sorted(frequencies.items()))


def count_schedules(n):
    """Count length-n binary strings with no consecutive ones."""
    if n < 0:
        raise ValueError("The length must be non-negative.")
    current, following = 1, 2
    for _ in range(n):
        current, following = following, current + following
    return current


def shortest_route(arcs, source, target):
    """Return one shortest route. Vertex names are strings, weights non-negative integers."""
    if source not in arcs or target not in arcs:
        raise ValueError("The source or target vertex is missing.")
    for outgoing in arcs.values():
        for vertex, weight in outgoing:
            if vertex not in arcs or not isinstance(weight, int) or weight < 0:
                raise ValueError("An arc needs a known endpoint and a non-negative integer weight.")

    distances = {source: 0}
    predecessor = {}
    queue = [(0, source)]
    while queue:
        distance, u = heappop(queue)
        if distance != distances[u]:
            continue
        if u == target:
            route = [target]
            while route[-1] != source:
                route.append(predecessor[route[-1]])
            return distance, list(reversed(route))
        for v, weight in arcs[u]:
            candidate = distance + weight
            if candidate < distances.get(v, inf):
                distances[v] = candidate
                predecessor[v] = u
                heappush(queue, (candidate, v))
    return inf, []


def categorical_split_scores(positive, totals):
    """Enumerate unordered two-way splits and their weighted Gini impurities."""
    categories = sorted(totals)
    sample_size = sum(totals.values())
    positive_total = sum(positive.values())

    def contribution(count, size):
        return Fraction(2 * count * (size - count), size * sample_size)

    scores = {}
    for size in range(len(categories) - 1):
        for others in combinations(categories[1:], size):
            left = (categories[0],) + others
            left_size = sum(totals[c] for c in left)
            left_count = sum(positive[c] for c in left)
            scores[left] = (contribution(left_count, left_size)
                            + contribution(positive_total - left_count, sample_size - left_size))
    return scores


def merge_comparison_bound(n):
    """Worst-case comparisons for balanced merge sort on n distinct items."""
    if n < 1:
        raise ValueError("A positive input length is required.")
    if n == 1:
        return 0
    return merge_comparison_bound(n // 2) + merge_comparison_bound(n - n // 2) + n - 1


def minimum_spanning_tree(vertices, edges):
    """Kruskal's algorithm for an undirected graph. Edges are (weight, endpoint, endpoint)."""
    components = {vertex: vertex for vertex in vertices}

    def root(vertex):
        while components[vertex] != vertex:
            components[vertex] = components[components[vertex]]
            vertex = components[vertex]
        return vertex

    tree = []
    for weight, u, v in sorted(edges):
        first, second = root(u), root(v)
        if first != second:
            components[second] = first
            tree.append((weight, u, v))
    if len(tree) != len(vertices) - 1:
        raise ValueError("A connected, nonempty graph is required.")
    return tree


def verify_matching_cover(qualifications, matching, inspectors, stations):
    """Check that the proposed matching and cover certify each other's optimality."""
    assert all(station in qualifications[inspector] for inspector, station in matching.items())
    assert len(set(matching.values())) == len(matching)
    assert all(i in inspectors or s in stations for i in qualifications for s in qualifications[i])
    assert len(matching) == len(inspectors) + len(stations)
    return len(matching)


def check_flow_and_find_cut(capacities, flow, source, sink):
    """Compare a proposed flow with all cuts; exhaustive search suits small examples."""
    vertices = {v for arc in capacities for v in arc}
    balance = dict.fromkeys(vertices, 0)
    assert flow.keys() <= capacities.keys()
    for (u, v), capacity in capacities.items():
        amount = flow.get((u, v), 0)
        assert 0 <= amount <= capacity
        balance[u] += amount
        balance[v] -= amount
    internal = sorted(vertices - {source, sink})
    assert all(balance[v] == 0 for v in internal)
    assert balance[source] == -balance[sink]
    best = inf
    for size in range(len(internal) + 1):
        for subset in combinations(internal, size):
            side = {source, *subset}
            capacity = sum(c for (u, v), c in capacities.items() if u in side and v not in side)
            best = min(best, capacity)
    assert balance[source] == best
    return best


def chain_scores(central_weight):
    """Solve the anchored four-vertex chain with outer weights 2 exactly."""
    k = Fraction(central_weight)
    if k <= 0:
        raise ValueError("The central weight must be positive.")
    b = k / (2 * (1 + k))
    c = 1 - b
    assert 2 * b + k * (b - c) == 0 and k * (c - b) + 2 * (c - 1) == 0
    energy = (2 * b**2 + k * (b - c)**2 + 2 * (c - 1)**2) / 2
    return b, c, energy


def extended_examples():
    # A truth-table audit, including the two threshold rules.
    disagreements = []
    extra_majority = []
    for s, d, h in product((False, True), repeat=3):
        original = (s and h) or (d and h)
        proposed = (s and h) or d
        majority = (s and d) or (s and h) or (d and h)
        assert original == (h and (s or d))
        assert not original or proposed
        if original != proposed:
            disagreements.append((s, d, h))
        if majority != original:
            extra_majority.append((s, d, h))
    assert disagreements == [(False, True, False), (True, True, False)]
    assert extra_majority == [(True, True, False)]

    # Enumerate valid execution orders for the five computed nodes.
    dependencies = (("u", "z"), ("z", "r"), ("r", "loss"), ("z", "m"))
    orders = [order for order in permutations(("u", "z", "r", "loss", "m"))
              if all(order.index(u) < order.index(v) for u, v in dependencies)]
    assert len(orders) == 3
    x, w, bias, target = 3, 2, -1, 4
    z = w * x + bias
    residual = z - target
    assert (residual**2 / 2, z**2, x * (residual + 2*z)) == (0.5, 25, 33)

    positive = dict(A=1, B=2, C=8, D=9)
    scores = categorical_split_scores(positive, dict.fromkeys(positive, 10))
    assert len(scores) == 7 and min(scores, key=scores.get) == ("A", "B")
    assert scores[("A", "B")] == Fraction(51, 200) and scores[("A",)] == Fraction(59, 150)
    assert merge_comparison_bound(5) == 8 and merge_comparison_bound(8) == 17
    for exponent in range(7):
        n = 2 ** exponent
        assert merge_comparison_bound(n) == n * exponent - n + 1

    edges = [(1, "A", "B"), (2, "A", "C"), (2, "B", "C"), (3, "B", "D"),
             (4, "C", "D"), (6, "A", "D")]
    tree = minimum_spanning_tree("ABCD", edges)
    assert sum(weight for weight, _, _ in tree) == 6

    qualifications = {"U": "JK", "V": "JK", "W": "K", "X": "LM"}
    matching = {"U": "J", "V": "K", "X": "L"}
    assert verify_matching_cover(qualifications, matching, {"X"}, {"J", "K"}) == 3
    trained = dict(qualifications, W="KL")
    augmented = dict(matching, W="L", X="M")
    assert verify_matching_cover(trained, augmented, set(trained), set()) == 4

    capacity = {("s", "a"): 4, ("s", "b"): 4, ("a", "c"): 3, ("a", "d"): 1,
                ("b", "c"): 1, ("b", "d"): 1, ("c", "t"): 3, ("d", "t"): 4}
    flow = {("s", "a"): 4, ("s", "b"): 1, ("a", "c"): 3, ("a", "d"): 1,
            ("b", "d"): 1, ("c", "t"): 3, ("d", "t"): 2}
    assert check_flow_and_find_cut(capacity, flow, "s", "t") == 5
    capacity["b", "d"] += 1
    for arc in (("s", "b"), ("b", "d"), ("d", "t")):
        flow[arc] += 1
    assert check_flow_and_find_cut(capacity, flow, "s", "t") == 6
    assert chain_scores(1) == (Fraction(1, 4), Fraction(3, 4), Fraction(1, 4))
    assert chain_scores(3) == (Fraction(3, 8), Fraction(5, 8), Fraction(3, 8))
    print("Classifier disagreement states:", disagreements)
    print("Computation graph:", len(orders), "valid orders; weight derivative = 33")
    print("Split AB vs CD: weighted Gini impurity =", scores[("A", "B")])
    print("Merge sort: worst-case comparisons for 8 records =", merge_comparison_bound(8))
    print("Minimum spanning tree:", tree)
    print("Assignments: 3 before training, 4 afterwards. Network flow: 5, then 6.")
    print("Graph interpolation (central weight 1):", chain_scores(1))


def main():
    states = list(product((False, True), repeat=4))
    accepted = sum(accept_record(*state) for state in states)
    false_acceptances = sum(
        ((r and i and d) or v) and not accept_record(r, i, d, v)
        for r, i, d, v in states
    )
    assert (accepted, false_acceptances) == (3, 6)
    print(f"Lesson 6 — {accepted}/16 states accepted. The faulty rule accepts {false_acceptances} extra states.")

    durations = {"A": 2, "B": 5, "C": 3, "D": 4, "E": 2, "F": 1}
    predecessors = {"A": [], "B": ["A"], "C": ["A"], "D": ["B", "C"],
                    "E": ["C"], "F": ["D", "E"]}
    schedule = earliest_schedule(durations, predecessors)
    assert schedule == {"A": (0, 2), "B": (2, 7), "C": (2, 5), "D": (7, 11),
                        "E": (5, 7), "F": (11, 12)}
    print("Lesson 7 —", ", ".join(f"{v}: {schedule[v][0]}–{schedule[v][1]}" for v in sorted(schedule)))

    # Record identifiers run from 1 to 120. Allocate flagged records to disjoint regions.
    a = set(range(1, 16)) | set(range(31, 40)) | {42, 43}
    b = set(range(16, 24)) | set(range(31, 37)) | set(range(40, 44))
    c = set(range(24, 31)) | set(range(37, 44))
    union_size, by_flag_count = count_flags(a, b, c)
    assert (len(a), len(b), len(c)) == (26, 18, 14)
    assert (len(a & b), len(a & c), len(b & c), len(a & b & c)) == (8, 5, 4, 2)
    assert (union_size, by_flag_count) == (43, {1: 30, 2: 11, 3: 2})
    print(f"Lesson 8 — {union_size}/120 records flagged. Records by number of flags: {by_flag_count}.")

    for n in range(9):
        enumerated = sum("11" not in "".join(x) for x in product("01", repeat=n))
        assert enumerated == count_schedules(n)
    print("Lesson 9 — Schedule counts for lengths 0–6:", [count_schedules(n) for n in range(7)])

    arcs = {"S": [("A", 4), ("B", 2)], "B": [("A", 1), ("C", 5), ("D", 8)],
            "A": [("C", 2), ("D", 7)], "C": [("D", 1), ("T", 6)],
            "D": [("T", 3)], "T": []}
    distance, route = shortest_route(arcs, "S", "T")
    assert (distance, route) == (9, ["S", "B", "A", "C", "D", "T"])
    print("Lesson 10 —", " → ".join(route), f"({distance} minutes)")


if __name__ == "__main__":
    main()
    extended_examples()
