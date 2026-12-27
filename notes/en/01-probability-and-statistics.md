# Part I. Probability and statistics for engineers

An inspection station records whether each component triggers an alarm. Probability starts with a model of the process and predicts how many alarms we might see. Statistics works in the other direction, using a finite sample to estimate a property of the process or test a claim about it. The five lessons use illustrative data that can be checked by hand and with the [Python lab](../../labs/en/01_probability_and_statistics.py).

## Lesson 1. Conditional probability and diagnosis with Bayes' formula

### Which rate are we measuring?

A sensor detects 95% of defective components. An operator wants to know what percentage of the components in the reject bin are actually defective. The two questions have different denominators. Let $D$ denote a defect and $A$ an alarm. For the population of components passing through the station under a specified operating condition,

$$
P(D\mid A)=\frac{P(D\cap A)}{P(A)},\qquad P(A)>0.
$$

When $P(D)>0$, the same joint probability can be written as $P(D\cap A)=P(A\mid D)P(D)$. Partitioning the population into $D$ and its complement $D^c$ gives $P(A)=P(A\mid D)P(D)+P(A\mid D^c)P(D^c)$. Combining these identities yields Bayes' formula. Write $\pi=P(D)$ for the incoming defect rate, $s=P(A\mid D)$ for sensitivity and $f=P(A\mid D^c)$ for the false-positive rate. Then

$$
P(D\mid A)=\frac{s\pi}{s\pi+f(1-\pi)}.
$$

### Worked example at the inspection station

Suppose 1% of incoming components have a defect, sensitivity is 95% and the false-positive rate is 3%. In 10,000 components, we expect 100 defective and 9,900 sound components. The station should flag about 95 in the first group and 297 in the second. The required probability is $95/(95+297)=0.24235$. Roughly 24 of every 100 components in the reject bin have a defect. This fraction depends on the incoming stream even when the sensor characteristics $s$ and $f$ remain fixed.

Another way to check the calculation is through odds. If $0<\pi<1$ and $f>0$, the posterior odds equal the prior odds multiplied by the likelihood ratio $s/f$. One alarm in this example multiplies the odds by $0.95/0.03$. To multiply by the same factor again after a second alarm, the two readings must have the same sensitivity and false-positive rate and be independent **conditional on each true state**. Two algorithms that examine the same scratch in an image may both misclassify it. This possibility matters when combining their outputs.

### From evidence to an action

A probability describes what the station has learned. Turning that information into a decision requires a loss for each action and each possible state of the part. Suppose a sound part diverted for rework costs $C_{\mathrm{FP}}$ and a defective part released to the customer costs $C_{\mathrm{FN}}$. Set the losses of the two correct decisions to zero. For an observation $x$ with posterior defect probability $q(x)$, the expected loss of diversion conditional on $x$ is $C_{\mathrm{FP}}[1-q(x)]$. The corresponding loss of release is $C_{\mathrm{FN}}q(x)$. Diversion minimises conditional expected loss precisely when

$$
q(x)\ \ge\ \frac{C_{\mathrm{FP}}}{C_{\mathrm{FP}}+C_{\mathrm{FN}}}.
$$

At equality either action has the same expected loss. To see why these local comparisons also give the best overall rule, partition production by the possible readings. The overall expected loss is a weighted sum of the conditional losses, and the weights are the probabilities of observing the readings. Choosing the smaller term within each group minimises the sum. This proof assumes the actions available for one part do not depend on what was done with earlier parts. A fixed number of rework slots per shift couples the decisions. Under that constraint the expected saving from each diversion becomes an input to an allocation problem.

The same threshold can be expressed on an evidence scale. Let $g_1(x)$ and $g_0(x)$ denote the mass functions of a discrete reading in the defective and sound populations, respectively. Their ratio $\Lambda(x)=g_1(x)/g_0(x)$ is a likelihood ratio where the denominator is positive. For a continuous reading use the corresponding densities with respect to the same measurement scale. Bayes' formula gives posterior odds equal to prior odds times $\Lambda(x)$. With positive losses and $0<\pi<1$, the diversion threshold on this scale is

$$
\Lambda(x)\ \ge\ \frac{C_{\mathrm{FP}}}{C_{\mathrm{FN}}}\frac{1-\pi}{\pi}.
$$

Thus an identical sensor reading can legitimately lead to different decisions on two production lines. Moving a probability threshold is justified by a change in relative cost. Changing the probabilities assigned to a score may also be necessary when the base rate changes.

### Worked case: an image classifier deployed on a low-defect line

During development, a camera team balanced its training and calibration data so that half the parts were defective. In this population a particular high-score band has posterior probability $0.80$. Assume the probability of falling in that band *within each true class* stays the same on deployment. The calibration posterior odds are $0.80/0.20=4$. Dividing by the calibration prior odds of 1 gives likelihood ratio 4 for the band. If only 2% of parts on the deployment line are defective, the posterior odds become $4(0.02/0.98)$, and the deployment posterior is $0.08/(0.98+0.08)=0.07547$. The conditions of this calculation are commonly called prior probability shift or label shift.

Suppose diversion of a sound part costs 3 units while release of a defective part costs 50. The posterior threshold is $3/53=0.05660$. In the high-score band, diversion has conditional expected loss $3(1-0.07547)=2.7736$ units and release has loss $50(0.07547)=3.7736$ units. The expected saving is one unit per part in that band. If the deployment defect rate later falls to 0.5%, the same band has posterior $0.02/(0.995+0.02)=0.01970$, below the threshold. This reversal can be checked without retraining the camera, provided the class-conditional band frequencies remain stable.

