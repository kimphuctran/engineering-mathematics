#!/usr/bin/env python3
"""From a loom vibration signal to a capacity-constrained, audited decision.

Use Python 3.9+ with its standard library. All data and model assumptions
are synthetic. Run from the repository root with
    python3 labs/en/13_hclm_decision_lab.py
"""

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import comb, cos, expm1, fsum, hypot, isclose, log, pi, prod, sin
from random import Random


@dataclass(frozen=True)
class Job:
    name: str
    prior: F
    sensitivity: F
    false_alarm: F
    loss: int
    minutes: int

    def flag_probability(self):
        return self.prior * self.sensitivity + (1 - self.prior) * self.false_alarm

    def posterior(self, flag):
        hit = self.sensitivity if flag else 1 - self.sensitivity
        flag_probability = self.flag_probability()
        evidence = flag_probability if flag else 1 - flag_probability
        return self.prior * hit / evidence


JOBS = (
    Job("A", F(1, 10), F(4, 5), F(1, 10), 17, 7),
    Job("B", F(1, 5), F(3, 4), F(1, 4), 14, 6),
    Job("C", F(1, 5), F(3, 4), F(1, 4), 14, 6),
)
FLAGS = tuple(product((False, True), repeat=len(JOBS)))


def vibration(amplitude, phase=0.0, samples=16):
    return [2 + 1.2 * cos(2 * pi * 2 * t / samples)
            + amplitude * cos(2 * pi * 4 * t / samples + phase)
            for t in range(samples)]


def amplitude_at(trace, k):
    n = len(trace)
    if not 0 < k < n / 2:
        raise ValueError("use an interior, positive Fourier bin")
    re = fsum(x * cos(2 * pi * k * t / n) for t, x in enumerate(trace))
    im = fsum(-x * sin(2 * pi * k * t / n) for t, x in enumerate(trace))
    return 2 * hypot(re, im) / n


def choose(flags, minutes=12):
    """Enumerate feasible subsets. First maximal subset in mask order wins ties."""
    gains = [job.loss * job.posterior(flag) - 1 for job, flag in zip(JOBS, flags)]
    best_mask, best_gain = 0, F(0)
    for mask in range(1, 1 << len(JOBS)):
        chosen = [i for i in range(len(JOBS)) if mask & (1 << i)]
        if sum(JOBS[i].minutes for i in chosen) <= minutes:
            gain = sum(gains[i] for i in chosen)
            if gain > best_gain:
                best_mask, best_gain = mask, gain
    return tuple(i for i in range(len(JOBS)) if best_mask & (1 << i)), best_gain


def focal_flag_probabilities(focal):
    """Condition the focal job on Y=1 and integrate over its companions' states."""
    return [job.sensitivity if i == focal else job.flag_probability()
            for i, job in enumerate(JOBS)]


def model_miss_probability(focal, policy):
    prob = focal_flag_probabilities(focal)
    return sum(prod(p if flag else 1 - p for p, flag in zip(prob, flags))
               for flags in FLAGS if focal not in policy[flags])


def audit(focal, size, seed, policy):
    """Each coin-drawn flag encodes one synthetic trace above or below threshold."""
    rng = Random(seed)
    probabilities = focal_flag_probabilities(focal)
    misses = 0
    for _ in range(size):
        flags = tuple(rng.random() < p for p in probabilities)
        misses += focal not in policy[flags]
    return misses


def binomial_upper(misses, size, alpha):
    """One-sided Clopper-Pearson upper bound by inversion for this small audit."""
    if not 0 <= misses <= size or size < 1 or not 0 < alpha < 1:
        raise ValueError("invalid binomial audit counts or error allowance")
    if misses == size:
        return 1.0
    if misses == 0:
        return -expm1(log(alpha) / size)
    left, right = 0.0, 1.0
    for _ in range(60):
        p = (left + right) / 2
        lower_tail = fsum(comb(size, j) * p**j * (1 - p)**(size - j)
                          for j in range(misses + 1))
        if lower_tail > alpha:
            left = p
        else:
            right = p
    return right


def main():
    amplitudes = (0.8, 0.9, 0.75)
    phases = (0.0, pi / 4, -pi / 3)
    measured = [amplitude_at(vibration(a, phase), 4)
                for a, phase in zip(amplitudes, phases)]
    assert all(isclose(a, m, abs_tol=1e-12) for a, m in zip(amplitudes, measured))
    aliased = [cos(2 * pi * 96 * t / 128) for t in range(16)]
    assert isclose(amplitude_at(aliased, 4), 1.0, abs_tol=1e-12)
    print("32 Hz amplitudes:", ", ".join(f"{a:.2f}" for a in measured))
    print("Information functional before/after null compression:",
          f"{log(2):.5f}, {0.5 * log(2):.5f} nats")
    flags = tuple(a >= 0.60 for a in measured)
    selection, gain = choose(flags)
    assert selection == (1, 2) and gain == 10
    print("Inspected:", ", ".join(JOBS[i].name for i in selection),
          "| net expected gain:", gain)
    policy = {flags: choose(flags)[0] for flags in FLAGS}
    assert all((0 in selected) == (flags[0] and not (flags[1] and flags[2]))
               for flags, selected in policy.items())
    print("Policy and protected risks at a 12-minute budget")
    model_risks = tuple(model_miss_probability(i, policy) for i in range(3))
    assert model_risks == (F(149, 500), F(1003, 8000), F(1003, 8000))
    release = True
    for name, focal, size, seed, limit in (
        ("standard", 0, 240, 2009, 0.36),
        ("fast", 1, 160, 2012, 0.15),
    ):
        misses = audit(focal, size, seed, policy)
        upper = binomial_upper(misses, size, 0.025)
        passed = upper <= limit
        release = release and passed
        print(f"{name}: model={float(model_risks[focal]):.6f}, "
              f"misses={misses}/{size}, upper={upper:.6f}, "
              f"limit={limit:.2f}, passes={passed}")
    print("Joint audit decision:", "eligible for review" if release else "withhold")
    print("13-minute sensitivity:")
    expanded = {flags: choose(flags, 13)[0] for flags in FLAGS}
    for i, job in enumerate(JOBS):
        risk = model_miss_probability(i, expanded)
        print(f"  {job.name}: miss probability={risk} ({float(risk):.6f})")


if __name__ == "__main__":
    main()
