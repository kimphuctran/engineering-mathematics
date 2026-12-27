# What can be learned from two sensor channels?

A coating line uses two optical channels to detect whether a batch will need rework. Both channels respond to both sources of variation, surface texture and moisture. A calibration engineer starts with a pair of readings and estimates two source deviations. A learning engineer feeds the estimates to a classifier. A quality engineer decides which batches to hold. Each step uses a different mathematical object. An inverse maps readings to source coordinates, a derivative maps changes in weights to changes in loss, and a conditional probability maps evidence to an expected cost. In this synthetic case all quantities are scaled against fixed calibration standards. Each lesson specifies what is held fixed and which observation would test its conclusion.

## Lesson 34. Singular values, identifiable directions and regularised inversion

### Which combinations of the two sources are measured well?

Let $x=(x_1,x_2)^\top$ be the two source deviations, measured in reference units about a nominal operating point. Negative values are meaningful below that point. The instrument reports $y=Ax+\varepsilon$ with additive measurement error $\varepsilon$. Calibration under controlled variations gives

$$
A=\frac14\begin{pmatrix}5&3\\3&5\end{pmatrix},\qquad
u_+=\frac{(1,1)^\top}{\sqrt 2},\qquad u_-=\frac{(1,-1)^\top}{\sqrt 2}.
$$

Apply $A$ to each unit vector. A common change $u_+$ is amplified by 2 and a contrast $u_-$ by $1/2$. Because these vectors are orthonormal, this calculation exhibits a singular value decomposition $A=U\operatorname{diag}(2,1/2)U^\top$ with $U=[u_+,u_-]$. Left and right singular vectors coincide here because $A$ is symmetric positive definite. In a general mixing instrument the right vectors live in source space and the left vectors in reading space. The condition number is $2/(1/2)=4$. This is a worst-direction relative sensitivity bound. For an absolute perturbation along the contrast, the inverse multiplies its Euclidean length by exactly 2.

Suppose the readings are $(3,1)^\top$. Their half-sum is 2 and their half-difference is 1. In source coordinates divide these by 2 and $1/2$, respectively, to get half-sum 1 and half-difference 2. Thus $x=(3,-1)^\top$ fits the readings exactly. If a repeat measurement adds $(0.1,-0.1)^\top$, the estimated source changes by $(0.2,-0.2)^\top$. The same-sized error $(0.1,0.1)^\top$ changes it by only $(0.05,0.05)^\top$. Reporting a single fit residual would conceal this directional difference.

### Two ways of treating a weak measurement

Truncated SVD inverts only singular values at least a declared cutoff. A cutoff of 1 retains the common response and discards the contrast. It gives $\hat x=(1,1)^\top$, predicted readings $(2,2)^\top$ and a squared residual of 2. The discarded contrast is set to zero by the reconstruction convention. The experiment itself had a nonzero response to a contrast. Numerical rank depends here on the scale of acceptable noise and on the chosen cutoff.

Ridge minimises $\|Ax-y\|_2^2+\lambda\|x\|_2^2$, where $\lambda>0$ penalises departure from the nominal source. In each singular coordinate it minimises $(s t-z)^2+\lambda t^2$, where $z$ is the measured coordinate and $t$ the unknown source coefficient. Setting its derivative to zero gives the unique minimiser

$$
\hat t=\frac{s}{s^2+\lambda}z,\qquad
\widehat z=s\hat t=\frac{s^2}{s^2+\lambda}z.
$$

At $\lambda=1$ the filters on measured coordinates are $4/5$ and $1/5$. Half-sum and half-difference of the predicted readings become $8/5$ and $1/5$. The reconstructed source has half-sum $4/5$ and half-difference $2/5$, hence $\hat x=(6/5,2/5)^\top$. Its predicted readings are $(9/5,7/5)^\top$. The squared residual and squared source norm both equal $8/5$. Different filters answer different questions. Recovering a true material contrast makes bias in the contrast important, whereas stabilising predictions under repeat measurements makes its noise variance important. Calibrated test pieces with independently known source values can measure both quantities at the scale of intended use.

### Exercises with solutions

