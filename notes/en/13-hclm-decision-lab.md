# From a vibration trace to an auditable inspection decision

Three weaving runs, A, B and C, finish together. A technician can inspect fabric from some of them during a twelve-minute production pause. A vibration recorder provides a short trace for each run. When should the mill place this new inspection rule into service? We will answer two different questions with the same model. First, which runs should the technician inspect today? Second, how often would that rule leave an affected run uninspected, separately for standard-speed and fast production?

This case belongs to the 2026 edition. All signals, probabilities, costs and audit records are synthetic. Its connection to Kim Phuc Tran's Human-Centered Learning Mechanics (HCLM) lies in the distinction between an observable score, a permitted intervention and a protected outcome. The HCLM preprint studies changes to learning parameters under task and risk constraints. Here the intervention is the assignment of inspection time. Fourier analysis, Bayes' formula, discrete optimisation and binomial inference supply the mathematics for this particular industrial decision. [Tran, HCLM, version 4 (2026)](https://arxiv.org/abs/2605.22940v4).

## Measuring a repeatable quantity

An accelerometer records $N=16$ samples at $f_s=128$ Hz. The discrete Fourier transform (DFT) therefore has frequency spacing $f_s/N=8$ Hz. For sample number $n=0,\ldots,15$, write the measured acceleration, in metres per second squared, as

$$
x[n]=2+1.2\cos(2\pi\,2n/16)+a\cos(2\pi\,4n/16+\phi).
$$

The first term represents an offset. The second is a 16 Hz component. The third is a 32 Hz component with amplitude $a$ and phase $\phi$. For any interior positive frequency bin $k$, define its one-sided amplitude by

$$
a_k=\frac{2}{N}\left|\sum_{n=0}^{N-1}x[n]\exp(-2\pi\mathrm{i}kn/N)\right|.
$$

Here $\mathrm{i}^2=-1$ and the vertical bars denote complex modulus. At $k=4$ the constant and the 16 Hz sinusoid contribute zero. To see why, sum the geometric series of complex exponentials at each nonzero integer frequency modulo $N$. The ratio differs from one but its $N$th power equals one. Writing the 32 Hz cosine as two exponentials then leaves $Na\exp(\mathrm{i}\phi)/2$ in bin 4. Taking the modulus and multiplying by $2/N$ returns $a$. The starting phase can move a peak in the time trace while leaving this measurement unchanged.

For A, B and C take $(a,\phi)$ equal to $(0.80,0)$, $(0.90,\pi/4)$ and $(0.75,-\pi/3)$. Fix a monitoring rule $E=1$ when $a_4\geq0.60$ and $E=0$ otherwise. All three runs signal. In statistical process monitoring (SPM), this is a one-window threshold rule. Statistical process control (SPC) would also specify what investigation or corrective action follows a signal. To interpret this threshold as a control limit in a real installation, one would need a stable in-control reference study at each operating speed. The exercise supplies its operating characteristics directly.

There is a physical limit to this measurement. Sample a 96 Hz cosine at 128 Hz. Its samples equal those of a 32 Hz cosine with zero initial phase because $96=128-32$. A laboratory implementation therefore needs suitable analogue filtering before sampling to attribute bin 4 to a physical band. Taking more decimal places in the DFT cannot distinguish these two sampled traces.

## What changes when a representation is compressed?

Suppose a separate probe collection has centred, standardised 16 Hz and 32 Hz features $z=(u,v)$ with identity covariance. The collection covers runs with different amplitudes at both frequencies. The score for the fixed readout is the second coordinate $v$, with the threshold transformed to the same units. Consider the representation $T_\lambda z=(\lambda u,v)$, $0\leq\lambda\leq1$. For every input the readout remains $v$. With unit reference noise and $I_2$ the two-dimensional identity matrix, the following covariance functional can nevertheless change:

$$
J(\lambda)=\tfrac12\log\det\bigl(I_2+\operatorname{Cov}(T_\lambda z)\bigr)
           =\tfrac12\log\bigl(2(1+\lambda^2)\bigr).
$$

The logarithm is natural. In the notation of the [preceding chapter](12-hclm-mathematical-foundations.md), $J=pH_1=2H_1$ because the representation has $p=2$ coordinates. Values of $J$ are total nats for both coordinates, while $H_1$ is measured in nats per coordinate. Compressing the first coordinate completely lowers $J$ from $0.69315$ to $0.34657$ nats. The identity follows by multiplying the two diagonal entries. The fixed score, the flags, the planning rule below and each selected subset are identical on the same inputs. This is a finite-dimensional example of prediction-preserving compression. $J$ is a covariance summary here. A mutual-information interpretation needs a specified probability channel and distributional assumptions. A future readout that also uses $u$ could observe the discarded direction. The choice of readout is part of the mathematical statement.

## Updating the defect probability by operating regime

Let $Y=1$ denote a fabric marking confirmed by an independent reference inspection and $g$ the operating regime. The prior $p_g=P(Y=1\mid g)$, sensitivity $s_g=P(E=1\mid Y=1,g)$ and false-alarm probability $f_g=P(E=1\mid Y=0,g)$ are model inputs. The three pairs $(Y,E)$ are independent across runs conditional on their specified regimes. Inspection finds and corrects every marking in an inspected run. It costs one unit for each run, and the losses for uncorrected markings add across runs.

| Run | Regime | Prior $p_g$ | Sensitivity $s_g$ | False alarm $f_g$ | Loss if missed | Minutes to inspect |
|---|---|---:|---:|---:|---:|---:|
| A | Standard | 0.10 | 0.80 | 0.10 | 17 | 7 |
| B | Fast | 0.20 | 0.75 | 0.25 | 14 | 6 |
| C | Fast | 0.20 | 0.75 | 0.25 | 14 | 6 |

The marginal probability of a signal is $h_g=p_gs_g+(1-p_g)f_g$. It is $0.17$ at standard speed and $0.35$ at fast speed. Bayes' formula gives posterior marking probabilities

$$
q_g(1)=\frac{p_gs_g}{h_g},\qquad q_g(0)=\frac{p_g(1-s_g)}{1-h_g}.
$$

Thus the positive and negative posteriors are $8/17$ and $2/83$ for A, and $3/7$ and $1/13$ for B or C. The false-alarm rate of the standard-speed monitor is $0.10$ per sound run. The probability that a standard-speed run with a signal is sound is $1-8/17=9/17$. The first conditions on the state of the fabric, the second on the measured signal. Confusing the denominators would change the economic value of the inspection.

## Which runs should be inspected today?

For run $i$, let $L_i$ denote the loss if a marking goes uncorrected, $t_i$ its inspection time, and $d_i$ a binary decision equal to one for inspection. After seeing all flags, write $q_i$ for the posterior of run $i$. Its expected cost is $d_i+(1-d_i)L_iq_i$. Summing costs shows that a planner with twelve minutes should maximise the net gain

$$
\sum_{i\in\{A,B,C\}}d_i(L_i q_i-1),
\qquad \sum_i t_i d_i\leq12,\qquad d_i\in\{0,1\}.
$$

For today's three positive flags, the net gains are 7, 5 and 5. The feasible choices are no inspection, A alone, B alone, C alone, or B and C together. The largest gain is 10 for B and C. Expected cost before any inspection is $8+6+6=20$ units. Checking B and C costs two units and leaves an expected eight units of uncorrected loss from A, for a total of ten. A ranks first by gain per minute, $7/7>5/6$. Choosing it first leaves five minutes, insufficient for another inspection.

To evaluate the policy we must know its action on all eight flag patterns. If A has no signal its net gain is $17(2/83)-1=-49/83$. A fast run with no signal has positive gain $14/13-1=1/13$. The planner then selects B and C. If A signals it yields seven. Checking both fast runs yields ten when both signal and at most $5+1/13$ otherwise. We obtain the complete rule: inspect A alone exactly when A signals and at least one fast run does not signal. In all other cases inspect B and C together. Capacity couples the three decisions even though the three measurements are stochastically independent.

## A protected outcome for each regime

Take one marked run, called the focal run, and retain its two ordinary companions in the same planning period. Define $R_g$ as the probability that the focal run goes uninspected conditional on its being marked in regime $g$. For the twelve-minute policy B and C play symmetric roles, so either can stand for a fast focal run. Sampling marked runs deliberately targets the conditional miss risk. It cannot by itself estimate how often markings occur in the factory.

A marked A is missed if it has no signal, or if it signals and both fast companions also signal. Independence and the marginal companion signal probability give

$$
R_{\mathrm{standard}}=(1-0.80)+0.80(0.35)^2=0.298.
$$

A marked B is missed exactly when A is inspected. A signals with marginal probability $0.17$. Given that B is marked, B and C both signal with probability $0.75\times0.35$. Hence

$$
R_{\mathrm{fast}}=0.17(1-0.75\times0.35)=0.125375.
$$

The first number is greater than the monitor's $0.20$ probability of a negative flag on a marked standard-speed run. Even a correctly signalled A can lose its inspection slot. The calculation explains how a decision policy can create an additional failure mode downstream of the sensor. Aggregating the two regimes into one average could hide precisely this effect. In a plant the probabilities used here would be estimates, and correlated conditions shared by the three runs would require a joint model.

## Would fresh evidence support release?

Before examining new data, fix the entire rule, the planning capacity, a limit of 0.36 for standard-speed misses and 0.15 for fast-run misses. The laboratory uses 240 independent synthetic planning periods with a marked A and 160 with a marked B. Within each period the companions follow their ordinary distribution. The program generates flags directly from the stated probabilities. These flags encode the same decisions as traces generated with amplitudes above and below the fixed spectral threshold. Each period contributes one binary outcome. The random seeds make the exercise reproducible.

For $k$ misses among $n$ independent periods with common miss probability $r$, let $U$ be the one-sided exact binomial upper limit. Allocate the total error allowance 0.05 equally across both regimes. For $k<n$, $U$ solves

$$
\sum_{j=0}^{k}{n\choose j}U^j(1-U)^{n-j}=0.025.
$$

The left side decreases with $U$, so bisection works. For $k=n$ use $U=1$. In repeated independent audits of a fixed rule, each bound covers its respective risk with probability at least $0.975$. The union bound gives simultaneous coverage of at least $0.95$. This argument also applies if the two regime audits are dependent on each other, provided each regime still has its required binomial sampling law. [Clopper and Pearson (1934)](https://doi.org/10.1093/biomet/26.4.404).

| Operating regime | Missed / audited | Observed fraction | Simultaneous upper limit for this regime | Required limit |
|---|---:|---:|---:|---:|
| Standard | 62 / 240 | 0.25833 | 0.318575 | 0.36 |
| Fast | 22 / 160 | 0.13750 | 0.200746 | 0.15 |

The prescribed decision is to **withhold the candidate rule**. The standard-speed bound passes. The fast-run point estimate is below 0.15 but the upper limit exceeds it. This outcome leaves open whether the true fast-run risk exceeds 0.15. Indeed, the known synthetic model gives $0.125375$. A real operator cannot substitute the unknown real risk with a value generated by a teaching model. If the team changes the rule after studying the misses, it must evaluate the revised candidate under a fresh or otherwise justified audit protocol. If the process regime changes, evidence collected under the old regime needs an argued basis for transfer.

## Exercises with solutions

**1. Correlated windows.** Suppose a single affected run contributes ten overlapping windows, all with the same flag, and the deployment decision is taken once per run. Can ten windows serve as ten independent audit units?

*Solution.* Let $M$ be the Bernoulli miss indicator for that run, with probability $r$. The sum of the ten repeated indicators is $10M$, whose variance is $100r(1-r)$. Ten independent indicators would have variance $10r(1-r)$. The ten copies carry one run-level outcome. For this capacity-constrained policy the audit must also retain the two companion runs whose measurements determine allocation.

**2. A one-minute intervention.** Expand the inspection pause to thirteen minutes. If two plans have equal gain, select the plan with the smaller binary mask, with bit weights 1, 2 and 4 for A, B and C. Determine how the two fast positions differ.

*Solution.* With A positive, the optimal pair is A plus the fast run of greatest gain. Ties go to B. With A negative, select B and C. A marked B misses inspection when A signals, B does not signal and C signals, giving $0.17(0.25)(0.35)=0.014875$. A marked C misses inspection when A signals and either B signals, or both fast runs have no signal. This gives $0.17[0.35+0.65(0.25)]=0.087125$. Equal sensor quality no longer implies equal treatment of the two positions. A revised audit should specify which position or mixture it protects.

**3. The effect of distribution shift.** Suppose an independent engineering study establishes that the total variation distance between the audit and deployment laws for each *conditioned planning period* is at most 0.02. Which empirical bounds can still support their original limits?

*Solution.* For any event the change in probability is at most the total variation distance. Add 0.02 to each upper limit. The resulting bounds are $0.338575$ and $0.220746$. Standard speed still passes and fast speed still fails the release criterion. A bound on the unconditioned population would need additional assumptions to bound the law conditional on a rare marking.

**Reproduce the calculations.** From the repository root run `python3 labs/en/13_hclm_decision_lab.py`. The program checks the Fourier amplitudes and the alias example, enumerates all feasible subsets, recovers both exact twelve-minute risks by summing the eight flag patterns, and repeats both audits and the thirteen-minute sensitivity analysis. [Python lab](../../labs/en/13_hclm_decision_lab.py).