A count table provides an independent audit. Suppose 60% of defective parts and 15% of sound parts fall in the high band, giving the required ratio of four. Among 10,000 deployment parts at 2% prevalence, the expected high-band counts are 120 defective and 1,470 sound. Their fraction $120/1590$ reproduces the corrected posterior. The low band contains 80 defective and 8,330 sound parts, making release preferable there. Diverting only the high band gives expected total loss $1470(3)+80(50)=8410$ units per 10,000 parts. Releasing every part costs $200(50)=10000$ units. The difference of 1,590 units agrees with the expected saving per high-band part.

**Practical.** Before applying this correction to a deployed model, reconstruct its original odds from a calibration cohort and record how parts were selected for inspection. Select a fresh, labelled sample on the line. Compare the *within-class* high-band frequencies with 0.60 and 0.15, allowing for sampling error. A new light source that makes scratches visible in sound parts may change the second frequency. A base-rate correction alone cannot repair that change. To reproduce the cost calculation in the [lab](../../labs/en/01_probability_and_statistics.py), use `prior_shift_posterior` and evaluate both actions at the returned probability.

### Exercises and solutions

1. A change of supplier raises the incoming defect rate to 4%. Sensor characteristics stay the same. What proportion of the new reject bin would you expect to be defective?
2. Return to the 1% defect rate. A component triggers alarms on two readings. Calculate the probability of a defect if the readings are conditionally independent. Repeat the calculation when the software simply copies the first reading.

**Solutions.** (1) In 10,000 components the expected counts are $400(0.95)=380$ true alarms and $9600(0.03)=288$ false alarms. The requested proportion is $380/668=56.89\%$. (2) Under conditional independence substitute $s^2$ and $f^2$ for $s$ and $f$ to obtain $91.01\%$. With a copied result, observing two alarms is exactly the event $A$, which gives $24.23\%$. Vary the first argument of `posterior_alarm` in the [lab](../../labs/en/01_probability_and_statistics.py) to explore the effect of the incoming defect rate.

### Further exercises and solutions

3. **Transporting an enriched score.** A score band has defect probability 0.90 in a development cohort that is 25% defective. On a new line the defect rate is 1%. Within-class band frequencies are stable. A false diversion costs 5 units and a missed defect costs 15. Choose an action for a part in the band.
4. **More than two states.** Before a vibration alarm, the probabilities of normal operation, swarf contamination and bearing wear are 0.90, 0.08 and 0.02. The alarm probabilities in the three states are 0.04, 0.60 and 0.90. After an alarm, what are the three posterior probabilities? How much expected loss could a perfect intervention avert if contamination costs 12 units and wear costs 40?

**Solutions.** (3) The development posterior odds are 9, while the development prior odds are $1/3$. The evidence ratio is 27. On deployment the posterior odds are $27/99$, so the posterior probability is $27/126=0.21429$. The threshold $5/(5+15)=0.25$ exceeds this value. Release has expected loss $15(0.21429)=3.2143$ against $5(0.78571)=3.9286$ for diversion. (4) Multiply each prior by its alarm probability. The resulting joint probabilities are 0.036, 0.048 and 0.018, with sum 0.102. Normalising gives $6/17,8/17,3/17$. The expected avoidable loss is $(8/17)12+(3/17)40=216/17=12.71$ units. An intervention with a fixed cost above that amount would increase expected loss under these assumptions.

## Lesson 2. Random variables and the choice of distribution

### From a measured quantity to a probability model

Let $X$ count defects in a sample, and let $T$ denote the time from machine startup to the first stoppage. For discrete $X$, sum $P(X=k)$ over the counts of interest. For continuous $T$ with density $f_T$, calculate $P(a<T\le b)=\int_a^b f_T(t)\,dt$. A time density has units of inverse time. If time is measured in hours, integrating the density with respect to hours produces a probability.

Suppose $n$ inspections are independent and each component has defect probability $p$. Exactly $k$ defects can occupy $\binom nk$ different sets of positions. Each arrangement has probability $p^k(1-p)^{n-k}$, so

$$
P(X=k)=\binom nk p^k(1-p)^{n-k},\qquad k=0,\ldots,n.
$$

Writing $X$ as a sum of $n$ defect indicators gives $E(X)=np$. Independence allows their variances to add, yielding $\operatorname{Var}(X)=np(1-p)$. Simple random sampling without replacement from a finite lot containing exactly $K$ defective components out of $N$ makes the indicators dependent. In that case the probability of precisely $k$ defects is $\binom Kk\binom{N-K}{n-k}/\binom Nn$ for feasible $k$.

### Worked example in lot acceptance

Accept the lot if at most one defect appears in ten independent inspections. When $p=0.02$, the acceptance probability is

$$
P(X\le 1)=0.98^{10}+10(0.02)0.98^9=0.983822.
$$

About 98.38% of samples will lead to acceptance under this operating condition. To assess the same rule under a poorer process, calculate the acceptance probability at the new $p$. At $p=0.20$, it is still $0.8^{10}+2(0.8)^9=0.37581$. An acceptance rate becomes informative when its associated process defect rate is specified.

When $n$ is large and $p$ small with $np$ close to a constant, a Poisson variable of mean $\lambda=np$ provides an approximation. In this example it gives $P(X\le1)=e^{-0.2}(1+0.2)=0.982477$. The approximate and exact probabilities differ by about $0.00135$ in absolute terms.

### Sampling a sizeable fraction of a finite lot

The binomial and hypergeometric models can give noticeably different operating characteristics even at the same defect fraction. Consider a tray of $N=40$ valves with exactly $K=8$ defects. An inspector takes $n=5$ valves without replacement and accepts only if all five are sound. The probability of acceptance is $\binom{32}{5}/\binom{40}{5}=0.30604$. Independent sampling at $p=8/40$ gives $0.8^5=0.32768$. The difference has a physical direction. After each sound draw, a slightly larger proportion of the remaining tray is defective.

