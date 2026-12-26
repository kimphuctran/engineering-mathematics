# Industrial signal processing: locating a web mark and reducing a sensor data rate

A detector on a moving textile web must locate a printed mark, even though its reflected intensity and background brightness vary. A production monitor must report a slow vibration component after reducing the data rate, even though much larger high-frequency components enter the sensor. These problems use different properties of a digital filter. The first uses the known waveform of a short event to locate it in time. The second preserves a frequency band while rejecting signals that would become indistinguishable after resampling. All signals, noise values, operating speeds and acceptance limits in this chapter are **manufactured teaching data**. The [Python lab](../../labs/en/10_signal_applications.py) constructs them from the stated parameters and checks the numerical results using the standard library.

## Case A. Locating a registration mark in reflected light

### Measurement, model and time reference

A stationary optical head observes a printed light-and-dark registration mark as cloth moves past it. The detector samples the reflected light at $f_s=2000$ Hz. After removing the nominal brightness, a correctly oriented mark produces the five-sample template $s=(1,2,0,-2,-1)$. The reference time is the *first* sample of the mark. The negative values represent darker material relative to the background; the optical detector itself still records nonnegative intensities. An encoder supplies a start-index gate, $d=2,\ldots,8$, for the expected mark. A nearby repeated print may also resemble the mark.

For a record of $N$ readings, define $s_d[n]=s[n-d]$ on $d\le n<d+M$ and zero otherwise, where $M=5$. Model an isolated occurrence as $x[n]=b+a s_d[n]+e[n]$, with unknown background $b$, amplitude $a\ge0$, delay $d$ and residual $e[n]$. A complete, nonwrapping window requires $0\le d\le N-M$. With a constant background the zero sum of the template matters: adding a constant to all samples leaves its correlation score unchanged. A background gradient or a change in web speed can distort the shape; neither is removed merely by having zero sum.

### Deriving the detector

Write $E_s=\sum_j s[j]^2$ for template energy and $r[d]=\sum_{j=0}^{M-1}s[j]x[d+j]$ for the valid cross-correlation. Compare candidate shifts on the same full record. Since every admissible $s_d$ has zero sum, least squares over $b$ gives the same estimate $\bar x$ for every shift. At fixed $d$ the remaining sum of squares is

$$
Q(a,d)=\sum_n(x[n]-\bar x)^2-2a r[d]+a^2 E_s.
$$

Solving this scalar quadratic gives $\hat a(d)=\max(0,r[d])/E_s$. The reduction in squared error is $\max(0,r[d])^2/E_s$. Thus positive-polarity templates with equal energy are ranked by their positive correlation. If polarity can reverse and either sign is meaningful, the unconstrained reduction is $r[d]^2/E_s$. Fitting separately cropped windows and comparing their raw residual sums would introduce a window-dependent energy term. The derivation above avoids that difference. Two genuine occurrences in one full record violate the single-occurrence model; a prespecified gate can isolate the intended occurrence when their template supports are sufficiently far apart.

The same filter maximises a signal-to-noise criterion. In a correctly aligned window with the background removed, a linear detector with weights $w$ has event contribution $a w^\top s$. If the residual samples have mean zero, common variance $\sigma^2$ and zero cross-covariance, its noise variance is $\sigma^2w^\top w$. Cauchy–Schwarz bounds the squared signal-to-noise ratio by $a^2E_s/\sigma^2$, with equality for weights proportional to $s$. This argument needs the white-noise covariance assumption; it does not require Gaussian noise. Gaussian noise is needed for the normal-tail false-alarm calculation below. With a known positive-definite covariance matrix $C$ and a removed background, the corresponding weights are proportional to $C^{-1}s$. A physically plausible correlation pattern in the background is a reason to measure noise from unmarked web before setting a threshold.

### Two peaks in a manufactured record

The example has 24 readings. Start with background 8, add $1.6s$ at start 4 and $1.4s$ at start 14, and add the fixed residual vector in the lab. Its entries lie between $-0.2$ and $0.2$. For the intended mark, the five measured values are $(9.5,11.3,8.0,4.7,6.6)$. The energy is $1+4+0+4+1=10$. The score at start 4 is $9.5+2(11.3)-2(4.7)-6.6=16.1$, giving $\hat a=1.61$.

