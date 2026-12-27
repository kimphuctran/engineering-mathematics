# Applied probability and statistics for a winding line

Would a change to the tension controller shorten recovery after a speed step? Would an inspection alarm justify holding a production lot? Both questions arise on the same line. They require different probability calculations because different things are random. For the controller, we randomise a setting within each batch. For inspection, we sample packages from a finite lot. The numbers below are **original synthetic teaching data**. The [standard-library Python practical](../../labs/en/17_applied_statistics.py) recomputes the inspection probabilities, the paired estimates, the exact randomisation test and a prospective sample-size calculation.

## Lesson 37. Define the measurement and the sampling unit

### Eight batches, sixteen runs, eight independent contrasts

A pilot winding line can operate with baseline setting B or candidate setting C. Each material batch supplies two comparable rolls. One roll occupies the first test slot and the other the second. Before either run, an independent fair coin chooses whether B or C is used first; the other setting takes the remaining slot. Both runs receive the same prescribed speed step. Between runs the technician restores the initial speed and tension and allows the equipment to settle. This design makes the comparison insensitive to a batch effect shared by the two rolls. If the first setting changes the response of the second roll through a persistent temperature rise, that benefit is compromised.

Define the recovery time as the time from the speed step to the beginning of the first full second in which tension stays within 2% of its target. A monitor identifies the beginning retrospectively once the full second is observed. Both settings use the same event definition, clock and sample rate. All sixteen runs reached the band during the observation period. The table gives the measured durations rounded to whole seconds. A positive difference $d_i=B_i-C_i$ means a faster recovery with C.

| Batch | First setting | B (s) | C (s) | $d_i$ (s) |
|---|---|---:|---:|---:|
| 01 | B | 29 | 24 | 5 |
| 02 | C | 41 | 38 | 3 |
| 03 | C | 34 | 30 | 4 |
| 04 | B | 26 | 27 | −1 |
| 05 | C | 38 | 36 | 2 |
| 06 | B | 32 | 26 | 6 |
| 07 | B | 35 | 35 | 0 |
| 08 | C | 43 | 38 | 5 |

The 16 measured durations provide eight paired contrasts. The underlying tension readings determine each duration. Increasing the sensor sampling rate could improve timing resolution but would not produce another independently assigned roll. Treating every reading as an experimental replicate would manufacture degrees of freedom. Splitting a trace into many overlapping windows has the same problem when assessing a machine-learning predictor on future batches. Reserve complete batches before fitting the model, choosing a threshold or normalising inputs.

### What comparison does the design support?

For the two fixed test slots $j=1,2$ of batch $i$, write $Y_{ij}(B)$ and $Y_{ij}(C)$ for the durations that would be observed under each setting. Only one duration per slot is observed. With no carryover or interference, the two equally likely assignments give

$$
\mathbb{E}_{\mathrm{assign}}(d_i)
=\tfrac12\sum_{j=1}^2\{Y_{ij}(B)-Y_{ij}(C)\}.
$$

To see this, average the possible contrasts $Y_{i1}(B)-Y_{i2}(C)$ and $Y_{i2}(B)-Y_{i1}(C)$. The slot effects cancel in expectation even if the second slot usually runs warmer. Equality of times at both settings on every individual slot is a stronger statement than zero mean effect over the slots. That distinction determines the null hypothesis in Lesson 39.

The eight batches were available during one pilot week. Random assignment within them supports a causal comparison for those materials under the stated conditions. Estimating the effect over all suppliers, shifts or seasons additionally requires a sampling argument. If an operator excluded batches after a failure to recover, the sample would favour short recovery times. A future protocol could prespecify a maximum observation time, record every timeout and analyse a binary on-time endpoint or a censored time. Discarding a timeout and entering an exact time equal to the limit are both consequential choices.

### Worked checks

1. **Precision of the clock.** A student claims 100 readings per second imply 100 independent observations per second about the setting effect. **Solution.** The setting was assigned once to a roll. The readings help locate one recovery time. For uncertainty about the paired effect, retain the batch as the unit. Quantisation or timing uncertainty can be modelled separately if important.
2. **Assignment versus sampling.** An operator proposes always running C second to save setup time. What would change? **Solution.** Setting and position would coincide. A second-slot warm-up effect could masquerade as an improvement. The fair coin removes this systematic assignment in expectation. Independently drawing new batches across shifts addresses a different question about the target production population.

