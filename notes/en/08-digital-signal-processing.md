# Digital signal processing for rotating machinery

A housing-mounted accelerometer measures acceleration in metres per second squared. A tachometer measures shaft speed in revolutions per second. How can we tell whether an apparent increase in vibration is simply a change in speed? We follow the measurement from continuous time to a classification decision. Cases use original synthetic data. The [signal-processing practical](../../labs/en/08_digital_signal_processing.py) reproduces the numerical examples.

## Lesson 22. Sampling, aliasing and quantisation

### What survives sampling?

Let $x_a(t)$ denote continuous-time acceleration and let $T_s=1/f_s$ be the interval between samples. The recorded sequence is $x[n]=x_a(nT_s)$. An analogue sinusoid of frequency $f$ Hz becomes a discrete sinusoid of angular frequency $\omega=2\pi f/f_s$ radians per sample. For any integer $m$,

$$
e^{j2\pi(f+mf_s)n/f_s}=e^{j2\pi fn/f_s}e^{j2\pi mn}=e^{j2\pi fn/f_s}.
$$

Sampling therefore identifies infinitely many continuous frequencies with the same discrete frequency. For a real cosine there is a second equivalence: its even symmetry identifies $f$ with $-f$. A zero-phase 56 Hz cosine sampled at 64 Hz produces exactly the same samples as a zero-phase 8 Hz cosine of equal amplitude. No subsequent software, including an accurately trained classifier, can recover which of these two specified waveforms produced that sequence. A tachometer, a second sampling rate or a suitable analogue front end adds information.

![Both continuous waveforms pass through the same discrete samples.](figures/sampling.png)

The ideal sampling theorem gives unique reconstruction of a band-limited signal when it has no content at or beyond $f_s/2$ and the appropriate complete sample sequence is available. The ideal reconstruction sums shifted sinc functions. A useful way to see the sampling-rate condition is to view sampling as multiplication by a train of impulses: in frequency, this repeats the spectrum at shifts of $f_s$. With a maximum signal frequency $B$, the adjacent copies have disjoint support if $f_s>2B$. In the equality case, for example, $\sin(2\pi(f_s/2)n/f_s)=0$ for every $n$. In practice a low-pass filter needs a transition band. Choose the sensor bandwidth, filter attenuation and sampling rate together.

### A measurement chain with units

Suppose acceleration is confined by the sensor range to $[-8,8)$ m/s². An ideal uniform 12-bit quantiser has $2^{12}=4096$ levels. The interval width is $\Delta=16/4096=0.00390625$ m/s². With midpoint representation and no overload, each rounding error has magnitude at most $\Delta/2$. If the error can reasonably be modelled as uniform on $[-\Delta/2,\Delta/2]$, its mean is zero and its variance is $\Delta^2/12$, from integrating $u^2/\Delta$ over the interval. Very small periodic inputs can make errors strongly signal-dependent. Clipping a 10 m/s² acceleration at the upper limit also breaks the half-step bound.

An anti-alias design must reserve headroom for unwanted inputs. Suppose an out-of-band tone has peak amplitude 0.4 m/s². To reduce its amplitude below one quantisation interval before conversion, the magnitude response at that frequency must be below $0.00390625/0.4=0.009766$, about $-40.2$ dB for amplitude. This calculation gives a requirement at one interfering frequency. A filter specification must also include in-band distortion, attenuation elsewhere and tolerance to changes in the interference spectrum.

### Exercises with solutions

1. **Frequency ambiguity.** A 190 Hz tone is sampled at 256 Hz. Where does its positive-frequency alias appear? Could a longer record resolve it? **Solution.** The signed representative is $190-256=-66$ Hz, so a real cosine appears at 66 Hz. A longer record narrows the Fourier-bin spacing while the two candidate signals still have identical samples.
2. **Sampling after a speed increase.** A shaft runs at up to 30 Hz and the fifth harmonic is required. Is 256 Hz adequate? **Solution.** The highest wanted component is 150 Hz. At 256 Hz it aliases to 106 Hz. Even an ideal anti-alias filter at 128 Hz would discard the desired component. Choose a rate above 300 Hz and specify the allowable transition band and attenuation before choosing the analogue filter.
3. **Quantisation units.** Change the sensor range to $[-16,16)$ with the same converter. **Solution.** The interval width doubles to 0.0078125 m/s². Under the uniform-error model the standard deviation doubles and the variance quadruples. Increasing range trades resolution for overload margin.