| Candidate start $d$ | 3 | 4 | 5 | 13 | 14 | 15 |
|---|---:|---:|---:|---:|---:|---:|
| Correlation $r[d]$ | 6.5 | 16.1 | 6.1 | 5.2 | 14.4 | 5.9 |

The maximum within the encoder gate occurs at 4. The peak at 14 is a separate occurrence, while neighbouring peaks around 4 arise partly from the shape of the template itself. Its one-sided autocorrelations at lags 0 to 4 are $(10,4,-4,-4,-1)$. Consequently a single noise-free pulse of height 1.6 gives a neighbouring score of 6.4 one sample away. Counting every threshold crossing as a separate mark would count shoulder samples as new events. An implementation needs a stated rule for accepting local peaks, a refractory interval or a physical gate. If two identical marks have equal amplitude, a noiseless unrestricted search can have two exact maximisers. A larger signal-to-noise ratio cannot distinguish their physical identities.

For a *separate noise model* with $\sigma=0.4$, the standard deviation of an empty-window score is $0.4\sqrt{10}=1.26491$. At the true amplitude 1.6 the expected score is 16. The output power signal-to-noise ratio is $16^2/1.6=160$, or $10\log_{10}(160)=22.04$ dB. The manufactured residual vector is used for the numerical trace, not to estimate the model variance. If an entire empty record is Gaussian and 20 valid starts are inspected, a one-sided threshold of $0.4\sqrt{10}\,\Phi^{-1}(1-0.01/20)=4.16222$ bounds the probability of one or more false crossings by 0.01. The union bound allows the overlapping windows to have correlated scores. This threshold controls a noise-only error; it does not protect against a real but unintended repeated print.

### Causal output and linear versus circular correlation

A causal FIR implementation uses $h[k]=s[M-1-k]$. Its output at index $d+M-1$ is exactly $r[d]$. The mark that starts at 4 therefore becomes fully observable at index 8. At 2 kHz, the reference time is 2.0 ms into the record and the first complete score becomes available at 4.0 ms. At web speed 0.8 m/s the reference position is 1.6 mm from the position at index zero. If the cutter is 60 mm downstream, the travel time after the reference passes the optical head is 75 ms. A simple trigger available on the complete-window score with 0.5 ms processing time leaves $75-2-0.5=72.5$ ms before actuation. A rule that waits to compare *every* score through the end of the gate incurs additional delay: start 8 has its complete score at sample 12. For the mark at 4, finalising that gate-wide comparison consumes 4 ms after the reference, leaving 70.5 ms with the same processing time. Clock alignment and mechanical latency would need to be added to a real timing budget.

Circular correlation represents a different measurement assumption. Take the eight-sample record $(0,-2,-1,0,0,0,1,2)$. A circular search at start 6 reads positions $6,7,0,1,2$, giving exactly the template and hence score 10. The four complete linear windows instead have scores $(-4,-4,-2,-4)$. On a finite strip, the first and last segments may be unrelated. FFT-based correlation for an isolated record can use zero padding to at least $N+M-1$ before mapping lags and retaining valid starts. In a continuous stream, retain samples across genuinely adjacent data blocks rather than connecting the end of a record to its own beginning.

### Solved problems for the optical head

1. **Brightness drift and polarity.** All five samples at start 4 increase by 2. What happens to the score and amplitude? What happens instead if the mark contrast reverses about a fixed background?
   
   **Solution.** The added score is $2\sum s[j]=0$, so the score remains 16.1 and the amplitude 1.61. Reflecting the entire observed window about the constant background, including its residual, negates its score to $-16.1$. A positive-polarity fit then chooses amplitude zero. If only the true mark reverses while the same residual stays fixed, the signal term changes from 16 to $-16$ and the residual term remains 0.1, giving $-15.9$. A known reversed orientation should use the reversed polarity template.

2. **A faster web.** Keeping the old five-sample timing as a provisional assumption, calculate the remaining actuation time if web speed rises to 0.92 m/s and the decision is available from the intended single complete window plus 0.5 ms of processing. Identify the assumption most likely to need recalibration.
   
   **Solution.** Travel time is $0.060/0.92=65.217$ ms. Subtract 2.0 ms for the complete score and 0.5 ms for processing to obtain 62.717 ms. A physical mark of fixed length passes the optical head more quickly at the higher speed. Its shape in *samples* may compress; encoder-based spatial resampling or a template indexed by speed can restore alignment.