One can see the same dependence in the variance. For two distinct draws, let $I_i$ and $I_j$ be the defect indicators. By symmetry each has mean $p=K/N$. Counting ordered pairs gives $E(I_iI_j)=K(K-1)/[N(N-1)]$. Subtracting $p^2$ yields $\operatorname{Cov}(I_i,I_j)=-p(1-p)/(N-1)$. There are $n(n-1)$ ordered off-diagonal terms in the variance of their sum, so

$$
\operatorname{Var}(X)=np(1-p)\frac{N-n}{N-1}.
$$

The final factor is the finite-population correction for the variance. It is $35/39$ for the valves, giving variance $0.71795$ against the binomial value $0.8$. Inspecting all $N$ valves makes the count exactly $K$, and the formula gives zero variance. The same calculation describes a mini-batch drawn without replacement from a fixed labelled dataset when the quantity counted is the number of examples of one class. It describes variation across batches drawn from that dataset. Variation across newly produced lots is a separate source of uncertainty.

### Counting stoppages, timing the wait and measuring a tolerance

A rate alone does not determine a probability distribution. In a homogeneous Poisson process with rate $r$, counts in disjoint intervals are independent and a count over duration $t$ is Poisson with mean $rt$. In particular $P(N(t)=0)=e^{-rt}$. If $T$ is the waiting time from the start to the next event, $T>t$ precisely when $N(t)=0$. Thus $P(T>t)=e^{-rt}$, and differentiating the cumulative distribution gives density $re^{-rt}$ for $t\ge0$. Direct integration of the survival curve gives $E(T)=1/r$. Dividing $P(T>s+t)$ by $P(T>s)$ proves the memoryless property. In practice one can check whether counts have much larger variance than their mean over comparable windows. A common cause of excess variance is a rate that varies with the product or shift. The mean alone cannot distinguish this explanation from clustering of events.

For a continuous dimension measured as $W=\mu+\sigma Z$ with $Z$ standard normal, a tolerance interval $[a,b]$ has probability $\Phi((b-\mu)/\sigma)-\Phi((a-\mu)/\sigma)$. A shaft diameter with mean 10.00 mm and standard deviation 0.05 mm falls between 9.90 and 10.10 mm with probability $\Phi(2)-\Phi(-2)=0.95450$. This model specifies the entire shape of the distribution. A tolerance calculation can be badly wrong when a second machine adds a shoulder to the distribution, even if an estimate of the overall variance is precise. Keeping the original measurements alongside pass/fail indicators makes such a problem easier to diagnose.

### Worked case: learning a failure probability from binary labels

Twelve independent start-up tests at one operating setting give three failures. Write $y_i=1$ for failure and suppose the model predicts the same $q$ for all twelve. The probability of the observed ordered labels is $L(q)=\prod_i q^{y_i}(1-q)^{1-y_i}$. Grouping by outcome gives $q^3(1-q)^9$. If only the count is observed a binomial coefficient also appears, but it does not depend on $q$ and therefore does not affect the fitted value. Taking a logarithm converts the product to a sum. Dividing the negative logarithm by 12 yields binary cross-entropy, expressed in natural-log units per test,

$$
H(q)=-\frac{3}{12}\log q-\frac{9}{12}\log(1-q).
$$

For $0<q<1$, differentiating gives $H'(q)=(q-0.25)/[q(1-q)]$. The loss falls up to $q=0.25$ and rises thereafter, so $q=0.25$ uniquely minimises it. At $q=0.10$, $0.25$ and $0.50$, the losses are respectively $0.65467$, $0.56234$ and $0.69315$. A model assigning $q=0$ gives infinite loss as soon as one failure is observed. In a classifier the forecast varies with the features: replace each occurrence of $q$ by the model's $q_i$ before summing. The product likelihood then uses conditional independence of the labels given their features. Ten crops from one defective image usually provide less independent evidence than ten images from different components.

**Practical.** In the [lab](../../labs/en/01_probability_and_statistics.py), use `bernoulli_log_loss` with the twelve outcomes. Compare the constant forecasts 0.25 and 0.10, then replace one of the nine successes of the *device* by a failure. The revised optimum is $4/12$, because the label denoting failure is a statistical success for the Bernoulli count. Record which physical event has been coded as 1 before interpreting the output.

### Exercises and solutions

1. A lot of 12 components contains exactly 3 defectives. Select two components uniformly without replacement. Calculate the probability that both pass, then compare with sampling with replacement.
2. Suppose stoppages follow a homogeneous Poisson process with rate $0.2$ per hour. Given that the machine has run for 2 hours without stopping, what is the probability that it runs a further 3 hours without a stop?

**Solutions.** (1) Without replacement the probability is $(9/12)(8/11)=6/11$. With replacement it is $(9/12)^2=9/16$. (2) The probability of no stop in $t$ hours is $e^{-0.2t}$. The conditional probability is $e^{-0.2(5)}/e^{-0.2(2)}=e^{-0.6}=0.54881$. This property depends on the constant-rate model. Wear that increases with age can call for a different lifetime model. Use `binomial_range` in the [lab](../../labs/en/01_probability_and_statistics.py) to calculate points for a plot of acceptance probability against $p$.

### Further exercises and solutions

3. **Stops within a maintenance window.** Stoppages follow a homogeneous Poisson process with rate 0.5 per hour. In a 4-hour window, find the probability of at least two stops. Compare it with the probability that the *first* stop occurs during those four hours.
4. **Tolerances after a mean shift.** Use the normal diameter model above. Tool wear shifts the mean to 10.05 mm while leaving the standard deviation at 0.05 mm. Calculate the new pass probability and the expected number of rejected shafts in a production run of 1,000.

**Solutions.** (3) The 4-hour count has mean 2. Hence $P(N\ge2)=1-e^{-2}(1+2)=0.59399$. The first stop occurs within the window with probability $P(N\ge1)=1-e^{-2}=0.86466$. The difference $2e^{-2}$ is the probability of exactly one stop. (4) The standardised lower and upper limits are $-3$ and $1$. Thus the pass probability is $\Phi(1)-\Phi(-3)=0.83999$. The expected rejection count is about $1000(1-0.83999)=160$. Independence is needed for a binomial distribution of the count, whereas linearity of expectation is enough for its mean.