## Lesson 23. Convolution, filters and delay

### From the impulse response to a filter

Any finite sequence can be written as $x[n]=\sum_k x[k]\delta[n-k]$. A linear time-invariant system maps $\delta[n-k]$ to $h[n-k]$. By superposition,

$$
y[n]=\sum_k x[k]h[n-k]=\sum_k h[k]x[n-k].
$$

For a causal finite impulse response (FIR) filter of length $L$, the second sum has $k=0,\ldots,L-1$. With zero extension of a finite input of length $N$, the full output has $N+L-1$ samples. Online operation gives one current output per new sample and retains the previous $L-1$ inputs. Reporting only the central or first $N$ outputs changes how the beginning and end of an event appear.

Take $h=(1/4,1/2,1/4)$ and $x=(1,2,2)$. The complete convolution is $(0.25,1,1.75,1.5,0.5)$. At $n=2$ the calculation is $(1/4)2+(1/2)2+(1/4)1=1.75$. Since the coefficients sum to one, an established constant input is unchanged. For zero-mean white noise of variance $\sigma^2$, the output variance is $\sigma^2\sum h[k]^2=3\sigma^2/8$. The equality uses uncorrelated samples at distinct lags. Applied to slowly drifting noise, the same filter can provide very little attenuation.

### Frequency response and a real-time constraint

A complex sinusoid is an eigenfunction of convolution. Substituting $x[n]=e^{j\omega n}$ gives $y[n]=H(e^{j\omega})e^{j\omega n}$, where $H(e^{j\omega})=\sum_k h[k]e^{-j\omega k}$. For the three-tap filter,

$$
H(e^{j\omega})=e^{-j\omega}\left(\tfrac12+\tfrac12\cos\omega\right)
              =e^{-j\omega}\cos^2(\omega/2).
$$

The phase factor corresponds to a one-sample delay wherever the response is nonzero. At $f_s=256$ Hz and $f=64$ Hz, the gain is $1/2$ and the delay is $1/256$ s. A monitor downstream must account for this delay when aligning a detection with a tachometer pulse. If a desired spectral component is doubled in amplitude during preprocessing to compensate for the gain, any noise in the same band is doubled as well.

Contrast the finite filter with $y[n]=(1-a)x[n]+ay[n-1]$. Starting from zero, its impulse response is $(1-a)a^n$ for $n\ge0$. For $0<a<1$, the impulse response is absolutely summable and bounded inputs produce bounded outputs. For a unit step, $y[n]=1-a^{n+1}$. With $a=0.8$, the first sample above 90% occurs when $0.8^{n+1}\le0.1$, hence $n=10$. Steady-state noise variance for white input is $\sigma^2(1-a)/(1+a)$, obtained by summing a geometric series. Noise suppression therefore competes with the time needed to recognise a genuine change.

### Exercises with solutions

1. **A narrow pulse.** An isolated impulse of height 4 m/s² passes through the FIR filter. Which samples exceed a threshold of 1.5 m/s²? **Solution.** The output is $(1,2,1)$ at indices $0,1,2$. Only the delayed centre sample exceeds the threshold.
2. **A line removed exactly.** Which input frequency is cancelled at $f_s=256$ Hz? **Solution.** The cosine-squared factor vanishes at $\omega=\pi$ modulo $2\pi$. That represents 128 Hz. Near 128 Hz the gain is small but generally nonzero.
3. **Noise or drift?** With the first-order recursive filter and $a=0.8$, compare constant offset with independent random noise. **Solution.** The steady-state gain for a constant is one. The white-noise variance factor is $0.2/1.8=1/9$. Neither figure describes clipping or a changing sensor bias during start-up.

## Lesson 24. Fourier coefficients and the FFT

### DFT conventions, inversion and energy

For $N$ samples we use an unnormalised forward transform and place $1/N$ in the inverse:

$$
X[k]=\sum_{n=0}^{N-1}x[n]e^{-j2\pi kn/N},\qquad
x[n]=\frac1N\sum_{k=0}^{N-1}X[k]e^{j2\pi kn/N}.
$$

For integer $r$ the sum $\sum_{n=0}^{N-1}e^{j2\pi rn/N}$ is $N$ when $r$ is divisible by $N$, and zero otherwise by the geometric-sum formula. Substitution of the forward transform into the inverse then cancels every cross-term between different frequency indices. The same orthogonality gives Parseval's identity $\sum_n|x[n]|^2=N^{-1}\sum_k|X[k]|^2$. Both statements depend on the normalisation convention.