3. **Changing the search region.** For the Gaussian empty-window noise model, find a one-sided threshold controlling the probability of any false crossing at 0.01 when only the seven prespecified gate starts are searched.
   
   **Solution.** Assign each start a tail probability at most $0.01/7$. Multiplying its normal quantile by the score standard deviation gives $0.4\sqrt{10}\,\Phi^{-1}(1-0.01/7)=3.77286$. The smaller search allows a lower threshold than 4.16222. Choosing the most favourable gate after viewing the record would invalidate the seven-start calculation.

## Case B. Decimation without creating a false process vibration

### State the bands before choosing the filter

A line monitor acquires at 1,200 Hz. The reported process feature has frequencies from DC through 40 Hz, and the archive keeps every fourth sample, giving an output rate of 300 Hz. The specified filter must keep amplitude gain in $[0.99,1.01]$ over 0–40 Hz, attenuate all input frequencies from 150 to 600 Hz to a gain at most 0.0015, and have group delay at most 30 ms. The interval between 40 and 150 Hz is a transition band. The analogue acquisition chain is assumed to have already limited the input appropriately for the original ADC. A digital filter cannot undo aliasing that took place at that ADC.

After downsampling, frequencies separated by any integer multiple of 300 Hz have identical discrete-time complex phases. For real cosines, reflection about a multiple of 300 Hz also gives the same positive folded frequency. In the first ADC's interval $[0,600]$, frequencies in $[260,340]$ and $[560,600]$ can therefore fold into the target band $[0,40]$. In particular 30, 270 and 330 Hz can all appear at 30 Hz. Looking at the 300 Hz archive alone cannot determine how much energy came from each. Filtering before selecting every fourth sample rejects the high-frequency sources while they are still distinguishable.

### A finite filter with a verifiable specification

Compare three odd-length, linear-phase FIR filters with lengths 33, 49 and 65. For $M=(L-1)/2$, choose nominal cutoff $f_c=95$ Hz and define a windowed impulse response

$$
h[n]=\frac{w[n]h_0[n]}{\sum_{j=0}^{L-1}w[j]h_0[j]},\qquad
w[n]=0.54-0.46\cos\!\left(\frac{2\pi n}{L-1}\right).
$$

Here $h_0[M]=2f_c/f_s$ and $h_0[M+k]=\sin(2\pi f_ck/f_s)/(\pi k)$ for nonzero $k$. The sinc coefficients come from integrating the inverse frequency transform of an ideal two-sided rectangular passband. The Hamming window truncates them smoothly, and normalising their sum to one gives exact DC gain in real arithmetic. The cutoff parameter alone does not determine passband ripple or stopband attenuation; length and window matter as well.

Because the coefficients are symmetric, $H(f)=e^{-i2\pi fM/f_s}G(f)$ with real signed gain

$$
G(f)=h[M]+2\sum_{k=1}^M h[M+k]\cos(2\pi k f/f_s).
$$

Group delay in the passband is $M/f_s$. The sign of $G$ also matters when adding coherent signals. For uniform grid spacing $\Delta=0.1$ Hz, the error between $G$ and its linear interpolant on any one grid interval is at most $B_2\Delta^2/8$, where

$$
B_2=2(2\pi/f_s)^2\sum_{k=1}^M k^2|h[M+k]|.
$$

This follows by bounding the absolute second derivative term by term and using the interpolation error formula with $|(f-a)(f-b)|\le(b-a)^2/4$. The grid contains both endpoints of each verification band. Adding the error bound to the largest grid magnitude bounds the stopband magnitude in between grid points; subtracting and adding it to the passband extrema bounds the signed passband gain. The figures below include that interpolation allowance and use double-precision coefficient evaluation.

| Taps | Passband gain bounds, approximately | Stopband gain upper bound | Group delay | Outcome |
|---:|---|---:|---:|---|
| 33 | 0.983630 to 1.000130 | 0.013038 | 13.333 ms | Attenuates the 40 Hz edge too much and misses the stopband limit |
| 49 | 0.999999 to 1.005097 | 0.002670 | 20.000 ms | Stopband response at 150 Hz already exceeds the limit |
| 65 | 0.995686 to 1.000003 | 0.001001 | 26.667 ms | Meets all three specifications |

