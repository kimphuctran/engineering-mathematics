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

### Exercises and solutions

1. A change of supplier raises the incoming defect rate to 4%. Sensor characteristics stay the same. What proportion of the new reject bin would you expect to be defective?
2. Return to the 1% defect rate. A component triggers alarms on two readings. Calculate the probability of a defect if the readings are conditionally independent. Repeat the calculation when the software simply copies the first reading.

**Solutions.** (1) In 10,000 components the expected counts are $400(0.95)=380$ true alarms and $9600(0.03)=288$ false alarms. The requested proportion is $380/668=56.89\%$. (2) Under conditional independence substitute $s^2$ and $f^2$ for $s$ and $f$ to obtain $91.01\%$. With a copied result, observing two alarms is exactly the event $A$, which gives $24.23\%$. Vary the first argument of `posterior_alarm` in the [lab](../../labs/en/01_probability_and_statistics.py) to explore the effect of the incoming defect rate.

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

### Exercises and solutions

1. A lot of 12 components contains exactly 3 defectives. Select two components uniformly without replacement. Calculate the probability that both pass, then compare with sampling with replacement.
2. Suppose stoppages follow a homogeneous Poisson process with rate $0.2$ per hour. Given that the machine has run for 2 hours without stopping, what is the probability that it runs a further 3 hours without a stop?

**Solutions.** (1) Without replacement the probability is $(9/12)(8/11)=6/11$. With replacement it is $(9/12)^2=9/16$. (2) The probability of no stop in $t$ hours is $e^{-0.2t}$. The conditional probability is $e^{-0.2(5)}/e^{-0.2(2)}=e^{-0.6}=0.54881$. This property depends on the constant-rate model. Wear that increases with age can call for a different lifetime model. Use `binomial_range` in the [lab](../../labs/en/01_probability_and_statistics.py) to calculate points for a plot of acceptance probability against $p$.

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

### Exercises and solutions

1. Return to the two-probe example. Find the probability of at least one alarm. Why does it differ from the expected number of alarms per component?
2. Each of sixteen measurements has standard deviation 2 g. Every pair of distinct measurements has correlation $0.1$. Find the standard error of their mean.

**Solutions.** (1) The probability of at least one alarm is $1-0.90=0.10$. The expected count is $0.12$ because the two-alarm event, of probability $0.02$, contributes one extra alarm. (2) Write the variance of the sum and divide by $16^2$. There are 16 variance terms of 4 and $16(15)$ covariance terms of $0.4$. Thus $\operatorname{Var}(\bar W)=4[1+15(0.1)]/16=0.625$ g$^2$, which gives a standard error of $0.791$ g. The independence assumption would give only $0.5$ g. Verify the two-indicator calculation with `paired_flags` in the [lab](../../labs/en/01_probability_and_statistics.py).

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

### Exercises and solutions

1. Sixteen independent observations from a normal process have sample mean 12.4 mm and sample standard deviation 0.8 mm. Find a 95% interval with $t_{0.975,15}=2.131$.
2. The standard deviation is known to be 1.2 mm. If the normal model is appropriate, how many independent observations are needed for a 95% normal interval with margin of error at most 0.3 mm?

**Solutions.** (1) The margin is $2.131(0.8)/4=0.4262$ mm. The interval is $[11.9738,\,12.8262]$ mm. (2) Solve $1.96(1.2)/\sqrt n\le0.3$ to obtain $n\ge61.4656$ and round up to 62. If 1.2 is a preliminary estimate, the sample-size calculation depends on its accuracy. The functions `mean_interval` and `wilson_interval` in the [lab](../../labs/en/01_probability_and_statistics.py) recover the intervals from the data.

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

### Exercises and solutions

1. If the sampling plan yields three defects, what decision follows? What can acceptance under this rule establish about the true rate?
2. Calculate the predicted value at 4 V and the residual of the corresponding observation. Why should the line be used cautiously at 10 V?

**Solutions.** (1) With three defects, $p\text{-value}=0.075484>0.05$, so the sample gives insufficient evidence to reject $H_0$. The power calculation shows that a process above the limit can still give this decision. (2) At 4 V, $\hat y=8.7$ µm and the residual is $y-\hat y=8-8.7=-0.7$ µm. The voltage 10 V is outside the tested range of 1–5 V. Sensor saturation, for example, could change the slope there. Use `binomial_range` to explore power and `fit_line` to check the regression coefficients in the [lab](../../labs/en/01_probability_and_statistics.py).