For $x=(1,2,0,-1)$, $N=4$, one obtains $X=(2,1-3j,0,1+3j)$. In detail, $X[1]=1+2(-j)+0(-1)+(-1)j=1-3j$. Time-domain energy is $1+4+0+1=6$ and spectral energy is $(4+10+0+10)/4=6$. The pair of conjugate coefficients is a consequence of real-valued input. An amplitude plot retains the magnitudes but discards the timing information in the phase. A circular time shift changes each phase by a known linear term and leaves the magnitudes unchanged.

### How the fast transform saves work

For even $N$, separate the input samples at even and odd indices. Calling the length-$N/2$ transforms $E$ and $O$ gives the butterfly equations, with $W_N=e^{-2\pi j/N}$:

$$
X[k]=E[k]+W_N^k O[k],\qquad X[k+N/2]=E[k]-W_N^kO[k].
$$

The sign change follows from $W_N^{N/2}=-1$. Both outputs reuse the same product. If $N$ is a power of two, there are $\log_2N$ stages of $N/2$ butterflies each. At $N=256$, this is 1,024 butterflies. The direct formula has 65,536 summands. These are counts of different operations, so their ratio alone does not predict execution-time speedup. Memory layout, complex arithmetic and the cost of computing or reusing twiddle factors matter. The teaching program implements both versions and checks agreement against direct summation for a short record.

A DFT represents one period of a periodic extension. Multiplication $X[k]H[k]$ followed by inverse transformation implements circular convolution. To obtain linear convolution of finite sequences of lengths $N$ and $L$, pad both to at least $N+L-1$ before transformation. For $x=(1,2,2)$ and the preceding FIR, a four-point transform folds the final 0.5 back into the first output sample, turning 0.25 into 0.75. Padding to eight points in the radix-two implementation gives enough room, with the last three samples zero up to rounding.

### Exercises with solutions

1. **A bin-centred cosine.** Take $x[n]=2\cos(2\pi 3n/16)$ for $0\le n<16$. **Solution.** The only nonzero coefficients are $X[3]=16$ and $X[13]=16$. The single-sided peak amplitude is $2|X[3]|/16=2$. DC and, for even $N$, Nyquist bins stand alone and do not receive this factor of two.
2. **Physical units.** At 256 samples/s with 128 samples per record, what do bins 3 and 125 represent? **Solution.** Bin spacing is 2 Hz. Bin 3 represents $+6$ Hz and bin 125 represents $-6$ Hz under signed indexing. The record duration for the DFT grid is $128/256=0.5$ s.
3. **Time shift.** Delay a periodic length-four signal by one sample. What happens to $X[1]=1-3j$? **Solution.** Multiply by $e^{-j2\pi/4}=-j$. The new value is $-3-j$, with the same magnitude $\sqrt{10}$.

## Lesson 25. Spectral leakage, windows and feature design

### When a tone falls between bins

At $f_s=64$ Hz, a 64-sample record has a 1 Hz frequency grid. A 10 Hz sinusoid completes ten whole cycles and projects onto the two matching complex exponentials. A 10.5 Hz sinusoid is different. Its finite rectangular record has a jump under periodic extension, and the geometric sum at an off-grid frequency is generally nonzero at many bins. For a single complex exponential with displacement $\delta$ radians per sample, the magnitude of the sum is $|\sin(N\delta/2)/\sin(\delta/2)|$, interpreted as $N$ at zero displacement. This response has a main lobe and sidelobes.

A taper reduces the influence of the record boundaries. For spectral analysis the periodic Hann window is $w[n]=(1-\cos(2\pi n/N))/2$. For the interior bins of a real, well-separated sinusoid we estimate peak amplitude as $2|\sum_n w[n]x[n]e^{-j2\pi kn/N}|/\sum_n w[n]$. Dividing by the sum of the window accounts for coherent gain. It does not repair frequency mismatch or guarantee separation between close peaks. If the aim is power spectral density (PSD) rather than sinusoidal amplitude, a different normalisation is required.

![One-sided amplitude estimates for the same off-grid sinusoid.](figures/leakage.png)

For a unit-amplitude 10.5 Hz cosine with initial phase zero, the lab gives the following estimates.