1. **Lose an entire direction.** Replace the smaller singular value by zero while keeping the same bases and readings. Which solutions minimise the squared residual? **Solution.** The instrument can predict only $(2,2)^\top$ at the optimum. Every source $(1+a,1-a)^\top$ has this prediction. Its squared norm is $2+2a^2$, so the minimum-norm convention selects $a=0$. Repeating the same noiseless measurement cannot identify $a$.
2. **Interpret the penalty statistically.** Suppose noise has independent centred Gaussian coordinates of variance $\tau^2$ and the source has an independent centred isotropic Gaussian prior of variance $\rho^2$ per coordinate. **Solution.** The negative log posterior, up to constants, is $\|Ax-y\|^2/(2\tau^2)+\|x\|^2/(2\rho^2)$. Its mode is ridge with $\lambda=\tau^2/\rho^2$. Correlated noise or a directional source prior changes the quadratic forms.
3. **Quantify the trade-off.** Measurement noise along the contrast has variance $0.04$. Compare ordinary inversion with ridge at $\lambda=1$. **Solution.** Ordinary inversion multiplies contrast noise by 2 and gives variance $0.16$. Ridge multiplies it by $(1/2)/(1/4+1)=0.4$, giving variance $0.0064$. For a fixed true contrast coefficient $t$, its expected estimate is $0.2t$. Squared bias $0.64t^2$ must be added to the variance to compare mean squared errors.

## Lesson 35. Matrix calculus through a two-layer classifier

### Differentiate the quantity the engineer actually trains

Consider a different batch whose reconstructed, scaled source vector is $x=(1,-1)^\top$. Freeze the inverse used to construct it. A two-layer classifier computes hidden activations $h=\tanh(Wx+b)$ coordinatewise, logits $z=Vh+c$ and probabilities $p_k=e^{z_k}/\sum_j e^{z_j}$. Class 1 denotes rework and class 0 a conforming batch. For one labelled example with class index $t$, its cross-entropy loss is $L=\log\sum_j e^{z_j}-z_t$. Both bias vectors $b,c$ are initially zero and participate in training. In software subtract the largest logit before exponentiation and add it back when evaluating the log-sum-exp. The probabilities are invariant to a common logit shift.

Take the true class to be 1 and choose the following weights. All logarithms are natural.

$$
W=\begin{pmatrix}\log(3)/4&-\log(3)/4\\0&0\end{pmatrix},\qquad
V=\begin{pmatrix}0&0\\2\log(3)&1\end{pmatrix}.
$$

Then $Wx=(\log(3)/2,0)^\top$. The identity $\tanh(s)=(e^{2s}-1)/(e^{2s}+1)$ gives $h=(1/2,0)^\top$. The logits are $(0,\log 3)^\top$, so $p=(1/4,3/4)^\top$ and $L=\log(4/3)\approx0.287682$. This is a model output for one batch. Its interpretation as a rework frequency still needs evidence from labelled batches.

### Push a perturbation forward and a derivative backward

Write $e_t$ for the one-hot label vector. Differentiating the log-sum-exp gives the logit gradient $\delta=p-e_t$. Under simultaneous parameter perturbations, $dz=(dV)h+V\,dh+dc$ and $dh=\operatorname{diag}(1-h_i^2)((dW)x+db)$. Use the Frobenius inner product $\langle A,B\rangle_F=\sum_{ij}A_{ij}B_{ij}$ to identify matrix gradients from $dL=\delta^\top dz$. Collect the coefficients of $dV_{ij}$ and $dW_{ij}$ to obtain

$$
\nabla_V L=\delta h^\top,\qquad
g=(V^\top\delta)\odot(1-h^2),\qquad
\nabla_W L=g x^\top,\qquad \nabla_b L=g,\quad \nabla_c L=\delta.
$$

Here $\odot$ and the square on $h$ act entry by entry. The outer product keeps the gradient the same shape as its parameter matrix, even if the hidden and output dimensions differ. Numerically, $\delta=(1/4,-1/4)^\top$, $g=(-3\log(3)/8,-1/4)^\top$, and the rows of $\nabla_V L$ are $(1/8,0)$ and $(-1/8,0)$. The second hidden unit has zero activation on this record, so its outgoing weights receive no gradient. Its incoming weights can still move because its activation derivative is 1 and its outgoing coefficient enters $V^\top\delta$.

