"""Optimisation for learning on small, fully specified calibration data. Python 3.8+."""

from itertools import combinations, product
from math import exp, fsum, hypot, isclose, isfinite, log, log1p
from random import Random
from statistics import mean, pvariance


# x is a dimensionless setting; y is a displacement in micrometres.
CALIBRATION = ((-1.0, 1.0), (0.0, 2.0), (1.0, 4.0))
# Independent illustrative classification example: label 1 denotes a defect.
DEFECTS = ((-1.0, 0), (0.0, 0), (1.0, 1), (2.0, 1))


def square_statistics(data, theta):
    """Mean half-squared loss, its gradient, and Hessian for an affine predictor."""
    if not data:
        raise ValueError("Supply at least one observation.")
    n = len(data)
    a, w = theta
    errors = [a + w * x - y for x, y in data]
    loss = fsum(r * r for r in errors) / (2 * n)
    gradient = (fsum(errors) / n, fsum(x * r for (x, _), r in zip(data, errors)) / n)
    h01 = fsum(x for x, _ in data) / n
    h11 = fsum(x * x for x, _ in data) / n
    return loss, gradient, ((1.0, h01), (h01, h11))


def ridge_fit(data, penalty):
    """Centred one-feature ridge, with an unpenalised intercept."""
    if not data or not isfinite(penalty) or penalty < 0:
        raise ValueError("Supply data and a finite non-negative penalty.")
    mx, my = mean(x for x, _ in data), mean(y for _, y in data)
    cov = mean((x - mx) * (y - my) for x, y in data)
    variance = mean((x - mx) ** 2 for x, _ in data)
    if variance + penalty == 0:
        raise ValueError("Without penalty, constant x does not identify a unique slope.")
    w = cov / (variance + penalty)
    return my - w * mx, w


def sigmoid(z):
    """Stable logistic probability, including very large positive/negative logits."""
    if z >= 0:
        return 1 / (1 + exp(-z))
    ez = exp(z)
    return ez / (1 + ez)


def logistic_statistics(data, theta):
    """Mean binary cross-entropy, gradient, and Hessian for (intercept, slope)."""
    if not data:
        raise ValueError("Supply at least one labelled observation.")
    a, w = theta
    loss = g0 = g1 = h00 = h01 = h11 = 0.0
    for x, y in data:
        if y not in (0, 1):
            raise ValueError("A binary label must be zero or one.")
        z = a + w * x
        p = sigmoid(z)
        # Express loss as softplus of the signed wrong-class logit.
        t = -z if y == 1 else z
        loss += max(0.0, t) + log1p(exp(-abs(t)))
        error = p - y
        weight = p * (1 - p)
        g0 += error
        g1 += error * x
        h00 += weight
        h01 += weight * x
        h11 += weight * x * x
    n = len(data)
    return loss / n, (g0 / n, g1 / n), ((h00 / n, h01 / n), (h01 / n, h11 / n))


def newton_step_2d(theta, gradient, hessian):
    """Solve the small positive-definite Newton system used in the logistic case."""
    h00, h01 = hessian[0]
    h10, h11 = hessian[1]
    det = h00 * h11 - h01 * h10
    if not isclose(h01, h10) or h00 <= 0 or det <= 0:
        raise ValueError("The example needs a symmetric positive-definite Hessian.")
    g0, g1 = gradient
    da = (h11 * g0 - h01 * g1) / det
    dw = (h00 * g1 - h10 * g0) / det
    return theta[0] - da, theta[1] - dw


def mini_batch_trace(data, theta, steps, batch_size, step_size, seed=7):
    """Uniform independent draws with replacement, including the initial point."""
    if not data or steps < 0 or batch_size < 1 or step_size <= 0:
        raise ValueError("Check data, iterations, batch size and positive step size.")
    rng = Random(seed)
    trace = [theta]
    for _ in range(steps):
        batch = [rng.choice(data) for _ in range(batch_size)]
        _, (ga, gw), _ = square_statistics(batch, theta)
        theta = theta[0] - step_size * ga, theta[1] - step_size * gw
        trace.append(theta)
    return trace


def soft_threshold(value, threshold):
    """One-dimensional proximal operator of threshold times absolute value."""
    if threshold < 0:
        raise ValueError("Threshold must be non-negative.")
    return max(0.0, value - threshold) + min(0.0, value + threshold)


def proximal_step(data, theta, penalty, step_size):
    """Least squares plus an L1 penalty on slope only."""
    if penalty < 0 or step_size <= 0:
        raise ValueError("Use a non-negative penalty and a positive step size.")
    _, (ga, gw), _ = square_statistics(data, theta)
    trial = theta[1] - step_size * gw
    return theta[0] - step_size * ga, soft_threshold(trial, step_size * penalty)