## Lesson 38. Lot inspection, operating characteristics and Bayes' rule

### An exact calculation for a finite lot

The same line ships lots of $N=40$ packages. Define an affected package as one failing a prespecified winding-quality criterion under a reference inspection. An inspector samples $n=8$ distinct packages uniformly without replacement and holds the lot if at least two sampled packages are affected. For this calculation classification by the reference inspection is exact. Let $K$ be the number of affected packages in the entire lot and $X$ the number in the sample. Conditional on $K$, the sample space is the $\binom{40}{8}$ equally likely subsets. Count the subsets with $x$ affected packages to obtain

$$
P(X=x\mid K)=\frac{\binom Kx\binom{40-K}{8-x}}{\binom{40}{8}},
\qquad A(K)=P(X\le1\mid K).
$$

A binomial coefficient with an impossible count contributes zero. The acceptance probability $A(K)$ as a function of $K$ is called the operating characteristic. Replenishing inspected packages before each draw would give a different sampling law. Here every observation depletes the remaining lot.

| Affected $K$ out of 40 | Probability of hold | Probability of acceptance |
|---:|---:|---:|
| 0 | 0.000000 | 1.000000 |
| 2 | 0.035897 | 0.964103 |
| 6 | 0.344203 | 0.655797 |
| 10 | 0.659176 | 0.340824 |
| 40 | 1.000000 | 0.000000 |

For $K=2$, a hold requires that both particular affected packages appear. Their inclusion probability is $(8/40)(7/39)=0.035897$. For $K=10$, the plan accepts over one third of lots despite one quarter of their contents being affected. The operating characteristic exposes both the cost to a producer whose lot is held and the risk to a customer receiving an accepted lot.

### Reverse the conditioning before making a decision

Suppose, for a specified production population, exactly 20% of lots are high-burden with $K=10$ and the remaining 80% have $K=2$. These are scenario assumptions about complete lots, unrelated to the eight pilot batches. Let $H$ denote the high-burden class and $R$ a hold. Total probability and Bayes' rule give

$$
P(R)=0.2P(R\mid H)+0.8P(R\mid H^c)=0.160553,\qquad
P(H\mid R)=\frac{0.2P(R\mid H)}{P(R)}=0.821131.
$$

Among accepted lots the corresponding high-burden probability is 0.081202. An acceptance reduces the estimated risk but leaves some genuinely high-burden lots. Lowering the high-burden prevalence from 20% to 5%, while retaining the two conditional inspection probabilities, reduces $P(H\mid R)$ to 0.491472. Transporting a classifier or alarm to a lower-prevalence site can change the meaning of its alerts in this way.

### Worked checks

1. **Action under asymmetric loss.** Suppose a complete reinspection costs 2 units and removes an avoidable loss of 10 units exactly when the lot is high-burden. All other consequences are equal. **Solution.** Given the inspection outcome, reinspection is preferable when $10P(H\mid\text{outcome})>2$. At 20% prevalence, reinspect held lots (expected avoided loss 8.21) and release accepted lots (0.81). Real capacities and imperfect reinspection would change this policy.
2. **Convenience sampling.** All eight packages come from the top of a pallet, where the supplier tends to place the newest rolls. Does the table still apply? **Solution.** Uniformly random subsets underlie the counting argument. If affected packages cluster by production time, the top-layer sample may over- or under-represent them. Draw from a recorded random list of all 40 positions, or prespecify a stratified design and calculate its own operating characteristic.

## Lesson 39. Estimate an effect, test a sharp null and plan replication

### A mean effect and a future batch answer different questions

The eight recovery differences sum to 24 s, with mean $\bar d=3$ s. Their squared deviations from 3 sum to 44 s². The sample standard deviation is $s_d=\sqrt{44/7}=2.5071$ s and the standard error is $s_d/\sqrt8=0.8864$ s. Under a model of independent, identically distributed normal batch differences, the Student statistic $(\bar d-\mu_d)/(s_d/\sqrt8)$ has seven degrees of freedom. Using the 0.975 quantile 2.3646 gives a two-sided 95% interval for the population mean effect of

