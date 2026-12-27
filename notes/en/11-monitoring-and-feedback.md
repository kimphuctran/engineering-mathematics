# What changes when a control chart signals?

A textile mill measures the linear density of yarn in tex, the mass in grams per kilometre. A new sensor starts reporting unusually variable readings. Three people ask three different questions. The metrologist wants to know whether the sensor changed. The quality engineer wants the waiting time to a signal under stable production. The shift supervisor has to decide whether to inspect the instrument, adjust the process or continue production. The same curve cannot answer all three questions. This chapter develops a model in which each can be answered, or its lack of identifiability proved.

Kim Phuc Tran's research with coauthors on cumulative sum (CUSUM) charts for the coefficient of variation studies how measurement error changes chart performance. His later work on Human-Centered Learning Mechanics (HCLM) asks which changes to a learned representation are observable, what outcomes a proposed update must protect and how a finite sample can support a decision. A recurring mathematical question links those works: **which different underlying changes could have produced the same observation, and which extra observation or intervention would distinguish them?** The yarn measurements, run rule and inspection costs below are teaching examples developed for the 2026 edition. [2019 monitoring paper](https://doi.org/10.1007/s00170-019-03987-6) · [2026 HCLM preprint, version 4](https://arxiv.org/abs/2605.22940v4)

## One observed coefficient of variation, two explanations

Let $X_i$ denote the true linear density of specimen $i$, with mean $\mu>0$ and variance $\sigma^2$. A calibrated scale reports $Y_i=X_i+b+\varepsilon_i$, with a fixed offset $b$, a zero-mean error independent of $X_i$, and error variance $\tau^2$. Assume $\mu+b>0$. The observed coefficient of variation (CV) is the standard deviation divided by the mean. Thus

$$
\mathrm{CV}(Y)=\frac{\sqrt{\sigma^2+\tau^2}}{\mu+b}.
$$

With $\mu=20$, $b=0$, $\sigma=1$ and $\tau=1$ in tex, the true CV is 5% and the observed CV is about 7.07%. Holding the mean fixed, a perfectly repeatable instrument observing a process with $\sigma=\sqrt{2}$ gives the same observed CV. If both components are Gaussian, even the entire one-reading distribution agrees. Infinitely many single readings of distinct specimens can pin down the sum of variances yet leave its components unknown.

A different *design* breaks the ambiguity. Take two readings $Y_{i1}$ and $Y_{i2}$ of the very same specimen. Suppose its true density remains constant and the errors are independent across readings and from the specimen. Then

$$
\operatorname{Cov}(Y_{i1},Y_{i2})=\sigma^2,\qquad
\tfrac12\operatorname{Var}(Y_{i1}-Y_{i2})=\tau^2.
$$

The specimen cancels in the difference. Its variance survives in the covariance because it is shared by the two readings. Independent specimens, or two sensors with a common temperature bias, change the argument. A persistent offset $b$ still needs a reference specimen of known density. This is a practical reason to write down the observation map before fitting its parameters.

## From a flag to a stopping time

To expose the mechanics of a chart with memory, consider a simple runs rule. At each sampling time a fixed reference limit produces a flag $B_t$ equal to zero or one. Signal on the **second consecutive flag**. The stopping time $T$ is the sampling time of the first signal. Under a fixed operating regime suppose the flags are independent with the same probability $p$, where $0<p<1$. Before a signal, state 0 means the previous reading was clear or monitoring has just begun. State 1 means the previous reading was flagged.

For rows indexed by the present state and columns by the next transient state, the transition matrix is

$$
Q=\begin{pmatrix}1-p&p\\1-p&0\end{pmatrix}.
$$

From state 1 the missing mass $p$ goes to the absorbing signal. Starting from state 0, the chance of no signal in the first $n$ readings is $(1,0)Q^n(1,1)^\top$. Let $m_0,m_1$ be expected *additional* readings until a signal. Counting the first reading and conditioning on its result gives

$$
m_0=1+(1-p)m_0+pm_1,\qquad m_1=1+(1-p)m_0.
$$

Eliminating $m_1$ yields the zero-state average run length $\mathrm{ARL}=(1+p)/p^2$. Under the in-control regime $p_0=0.1$, $\mathrm{ARL}_0=110$ readings and the probability of signalling within ten readings is 0.080253. Following an immediate shift to $p_1=0.3$ from state 0, the corresponding values are 14.444 readings and 0.503588. The result changes if the shift arrives with a flag already pending. With a one-minute sampling interval, 110 is a mean elapsed time in minutes from startup. It supplies neither a deadline nor the probability of a signal on the next reading.

![Probability of at least one signal by a given reading for two consecutive flags. The two curves start at zero and the shifted process reaches a signal sooner.](figures/run-length-en.png)

The plotted curves follow the matrix recurrence exactly. Pair probabilities alone give the wrong answer: adjacent pairs share one flag. A CUSUM also carries state, but it accumulates signed deviations from a reference level. Its state and transition law must be derived for the chart actually used. This distinction belongs to statistical process monitoring (SPM). The statistical process control (SPC) response starts with investigation of the signal and an appropriate process action.

## Feedback, stochastic dynamics and the cost of a larger step

Suppose an independent reference measurement establishes that a scalar calibration error $x$ is observable. A proportional correction produces the idealised evolution $\dot x=-a x$ for gain $a>0$. With the Lyapunov function $V(x)=x^2/2$, the chain rule gives $\dot V=-a x^2$. Consequently $x(t)=x(0)e^{-at}$. This identifies both the state that contracts and the time scale $1/a$. It says nothing about a bias that the reference cannot see.

