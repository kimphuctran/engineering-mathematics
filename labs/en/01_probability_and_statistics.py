#!/usr/bin/env python3
"""Numerical examples for Lessons 1–5. Uses only the Python 3 standard library."""

from math import ceil, comb, exp, fsum, inf, isclose, isfinite, log, log1p, sqrt
from statistics import NormalDist, mean, stdev


def check_probability(value):
    if not 0 <= value <= 1:
        raise ValueError("Probability must be in [0, 1].")


def posterior_alarm(prior, sensitivity, false_positive):
    """Return the probability of a defect given an alarm."""
    for value in (prior, sensitivity, false_positive):
        check_probability(value)
    true_alarm = prior * sensitivity
    alarm = true_alarm + (1 - prior) * false_positive
    if alarm == 0:
        raise ValueError("The conditioning event has zero probability.")
    return true_alarm / alarm


def binomial_range(n, p, low, high):
    """Sum the binomial probabilities from low to high for the small samples in the lessons."""
    check_probability(p)
    if not all(isinstance(k, int) for k in (n, low, high)) or not 0 <= low <= high <= n:
        raise ValueError("Use integers with 0 <= low <= high <= n.")
    return fsum(comb(n, k) * p**k * (1 - p)**(n - k) for k in range(low, high + 1))


def paired_flags(p_left, p_right, p_both):
    """Return the mean of the sum, covariance and variance of the sum for two indicators."""
    for value in (p_left, p_right, p_both):
        check_probability(value)
    if not max(0, p_left + p_right - 1) <= p_both <= min(p_left, p_right):
        raise ValueError("The joint probability is incompatible with the marginal probabilities.")
    covariance = p_both - p_left * p_right
    variance = p_left * (1 - p_left) + p_right * (1 - p_right) + 2 * covariance
    return p_left + p_right, covariance, variance


def mean_interval(sample, t_critical):
    """Two-sided mean interval given a Student critical value with n-1 degrees of freedom."""
    if len(sample) < 2 or t_critical <= 0:
        raise ValueError("At least two observations and a positive critical value are required.")
    center = mean(sample)
    half_width = t_critical * stdev(sample) / sqrt(len(sample))
    return center - half_width, center + half_width


def wilson_interval(successes, n, level=0.95):
    """Two-sided Wilson interval for a success probability."""
    if not isinstance(n, int) or not isinstance(successes, int) or not 0 <= successes <= n or n < 1:
        raise ValueError("Use a positive integer n and an integer number of successes between 0 and n.")
    if not 0 < level < 1:
        raise ValueError("The confidence level must lie strictly between 0 and 1.")
    z = NormalDist().inv_cdf((1 + level) / 2)
    p = successes / n
    divisor = 1 + z**2 / n
    center = (p + z**2 / (2 * n)) / divisor
    half_width = z * sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / divisor
    return center - half_width, center + half_width


def fit_line(x, y):
    """Return the intercept, slope, residual sum of squares and slope standard error."""
    if len(x) != len(y) or len(x) < 3:
        raise ValueError("At least three paired observations are required.")
    x_bar, y_bar = mean(x), mean(y)
    sxx = fsum((xi - x_bar)**2 for xi in x)
    if sxx == 0:
        raise ValueError("At least two distinct x values are required.")
    sxy = fsum((xi - x_bar) * (yi - y_bar) for xi, yi in zip(x, y))
    slope = sxy / sxx
    intercept = y_bar - slope * x_bar
    sse = fsum((yi - intercept - slope * xi)**2 for xi, yi in zip(x, y))
    return intercept, slope, sse, sqrt(sse / ((len(x) - 2) * sxx))


def prior_shift_posterior(source_score, source_prior, target_prior):
    """Transport a calibrated score when class-conditional score distributions are stable."""
    check_probability(source_score)
    if not 0 < source_prior < 1 or not 0 < target_prior < 1:
        raise ValueError("Both populations must contain both classes.")
    positive = source_score * target_prior / source_prior
    negative = (1 - source_score) * (1 - target_prior) / (1 - source_prior)
    return positive / (positive + negative)


def bernoulli_log_loss(labels, probabilities):
    """Mean negative Bernoulli log likelihood in nats, with the exact endpoint limits."""
    if len(labels) != len(probabilities) or not labels:
        raise ValueError("Supply the same nonzero number of labels and forecasts.")
    losses = []
    for label, probability in zip(labels, probabilities):
        if label not in (0, 1):
            raise ValueError("Use binary labels.")
        check_probability(probability)
        if label == 1:
            losses.append(-log(probability) if probability > 0 else inf)
        else:
            losses.append(-log1p(-probability) if probability < 1 else inf)
    return fsum(losses) / len(losses)


def mixture_variance(weights, means, variances):
    """Return the mixture mean and its within- and between-regime variance components."""
    if not weights or not len(weights) == len(means) == len(variances):
        raise ValueError("Supply one weight, mean and variance per regime.")
    for weight in weights:
        check_probability(weight)
    if not isclose(fsum(weights), 1.0, rel_tol=0.0, abs_tol=1e-12):
        raise ValueError("Regime weights must sum to one.")
    if any(v < 0 or not isfinite(v) for v in variances) or not all(isfinite(m) for m in means):
        raise ValueError("Means must be finite and variances finite and nonnegative.")
    center = fsum(w * m for w, m in zip(weights, means))
    within = fsum(w * v for w, v in zip(weights, variances))
    between = fsum(w * (m - center)**2 for w, m in zip(weights, means))
    return center, within, between


def calibration_group(failures, n, forecast):
    """Observed rate, Wilson interval and observed Brier score in a fixed score group."""
    check_probability(forecast)
    interval = wilson_interval(failures, n)
    observed = failures / n
    brier = observed * (1 - forecast)**2 + (1 - observed) * forecast**2
    return observed, interval, brier


