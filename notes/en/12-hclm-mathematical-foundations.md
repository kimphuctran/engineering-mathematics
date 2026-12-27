# The mathematics of Human-Centered Learning Mechanics

A vibration classifier trained on an industrial motor reports the same scores as yesterday, although the volume occupied by its internal features has halved. Should the maintenance engineer accept the update? A second model has better average accuracy but misses more faults at low shaft speed. Should that update go into service? The first question concerns which changes a measurement can detect. The second concerns whose operating conditions the acceptance rule protects. Both questions admit precise mathematical answers once the measurement, the operating law and the decision rule have been specified.

Kim Phuc Tran's research supplies two points of reference for this chapter. In work on statistical process monitoring, Tran and colleagues designed a control chart for compositional measurements and evaluated its run length using a Markov-chain approximation. In the 2026 Human-Centered Learning Mechanics (HCLM) preprint, Tran asks which changes of a learned representation are observable, attainable and compatible with declared risks. This chapter uses the two works to teach a common engineering practice: declare what is observed, specify the event that matters and derive what the available evidence permits one to decide. The connection is pedagogical. The numerical examples below are original classroom constructions. [Tran et al., 2018](https://doi.org/10.1002/qre.2260) · [Tran, 2026, arXiv v4](https://arxiv.org/abs/2605.22940v4)

## A statistical tradition: what does an alarm measure?

In statistical process monitoring (SPM), observations arrive in time order. Statistical process control (SPC) uses tools including control charts to distinguish a stable reference process from possible changes. A control limit is calibrated under a reference operating law. An engineering specification limit expresses what is acceptable for the application. Crossing the former prompts investigation. Exceeding the latter can have product consequences even when the process has been stable for months.

Take a chart with an ordinary state 0, a warning state 1 and an absorbing alarm. As a teaching model, suppose its matrix of one-step transitions among the two transient states is

$$
Q=\begin{pmatrix}0.94&0.04\\0.15&0.75\end{pmatrix}.
$$

Each row sums to less than one. The missing mass is the conditional probability of an alarm at the next observation: 0.02 in state 0 and 0.10 in state 1. Let $T$ count the observations up to and including the first alarm. Define $t_i=\mathbb E[T\mid X_0=i]$, where $X_0$ is the initial state. Conditioning on the first observation gives $t_i=1+\sum_jQ_{ij}t_j$. The immediate alarm contributes one observation and zero remaining observations. Since every transient row has sum at most 0.98, survival for $k$ steps has probability at most $0.98^k$. Both expectations therefore exist and the solution is unique. Solving two linear equations gives $t_0=290/9$ and $t_1=70/3$. The reciprocal of the initial hazard would give 50 from state 0. The chart can enter the warning state before signalling, which explains the discrepancy.

The same discipline applies to an adaptive learner. An alarm probability conditional on the present state, a run length averaged over future states and a probability of accepting a bad model are three different objects. If the policy after an alarm is to freeze the model and inspect recent motor runs, that policy belongs in the design. The expected waiting time alone contains no instruction about how to act.

## Information theory and matrix geometry: what has been compressed?

Let $z_i\in\mathbb R^p$ be the feature vector produced from probe record $i$. Assemble $m\geq2$ rows $z_i^\top$ in a matrix $Z$. With $\bar z$ denoting the sample mean, define the sample covariance $C$ and the scalar $H_\nu$ by

$$
C=\frac{1}{m-1}\sum_{i=1}^{m}(z_i-\bar z)(z_i-\bar z)^\top,\qquad
H_\nu=\frac{1}{2p}\log\det(I_p+C/\nu).
$$

Here $\nu>0$ is a fixed reference noise variance expressed in the units of the feature covariance, $I_p$ is the identity matrix and $\log$ is natural. Features with different physical units need a declared scaling before an isotropic noise model is meaningful. Holding this scaling fixed makes comparisons between models interpretable. If every feature is multiplied by three, $C$ increases by a factor of nine. Multiplying $\nu$ by nine as well leaves $H_\nu$ unchanged. Keeping the old $\nu$ would describe a different signal-to-noise ratio.

For covariance eigenvalues $\lambda_1,\ldots,\lambda_p$, the total $pH_\nu$ equals $\frac12\sum_j\log(1+\lambda_j/\nu)$. There is an instructive information-theoretic interpretation. For a Gaussian feature vector with population covariance $C$ passed through independent Gaussian noise of variance $\nu$ per coordinate, this total equals the mutual information between the feature vector and the noisy observation. The identity follows by subtracting the noise's differential entropy from the output's differential entropy. Among input laws with the same covariance, the Gaussian maximises output entropy, so the expression gives an upper bound more generally. Plugging in a sample covariance gives a descriptive batch statistic. It does not by itself estimate how often a fault will be missed.