## Lesson 3. Dependence, sample means and the central limit theorem

### Two indications on one component

Two probes inspect different faces of a component. Let $X$ and $Y$ equal 1 when their respective probes flag a defect, and 0 otherwise. Suppose the joint probabilities for $(X,Y)=(0,0),(1,0),(0,1),(1,1)$ are $0.90$, $0.03$, $0.05$ and $0.02$. Summing over the other variable gives the marginal probabilities $P(X=1)=0.05$ and $P(Y=1)=0.07$. Independence would give a probability $0.05(0.07)=0.0035$ for two alarms. The model assigns a substantially larger probability to that event.

Covariance is defined as $E[(X-E(X))(Y-E(Y))]$. Expand the product and apply linearity of expectation to obtain

$$
\operatorname{Cov}(X,Y)=E(XY)-E(X)E(Y),\qquad
\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)+2\operatorname{Cov}(X,Y).
$$

The product $XY$ equals 1 precisely when both probes raise an alarm. Substitution gives covariance $0.0165$, expected alarms per component $0.12$, and variance of the count $0.1456$. Ignoring dependence understates the variance by $0.033$. More generally, zero covariance rules out a linear association as measured by covariance. For example, if $U$ is uniform on $[-1,1]$, then $E(U)=E(U^3)=0$ and $\operatorname{Cov}(U,U^2)=0$, even though knowing $U$ determines $U^2$.

### Averaging repeated observations

Let $W_1,\ldots,W_n$ be independent and identically distributed with mean $\mu$ and finite variance $\sigma^2>0$. Their sample mean $\bar W=n^{-1}\sum_i W_i$ has expectation $\mu$ and variance $\sigma^2/n$. The central limit theorem states that $\sqrt n(\bar W-\mu)/\sigma$ converges in distribution to the standard normal as $n$ grows. If each $W_i$ is normal, the normal distribution of the mean is exact for every $n$. For skewed distributions or processes with extremely rare observations, assess the approximation at the sample size and in the tail region of interest.

Suppose independent package masses have mean 500 g and standard deviation 4 g. For $n=64$, the standard error of the mean is $4/\sqrt{64}=0.5$ g. A sample mean of 501 g is two standard errors above the process mean. The normal approximation gives $P(\bar W>501)\approx 1-\Phi(2)=0.02275$, where $\Phi$ is the standard normal cumulative distribution function. If consecutive packages share the same machine adjustment, covariance between package masses can also contribute to the variance of their mean.

### Decomposing variability by production regime

Suppose a reading $Y$ comes with a production regime $G$, such as the shift that produced the part. For a finite set of regimes with probabilities $w_g$, write $\mu_g=E(Y\mid G=g)$ and $\sigma_g^2=\operatorname{Var}(Y\mid G=g)$. Expanding the population mean as a sum over the regimes gives $\mu=\sum_gw_g\mu_g$. To decompose variance, write $Y-\mu=(Y-\mu_g)+(\mu_g-\mu)$ within regime $g$. When the square is averaged conditionally on that regime, its cross term vanishes because $E(Y-\mu_g\mid G=g)=0$. Averaging over regimes therefore gives the law of total variance:

$$
\operatorname{Var}(Y)=\sum_g w_g\sigma_g^2+\sum_g w_g(\mu_g-\mu)^2.
$$

The first term measures within-regime variation. The second measures the variation of the regime means. An engineer can reduce the first term by improving the repeatability of a sensor; if offsets differ between shifts, the second may survive that improvement. Keeping the shift identifier makes these distinct explanations testable.

**Worked case.** A process runs in a stable regime 75% of the time and a high-load regime 25% of the time. A vibration score in the stable regime has mean 20 and variance 1. In high load its mean is 24 and its variance is 9. The unconditional mean is $0.75(20)+0.25(24)=21$. The average within-regime variance is $0.75(1)+0.25(9)=3$. The variance of the regime means is $0.75(20-21)^2+0.25(24-21)^2=3$. A randomly timed observation therefore has variance 6.

Four readings are now taken in one short window with a common, randomly selected regime. Suppose they are independent *given that regime*. The conditional variance of their mean is $\sigma_g^2/4$, while its conditional mean is still $\mu_g$. Applying the decomposition to the window average gives $3/4+3=3.75$. Taking four readings in independently selected windows, each with a fresh regime, would instead give $6/4=1.5$. The two experiments have the same number of readings and the same marginal distribution for each reading. Their different precision comes entirely from sampling design. A validation set consisting of many records from three machines likewise cannot establish how a model performs across a large population of machines without assumptions about variation between machines.

### What the law of large numbers adds to the central limit theorem

For a mean of independent, identically distributed measurements with finite variance $\sigma^2$, Chebyshev's inequality gives

$$
P(|\bar W-\mu|\ge\epsilon)\le\frac{\sigma^2}{n\epsilon^2}\quad(\epsilon>0).
$$

To prove the inequality, observe that the nonnegative random variable $(\bar W-\mu)^2$ is at least $\epsilon^2$ on the event in question. Its expectation must therefore be at least $\epsilon^2$ times that event's probability. Substituting $\operatorname{Var}(\bar W)=\sigma^2/n$ completes the proof. The bound tends to zero at every fixed tolerance: this is a finite-variance proof of the weak law of large numbers. The central limit theorem additionally describes the shape of the fluctuations on the shrinking $1/\sqrt n$ scale. Neither result removes systematic bias. If every balance has a fixed offset of 2 g, the sample mean concentrates around the offset mean and can become a very precise estimate of the wrong quantity.

### Covariance in a two-feature learning model

