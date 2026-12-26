"""Choose batches for inspection to minimise expected loss. All data are hypothetical."""

from fractions import Fraction as F
from itertools import combinations


# Batch, prior defect probability, sensitivity, specificity, positive result?,
# loss if a defect escapes detection, minutes, reagent vials.
BATCHES = [
    ("A", F(1, 10), F(9, 10), F(9, 10), True, 22, 4, 0),
    ("B", F(1, 5), F(4, 5), F(4, 5), True, 18, 3, 1),
    ("C", F(1, 10), F(4, 5), F(4, 5), True, 26, 3, 0),
    ("D", F(2, 5), F(3, 4), F(3, 4), False, 22, 2, 1),
]


def posterior_defect_probability(prior, sensitivity, specificity, positive):
    """Return the probability of a defect given the screening result."""
    if_defective = sensitivity if positive else 1 - sensitivity
    if_sound = 1 - specificity if positive else specificity
    signal_probability = prior * if_defective + (1 - prior) * if_sound
    if not signal_probability:
        raise ValueError("The observed result has zero probability under this model.")
    return prior * if_defective / signal_probability


def inspection_options(prior_c):
    """Return (name, minutes, vials, expected value) for each batch."""
    options = []
    for name, prior, sensitivity, specificity, positive, loss, minutes, vials in BATCHES:
        posterior = posterior_defect_probability(
            prior_c if name == "C" else prior, sensitivity, specificity, positive
        )
        options.append((name, minutes, vials, posterior * loss))
    return options


def enumerate_plans(options, time_budget, vial_budget):
    """Calculate the value of every feasible subset, including the empty one."""
    plans = {}
    for size in range(len(options) + 1):
        for subset in combinations(options, size):
            if sum(item[1] for item in subset) <= time_budget and sum(item[2] for item in subset) <= vial_budget:
                plans[tuple(item[0] for item in subset)] = sum((item[3] for item in subset), F(0))
    return plans


def optimal_value(options, time_budget, vial_budget):
    """Solve the two-resource 0–1 selection problem using dynamic programming."""
    table = [[F(0)] * (vial_budget + 1) for _ in range(time_budget + 1)]
    for _, minutes, vials, value in options:
        for t in range(time_budget, minutes - 1, -1):
            for r in range(vial_budget, vials - 1, -1):
                table[t][r] = max(table[t][r], value + table[t - minutes][r - vials])
    return table[time_budget][vial_budget]


def main():
    for prior_c in (F(1, 10), F(3, 43), F(1, 20)):
        options = inspection_options(prior_c)
        for t in range(13):
            for r in range(3):
                assert max(enumerate_plans(options, t, r).values()) == optimal_value(options, t, r)
        plans = enumerate_plans(options, 6, 1)
        best = max(plans.values())
        selected = ["+".join(names) for names, value in plans.items() if value == best]
        if prior_c == F(1, 10):
            assert len(plans) == 8
            assert [batch[3] for batch in options] == [11, 9, 8, 4]
            assert best == 17 and selected == ["B+C"]
            for names, value in plans.items():
                print(f"{'+'.join(names) or '∅'}: {value}")
        elif prior_c == F(3, 43):
            assert set(selected) == {"A+D", "B+C"}
        else:
            assert selected == ["A+D"]
        print(f"p_C = {prior_c}: {', '.join(selected)}, expected loss avoided = {best}")


if __name__ == "__main__":
    main()
