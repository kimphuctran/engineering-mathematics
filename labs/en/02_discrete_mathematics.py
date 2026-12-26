"""Practical exercises for Lessons 6–10. Run with Python 3.9 or later."""

from collections import Counter
from heapq import heappop, heappush
from itertools import product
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