Consider two dimensionless features with covariance entries $C_{11}=4$, $C_{12}=C_{21}=2$ and $C_{22}=3$. The readout sends only the first feature to the motor score. Multiply the second by $\gamma$, keeping the readout fixed. Every score on every record is preserved. With $\nu=1$ the determinant can be computed without an eigensolver:

$$
\det(I_2+C_\gamma)=5(1+3\gamma^2)-4\gamma^2=5+11\gamma^2.
$$

Before the change $H_1=\log(16)/4$. After setting $\gamma=0$, $H_1=\log(5)/4$. The decrease of $\log(16/5)/4\approx0.2908$ nats per coordinate accompanies exactly zero change in any motor score. Why is the latter value the smallest among *all* two-coordinate representations preserving that fixed first coordinate? Write $v$ for the variance of any replacement second coordinate and $c$ for its covariance with the first. Cauchy–Schwarz gives $c^2\leq4v$. Consequently $5(1+v)-c^2\geq5+v\geq5$. A constant second coordinate attains equality. This elementary proof is a two-dimensional instance of the fixed-readout analysis using a regularised Schur complement in Tran's preprint. If a separate diagnostic reads the second coordinate, its output must be included explicitly before making a claim about it. [HCLM, Section 3](https://arxiv.org/html/2605.22940v4#S3)

## Differential geometry and feedback: which change can be seen?

Let $\theta$ be a vector of trainable parameters. Stack a selected collection of model scores in $F(\theta)$ and denote its Jacobian by $J$. For a small step of length $\eta$ in direction $w$, differentiability gives $F(\theta+\eta w)=F(\theta)+\eta Jw+o(\eta)$. Vectors with $Jw=0$ leave these scores unchanged to first order. This statement refers to the selected probe records. It also has a different scope from the preceding example, where a fixed linear readout gave an exact equality at every step size.

To compare parameter velocities, choose a symmetric positive definite matrix $M$ and use $\|w\|_M^2=w^\top Mw$. The observable velocities form the $M$-orthogonal complement of $\ker J$. One way to calculate its projection is to solve for the shortest vector having the same measured derivative as the proposed $w$:

$$
\min_u \tfrac12u^\top Mu \quad\text{subject to } Ju=Jw.
$$

Stationarity gives $Mu=J^\top y$ for a multiplier $y$. Substitution yields the projector $P=M^{-1}J^\top(JM^{-1}J^\top)^\dagger J$, where the dagger denotes the Moore–Penrose pseudoinverse. Redundant observations can make the middle matrix singular. The projected vector is still unique because the objective is strictly convex. In computations, a change in rank tolerance can change which weakly observable directions survive. Recording the metric, probe set and tolerance makes this choice reproducible.

Let $L(\theta)$ be the task loss and $H(\theta)$ the selected representation statistic. Their gradients are $g$ and $h$. In Euclidean coordinates, the reference velocity is $-g$. A scalar feedback coefficient $\beta\geq0$ adds $-\beta h$ when all directions are permitted. Take $g=(2,0)^\top$ and $h=(-1,2)^\top$. Along $w=-g-\beta h$, the directional derivatives are

$$
g^\top w=-4+2\beta,\qquad h^\top w=2-5\beta.
$$

The plant engineer requests at least three quarters of the original loss-decrease rate and at least $1/4$ unit of information decrease per unit time. These requirements mean $-4+2\beta\leq-3$ and $2-5\beta\leq-1/4$. Thus $9/20\leq\beta\leq1/2$. Taking $\beta=0.48$ gives rates $-3.04$ and $-0.40$. Making the actuator stronger without an upper bound would eventually violate the first requirement.

Now take $F(\theta)=\theta_1$. Only the horizontal component $Ph=(-1,0)^\top$ of the information intervention is available. The reference motion $-g$ stays as before. The information rate becomes $2-\beta$, so meeting the request requires $\beta\geq9/4$, while the task still requires $\beta\leq1/2$. The supposed disagreement between the two calculations has a physical explanation: the first controller did most of its compression through movement in a coordinate the probes never saw. Asking an operator to choose a different scalar within the new empty interval would give them an impossible task. One must change the declared request, supply additional justified observations or retain the approved operating point.

### Variational calculus and optimal transport: a distribution of learners