def gradient_check(loss_and_derivatives, theta, direction, epsilon):
    """Compare a central difference with the analytic directional derivative."""
    if epsilon <= 0:
        raise ValueError("The finite-difference increment must be positive.")
    plus = tuple(v + epsilon * d for v, d in zip(theta, direction))
    minus = tuple(v - epsilon * d for v, d in zip(theta, direction))
    finite_difference = (loss_and_derivatives(plus)[0] - loss_and_derivatives(minus)[0]) / (2 * epsilon)
    analytic = sum(d * g for d, g in zip(direction, loss_and_derivatives(theta)[1]))
    return finite_difference, analytic


def main():
    least_squares = ridge_fit(CALIBRATION, 0.0)
    ridge = ridge_fit(CALIBRATION, 1 / 3)
    ls_loss, ls_gradient, hessian = square_statistics(CALIBRATION, least_squares)
    ridge_loss = square_statistics(CALIBRATION, ridge)[0]
    assert isclose(ls_loss, 1 / 36) and hypot(*ls_gradient) < 1e-12
    assert isclose(ridge[1], 1.0) and isclose(ridge_loss, 1 / 9)
    print(f"Least squares: a={least_squares[0]:.6f}, w={least_squares[1]:.6f}, loss={ls_loss:.6f}")
    print(f"Ridge: a={ridge[0]:.6f}, w={ridge[1]:.6f}, penalised objective={ridge_loss + ridge[1] ** 2 / 6:.6f}")
    scaled = tuple((1000 * x, y) for x, y in CALIBRATION)
    scaled_h = square_statistics(scaled, (0.0, 0.0))[2]
    print(f"Hessian condition numbers: {1 / hessian[1][1]:.2f}, {scaled_h[1][1]:.2f}")

    initial = (0.0, 0.0)
    loss, grad, hess = logistic_statistics(DEFECTS, initial)
    full_gradient_step = initial[0] - grad[0], initial[1] - grad[1]
    newton = newton_step_2d(initial, grad, hess)
    assert isclose(loss, log(2)) and grad == (0.0, -0.5)
    assert isclose(newton[0], -0.8) and isclose(newton[1], 1.6)
    for name, theta in [("initial", initial), ("gradient", full_gradient_step), ("Newton", newton)]:
        print(f"Logistic {name}: theta={theta}, mean cross-entropy={logistic_statistics(DEFECTS, theta)[0]:.6f}")
    for z, y, expected in [(1000, 0, 1000), (-1000, 1, 1000), (1000, 1, 0)]:
        actual = logistic_statistics([(0, y)], (z, 0))[0]
        assert isfinite(actual) and isclose(actual, expected, abs_tol=1e-12)

    single_slopes = [square_statistics([row], initial)[1][1] for row in CALIBRATION]
    with_replacement = [mean(pair) for pair in product(single_slopes, repeat=2)]
    without_replacement = [mean(pair) for pair in combinations(single_slopes, 2)]
    assert isclose(pvariance(single_slopes), 14 / 3)
    assert isclose(pvariance(with_replacement), 7 / 3)
    assert isclose(pvariance(without_replacement), 7 / 6)
    print("Slope-gradient variances (one, two with replacement, two without):",
          *(round(pvariance(s), 6) for s in (single_slopes, with_replacement, without_replacement)))
    final = mini_batch_trace(CALIBRATION, initial, 100, 2, 0.05)[-1]
    print(f"Seeded mini-batch example: a={final[0]:.4f}, w={final[1]:.4f}, full loss={square_statistics(CALIBRATION, final)[0]:.6f}")

    theta = mean(y for _, y in CALIBRATION), 0.0
    w_path = []
    for _ in range(3):
        w_path.append(theta[1])
        theta = proximal_step(CALIBRATION, theta, 0.5, 1.0)
    assert all(isclose(v, target) for v, target in zip(w_path, (0.0, 0.5, 2 / 3)))
    lasso = (7 / 3, 0.75)
    new = proximal_step(CALIBRATION, lasso, 0.5, 1.0)
    assert hypot(lasso[0] - new[0], lasso[1] - new[1]) < 1e-12
    print("L1 slopes at iterations 0, 1 and 2:", ", ".join(f"{w:.6f}" for w in w_path))

    fun = lambda p: logistic_statistics(DEFECTS, p)
    numeric, analytic = gradient_check(fun, (0.2, -0.4), (0.6, -0.8), 1e-5)
    assert isclose(numeric, analytic, rel_tol=1e-8, abs_tol=1e-9)
    print(f"Directional derivative: finite difference={numeric:.8f}, analytic={analytic:.8f}")
    holdout = (2.0, 4.0)
    for name, (a, w) in [("least squares", least_squares), ("ridge", ridge)]:
        error = a + w * holdout[0] - holdout[1]
        print(f"Illustrative later point, {name}: squared error={error ** 2:.6f}")


if __name__ == "__main__":
    main()
