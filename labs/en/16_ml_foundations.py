#!/usr/bin/env python3
"""Verify the synthetic two-channel calibration, gradient and independent-batch audit.

Run with Python 3.9+ from the repository root:
    python3 labs/en/16_ml_foundations.py
"""

from fractions import Fraction as F
from math import exp, fsum, isclose, log, tanh


def dot(a, b):
    return fsum(x * y for x, y in zip(a, b))


def reconstruct(measurement, *, penalty=0.0, cutoff=0.0):
    """Invert the two known orthogonal modes of the specified mixing matrix."""
    if penalty < 0 or cutoff < 0:
        raise ValueError("penalty and cutoff must be non-negative")
    common = (measurement[0] + measurement[1]) / 2
    contrast = (measurement[0] - measurement[1]) / 2
    modes = [
        value * s / (s * s + penalty) if s >= cutoff else 0.0
        for s, value in ((2.0, common), (0.5, contrast))
    ]
    return (modes[0] + modes[1], modes[0] - modes[1])


def network(weights, readout, x, target, hidden_bias=(0.0, 0.0), output_bias=(0.0, 0.0)):
    """Forward evaluation and gradients of a single softmax cross-entropy."""
    hidden = [tanh(dot(row, x) + b) for row, b in zip(weights, hidden_bias)]
    logits = [dot(row, hidden) + c for row, c in zip(readout, output_bias)]
    largest = max(logits)
    exponentials = [exp(z - largest) for z in logits]
    total = fsum(exponentials)
    probabilities = [a / total for a in exponentials]
    loss = largest - logits[target] + log(total)
    delta = [p - int(k == target) for k, p in enumerate(probabilities)]
    grad_readout = [[d * h for h in hidden] for d in delta]
    grad_hidden = [dot(column, delta) * (1 - h * h)
                   for column, h in zip(zip(*readout), hidden)]
    grad_weights = [[g * t for t in x] for g in grad_hidden]
    return loss, probabilities, grad_weights, grad_readout, grad_hidden, delta


def shifted(weights, direction, step):
    return [[w + step * d for w, d in zip(row, dr)]
            for row, dr in zip(weights, direction)]


def squared_score(p, k, n):
    return (k * (1 - p) ** 2 + (n - k) * p ** 2) / n


def action_cost(k, n, act):
    return 2 * (n - k) if act else k


def main():
    measurement = (3.0, 1.0)
    print("34. Estimated source deviations for the same instrument reading")
    for name, estimate, reference in (
            ("least squares", reconstruct(measurement), (3.0, -1.0)),
            ("truncated SVD", reconstruct(measurement, cutoff=1.0), (1.0, 1.0)),
            ("ridge", reconstruct(measurement, penalty=1.0), (1.2, 0.4))):
        assert all(isclose(a, b) for a, b in zip(estimate, reference))
        fitted = [dot(row, estimate) for row in ((1.25, 0.75), (0.75, 1.25))]
        sse = fsum((y - yhat) ** 2 for y, yhat in zip(measurement, fitted))
        print(f"  {name:15} ({estimate[0]:.3f}, {estimate[1]:.3f}), SSE {sse:.3f}")

    x = (1.0, -1.0)
    w = ((log(3) / 4, -log(3) / 4), (0.0, 0.0))
    v = ((0.0, 0.0), (2 * log(3), 1.0))
    direction = ((1.0, 0.0), (0.0, -1.0))
    loss, probabilities, grad_w, grad_v, grad_b, grad_c = network(w, v, x, 1)
    assert isclose(probabilities[1], 0.75) and isclose(loss, log(4 / 3))
    assert isclose(grad_v[1][0], -1 / 8)
    exact = fsum(dot(row, dr) for row, dr in zip(grad_w, direction))
    assert isclose(exact, -3 * log(3) / 8 - 1 / 4)
    print(f"35. Loss {loss:.8f}, probabilities {probabilities}, analytic slope {exact:.8f}")
    for step in (1e-2, 1e-4, 1e-6):
        right = network(shifted(w, direction, step), v, x, 1)[0]
        left = network(shifted(w, direction, -step), v, x, 1)[0]
        fd = (right - left) / (2 * step)
        print(f"  step {step:g}, symmetric difference {fd:.8f}")
        assert abs(fd - exact) < step * step + 1e-8

    # All gradients refer to the same point, before any parameter changes.
    rate = 0.1
    w1 = shifted(w, grad_w, -rate)
    v1 = shifted(v, grad_v, -rate)
    b1 = [-rate * g for g in grad_b]
    c1 = [-rate * g for g in grad_c]
    new_loss, new_probabilities, *_ = network(w1, v1, x, 1, b1, c1)
    assert new_loss < loss and new_probabilities[1] > probabilities[1]
    print(f"  One descent step: W={w1}, V={v1}, b={b1}, c={c1}")
    print(f"  New probability {new_probabilities[1]:.8f}, loss {new_loss:.8f}")

    # Each tuple is one cell (setting, frozen score, events, independent batches).
    cells = (("dry", F(1, 4), 4, 20), ("dry", F(3, 4), 12, 20),
             ("humid", F(1, 4), 6, 20), ("humid", F(3, 4), 18, 20))
    threshold = F(2, 3)
    total_n = sum(n for _, _, _, n in cells)
    pooled_score = sum(n * squared_score(p, k, n) for _, p, k, n in cells) / total_n
    fitted_score = sum(n * squared_score(F(k, n), k, n) for _, _, k, n in cells) / total_n
    pooled_cost = sum(action_cost(k, n, p >= threshold) for _, p, k, n in cells)
    group_cost = sum(action_cost(k, n, F(k, n) >= threshold) for _, _, k, n in cells)
    assert (pooled_score, fitted_score) == (F(3, 16), F(7, 40))
    assert (pooled_cost, group_cost) == (30, 26)
    print(f"36. Brier scores {pooled_score} (frozen), {fitted_score} (refit on audit)")
    print(f"  Costs on 80 batches {pooled_cost} (frozen), {group_cost} (refit on audit)")
    for setting, p, k, n in cells:
        if p >= threshold:
            print(f"  {setting}: posterior mean for the high score = {F(k + 1, n + 2)}")
    dry_weight = F(4, 5)
    high_risk = dry_weight * F(12, 20) + (1 - dry_weight) * F(18, 20)
    cost_per_batch = dry_weight * F(20, 40) + (1 - dry_weight) * F(10, 40)
    assert high_risk == F(33, 50) and cost_per_batch == F(9, 20)
    print(f"  After mix shift: high-score event rate {high_risk}, frozen cost {cost_per_batch}")


if __name__ == "__main__":
    main()