Train the same scalar calibration parameter many times with independent noise. A single trajectory reports one outcome. The density $\rho(t,x)$ describes the distribution of parameter values $x$ across repetitions. In the May 2026 HCLM preprint, Tran studies a formulation at this distributional level. The geometry is that of optimal transport: the squared Wasserstein distance between two laws of finite second moment is the smallest possible mean squared displacement $\mathbb E[(X-Y)^2]$ over joint laws with those two marginals. Transporting probability mass a long way costs more than moving it a short distance. [HCLM v1, Section 6.4](https://arxiv.org/html/2605.22940v1#S6.SS4) · [Jordan, Kinderlehrer and Otto, 1998](https://doi.org/10.1137/S0036141096303359)

Choose a fixed potential $U(x)=ax^2/2$ with $a>0$, and a positive diffusion coefficient $D$. For a smooth positive normalised density, consider its free energy $\mathcal F[\rho]$ and probability flux $j$:

$$
\mathcal F[\rho]=\int_{\mathbb R}(U\rho+D\rho\log\rho)\,dx,\qquad
j=-\rho\,\partial_x(U+D\log\rho).
$$

The conservation law $\partial_t\rho=-\partial_x j$ is the Fokker–Planck equation $\partial_t\rho=\partial_x(ax\rho)+D\partial_{xx}\rho$. The two terms describe drift towards zero and spreading by diffusion. Assuming finite integrals and sufficiently fast decay for boundary terms to vanish, differentiate $\mathcal F$ along the flow. Integrating by parts gives $d\mathcal F/dt=-\int\rho\,|\partial_x(U+D\log\rho)|^2\,dx\leq0$. The density thus follows a descent law even though an individual noisy trajectory need not decrease its potential at each step. For a stationary density with zero flux, $U+D\log\rho$ is constant. Normalisation gives a Gaussian centred at zero with variance $D/a$. Taking $D=0.02$ and $a=0.5$ recovers the variance 0.04 in the preceding monitoring chapter.

There are two distinct uses of entropy here. The integral $\int\rho\log\rho$ is the negative differential entropy of a law **over parameter values**. The earlier $H_\nu$ summarises a covariance **over probe inputs** for a given parameter. Each computation requires a different experiment. Measuring the second on a trained model does not supply the first. The December HCLM formulation specifies observable prediction changes and protected risks separately.

## Convex feasibility and control: can the learner respect its limits?

Several conditions on the same velocity often take the form $d_j^\top w\leq b_j$ after local linearisation. The vector $d_j$ is a gradient, and its right-hand side has units of change per unit learning time. A protected operating condition might limit the rise in low-speed fault loss, while another condition asks for a decrease in average loss. One way to exhibit incompatibility is to multiply these inequalities by nonnegative weights. Suppose the normalised requirements on a scalar actuator $u$ are $u\leq0.1$ and $-u\leq-0.3$. With equal weights one obtains $0\leq-0.1$. More quantitatively, every $u$ has worst signed violation at least $0.1$, since the average of its two signed violations is exactly $0.1$. At $u=0.2$ both violations equal $0.1$. This proves optimality and incompatibility even with an unlimited actuator. When several different units occur, fix positive scaling factors for the rows before comparing violation magnitudes. This is the elementary geometry behind the HCLM minimax certificate. [HCLM, Section 4](https://arxiv.org/html/2605.22940v4#S4) · [Boyd and Vandenberghe, *Convex Optimization*](https://web.stanford.edu/~boyd/cvxbook/)

A derivative guarantee still has to survive a finite step. In one dimension take state $s=0.8$, risk $R(s)=s^2$, limit $1$ and velocity $w=-4$. The initial risk is 0.64 and its directional derivative is $2sw=-6.4$. Yet the step $\eta=0.5$ takes the state to $-1.2$ and the risk to $1.44$. Expanding this particular quadratic gives the exact next risk, $0.64-6.4\eta+16\eta^2$. The admissible nonnegative step lengths are precisely $[0,0.45]$. At $\eta=0.45$ the state hits the opposite boundary. Curvature can therefore matter even when the derivative points steeply inside the admissible region.

For a general differentiable risk, suppose its gradient is $K$-Lipschitz along the whole proposed segment in the Euclidean metric. Suppose also that the norm error of the measured gradient $\hat q$ is at most $\varepsilon$. Integrating the directional derivative along the segment and using Cauchy–Schwarz gives

$$
R(\theta+\eta w)\leq R(\theta)+\eta\hat q^\top w+
\eta\varepsilon\|w\|+\tfrac12 K\eta^2\|w\|^2.
$$

If the right-hand side falls below the declared threshold, the step meets the threshold under these assumptions. A noisy estimate of the present risk needs its own upper margin. Error in the gradient, error in the starting risk and curvature over the step have different units and occupy different places in the calculation. The operator can inspect which term prevents approval and decide whether to reduce the step or obtain better measurements.

### Following a moving limit

Feedback acquires a time dimension when a supervisor changes the limit. Let $R(t)$ be the risk along the controlled trajectory, let $\tau(t)$ be a differentiable upper limit and write $e(t)=R(t)-\tau(t)$. Suppose the controller maintains $\dot e(t)\leq-k e(t)$ throughout the interval, for a fixed $k>0$. Multiply by $\exp(kt)$ and differentiate the product. Its derivative is nonpositive, giving

$$
e(t)\leq e(0)\exp(-kt).
$$

Starting on or below the limit keeps the risk there while the inequality holds. Starting above it gives a decaying upper bound, which can stay positive at every finite time. This one-sided comparison also allows the risk to drop much faster than the limiting curve. It supplies neither an exact crossing time nor a two-sided tracking error.

For a concrete test, suppose $e=-0.04$ and $k=2$ per hour. If the limit is fixed, the inequality allows the risk to rise at up to $0.08$ per hour at that instant. If the supervisor tightens the limit at $0.10$ per hour, then $\dot R\leq-0.02$ per hour is required at the same state. The measured risk did not change between these two calculations. What changed was how much room the policy will leave an hour from now. The derivative of the specification enters the control law for precisely this reason. [HCLM, Section 4](https://arxiv.org/html/2605.22940v4#S4)

## Statistical learning: what evidence supports release?

Suppose a candidate is fixed before a fresh audit of independent low-speed faulty motor runs, drawn from the intended operating population. For each run, record one if the candidate misses the fault and zero otherwise. For $n$ such runs let $p$ be the conditional miss probability and $K_n$ the count of misses. Under a common $p$, $\Pr_p(K_n=0)=(1-p)^n$. Following zero misses, the one-sided exact 95% binomial upper limit is $1-0.05^{1/n}$. At $n=100$ the limit is about 0.0295, which exceeds a proposed 0.02 limit. At $n=149$ it is about 0.0199. The opportunity to continue collecting runs whenever the current limit looks disappointing would need an explicitly sequential analysis. A hundred overlapping windows from one motor run do not support the same hundred-trial calculation.

Information theory also distinguishes two sampling experiments. Across fresh inputs to a *fixed* encoder, an activation covariance describes how outputs vary from input to input. Across repeated *training sets*, a learned predictor can encode which sample it saw. For an explicit counterexample, draw the features independently from the same continuous distribution, and draw independent fair binary labels independently of all features. A learning rule stores the label at each observed feature value and predicts zero elsewhere. With probability one it makes zero training errors. A new feature equals a stored value with probability zero, so fresh error is $1/2$. Conditional on a trained rule, its output on a new feature is almost surely constant. A vanishing output covariance on fresh data therefore coexists with a generalisation gap of one half. Information-theoretic generalisation bounds need a justified channel linking the whole sample to the released predictor. [Xu and Raginsky, 2017](https://proceedings.neurips.cc/paper/2017/hash/ad71c82b22f4f65b9398f76d8be4c615-Abstract.html) · [HCLM, Section 4](https://arxiv.org/html/2605.22940v4#S4)

## Problems with worked answers

1. **A different engineering decision.** Suppose a second team uses a diagnostic readout $z_1+2z_2$. Which compressions from the two-feature example preserve *both* readouts on all feature vectors? **Answer.** Stacking the rows $(1,0)$ and $(1,2)$ gives a determinant of 2. Thus the joint linear map has zero kernel. Our contraction changes the second output by $2(\gamma-1)z_2$, so only $\gamma=1$ preserves it for all feature vectors. Changing who reads a signal can change the answer to an otherwise identical compression problem.

2. **Different task and probe.** Take $g=(1,1)^\top$, $h=(1,-2)^\top$, $F(\theta)=\theta_1$, $M=I_2$. Compute both rates for $w=-g-\beta Ph$. **Answer.** We have $g^\top h=-1$, $g^\top Ph=1$ and $h^\top Ph=1$. The rates are $g^\top w=-2-\beta$ and $h^\top w=1-\beta$. A general formula must retain the unprojected task contribution $-h^\top g$ in the information rate and the projected interaction $-g^\top Ph$ in the task rate. The difference matters when training loss depends on outputs absent from the probe.

3. **Changing the noise convention.** The motor features are converted to units five times as large and the readout coefficients are divided by five. Choose the reference variance that preserves both the scores and the covariance functional. **Answer.** Scores are unchanged by the reciprocal readout transformation. Covariance scales by 25, so the new reference variance must be $25\nu$. Keeping $\nu$ fixed would treat an unchanged instrument as having twenty-five times the signal-to-noise ratio in the covariance calculation.

4. **Audit the claim.** A student uses the same 149 runs to tune a threshold until the candidate misses none. Can the 0.0199 bound above support release? **Answer.** The fitted threshold is a function of these outcomes. The zero-count probability for a candidate fixed in advance no longer describes the selection procedure. Freeze the chosen threshold and audit on new independent runs, or derive a simultaneous bound covering the entire declared threshold family. Record which population supplied the faulty runs and who set the acceptable risk. These are inputs to the decision, even when the numerical computation is exact.