$$
\bar d\ \pm\ 2.3646s_d/\sqrt8=[0.904,5.096]\,\mathrm{s}.
$$

The coverage statement describes repeated samples under that model. The observed discrete, rounded data and small batch count make the normal assumption an approximation for this example. The interval includes average improvements below a hypothetical 2 s engineering requirement. To predict the difference on a single new independent batch from the same model, add its own variance to the uncertainty in estimating the mean. The prediction interval is $\bar d\pm2.3646s_d\sqrt{1+1/8}=[-3.288,9.288]$ s. An overall mean improvement coexists with possible deterioration on an individual batch.

### An exact assignment test

Under the sharp null that the setting changes no slot's duration, the observed signs can be independently reversed by swapping the two assignments in each batch. All $2^8=256$ sign patterns are equally likely by the actual assignment rule. Use $|\sum_i d_i|$ as a prespecified two-sided statistic; dividing by eight gives the same ordering. Include equality in the tail so the observed assignment counts. The absolute magnitudes sum to 26. To reach a signed sum of at least the observed 24, the magnitudes assigned a negative sign must sum to at most 1. The unique nonzero options are to flip none or to flip the magnitude 1. The zero-difference pair supplies two assignments for each option. Counting the mirror tail gives $2(2)(2)=8$ extreme assignments, hence $p=8/256=0.03125$.

The calculation uses the randomisation itself and needs no normal distribution for the durations. Its premises include compliance with assignment and absence of carryover. Exactly four baseline-first pairs happened to occur. If the design had *required* four baseline-first pairs, only $\binom84=70$ assignments would be possible and enumeration would have to follow that restriction. The computed probability is conditional on the sharp null. It gives neither the probability that the null is true nor an engineering guarantee on how many seconds will be saved.

### Design an independent confirmation

For an operational endpoint, define a success as a new independent batch with observed $d_i\ge2$ s, retaining ties at 2 as successes. The estimand is now the chance $p$ of meeting this threshold over the intended production population. Six pilot batches succeeded. To plan a *future* single-stage study, assume independent representative batches, a common success probability and a fixed protocol. Reject $p\le0.5$ for at least $k$ successes among $m$ batches. The rejection probability at $p$ is the upper binomial tail. It increases with $p$, so checking $p=0.5$ controls size over the entire null.

At $m=8$, requiring seven successes gives size 0.035156 and power only 0.367081 when $p=0.75$. Searching increasing $m$ and taking the smallest integer $k$ with size at most 0.05 for each $m$ gives the first plan with at least 80% power at $p=0.75$: **23 new batches, reject at 16 successes**, size 0.046570 and power 0.803697. The published plan fixes the sample size before observation. Rechecking significance after every convenient batch would be a different procedure. Dependence between batches from one shift would invalidate the binomial calculation unless the design or model accounted for it.

### Worked checks

1. **A claim stronger than the evidence.** Can the pilot justify “every batch saves two seconds”? **Solution.** Batch 04 was one second slower and batch 07 showed no difference. The mean-effect interval extends below two, the prediction interval extends below zero and the exact test addresses a sharp zero-effect null. None establishes a uniform minimum benefit.
2. **Audit the replication rule.** Sixteen successes in 23 new batches trigger rejection. Is 15 sufficient because $15/23>0.5$? **Solution.** The cutoff controls a tail probability under the null. The observed fraction alone does not determine that probability; the prespecified rejection region begins at 16. Recalculating the rule after seeing 15 would change its type-I error.
3. **Choosing an analysis for deployment.** A manager needs tomorrow's lot-release policy and a scientist needs evidence on controller recovery. Which outputs belong in each report? **Solution.** The release decision needs the sampling design, conditional hold rates, the local class prevalence and action losses. The recovery study needs its assignment protocol, paired estimates, uncertainty, timeouts and the target batch population. They can support the same production decision only after stating how changing the controller changes package quality; these data did not measure that link.