For 65 taps the interpolation allowance is approximately $2.52\times10^{-6}$ in gain, compared with about $9.98\times10^{-4}$ as the largest sampled stopband magnitude. The 65-tap filter is the only one of these three designs to meet the specifications. This comparison does not imply 65 is the minimum possible length for all FIR designs. Changing coefficients to fixed-point values would require retesting their sum, the frequency bounds and accumulator range.

### Verify the effect on the reported feature

Manufacture a sensor record as the sum of three zero-phase cosines with amplitudes 0.20 at 30 Hz, 0.80 at 270 Hz and 0.50 at 330 Hz. All amplitudes use the same arbitrary sensor unit. At indices $n=4m$, the cosines at 270 and 330 Hz become respectively $\cos(2\pi m-2\pi 30m/300)$ and $\cos(2\pi m+2\pi 30m/300)$. Both equal the 30 Hz cosine. Direct subsampling produces a 30 Hz amplitude of $0.20+0.80+0.50=1.50$. A monitoring threshold of 0.30 would raise an alarm even though the physical 30 Hz component has amplitude 0.20.

The 65-tap filter has signed gains $G(30)=0.998258032$, $G(270)=-0.000408728$, and $G(330)=-0.000000911$. Its 32-input-sample delay is exactly eight output samples. All three tones therefore share the same folded cosine reference after compensating that delay. Their signed combination has amplitude

$$
0.20G(30)+0.80G(270)+0.50G(330)=0.199324169.
$$

The filtered 30 Hz tone alone would be about 0.199652. Relative to the original amplitude of 0.20, both passband attenuation and residual aliasing contribute to the error. The difference from 0.199652, the amplitude of the filtered desired tone alone, comes from the residual interfering tones. With unknown relative phases, phasors must be added before taking the magnitude. A conservative phase-independent bound on the aliased contribution from these two interferers is $(0.80+0.50)(0.0015)=0.00195$.

The [lab](../../labs/en/10_signal_applications.py) verifies this prediction independently in the time domain. It forms causal outputs only when all 65 input readings are available and keeps input indices $64,68,\ldots,1260$. The resulting 300 outputs contain exactly 30 cycles at 30 Hz. Projecting on cosine and sine at 30 Hz and taking the Euclidean norm gives measured amplitudes 1.500000000 before filtering and 0.199324169 after filtering. The projection uses a coherent observation window; a window containing a fractional number of cycles would require a different amplitude estimator or a leakage correction. The first complete FIR output at input index 64 has a centre timestamp at index 32. Collecting 65 readings takes 64 sampling intervals from the first reading. The steady-state group delay is 32 sampling intervals.

### Solved problems for the acquisition chain

4. **Map a nuisance band.** A drive introduces a 568 Hz component upstream of the decimator. What frequency appears after decimation if the filter is bypassed? Give two more frequencies in the original Nyquist interval that fold to the same positive frequency.
   
   **Solution.** Subtract $2(300)$ and take the absolute value to obtain 32 Hz. Other possibilities include 268 Hz ($300-32$) and 332 Hz ($300+32$), in addition to the genuine 32 Hz component. A spectrum analyser connected only to the 300 Hz stream cannot separate those sources.

5. **Tighten the delay budget.** The plant shortens the allowed passband group delay to 18 ms. Which of the three tested designs can still satisfy all specifications? What does the delay limit imply about odd symmetric FIR length?
   
   **Solution.** Only the 33-tap candidate satisfies the new delay budget, but it violates the passband and stopband conditions. None of the three meets all requirements. For the stated class, $M\le0.018(1200)=21.6$, hence integer $M\le21$ and $L=2M+1\le43$. Determining whether there is an acceptable 43-tap design requires a new coefficient design and response check.

6. **A missing alarm.** Reverse only the sign of the 270 Hz source in the manufactured record. Compute the unfiltered archived amplitude. Can the original high reading be corrected by subtracting a fixed amount from every archived amplitude?
   
   **Solution.** At the subsampled instants the signed amplitude becomes $0.20-0.80+0.50=-0.10$, so the measured amplitude is 0.10 with a phase reversal. This time aliasing hides part of the desired component. The earlier value of 1.50 overrepresented it. A constant correction to measured magnitude cannot recover the physical 30 Hz signal for both phase configurations. The high-rate samples or another independent observation must retain the information needed for separation.
