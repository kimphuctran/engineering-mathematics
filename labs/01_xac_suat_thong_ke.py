#!/usr/bin/env python3
"""Ví dụ số cho Bài 1–5. Chạy bằng Python 3, chỉ dùng thư viện chuẩn."""

from math import ceil, comb, exp, fsum, isclose, sqrt
from statistics import NormalDist, mean, stdev


def check_probability(value):
    if not 0 <= value <= 1:
        raise ValueError("Xác suất phải thuộc [0, 1].")


def posterior_alarm(prior, sensitivity, false_positive):
    """Xác suất có lỗi khi quan sát báo động."""
    for value in (prior, sensitivity, false_positive):
        check_probability(value)
    true_alarm = prior * sensitivity
    alarm = true_alarm + (1 - prior) * false_positive
    if alarm == 0:
        raise ValueError("Biến cố điều kiện có xác suất bằng 0.")
    return true_alarm / alarm


def binomial_range(n, p, low, high):
    """Tổng xác suất từ low đến high, cho cỡ mẫu nhỏ trong bài giảng."""
    check_probability(p)
    if not all(isinstance(k, int) for k in (n, low, high)) or not 0 <= low <= high <= n:
        raise ValueError("Cần các cận nguyên có thứ tự 0 <= low <= high <= n.")
    return fsum(comb(n, k) * p**k * (1 - p)**(n - k) for k in range(low, high + 1))


def paired_flags(p_left, p_right, p_both):
    """Kỳ vọng tổng, hiệp phương sai và phương sai tổng của hai chỉ báo."""
    for value in (p_left, p_right, p_both):
        check_probability(value)
    if not max(0, p_left + p_right - 1) <= p_both <= min(p_left, p_right):
        raise ValueError("Xác suất đồng thời không tương thích với xác suất biên.")
    covariance = p_both - p_left * p_right
    variance = p_left * (1 - p_left) + p_right * (1 - p_right) + 2 * covariance
    return p_left + p_right, covariance, variance


def mean_interval(sample, t_critical):
    """Khoảng hai phía của trung bình, với phân vị Student tra theo n-1."""
    if len(sample) < 2 or t_critical <= 0:
        raise ValueError("Cần ít nhất hai quan sát và phân vị dương.")
    center = mean(sample)
    half_width = t_critical * stdev(sample) / sqrt(len(sample))
    return center - half_width, center + half_width


def wilson_interval(successes, n, level=0.95):
    """Khoảng Wilson hai phía của xác suất thành công."""
    if not isinstance(n, int) or not isinstance(successes, int) or not 0 <= successes <= n or n < 1:
        raise ValueError("Cần n nguyên dương và số thành công nguyên từ 0 đến n.")
    if not 0 < level < 1:
        raise ValueError("Mức tin cậy phải nằm giữa 0 và 1.")
    z = NormalDist().inv_cdf((1 + level) / 2)
    p = successes / n
    divisor = 1 + z**2 / n
    center = (p + z**2 / (2 * n)) / divisor
    half_width = z * sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / divisor
    return center - half_width, center + half_width


def fit_line(x, y):
    """Hệ số chặn, hệ số góc, tổng bình phương dư và sai số chuẩn hệ số góc."""
    if len(x) != len(y) or len(x) < 3:
        raise ValueError("Cần ít nhất ba cặp quan sát.")
    x_bar, y_bar = mean(x), mean(y)
    sxx = fsum((xi - x_bar)**2 for xi in x)
    if sxx == 0:
        raise ValueError("Cần ít nhất hai giá trị x khác nhau.")
    sxy = fsum((xi - x_bar) * (yi - y_bar) for xi, yi in zip(x, y))
    slope = sxy / sxx
    intercept = y_bar - slope * x_bar
    sse = fsum((yi - intercept - slope * xi)**2 for xi, yi in zip(x, y))
    return intercept, slope, sse, sqrt(sse / ((len(x) - 2) * sxx))


def main():
    positive = posterior_alarm(0.01, 0.95, 0.03)
    print("Bài 1 | P(lỗi | báo động) =", round(positive, 6))
    print("Hai báo động độc lập có điều kiện:", round(posterior_alarm(0.01, 0.95**2, 0.03**2), 6))
    accept = binomial_range(10, 0.02, 0, 1)
    print("Bài 2 | P(X <= 1), nhị thức / Poisson:", round(accept, 6), round(1.2 * exp(-0.2), 6))
    expected, cov, var = paired_flags(0.05, 0.07, 0.02)
    print("Bài 3 | E(X+Y), Cov(X,Y), Var(X+Y):", round(expected, 6), round(cov, 6), round(var, 6))
    print("Xấp xỉ P(trung bình > 501):", round(1 - NormalDist().cdf(2), 6))
    student = mean_interval([50.1, 49.9, 50.0, 50.2, 49.8], 2.776445)
    wilson = wilson_interval(2, 20)
    print("Bài 4 | Khoảng Student và Wilson:", tuple(round(v, 4) for v in student),
          tuple(round(v, 4) for v in wilson))
    print("Cỡ mẫu khi sigma=1.2 và sai số biên 0.3:", ceil((NormalDist().inv_cdf(0.975)*1.2/0.3)**2))
    pvalue = binomial_range(20, 0.05, 4, 20)
    print("Bài 5 | p-value, P0(X>=3), lực tại p=0.2:", round(pvalue, 6),
          round(binomial_range(20, 0.05, 3, 20), 6), round(binomial_range(20, 0.2, 4, 20), 6))
    intercept, slope, sse, se = fit_line([1, 2, 3, 4, 5], [4, 5, 7, 8, 11])
    print("Hệ số chặn, hệ số góc, SSE, SE:", round(intercept, 3), round(slope, 3),
          round(sse, 3), round(se, 4))
    print("Khoảng 95% hệ số góc:", round(slope-3.182446*se, 4), round(slope+3.182446*se, 4))
    assert isclose(positive, 95/392) and isclose(accept, 0.98**10 + 0.2*0.98**9)
    assert isclose(var, 0.1456) and isclose(cov, 0.0165)
    assert isclose(sum(student)/2, 50) and 0 < wilson[0] < 0.1 < wilson[1] < 1
    assert 0.015 < pvalue < 0.017 and isclose(sse, 1.1) and isclose(slope, 1.7)


if __name__ == "__main__":
    main()