A learning algorithm records two centred sensor features $X$ and $Z$, with variances 4 and 9 and covariance 3. The covariance matrix is symmetric, and for any vector of weights $a$, $\operatorname{Var}(a^\top V)=a^\top\Sigma a$ with $V=(X,Z)^\top$. Expand the variance of the weighted sum to verify the expression, including both off-diagonal terms. Since a variance is nonnegative, every legitimate covariance matrix is positive semidefinite. For the linear predictor $2X-Z$ the variance is $4(4)+9-4(3)=13$. Treating the features as independent would instead give 25.

Standardising the variables divides $X$ by 2 and $Z$ by 3. The resulting features each have variance one and their covariance is $3/(2\cdot3)=0.5$, the original correlation. Standardisation alone therefore leaves a genuine association in the data. In standardised coordinates the unit-length direction $(1,1)/\sqrt2$ has variance $1.5$, while $(1,-1)/\sqrt2$ has variance $0.5$. The calculation reveals how one common source of movement could account for 75% of total standardised variance. It says nothing about which direction predicts product quality: the target variable has not yet entered the calculation.

**Practical.** Design the split before scaling features. Estimate means and standard deviations from training windows, carry those constants to validation windows, and keep each physical window together. If the training mean and standard deviation of a feature are 20 and 2, the validation reading 24 receives standardised value 2. Recentering that validation window at its own mean could erase a regime shift that will matter in deployment. Use `mixture_variance` in the [lab](../../labs/en/01_probability_and_statistics.py) to determine which variance component survives when the number of readings in a window grows.

### Exercises and solutions

1. Return to the two-probe example. Find the probability of at least one alarm. Why does it differ from the expected number of alarms per component?
2. Each of sixteen measurements has standard deviation 2 g. Every pair of distinct measurements has correlation $0.1$. Find the standard error of their mean.

**Solutions.** (1) The probability of at least one alarm is $1-0.90=0.10$. The expected count is $0.12$ because the two-alarm event, of probability $0.02$, contributes one extra alarm. (2) Write the variance of the sum and divide by $16^2$. There are 16 variance terms of 4 and $16(15)$ covariance terms of $0.4$. Thus $\operatorname{Var}(\bar W)=4[1+15(0.1)]/16=0.625$ g$^2$, which gives a standard error of $0.791$ g. The independence assumption would give only $0.5$ g. Verify the two-indicator calculation with `paired_flags` in the [lab](../../labs/en/01_probability_and_statistics.py).

### Further exercises and solutions

3. **Which unit should be resampled?** Two operating regimes occur with probabilities 0.6 and 0.4. Their means are 4 and 9 and their variances are 4 and 9, respectively. Compare the variance of ten conditionally independent readings averaged within one common regime with the variance of ten readings from independently selected regimes.
4. **Planning with a distribution-free bound.** Independent package masses have standard deviation 4 g. Find a sufficient sample size to make $P(|\bar W-\mu|\ge1\,\mathrm{g})\le0.05$ by Chebyshev's inequality. Compare with a normal-model design using 1.96.

**Solutions.** (3) The overall mean is 6. The average within-regime variance is $0.6(4)+0.4(9)=6$, and the between-regime variance is $0.6(4-6)^2+0.4(9-6)^2=6$. The shared-regime design gives $6/10+6=6.6$, while the fresh-regime design gives $(6+6)/10=1.2$. Bootstrap resampling of individual records within a single regime cannot recover the between-regime component. (4) The bound is $16/n$, so $n=320$ suffices. With an exactly normal model one can use $1.96(4)/\sqrt n\le1$ and round up to 62. The latter design uses the normal shape of the mean. Chebyshev's larger guarantee uses only finite variance and the sampling assumptions.

## Lesson 4. Estimation and measurement precision

### Why estimate variability as well as a mean?

An engineer measures diameters during shaft calibration and uses $\bar x$ to estimate the process mean $\mu$. The result depends on the sample. For independent and identically distributed observations with finite variance, $\bar X$ is an unbiased estimator of $\mu$. To estimate $\sigma^2$, use $S^2=\sum_i(X_i-\bar X)^2/(n-1)$ for $n\ge2$. To see why the denominator is $n-1$, write

$$
\sum_{i=1}^{n}(X_i-\bar X)^2=
\sum_{i=1}^{n}(X_i-\mu)^2-n(\bar X-\mu)^2.
$$

The right side has expectation $n\sigma^2-\sigma^2$. The estimated standard error of the mean is $s/\sqrt n$, smaller than the standard deviation of individual components for $n>1$ and $s>0$. Both quantities have the same units, but describe different sources of variation in dimensional control.

### A Student interval for a mean

For an independent random sample from a normal population with unknown $\sigma$, the quantity $T=(\bar X-\mu)/(S/\sqrt n)$ has a Student $t$ distribution with $n-1$ degrees of freedom. Starting with $P(-t_{1-\alpha/2,n-1}\le T\le t_{1-\alpha/2,n-1})=1-\alpha$, solve the inequality for $\mu$ to obtain the interval

$$
\bar x\ \pm\ t_{1-\alpha/2,n-1}\frac{s}{\sqrt n}.
$$

Five measured diameters are 50.1, 49.9, 50.0, 50.2 and 49.8 mm. Their mean is 50.000 mm, and the sum of squared deviations is 0.10 mm$^2$, giving $s=\sqrt{0.10/4}=0.1581$ mm. Using $t_{0.975,4}=2.7764$, the 95% confidence interval is $[49.8037,\,50.1963]$ mm. Under the sampling assumptions, about 95% of intervals obtained by repeating this entire procedure would contain the true mean. To assess compliance of individual shafts with tolerances, we also need the spread of individual diameters.

### An interval for a proportion