| Bin frequency (Hz) | Rectangular | Periodic Hann |
|---:|---:|---:|
| 9 | 0.20324 | 0.16973 |
| 10 | 0.62738 | 0.84886 |
| 11 | 0.64610 | 0.84880 |
| 13 | 0.13722 | 0.02427 |
| 16 | 0.06835 | 0.00199 |

At 16 Hz the apparent amplitude is almost 0.07 under the rectangular window even though the input contains no 16 Hz tone. A detector for a small neighbouring feature can therefore respond to the sidelobes of another component. The Hann window suppresses distant sidelobes at the cost of a wider main lobe. Zero-padding provides more closely spaced samples of the same windowed spectrum. It gives a smoother plot and can improve peak interpolation, but two otherwise unresolved components can still be unresolved.

### Two distinct measures of vibration

RMS acceleration measures the overall energy level on a record: $\mathrm{RMS}(x)=\sqrt{\sum_n x[n]^2/N}$. A bin or band aims to isolate part of that energy. For a windowed two-sided periodogram in physical frequency, use $P[k]=|\sum_n w[n]x[n]e^{-j2\pi kn/N}|^2/(f_s\sum_n w[n]^2)$. Its units here are $(\mathrm{m/s}^2)^2/\mathrm{Hz}$. Summing $P[k]\Delta f$ over all bins gives the window-weighted mean square $\sum w[n]^2x[n]^2/\sum w[n]^2$ by Parseval. In a one-sided PSD double the interior positive-frequency bins while retaining DC and Nyquist once. A stochastic spectrum estimate fluctuates from record to record. Averaging periodograms across segments can reduce variability at the cost of the coarser frequency grid of a shorter segment. Strongly overlapping segments share observations.

Consider $x[n]=3+2\cos(2\pi 5n/64)$ over 64 samples. Its mean is 3 and the cosine contributes power $2^2/2=2$. Overall RMS is $\sqrt{11}$, whereas RMS after removing the sample mean is $\sqrt{2}$. An engineer interested in a mechanical vibration superposed on a DC offset should specify which quantity goes into the feature table. Subtracting a mean computed across future runs would change the deployment procedure.

### Exercises with solutions

1. **Duration and bin spacing.** A 512-sample record at 256 Hz and a zero-padded 256-sample record at the same rate both use a 512-point transform. Compare them. **Solution.** Both have a 0.5 Hz output grid. The first records two seconds of measurements. The second records one second and interpolates its spectrum. With the same kind of window, the first has a narrower main lobe in hertz.
2. **An amplitude normalisation error.** A unit-amplitude 10 Hz cosine fits in a 64-sample record at 64 Hz. The periodic Hann sum is 32 and the positive raw coefficient magnitude is 16. **Solution.** The corrected amplitude is $2(16)/32=1$. Dividing by 64 gives 0.5, an error of about $-6.02$ dB.
3. **Which plot to compare?** Two teams report band features, one in m/s² and the other in $(\mathrm{m/s}^2)^2/\mathrm{Hz}$. Can the same numerical threshold be used? **Solution.** The features have different units. Integrating a PSD over a band gives mean square, and taking its square root gives band RMS. Peak amplitude equals $\sqrt{2}$ times RMS only for a pure sinusoid measured under the appropriate conventions.

## Lesson 26. A run-level vibration classifier under speed change

### A physical feature before a fitted model

In a rotating machine, a vibration at rotational order $q$ cycles $q$ times per shaft revolution. For approximately constant shaft speed $f_r$ over a record, the frequency of that order is $qf_r$. A twice-per-turn event therefore occurs at 32 Hz at 16 revolutions/s, and at 48 Hz at 24 revolutions/s. A classifier that always inspects 32 Hz implicitly assumes fixed speed. If speed changes within a record, a single average speed can smear an order; angular resampling using a time-resolved tachometer is one alternative, with interpolation and timing uncertainty of its own.

The synthetic experiment generates one 256-sample record per run at $f_s=256$ Hz. Signal amplitude is in m/s². Each record contains a fundamental with peak amplitude uniform on $[0.65,1.25]$, a second-order component, independent random phases and independent Gaussian sample noise with standard deviation 0.09. The second-order amplitude is uniform on $[0.12,0.38]$ for class 0 and $[0.32,0.68]$ for class 1. The overlapping ranges deliberately allow errors. Labels name simulation regimes. A labelled fault in the field would need independent evidence.

