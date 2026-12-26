#!/usr/bin/env python3
"""Manufactured pulse alignment and anti-alias decimation cases; standard library only."""
from math import cos, fsum, hypot, isclose, log10, pi, sin, sqrt
from statistics import NormalDist


def valid_correlations(samples, template):
    """Dot products at the starts of complete template windows, without wraparound."""
    if not template or len(samples) < len(template):
        raise ValueError("A template must fit inside the record.")
    return [
        fsum(value * samples[start + i] for i, value in enumerate(template))
        for start in range(len(samples) - len(template) + 1)
    ]


def pulse_case():
    template = (1, 2, 0, -2, -1)
    residual = (0.1, -0.2, 0, 0.2, -0.1, 0.1, 0, -0.1, 0.2, 0, -0.2, 0.1,
                0.1, 0, -0.1, 0.1, 0.2, -0.2, 0.1, 0, -0.1, 0.2, 0, -0.1)
    record = [8 + e for e in residual]
    for start, amplitude in ((4, 1.6), (14, 1.4)):
        for j, value in enumerate(template):
            record[start + j] += amplitude * value
    scores = valid_correlations(record, template)
    energy = fsum(x*x for x in template)
    permitted = range(2, 9)
    best = max(permitted, key=scores.__getitem__)
    print("A. Positive-polarity mark, gated start / amplitude / causal output index:",
          best, round(scores[best] / energy, 3), best + len(template) - 1)
    print("   Full-record scores:", [round(score, 2) for score in scores])
    sigma = 0.4
    noise_sd = sigma * sqrt(energy)
    threshold = NormalDist().inv_cdf(1 - 0.01 / len(scores)) * noise_sd
    print("   Noise-only score SD / per-record threshold / true-mark output SNR (dB):",
          round(noise_sd, 5), round(threshold, 5), round(10*log10(1.6**2*energy/sigma**2), 5))
    # A constructed seam-spanning mark is valid only on a circular record.
    edge = (0, -2, -1, 0, 0, 0, 1, 2)
    circular = [fsum(a * edge[(d + j) % len(edge)] for j, a in enumerate(template))
                for d in range(len(edge))]
    print("   Edge example, valid linear scores / best circular start and score:",
          valid_correlations(edge, template), circular.index(max(circular)), max(circular))
    assert best == 4 and isclose(scores[4], 16.1) and isclose(scores[14], 14.4)
    assert max(valid_correlations(edge, template)) < 0 and circular[6] == 10
    return scores


def windowed_lowpass(length, sample_rate, cutoff):
    """Odd-length symmetric Hamming-windowed sinc, normalised to unit DC gain."""
    if length < 3 or length % 2 == 0 or not 0 < cutoff < sample_rate/2:
        raise ValueError("Use odd length >= 3 and a cutoff inside the Nyquist interval.")
    mid = length // 2
    taps = []
    for n in range(length):
        k = n - mid
        ideal = 2*cutoff/sample_rate if k == 0 else sin(2*pi*cutoff*k/sample_rate)/(pi*k)
        window = 0.54 - 0.46*cos(2*pi*n/(length - 1))
        taps.append(ideal * window)
    scale = fsum(taps)
    return [h / scale for h in taps]


def zero_phase_gain(taps, frequency, sample_rate):
    """Signed real amplitude of a symmetric odd-length FIR after removal of its delay."""
    mid = len(taps) // 2
    omega = 2*pi*frequency/sample_rate
    return taps[mid] + 2*fsum(taps[mid+k]*cos(k*omega) for k in range(1, mid+1))


def band_bounds(taps, sample_rate):
    """Bounds for the stated 0–40 and 150–600 Hz case on a 0.1 Hz grid."""
    if sample_rate != 1200:
        raise ValueError("The fixed verification bands are for the 1200 Hz acquisition case.")
    mid = len(taps) // 2
    step = 0.1
    second_derivative_bound = (2 * (2*pi/sample_rate)**2
                               * fsum(k*k*abs(taps[mid+k]) for k in range(1, mid+1)))
    interpolation_error = second_derivative_bound * step**2 / 8
    pass_samples = [zero_phase_gain(taps, k/10, sample_rate) for k in range(401)]
    stop_samples = [abs(zero_phase_gain(taps, k/10, sample_rate)) for k in range(1500, 6001)]
    return (min(pass_samples) - interpolation_error, max(pass_samples) + interpolation_error,
            max(stop_samples) + interpolation_error)


def decimate_complete(samples, taps, factor):
    """Return pairs of input end-index and causal output, using only complete windows."""
    if not taps or factor < 1:
        raise ValueError("Supply filter taps and a positive integer factor.")
    first = ((len(taps) - 1 + factor - 1) // factor) * factor
    return [(n, fsum(coef*samples[n-k] for k, coef in enumerate(taps)))
            for n in range(first, len(samples), factor)]


def coherent_amplitude(observations, frequency, sample_rate):
    """Amplitude by quadrature projection over an integer number of uniform cycles."""
    scale = 2/len(observations)
    cosine = scale*fsum(value*cos(2*pi*frequency*n/sample_rate) for n, value in observations)
    sine = scale*fsum(value*sin(2*pi*frequency*n/sample_rate) for n, value in observations)
    return hypot(cosine, sine)


def decimation_case():
    fs = 1200
    factor = 4
    candidates = (33, 49, 65)
    solutions = []
    print("B. Length | pass gain lower / upper | stop gain upper | latency ms")
    for length in candidates:
        taps = windowed_lowpass(length, fs, 95)
        low, high, stop = band_bounds(taps, fs)
        delay_ms = (length//2) * 1000/fs
        print(f"   {length}: {low:.7f} {high:.7f} {stop:.7f} {delay_ms:.3f}")
        if low >= 0.99 and high <= 1.01 and stop <= 0.0015 and delay_ms <= 30:
            solutions.append(length)
    assert solutions == [65]
    taps = windowed_lowpass(solutions[0], fs, 95)
    amplitudes = {30: 0.2, 270: 0.8, 330: 0.5}
    gains = {f: zero_phase_gain(taps, f, fs) for f in amplitudes}
    predicted = sum(a*gains[f] for f, a in amplitudes.items())
    print("   Signed gains at 30, 270, 330 Hz:", *(f"{g:.9f}" for g in gains.values()))
    # 300 retained samples contain exactly 30 periods of the aliased 30 Hz cosine.
    count = 300
    first = len(taps) - 1
    n_samples = first + factor*(count-1) + 1
    signal = [fsum(a*cos(2*pi*f*n/fs) for f, a in amplitudes.items())
              for n in range(n_samples)]
    plain = [(n, signal[n]) for n in range(first, n_samples, factor)]
    filtered = decimate_complete(signal, taps, factor)
    plain_amp = coherent_amplitude(plain, 30, fs)
    measured = coherent_amplitude(filtered, 30, fs)
    print("   30 Hz amplitude: unfiltered / filtered / frequency-response prediction:",
          *(f"{v:.9f}" for v in (plain_amp, measured, predicted)))
    assert len(plain) == len(filtered) == count
    assert isclose(plain_amp, 1.5, abs_tol=1e-10)
    assert isclose(measured, predicted, abs_tol=1e-10)
    assert isclose(fsum(taps), 1.0, abs_tol=1e-12)


if __name__ == "__main__":
    pulse_case()
    decimation_case()