For $k$ defects in $n$ independent Bernoulli trials with a common probability, the point estimate is $\hat p=k/n$. With few defects, a symmetric interval around $\hat p$ can extend outside $[0,1]$. The Wilson interval consists of values of $p$ satisfying $|\hat p-p|\le z\sqrt{p(1-p)/n}$, where $z$ is the normal critical value for a two-sided interval. Solving this quadratic inequality gives the endpoints

$$
\frac{\hat p+z^2/(2n)\ \pm\ z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)}}{1+z^2/n}.
$$

For 2 defects in 20 inspections, $\hat p=0.10$ and the approximate 95% Wilson interval is $[0.0279,\,0.3010]$. Its width reflects the fact that only two defects were observed. It uses a normal approximation to the score statistic, so its actual coverage can differ from 95%.

### Estimating a parameter by maximum likelihood

A parameter describes a population under a model. An estimator is a function of random observations; its realised numerical value is an estimate. For independent Bernoulli observations, a sample with $k$ events in $n$ trials has log likelihood, up to a constant independent of $p$,

$$
\ell(p)=k\log p+(n-k)\log(1-p).
$$

For $0<k<n$, setting $\ell'(p)=k/p-(n-k)/(1-p)$ to zero gives $\hat p=k/n$. The second derivative $-k/p^2-(n-k)/(1-p)^2$ is negative throughout $(0,1)$, proving this is the unique maximiser. With no events the likelihood decreases over the interval and the maximum is at zero; with all events it is at one. Those cases give legitimate maximum likelihood estimates even though using them as exact probabilities for the next trial may be unwise.

Three different criteria help assess this estimator. Linearity gives $E(\hat p)=p$, so its bias is zero in this model. Independence gives $\operatorname{Var}(\hat p)=p(1-p)/n$, measuring variability across repeated samples. For any estimator $T$ of a scalar parameter $\theta$ with a finite second moment, add and subtract $E(T)$ in the squared error and take expectations to obtain

$$
E[(T-\theta)^2]=\operatorname{Var}(T)+[E(T)-\theta]^2.
$$

This identity explains why an estimate with a small bias can sometimes have lower mean squared error. For example, the smoothed estimate $(k+1)/(n+2)$ moves towards one half. Its expectation is $(np+1)/(n+2)$, its bias is $(1-2p)/(n+2)$, and its variance is $np(1-p)/(n+2)^2$. With $n=4,p=0.5$ its bias is zero and variance $1/36$ compared with $1/16$ for $k/n$. With $p=0$, however, $k/n$ is identically zero while the smoothed estimate has squared error $1/36$. The two examples show why performance must be described as a function of the underlying parameter and the chosen loss.

### Worked case: is a twenty-percent forecast calibrated?

A frozen classifier assigns a failure probability of exactly 0.20 to every part in a particular operating group. Forty new, independently sampled parts from this group include 12 failures. The estimate of the group failure probability is $12/40=0.30$; the observed calibration gap is $0.30-0.20=0.10$. Inverting the score inequality from the Wilson construction gives the 95% interval $[0.18075,0.45430]$ for the group probability. Subtracting the fixed forecast gives $[-0.01925,0.25430]$ for its gap. The interval contains zero and also permits gaps large enough to matter to a service engineer. An assessment of adequacy requires a tolerance, such as a maximum tolerable absolute gap of 0.05. This sample does not establish that level of accuracy.

A second way to describe the same validation records is their Brier score, the mean squared probability error. In this example it is $[12(1-0.20)^2+28(0-0.20)^2]/40=0.22$. For any constant forecast $q$, group the observations by their binary labels or expand the square to obtain

$$
\frac1n\sum_i(y_i-q)^2=\hat p(1-\hat p)+(\hat p-q)^2.
$$

The value 0.22 is therefore the sum of the sample's binary variability $0.30(0.70)=0.21$ and its squared calibration gap $0.01$. Changing the forecast to 0.30 minimises this particular sample's Brier score. Reporting 0.21 as the performance of the updated model on new units would reuse the data that chose the update. A separate group of units must be reserved to measure performance after recalibration.

Suppose a separately planned audit later finds 56 failures among 200 independent parts assigned that same 0.20 probability. With $\hat p=0.28$, its Wilson interval is $[0.22237,0.34592]$. Now the fixed forecast lies below the entire interval, although the point estimate is closer to 0.20 than the earlier estimate was. Precision has improved with the larger sample. Combining results across the two studies would require the same target operating distribution and a common group failure probability. Pooling can conceal changes in prevalence when maintenance or suppliers change between audits.

### Choosing an uncertainty statement for a model

Define the unit that the statement covers. An interval for the mean reading of all shafts, an interval for the failure proportion among parts receiving a particular forecast, and a range for one future individual reading solve different problems. A very precise mean can coexist with a large spread of individual readings. In the probability example, interval construction was conditional on the specified group and frozen forecast. If group boundaries were selected after inspecting which groups looked least calibrated, nominal per-group coverage no longer describes the selected finding. Likewise, labels from adjacent frames of one component should not be counted as independent parts.

**Practical.** List the unit, target population, forecast and sampling plan above the first line of your calibration worksheet. Calculate the Wilson endpoints, the gap endpoints and the Brier score before changing any model settings. If a team will compare many operating groups, record which were specified in advance and how the team will collect confirmation data. The [lab](../../labs/en/01_probability_and_statistics.py) function `calibration_group` returns the empirical rate, Wilson interval and Brier score from the counts and the fixed forecast.

### Exercises and solutions

1. Sixteen independent observations from a normal process have sample mean 12.4 mm and sample standard deviation 0.8 mm. Find a 95% interval with $t_{0.975,15}=2.131$.
2. The standard deviation is known to be 1.2 mm. If the normal model is appropriate, how many independent observations are needed for a 95% normal interval with margin of error at most 0.3 mm?