For each run, extract either (a) the Hann-corrected amplitude at 32 Hz or (b) the same amplitude at $2f_r$. Use one rule $\hat y=1$ when the feature is at least $\tau$. The threshold minimises the count of training mistakes. Why is it sufficient to test midpoints between consecutive sorted distinct scores, together with thresholds that predict one class for all runs? Between any two consecutive values the predicted binary vector is constant. Thus a finite comparison solves this one-dimensional optimisation exactly. In finite precision a midpoint can round to the lower endpoint. For the rule with an inclusive threshold the code then uses the upper endpoint, which gives the intended separation. In case of equal training loss the code selects the smallest candidate. The rule and tie convention are fixed before evaluating the held-out runs.

### Results and interpretation

The first 40 independent synthetic runs (20 of each class) all use a shaft speed of 16 Hz. The next 32 use 20 or 24 Hz, balanced within each speed. A separate seed per run makes the exercise reproducible. Both features are identical in training, so they learn the same threshold of approximately 0.350697 m/s². The test data distinguish their behaviour.

| Feature | Set | True negative | False positive | False negative | True positive |
|---|---|---:|---:|---:|---:|
| Fixed 32 Hz | Train | 18 | 2 | 0 | 20 |
| Order 2 | Train | 18 | 2 | 0 | 20 |
| Fixed 32 Hz | Test | 16 | 0 | 16 | 0 |
| Order 2 | Test | 14 | 2 | 1 | 15 |

The fixed-bin classifier misses every positive test run. Its accuracy of $16/32=50\%$ masks a sensitivity of zero. The order-based feature attains sensitivity $15/16$, specificity $14/16$ and accuracy $29/32$. These are observed counts for a constructed experiment. The change in test speed is known by design, as is the mechanism generating the second order. The result illustrates a modelling choice that an engineer can interrogate using the tachometer.

![Training and held-out run scores under a change in shaft speed.](figures/order-scores.png)

If missing a positive costs five units and an unnecessary inspection costs one, the fixed-bin and order-based test losses are $5(16)=80$ and $5(1)+2=7$. The threshold above minimised unweighted training errors. To tune for the asymmetric cost, change the training objective or use an independent development set, then collect another test set for the updated choice. Searching this small test set for the most favourable threshold makes its error rate an optimistic evaluation of the tuning procedure.

### Practical assignment and worked extensions

1. **Reproduce the comparison.** Run the linked practical, record the threshold, then compute positive predictive value for the order-based feature. **Solution.** Of 17 positive test predictions, 15 are correct, so precision is $15/17=88.2\%$. Sixteen of the 32 test runs are positive by design. A deployment population with a different prevalence can yield different precision at the same sensitivity and specificity.
2. **What constitutes an independent test case?** An analyst cuts each of the 72 records into 20 overlapping windows and randomly allocates windows to train and test. **Solution.** Windows from the same run share speed, phase, component amplitudes and sometimes raw samples. Split by run before cutting windows. If the intended use is a new machine, hold out whole machines where data permit and report how many machines and runs contributed.
3. **An ablation.** Replace the tachometer measurement by the constant 16 Hz in the order feature for every test run. Predict the new result. **Solution.** The order feature evaluates $2(16)=32$ Hz for all runs. Because the training feature and threshold already match those of the fixed-bin system, every predicted label matches that system too. This verifies which measured input enabled generalisation here.
4. **From class score to an inspection decision.** Suppose every high-score run must be reviewed and a shift can review only eight runs. **Solution.** The above threshold flags 17 of the 32 held-out runs. If these formed one shift, it would exceed the capacity by nine. Choosing whom to inspect now requires a resource-allocation rule, a loss model and an evaluation protocol. The capstone develops a small exact optimisation for this separate decision.

### Further reading

MIT OpenCourseWare, *Signals and Systems* (6.003), develops continuous- and discrete-time systems, sampling and Fourier representations. Steven W. Smith's *The Scientist and Engineer's Guide to Digital Signal Processing*, Chapters 8 and 9, provides additional illustrations of the discrete Fourier transform and its applications. [MIT course](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/) · [DFT applications](https://www.dspguide.com/ch9.htm)

### From frequency bins to inspection decisions

The 32 Hz feature here becomes an observable in a second weaving example. A readout can preserve that amplitude exactly even after another feature has vanished. Trace how three equal binary flags can still lead to different inspection decisions under a shared time budget. [Solve the weaving inspection case](13-hclm-decision-lab.md)