def line_intervals(x, y, target, t_critical):
    """Two-sided intervals for the mean and for one independent new observation."""
    if t_critical <= 0 or not isfinite(t_critical):
        raise ValueError("The Student critical value must be finite and positive.")
    intercept, slope, sse, _ = fit_line(x, y)
    center = intercept + slope * target
    x_mean = mean(x)
    sxx = fsum((xi - x_mean)**2 for xi in x)
    leverage = 1 / len(x) + (target - x_mean)**2 / sxx
    noise_variance = sse / (len(x) - 2)
    mean_width = t_critical * sqrt(noise_variance * leverage)
    prediction_width = t_critical * sqrt(noise_variance * (1 + leverage))
    return (center - mean_width, center + mean_width), (center - prediction_width, center + prediction_width)


def extended_examples():
    """Calculate the second worked case and learning-model checks in each lesson."""
    transported = prior_shift_posterior(0.8, 0.5, 0.02)
    print("Deployment defect probability, diversion loss, release loss:",
          *(round(v, 5) for v in (transported, 3 * (1 - transported), 50 * transported)))
    print("No defects among 5 of 40 valves, finite lot / independent:",
          round(comb(32, 5) / comb(40, 5), 6), round(0.8**5, 6))
    labels = [1] * 3 + [0] * 9
    losses = [bernoulli_log_loss(labels, [q] * len(labels)) for q in (0.1, 0.25, 0.5)]
    print("Cross-entropy at forecasts 0.10, 0.25, 0.50:", *(round(v, 5) for v in losses))
    center, within, between = mixture_variance([0.75, 0.25], [20, 24], [1, 9])
    print("Regime mean, variance of a four-reading mean (shared regime / fresh regimes):",
          center, within / 4 + between, (within + between) / 4)
    for k, n in [(12, 40), (56, 200)]:
        rate, (lower, upper), brier = calibration_group(k, n, 0.2)
        print(f"Calibration audit ({k}/{n}): rate, interval, gap interval, Brier score:",
              *(round(v, 5) for v in (rate, lower, upper, lower - 0.2, upper - 0.2, brier)))
    x_train, y_train = [1, 2, 3, 4, 5], [4, 5, 7, 8, 11]
    mean_ci, prediction_ci = line_intervals(x_train, y_train, 4, 3.182446)
    intercept, slope, sse, _ = fit_line(x_train, y_train)
    held_out = [(2, 6), (4, 9)]
    test_mse = mean((y - intercept - slope * x)**2 for x, y in held_out)
    print("4 V mean interval / prediction interval:",
          tuple(round(v, 4) for v in mean_ci), tuple(round(v, 4) for v in prediction_ci))
    print("Training MSE / test MSE:", round(sse / len(x_train), 4), round(test_mse, 4))
    assert isclose(transported, 120/1590) and isclose(3 * (1-transported) + 1, 50 * transported)
    assert losses[1] < min(losses[0], losses[2]) and isclose(losses[1], 0.5623351446)
    assert isclose(within / 4 + between, 3.75) and isclose((within + between) / 4, 1.5)
    assert isclose(calibration_group(12, 40, 0.2)[2], 0.22)
    assert mean_ci[0] > prediction_ci[0] and mean_ci[1] < prediction_ci[1]
    assert isclose(test_mse, 0.29)


def main():
    positive = posterior_alarm(0.01, 0.95, 0.03)
    print("Lesson 1 | P(defect | alarm) =", round(positive, 6))
    print("Two conditionally independent alarms:", round(posterior_alarm(0.01, 0.95**2, 0.03**2), 6))
    accept = binomial_range(10, 0.02, 0, 1)
    print("Lesson 2 | P(X <= 1), binomial / Poisson:", round(accept, 6), round(1.2 * exp(-0.2), 6))
    expected, cov, var = paired_flags(0.05, 0.07, 0.02)
    print("Lesson 3 | E(X+Y), Cov(X,Y), Var(X+Y):", round(expected, 6), round(cov, 6), round(var, 6))
    print("Approximate P(sample mean > 501):", round(1 - NormalDist().cdf(2), 6))
    student = mean_interval([50.1, 49.9, 50.0, 50.2, 49.8], 2.776445)
    wilson = wilson_interval(2, 20)
    print("Lesson 4 | Student and Wilson intervals:", tuple(round(v, 4) for v in student),
          tuple(round(v, 4) for v in wilson))
    print("Sample size for sigma=1.2 and margin of error 0.3:", ceil((NormalDist().inv_cdf(0.975)*1.2/0.3)**2))
    pvalue = binomial_range(20, 0.05, 4, 20)
    print("Lesson 5 | p-value, P0(X>=3), power at p=0.2:", round(pvalue, 6),
          round(binomial_range(20, 0.05, 3, 20), 6), round(binomial_range(20, 0.2, 4, 20), 6))
    intercept, slope, sse, se = fit_line([1, 2, 3, 4, 5], [4, 5, 7, 8, 11])
    print("Intercept, slope, SSE, slope SE:", round(intercept, 3), round(slope, 3),
          round(sse, 3), round(se, 4))
    print("95% slope interval:", round(slope-3.182446*se, 4), round(slope+3.182446*se, 4))
    assert isclose(positive, 95/392) and isclose(accept, 0.98**10 + 0.2*0.98**9)
    assert isclose(var, 0.1456) and isclose(cov, 0.0165)
    assert isclose(sum(student)/2, 50) and 0 < wilson[0] < 0.1 < wilson[1] < 1
    assert 0.015 < pvalue < 0.017 and isclose(sse, 1.1) and isclose(slope, 1.7)
    extended_examples()


if __name__ == "__main__":
    main()