**Solutions.** (1) The margin is $2.131(0.8)/4=0.4262$ mm. The interval is $[11.9738,\,12.8262]$ mm. (2) Solve $1.96(1.2)/\sqrt n\le0.3$ to obtain $n\ge61.4656$ and round up to 62. If 1.2 is a preliminary estimate, the sample-size calculation depends on its accuracy. The functions `mean_interval` and `wilson_interval` in the [lab](../../labs/en/01_probability_and_statistics.py) recover the intervals from the data.

### Further exercises and solutions

3. **Pooling two inspections.** Two independent samples from a common defect probability contain 3 defects in 10 parts and 8 defects in 40 parts. Find the joint maximum likelihood estimate. Compare it with the unweighted average of the two sample proportions. What changes if the two shifts have different defect probabilities?
4. **Zero failures during validation.** Fifty independent trials at a fixed setting produce no failures. Obtain a one-sided 95% upper confidence bound for the failure probability by inverting the probability of zero failures. Under the same assumptions, how many failure-free trials would be needed for this upper bound to reach 1% or less?

**Solutions.** (3) The joint likelihood is proportional to $p^{11}(1-p)^{39}$ and has maximum $11/50=0.22$. The unweighted average is $(0.30+0.20)/2=0.25$, which gives the ten-part sample the same influence as the forty-part sample. If the probabilities differ, the two MLEs are 0.30 and 0.20. A single operating average then requires specified deployment weights for the shifts. (4) The probability of zero failures is $(1-p)^n$. Equating it to 0.05 yields $p_U=1-0.05^{1/n}$, or $0.05816$ for $n=50$. Requiring $p_U\le0.01$ gives $n\ge\log(0.05)/\log(0.99)=298.073$. Round up to 299 trials. Selecting the setting after searching many candidates would require independent confirmation for this interpretation.

## Lesson 5. Testing a defect rate and fitting a straight line

### Choose the decision rule before opening the sample

A quality team wants to detect a defect rate above 5%. Set $H_0:p\le0.05$ against $H_1:p>0.05$. Take exactly 20 independent components, each with the same defect probability $p$. If $X$ counts defects, larger values provide stronger evidence against $H_0$. With rejection threshold $c$, the largest false-alarm probability under $H_0$ occurs at $p=0.05$, since the tail probability $P_p(X\ge c)$ increases with $p$.

At $p=0.05$, the upper tail from 3 defects is $0.075484$, while the tail from 4 defects is $0.015902$. Rejecting when $X\ge4$ therefore bounds the type I error by 5%. Because $X$ is discrete, the actual level at the boundary is only 1.59%. If exactly 4 defects are observed, the $p$-value of the one-sided test is

$$
P_{0.05}(X\ge4)=\sum_{j=4}^{20}\binom{20}{j}(0.05)^j(0.95)^{20-j}=0.015902.
$$

This is the probability of seeing four or more defects at the boundary of the null hypothesis. To assess the chance of detecting a particular poor process, evaluate the same rejection region at that defect probability. At $p=0.20$, the power is $0.588551$. About 41.1% of samples would still pass when the process defect rate has reached 20%.

### A continuous explanatory variable

In a calibration experiment the voltages $x=(1,2,3,4,5)$ V produce displacements $y=(4,5,7,8,11)$ µm. Consider $Y_i=\beta_0+\beta_1x_i+\varepsilon_i$ with $x_i$ treated as known without measurement error and $E(\varepsilon_i\mid x_i)=0$. Least squares chooses $b_0,b_1$ to minimise $\sum_i(y_i-b_0-b_1x_i)^2$. Equate the two partial derivatives to zero. The first equation gives $b_0=\bar y-b_1\bar x$. Substitution in the second gives

$$
b_1=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sum_i(x_i-\bar x)^2},\qquad S_{xx}=\sum_i(x_i-\bar x)^2>0.
$$

Here $\bar x=3$, $\bar y=7$, $S_{xx}=10$, and the numerator is 17. The calibration line is $\hat y=1.9+1.7x$. Within the calibrated range, an additional volt raises the predicted displacement by 1.7 µm. The residual sum of squares is $SSE=1.10$. If the errors are independent and normal with common variance, the estimated standard error of the slope is $\sqrt{SSE/[(n-2)S_{xx}]}=0.1915$ µm/V. With $t_{0.975,3}=3.1824$, the 95% interval for $\beta_1$ is $[1.0906,\,2.3094]$ µm/V. It excludes zero, which corresponds to rejecting $H_0:\beta_1=0$ in a two-sided test at the 5% level. With only five points, inspect residual plots, measurement conditions and replicate readings to judge the model assumptions.

### Why a slope estimate varies across experiments

For fixed calibration settings, substitute $Y_i=\beta_0+\beta_1x_i+\varepsilon_i$ into the least-squares slope and use $\sum_i(x_i-\bar x)=0$. This gives a useful representation:

$$
b_1=\beta_1+\frac{\sum_i(x_i-\bar x)\varepsilon_i}{S_{xx}}.
$$

If the errors have conditional mean zero, the slope is unbiased given the settings. If they are also uncorrelated with common variance $\sigma^2$, the variance of the numerator is $\sigma^2S_{xx}$ and the slope variance is $\sigma^2/S_{xx}$. Widely spaced settings improve slope precision under the linear model. Extrapolating the calibration simply to increase $S_{xx}$ may introduce curvature that invalidates the model. Normality of the errors is used for the exact small-sample Student interval. The algebra of the least-squares estimate works without assuming normality.

The fitted residuals $e_i=y_i-b_0-b_1x_i$ have two exact properties. The normal equations imply $\sum_i e_i=0$ and $\sum_i x_i e_i=0$. Consequently a fitted line with an intercept has zero sample correlation between the residuals and $x$ whenever both sample variances are positive. That fact cannot certify that the response is linear. Consider $x=(-1,0,1)$ and $y=(1,0,1)$. The fitted line is the constant $2/3$ and the residuals are $(1/3,-2/3,1/3)$. Their linear association with $x$ vanishes even though the residual pattern is visibly curved. Plot residuals against a physical setting, acquisition time and predicted response to look for distinct failures of the assumptions.