A stochastic version connects this calculation with a tradition used in HCLM, the analysis of noisy gradient flows. Let $W_t$ be standard Brownian motion, $s$ a constant noise amplitude, and $dx=-ax\,dt+s\,dW_t$, starting at deterministic $x_0$. Itô's formula adds a curvature term to the ordinary chain rule. If $v(t)=\mathbb E[x(t)^2]$, then

$$
v'(t)=-2av(t)+s^2,\qquad
v(t)=e^{-2at}x_0^2+\frac{s^2}{2a}(1-e^{-2at}).
$$

The mean tends to zero while the mean-square error tends to $s^2/(2a)$. For $a=0.5$ and $s=0.2$ this limiting value is 0.04. A deterministic contraction and residual variability can coexist. This scalar derivation illustrates the stochastic balance discussed in chapter 2 of Tran's industrial HCLM book. In a neural network one would need a specified potential, a well-posed process and control of the noise and curvature to make a comparable claim.

Implementation introduces a new quantity. With time step $h>0$ and independent zero-mean unit-variance innovations $\xi_k$, the Euler update is $x_{k+1}=(1-ah)x_k+s\sqrt h\,\xi_k$. Squaring and taking expectations removes the cross term under independence from the past. The mean-square recurrence is stable for $0<ah<2$, and the limiting variance is $s^2/(2a-a^2h)$. At $h=0.5$ the discrete limit is 0.045714, about 14.3% higher than the continuous limit. A proof for an ideal flow therefore needs a separate step-size argument before it applies to a running algorithm.

## Which inspection is worth buying?

A supervisor assigns probability $q=0.30$ to a process fault after reviewing an alarm. All costs below use the same unit. Acting costs 2 and averts the loss completely in this model. Continuing costs 7 if the fault is present and zero otherwise. The Bayes risk given $q$ is $r(q)=\min(2,7q)$. Acting is optimal for $q>2/7$. With the stated probability, acting immediately costs 2 in expectation.

A diagnostic result is available before the decision. Its sensitivity is 0.8 and its specificity is 0.9 conditional on the true fault state in this group of alarms. The positive branch has probability $0.30(0.8)+0.70(0.1)=0.31$ and posterior fault probability $24/31$. The negative branch has probability $0.69$ and posterior $2/23$. Act on the positive branch and continue on the negative one. The expected residual decision loss is $0.31(2)+7(0.30)(0.2)=1.04$. Information is therefore worth up to $2-1.04=0.96$ units per alarm. At an inspection price of 0.50, the policy costs 1.54 and saves 0.46 per alarm under the specified model.

This decision calculation uses the error rates **among the cases sent for diagnosis**. A factory that diagnoses only positive initial alarms observes a selected stream of labels. It cannot transfer the same numbers to all production without a sampling argument. If the result arrives after the decision deadline, its immediate operational value is zero under these action rules, even if its diagnostic accuracy is unchanged. The deadline, the person authorised to act and how a late result enters review belong in the decision specification.

## Problems with solutions

1. **Repeatability and common error.** Suppose each of the two measurement errors has variance 1 and their correlation is 0.4. Calculate one half of the variance of the difference between readings. How does it compare with the true error variance, and how could the experiment separate the two? **Solution.** The variance of the difference is $1+1-2(0.4)=1.2$. Dividing by two gives 0.6. A common environmental component disappears from the difference. Repeated measurements under separately randomised conditions, or an external reference measuring the common component, are needed to identify the total error variance.
2. **A pending flag.** A process moves to $p=0.3$ immediately after a flag. Calculate the expected additional readings until a signal. **Solution.** $m_1=1+0.7(1.3/0.09)=11.111\ldots$. Define the detection delay from the actual state at the change. Averaging over states at the change requires their distribution.
3. **Buying certainty.** Suppose a second test reveals the fault state perfectly. Compute the largest price per alarm worth paying under the same loss model and prior. **Solution.** With perfect information one acts exactly on faulty cases. Its expected action cost is $0.3(2)=0.6$, so its gross value is $2-0.6=1.4$. This is an upper bound on the gross value of any diagnostic observation for this particular choice of actions and costs.

## Research and further reading

- K. P. Tran, H. D. Nguyen, P. H. Tran and C. Heuchenne (2019). *On the performance of CUSUM control charts for monitoring the coefficient of variation with measurement errors*. International Journal of Advanced Manufacturing Technology 104, 1903–1917. [Article](https://doi.org/10.1007/s00170-019-03987-6)
- K. P. Tran, P. Castagliola, G. Celano and M. B. C. Khoo (2018). *Monitoring compositional data using multivariate exponentially weighted moving average scheme*. Quality and Reliability Engineering International 34, 391–402. Weighted memory, reference coordinates and run-length calibration are linked in this application. [Article](https://doi.org/10.1002/qre.2260)
- K. P. Tran. *Human-Centered Learning Mechanics: Control, Calibration and Governed Action for Industrial AI Decision Systems*. Springer Nature, in press. Chapters 2–4 connect stochastic dynamics, calibration and operational loss.
- K. P. Tran (2026). HCLM preprint, version 4, sections 3–4. Read the [next chapter](12-hclm-mathematical-foundations.md) for a worked development of observable change and constrained updates. [Preprint](https://arxiv.org/abs/2605.22940v4)