### Take one gradient descent step

Backpropagation has supplied the output error $\delta$ and hidden error $g$. Gradient descent can now use them to update the parameters. With learning rate $\eta=0.1$, update each parameter $\theta$ simultaneously as $\theta'=\theta-\eta\nabla_\theta L$, evaluating every gradient at the same old weights. For example, $W_{11}$ (the first hidden unit, first input) increases from $\log(3)/4$ to $\log(3)/4+0.1(3\log(3)/8)\approx0.315851$. The full update, rounded for display, is

$$
W'=\begin{pmatrix}0.315851&-0.315851\\0.025&-0.025\end{pmatrix},\quad
V'=\begin{pmatrix}-0.0125&0\\2.209725&1\end{pmatrix},
$$

$$
b'=\binom{0.041198}{0.025},\quad c'=\binom{-0.025}{0.025}.
$$

Feed the same $x$ through the updated network using the unrounded weights. The probability of rework increases from $0.75$ to $0.806753$ and the observed class loss falls from $0.287682$ to $0.214738$. This example has one training record. In a larger empirical objective, an update from one randomly selected record is a stochastic gradient step. Its loss can decrease on that record while the average loss on the other records rises.

### Check the whole derivative in a chosen direction

Hold $V$ and both biases fixed and choose $D=\operatorname{diag}(1,-1)$. Write $L(W)$ for the loss with the other inputs fixed. The differential predicts $\langle\nabla_W L,D\rangle_F=-3\log(3)/8-1/4\approx-0.66197961$. Perturb both selected entries together. The central difference $[L(W+sD)-L(W-sD)]/(2s)$ is $-0.66203775$ at $s=0.01$ and $-0.66197961$ at $s=0.0001$. For a smooth loss the truncation error is of order $s^2$, whereas rounding can dominate as $s$ becomes very small. A single direction can miss a programming error perpendicular to it. Additional directions, including individual entries and directions in $V$, probe different errors.

### Exercises with solutions

1. **Sensitivity to the calibrated input.** Compute the gradient with respect to the input. **Solution.** The same differential gives $\nabla_x L=W^\top g=(-3(\log 3)^2/32,3(\log 3)^2/32)^\top$. A common source change has zero first-order effect here. A contrast changes the loss, and Lesson 34 shows that its measurement can be relatively noisy.
2. **Recover curvature in logit space.** Differentiate the softmax with respect to its logits. **Solution.** Entry $(i,j)$ is $p_i(\mathbf 1_{i=j}-p_j)$. Thus the Hessian of $L$ in logit space is $\operatorname{diag}(p)-pp^\top$, here $(3/16)\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)$. Its eigenvalues are 0 and $3/8$. The zero mode adds the same constant to both logits.
3. **A saturated hidden unit.** Hold the upstream derivative fixed. Compare the gradient entering a $\tanh$ unit at activations $0.5$ and $0.99$. **Solution.** The derivative factors are $1-0.5^2=0.75$ and $1-0.99^2=0.0199$. The second gradient is about $0.0265$ times the first. Repeated multiplication by small factors over many layers can make early-layer updates small.
4. **Separate a derivative from a deployment claim.** Would a successful gradient check suffice to establish that the hold policy is cost-effective? **Solution.** It checks a local differential of the coded loss on the chosen inputs. The operating population, real rework outcomes and relative costs enter the next calculation and must be measured or specified separately.

## Lesson 36. Calibration, conditional decisions and a batch-level audit

### Reliability pooled across operating settings

Freeze preprocessing, weights and decision rules before the audit. For a small illustration assume the recorded probability takes only two values, $1/4$ and $3/4$. The table counts one independently sampled labelled batch per observation. Both settings contain equal numbers in each score stratum.

| Setting | Recorded probability | Batches | Rework events |
|---|---:|---:|---:|
| Dry | $1/4$ | 20 | 4 |
| Dry | $3/4$ | 20 | 12 |
| Humid | $1/4$ | 20 | 6 |
| Humid | $3/4$ | 20 | 18 |

