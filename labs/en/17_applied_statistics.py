"""Reproduce the original paired winding trial and inspection examples in Chapter 17.

Run with Python 3, using only the standard library. All observations are synthetic.
"""
from fractions import Fraction
from itertools import product
from math import comb, sqrt
from statistics import mean, stdev


# (batch, first setting in the randomised pair, baseline seconds, candidate seconds)
BATCHES = (
    ("01", "B", 29, 24),
    ("02", "C", 41, 38),
    ("03", "C", 34, 30),
    ("04", "B", 26, 27),
    ("05", "C", 38, 36),
    ("06", "B", 32, 26),
    ("07", "B", 35, 35),
    ("08", "C", 43, 38),
)


def rejection_probability(lot_size, affected, draws, permitted):
    """Probability of rejecting a lot in a simple random sample without replacement."""
    possible = range(max(0, draws - (lot_size - affected)), min(affected, draws) + 1)
    rejected = sum(
        comb(affected, count) * comb(lot_size - affected, draws - count)
        for count in possible
        if count > permitted
    )
    return Fraction(rejected, comb(lot_size, draws))


def randomisation_test(differences):
    """Inclusive two-sided tail for a mean difference under the sharp null."""
    target = abs(sum(differences))
    extreme = 0
    for signs in product((-1, 1), repeat=len(differences)):
        signed_sum = sum(s * d for s, d in zip(signs, differences))
        extreme += abs(signed_sum) >= target
    return extreme, 2 ** len(differences)


def binomial_tail(n, cutoff, p):
    return sum(comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(cutoff, n + 1))


def replication_plan(target_power=Fraction(4, 5)):
    p0, p1, alpha = Fraction(1, 2), Fraction(3, 4), Fraction(1, 20)
    for n in range(1, 101):
        # A cutoff of n+1 makes rejection impossible for a very small study.
        cutoff = next(k for k in range(n + 2) if binomial_tail(n, k, p0) <= alpha)
        power = binomial_tail(n, cutoff, p1)
        if power >= target_power:
            return n, cutoff, binomial_tail(n, cutoff, p0), power
    raise ValueError("No adequate sample size found in the search range")


def main():
    differences = [baseline - candidate for _, _, baseline, candidate in BATCHES]
    n = len(differences)
    centre, sd = mean(differences), stdev(differences)
    # P(T_7 <= t975) = .975. This quantile is for this fixed eight-batch example.
    t975 = 2.3646242515927844
    se = sd / sqrt(n)
    mean_half_width = t975 * se
    prediction_half_width = t975 * sd * sqrt(1 + 1 / n)
    print("Paired seconds (B - C):", differences)
    print(f"Mean {centre:.6f}; sample SD {sd:.6f}; SE {se:.6f}")
    print("95% t interval for mean: "
          f"[{centre - mean_half_width:.6f}, {centre + mean_half_width:.6f}] s")
    print("95% t prediction for one new pair: "
          f"[{centre - prediction_half_width:.6f}, {centre + prediction_half_width:.6f}] s")
    extreme, total = randomisation_test(differences)
    print(f"Two-sided exact randomisation: {extreme}/{total} = {extreme/total:.6f}")
    assert (extreme, total) == (8, 256)
    print("Affected in lot | reject | accept")
    for affected in (0, 2, 6, 10, 40):
        reject = rejection_probability(40, affected, 8, 1)
        print(f"{affected:15} | {float(reject):.6f} | {float(1-reject):.6f}")
    low = rejection_probability(40, 2, 8, 1)
    high = rejection_probability(40, 10, 8, 1)
    assert low == Fraction(8 * 7, 40 * 39)
    prior = Fraction(1, 5)
    alarm = prior * high + (1 - prior) * low
    posterior = prior * high / alarm
    passed_posterior = prior * (1 - high) / (1 - alarm)
    print(f"P(reject)={float(alarm):.6f}; P(high|reject)={float(posterior):.6f}; "
          f"P(high|accept)={float(passed_posterior):.6f}")
    lower_prior = Fraction(1, 20)
    posterior_lower = lower_prior * high / (lower_prior * high + (1 - lower_prior) * low)
    print(f"P(high|reject) at prevalence 0.05: {float(posterior_lower):.6f}")
    n_plan, cutoff, size, power = replication_plan()
    print(f"Prospective replication: n={n_plan}, cutoff={cutoff}, "
          f"size={float(size):.6f}, power={float(power):.6f}")
    print(f"Eight-pair plan at cutoff 7: size={float(binomial_tail(8, 7, Fraction(1, 2))):.6f}, "
          f"power={float(binomial_tail(8, 7, Fraction(3, 4))):.6f}")


if __name__ == "__main__":
    main()