In the five-point calibration example, $S_{yy}=\sum_i(y_i-\bar y)^2=30$. The sample correlation is $17/\sqrt{10(30)}=0.9815$. The fraction of in-sample response variation explained by the line is $R^2=1-1.10/30=0.9633$, equal to the squared correlation for simple regression with an intercept. Neither calculation uses a future response. A high correlation can coexist with poor extrapolation or with an unmeasured change in instrument offset.

### Worked case: predicting a new component and testing a fitted model

At a specified voltage $x_0$, the fitted mean response can be written $\hat y_0=\bar y+b_1(x_0-\bar x)$. Under the fixed-design common-variance model, $\bar y$ and $b_1$ have zero covariance, since the centred slope weights sum to zero. Their variances are $\sigma^2/n$ and $\sigma^2/S_{xx}$. Thus the estimated standard error of the fitted mean is $s\sqrt{h_0}$ with $s=\sqrt{SSE/(n-2)}$ and $h_0=1/n+(x_0-\bar x)^2/S_{xx}$. For a single new observation at $x_0$, an independent new error contributes another $\sigma^2$. The prediction standard error becomes $s\sqrt{1+h_0}$.

At 4 V the fitted response is 8.7 µm, $s=\sqrt{1.10/3}=0.6055$ µm and $h_0=1/5+(4-3)^2/10=0.30$. With the same Student critical value 3.1824 as before, the 95% interval for the mean response is $8.7\pm3.1824(0.33166)=[7.6445,9.7555]$ µm. The 95% prediction interval for one new displacement is $8.7\pm3.1824(0.69041)=[6.5028,10.8972]$ µm. Both intervals assume independent normal errors with constant variance and the same operating conditions for the new component. Increasing the number of well-chosen training measurements can shrink the uncertainty about the mean curve. Unpredictable variation of an individual reading remains.

Now suppose the fitted line is frozen before two new components are tested. Their voltages are 2 and 4 V and their measured displacements are 6 and 9 µm. The predictions are 5.3 and 8.7 µm. The test mean squared error is $[(6-5.3)^2+(9-8.7)^2]/2=0.29$ µm$^2$, while the training mean squared error was $1.10/5=0.22$ µm$^2$. The training residual variance estimate $1.10/3$ used in the intervals has a third purpose: estimating noise variance after fitting two coefficients. One should keep these three denominators attached to their intended quantities.

Two held-out components give a noisy assessment of prediction quality. Repeatedly adjusting the slope, feature scales or selected model after seeing their errors turns those components into a development set. Suppose many consecutive frames of the same part are randomly divided between training and testing. Then a model can perform well by recognising surface markings that recur on both sides. A test set intended to represent *new components* must assign all frames of a component together. A forecasting task intended for a later shift also requires training transformations to use only information available before that shift. For a classifier, normalising by a mean computed across future shifts is leakage even if its labels were hidden.

**Practical.** Produce two records for each held-out observation: the prediction saved before measuring its outcome, and the later measured outcome with its physical unit and time. Calculate the two squared losses by hand, then compare their average with the [lab](../../labs/en/01_probability_and_statistics.py). For a model comparison on the same components, retain paired differences in loss. Which component favours which model can be more informative than two separate average losses.

### Exercises and solutions

1. If the sampling plan yields three defects, what decision follows? What can acceptance under this rule establish about the true rate?
2. Calculate the predicted value at 4 V and the residual of the corresponding observation. Why should the line be used cautiously at 10 V?

**Solutions.** (1) With three defects, $p\text{-value}=0.075484>0.05$, so the sample gives insufficient evidence to reject $H_0$. The power calculation shows that a process above the limit can still give this decision. (2) At 4 V, $\hat y=8.7$ µm and the residual is $y-\hat y=8-8.7=-0.7$ µm. The voltage 10 V is outside the tested range of 1–5 V. Sensor saturation, for example, could change the slope there. Use `binomial_range` to explore power and `fit_line` to check the regression coefficients in the [lab](../../labs/en/01_probability_and_statistics.py).

### Further exercises and solutions

3. **Comparing two predictors on common components.** On four held-out components the residuals of model A are $(1,2,0,3)$ and those of B are $(1,1,2,1)$ µm. Compute both mean squared errors and the paired difference in squared loss, B minus A. Estimate the standard error of the mean difference if the four components are independent.
4. **Searching over significance tests.** A team tries ten independent settings, each with a valid test that rejects a true null with probability exactly 0.05. If all ten null hypotheses are true, what is the probability of at least one rejection? Give a per-test level that controls this probability at 0.05 even when the tests are dependent.

**Solutions.** (3) The squared losses are $(1,4,0,9)$ and $(1,1,4,1)$, with means 3.50 and 1.75 µm$^2$. The differences are $(0,-3,4,-8)$, so their mean is $-1.75$ µm$^2$. Their sample standard deviation is 5.058 µm$^2$ and the standard error of the paired mean is $5.058/\sqrt4=2.529$ µm$^2$. B is better on average in this small sample, but the differences change sign across components and the uncertainty is large. (4) Independence gives $1-0.95^{10}=0.40126$. For arbitrary dependence the union bound gives $P(\text{at least one false rejection})\le\sum_{j=1}^{10}P(\text{false rejection in test }j)$. Testing each at level 0.005 bounds the sum by 0.05. This calculation concerns the chance of any false rejection and does not specify the power at a particular setting.

### From a sample to a process signal

A 10% flag probability per reading does not specify the chance of a process signal within ten readings. For a rule requiring two consecutive flags, the preceding flag becomes part of the state. Before reading the derivation, explain why a pair has probability 0.01 under independence but the mean waiting time from startup is 110 readings. [Work through the stopping-time calculation](11-monitoring-and-feedback.md)