Pooling settings, the observed frequencies are $10/40=1/4$ and $30/40=3/4$. Yet the high-score rates within settings are $12/20=0.6$ and $18/20=0.9$. The pooled equality is an arithmetic result on this sample. Its analogue for a population is $\mathbb E[Y\mid P]=P$. A policy that also observes humidity can require the finer conditional probability $\mathbb E[Y\mid P,G]$, with $G$ the setting. The two conditioning sets answer different operational questions.

The Brier score averages $(Y-p)^2$. In a cell with $k$ events in $n$ batches, write $q=k/n$. Expanding both possible outcomes gives

$$
\frac{k(1-p)^2+(n-k)p^2}{n}=q(1-q)+(q-p)^2.
$$

A cell's empirical event rate minimises this expression. On the table the pooled frozen probabilities score $3/16=0.1875$. Replacing each by its observed setting-specific frequency scores $7/40=0.175$. The difference of $1/80$ quantifies within-sample miscalibration relative to those four cells. Refitting on these 80 outcomes makes the second score optimistic as a forecast of future performance. For a probability model, hold out whole batches or a later independent production period. If many images label the same batch, keeping them together preserves the audit's sampling unit.

### Choose an action and account for uncertainty

Holding a conforming batch costs 2 units. Releasing a rework batch costs 1. Correct actions cost zero. At event probability $p$, the two conditional costs are $2(1-p)$ and $p$. Hold on ties, so the threshold is $2/3$. The frozen policy holds all high-score batches. Its cost is $2(8+2)+(4+6)=30$ over 80 batches. A rule fitted to the four observed frequencies holds only high-score humid batches and costs $(4+12)+6+2(2)=26$. For the dry batches the costs per batch are $20/40$ and $16/40$, respectively. Both rules cost $10/40$ in the humid setting. A decision about changing the rule needs an independent estimate of these conditional costs under the intended production mix.

For a simple uncertainty calculation fix one score and setting. If independent batches in that cell have a common event probability $\theta$, a uniform $\operatorname{Beta}(1,1)$ prior and the binomial likelihood give a $\operatorname{Beta}(k+1,n-k+1)$ posterior. Multiplying the prior density by $\theta^k(1-\theta)^{n-k}$ gives the two posterior shape parameters. Posterior means at high score are $13/22$ for dry and $19/22$ for humid. At linear decision costs, posterior expected loss uses these means for a single new batch. These numbers depend on the exchangeability assumption within a cell and the prior. One batch photographed twenty times supplies one outcome to this argument.

### Exercises with solutions

1. **Change the operating mix.** Dry batches rise to 80% of future production. Suppose the conditional rates in the table persist and half of each setting still scores high. **Solution.** Because each setting sends half its batches to the high stratum, 80% of high-score batches are now dry. Their pooled event probability is $0.8(0.6)+0.2(0.9)=0.66$, below $2/3$. The unchanged frozen policy has expected cost $0.8(0.5)+0.2(0.25)=0.45$ per batch.
2. **Estimate a predictive chance.** After one additional high-score dry batch needs rework, update the posterior probability of an event on the following independent high-score dry batch. **Solution.** The posterior for the dry event probability becomes $\operatorname{Beta}(14,9)$. Integrating the next Bernoulli event over this posterior gives $14/23$, still below $2/3$.
3. **Specify a verification experiment.** How could the engineer compare the two rules before changing operations? **Solution.** Freeze both rules, define costs and eligible settings, and collect new independently labelled batches. Compute both losses on each same batch, then summarise paired differences by setting and with the intended production weights. If only held batches receive labels, released rework cases are missing. Obtain reference inspections on a representative, prespecified sample of releases to make the missed-event cost observable.

The calibration matrix fixes which source changes a sensor can distinguish. The gradient specifies which weight change the training loss can detect locally. The batch audit determines which change an operating decision can justify. These calculations provide a classroom route to the questions of observability and protected outcomes addressed in the [HCLM chapter](12-hclm-mathematical-foundations.md). Reproduce the three numerical checks with the [standard-library Python programme](../../labs/en/16_ml_foundations.py).
