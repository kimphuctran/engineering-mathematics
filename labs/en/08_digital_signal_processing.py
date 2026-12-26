"""Signal-processing laboratory. All acceleration records are synthetic (m/s²).

Run from any directory with Python 3.8+. No external packages or files.
"""
from cmath import exp as cexp
from math import cos, isclose, log2, pi, sin, sqrt
from random import Random


def dft(samples):
    """Unnormalised forward discrete Fourier transform for any non-empty length."""
    n = len(samples)
    if n == 0:
        raise ValueError("Supply at least one sample")
    return [sum(x * cexp(-2j*pi*k*t/n) for t, x in enumerate(samples))
            for k in range(n)]


def radix2_fft(samples):
    """Cooley–Tukey transform, requiring a power of two samples."""
    n = len(samples)
    if n < 1 or n & (n-1):
        raise ValueError("The radix-two demonstration needs a power of two")
    if n == 1:
        return [complex(samples[0])]
    even = radix2_fft(samples[::2])
    odd = radix2_fft(samples[1::2])
    twiddled = [cexp(-2j*pi*k/n) * x for k, x in enumerate(odd)]
    return [a+b for a, b in zip(even, twiddled)] + [a-b for a, b in zip(even, twiddled)]


def full_convolution(x, h):
    """Full linear convolution under zero extension."""
    if not x or not h:
        raise ValueError("Both input records must be non-empty")
    return [sum(h[k] * x[t-k] for k in range(len(h)) if 0 <= t-k < len(x))
            for t in range(len(x) + len(h) - 1)]


def hann(n):
    """Periodic Hann window for spectral analysis."""
    if n < 3:
        raise ValueError("Use at least three samples")
    return [0.5 - 0.5*cos(2*pi*t/n) for t in range(n)]


def amplitude(samples, frequency, fs, window=None):
    """One-sided sinusoidal amplitude estimate at a specified interior frequency."""
    if not samples or fs <= 0 or not 0 < frequency < fs/2:
        raise ValueError("Use a nonempty record and a frequency strictly inside (0, fs/2)")
    w = window if window is not None else [1.0] * len(samples)
    if len(w) != len(samples) or sum(w) <= 0:
        raise ValueError("Window must cover the record and have positive total weight")
    z = sum(a * b * cexp(-2j*pi*frequency*t/fs) for t,(a,b) in enumerate(zip(samples,w)))
    return 2*abs(z)/sum(w)


def make_run(index, speed_hz, label, fs=256, n=256):
    """An independent simulated run with known shaft speed and a varying second order."""
    rng = Random(28700 + index)
    phase1, phase2 = 2*pi*rng.random(), 2*pi*rng.random()
    fundamental = rng.uniform(0.65, 1.25)
    second = rng.uniform(0.12, 0.38) if label == 0 else rng.uniform(0.32, 0.68)
    return [fundamental*cos(2*pi*speed_hz*t/fs + phase1)
            + second*cos(4*pi*speed_hz*t/fs + phase2)
            + rng.gauss(0, 0.09) for t in range(n)]


def fit_threshold(training):
    """Minimise training mistakes; select the smallest candidate threshold on a tie."""
    values = sorted({x for x,y in training})
    if not values or {y for _, y in training} != {0, 1}:
        raise ValueError("Supply training examples from both classes")
    candidates = [float('-inf')]
    for left, right in zip(values, values[1:]):
        midpoint = left / 2 + right / 2
        candidates.append(midpoint if left < midpoint <= right else right)
    candidates.append(float('inf'))
    return min(candidates, key=lambda t: (sum((x>=t) != bool(y) for x,y in training), t))


def confusion(rows, threshold):
    """Counts in (TN, FP, FN, TP) order; rows contain (score, binary label)."""
    counts = [0]*4
    for value, label in rows:
        counts[2*label + int(value >= threshold)] += 1
    return tuple(counts)


def motor_experiment():
    """Train at 16 Hz. Evaluate on separate 20 and 24 Hz shaft-speed runs."""
    fs, n = 256, 256
    w = hann(n)
    train = {key: [] for key in ('fixed', 'order')}
    test = {key: [] for key in train}
    for i in range(72):
        in_train = i < 40
        speed = 16 if in_train else (20 if (i-40)//2 % 2 == 0 else 24)
        label = i % 2
        samples = make_run(i,speed,label)
        for key,freq in [('fixed',32),('order',2*speed)]:
            (train if in_train else test)[key].append((amplitude(samples,freq,fs,w),label))
    result = {}
    for key in train:
        threshold = fit_threshold(train[key])
        result[key] = (threshold,confusion(train[key],threshold),confusion(test[key],threshold))
    return result


def main():
    fs=64
    folds = max(abs(cos(2*pi*8*t/fs)-cos(2*pi*56*t/fs)) for t in range(64))
    print("Maximum discrepancy at the alias sample times:", format(folds,'.2e'))
    assert folds < 1e-12
    expected=[0.25,1.0,1.75,1.5,0.5]
    assert full_convolution([1,2,2],[0.25,0.5,0.25])==expected
    print("Full FIR output:",expected)
    short=[1.0,2.0,0.0,-1.0]
    direct=dft(short)
    assert max(abs(u-v) for u,v in zip(direct,radix2_fft(short)))<1e-12
    print("Four-point DFT:",[complex(round(v.real,8),round(v.imag,8)) for v in direct])
    assert isclose(sum(abs(v)**2 for v in direct)/len(short),sum(v*v for v in short))
    print("Non-coherent record centred on 10.5 Hz, fs=N=64")
    off=[cos(2*pi*10.5*t/fs) for t in range(64)]
    for k in [8,9,10,11,12,13,16]:
        print(f"{k:2} Hz  rectangular {amplitude(off,k,fs):.5f}  Hann {amplitude(off,k,fs,hann(64)):.5f}")
    print("N=256: DFT terms",256**2,"; radix-2 butterflies",int(256/2*log2(256)))
    print("Motor experiment: threshold, training (TN,FP,FN,TP), test (TN,FP,FN,TP)")
    for name,(threshold,train,test) in motor_experiment().items():
        print(f"{name}: {threshold:.6f}, {train}, {test}")
        assert sum(train)==40 and sum(test)==32


if __name__ == "__main__":
    main()
