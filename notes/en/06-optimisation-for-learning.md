# Optimisation for machine learning

A test engineer estimates a calibration line from measured displacements. A quality engineer estimates defect probabilities from labelled batches. Both tasks minimise a numerical objective, yet the objective, its curvature, the meaning of its parameters and the evidence required to approve a fitted model differ. This chapter develops those distinctions using two small industrial examples. Every reported numerical fit can be reproduced with the [optimisation-for-learning lab](../../labs/en/06_optimisation_for_learning.py).

## 1. Empirical risk, gradients and curvature

Let $(x_i,y_i)$ denote the input and measured outcome of observation $i$, and let $f_\theta(x)$ be a model with parameter vector $\theta$. An empirical-risk problem has the form

$$
\min_\theta F(\theta)=\frac{1}{n}\sum_{i=1}^{n}\ell(f_\theta(x_i),y_i)+\lambda R(\theta).
$$

The first term fits observed outcomes, and the second encodes a preference among parameter values. The division by $n$ matters. Switching from an average to a sum without changing $\lambda$ makes the penalty weaker relative to the data by a factor of $n$. An intercept, measured in response units, is often excluded from the penalty so that changing the instrument's reference level does not change the fitted slope. Document the convention along with the feature units when reporting an optimisation result.

For an affine score $z_i=r_i^\top\theta$, where $r_i=(1,x_i)^\top$ in a single-feature model, differentiating the loss with respect to the score gives a scalar $d_i$. The chain rule gives the parameter gradient $d_i r_i$. If the loss has second derivative $h_i$ in the score, its Hessian contribution is $h_i r_i r_i^\top$. Hence the empirical gradient is a sum of feature vectors weighted by their individual errors, and the Hessian is a weighted sum of outer products. If $h_i\ge0$, then for any direction $v$ the data Hessian satisfies

$$
v^\top H v=\frac1n\sum_i h_i(r_i^\top v)^2\ge0.
$$

This proves convexity of a twice differentiable loss in these linear parameters. It also reveals which directions the observations fail to measure: if every $r_i^\top v=0$, a change along $v$ leaves all scores unchanged. In a nonlinear model the Hessian also has a term involving the second derivative of the score itself. The outer-product argument alone then provides no convexity guarantee.

Consider a local change $\Delta$. The first-order prediction for loss is $F(\theta)+g^\top\Delta$. A second-order model adds $\tfrac12\Delta^\top H\Delta$. If $H$ is positive definite, the unconstrained minimum of that local quadratic solves $H\Delta=-g$. This is a linear system. In higher dimensions one normally solves the system or an approximation directly instead of explicitly forming the inverse. If curvature changes significantly over the proposed displacement, even an exactly calculated Newton step may need damping or a line search.

## 2. Least squares, identifiability and conditioning

### A displacement calibration with a known solution

A machine's dimensionless setting takes the values $x=(-1,0,1)$, corresponding to three offsets from nominal. A gauge reports displacements $y=(1,2,4)$ in micrometres. Fit $a+wx$ using mean half-squared error

$$
L(a,w)=\frac{1}{2n}\sum_i (a+wx_i-y_i)^2,\qquad n=3.
$$

The intercept $a$ is measured in micrometres and $w$ in micrometres per unit of the setting. Writing the rows $(1,x_i)$ as a matrix $X$, differentiation gives $\nabla L=X^\top(X\theta-y)/n$ and $H=X^\top X/n$. The normal equations $X^\top X\theta=X^\top y$ say that the residual vector is orthogonal to each column of $X$. Geometrically, the predictions are the orthogonal projection of $y$ onto the column space. They are unique even when several parameter vectors produce the same predictions. The parameters themselves are unique precisely when $X$ has full column rank.

Here $\sum_i x_i=0$, so $H$ is diagonal with entries $1$ and $2/3$. The right-hand side $X^\top y/n$ is $(7/3,1)^\top$. The fitted parameters are therefore $(a,w)=(7/3,3/2)$. The fitted-minus-observed residuals are $(-1/6,1/3,-1/6)$ micrometres. Their sum and their scalar product with $x$ both vanish, providing two checks independent of a solver status. Their squared sum is $1/6$ and the mean half-squared loss is $1/36$. Evidence for prediction outside these three settings would need further measurements. The optimum here certifies fit to the supplied training criterion.

### Same data in different units

Replace $x$ by $x'=1000x$ and replace $w$ by $w'=w/1000$. This leaves every prediction unchanged. The Hessian in $(a,w')$ is diagonal with entries $1$ and $2{,}000{,}000/3$. Its spectral condition number, the ratio of largest to smallest eigenvalue, changes from $1.5$ to about $666{,}666.67$. A stable full-gradient step of size $1/L$ in these coordinates is about $1.5\times10^{-6}$. The intercept error then contracts by only a factor $1-1.5\times10^{-6}$ per iteration. A tiny change in training loss could simply indicate poor parameter scaling. It gives little evidence of an accurate intercept.

Centering features removes cross terms with the intercept. Scaling feature columns can reduce curvature differences, though highly correlated columns can still make a model nearly singular. For ordinary least squares $H=X^\top X/n$ has positive eigenvalues equal to squared singular values of $X$ divided by $n$. Forming the normal equations thus squares the condition number of a full-rank design. In a numerical implementation handling general data, QR factorisation is a standard way to solve the least-squares problem directly. A singular value decomposition is particularly informative when rank or weakly identified directions matter. The closed form in the lab uses the centred moments of this one-feature example.

## 3. Ridge regularisation

Add the ridge penalty $\lambda w^2/2$ while leaving the intercept free. For a fixed $w$, the optimal intercept is $a=\bar y-w\bar x$. Substitution gives the one-dimensional stationarity equation

$$
(h+\lambda)w=c,\qquad
h=\frac1n\sum_i(x_i-\bar x)^2,\qquad
c=\frac1n\sum_i(x_i-\bar x)(y_i-\bar y).
$$

Thus $w=c/(h+\lambda)$ and $a=\bar y-w\bar x$. If $\lambda>0$, the slope is unique even for a constant feature, in which case $c=0$ and the chosen slope is zero. When $h>0$, the ridge fit shrinks the ordinary slope by $h/(h+\lambda)$. This explicit expression shows where the stabilisation comes from: a direction with weak data curvature gets a larger relative increase in curvature. For multiple centred features the corresponding matrix is $X_c^\top X_c/n+\lambda I$ on the slopes, and each eigenvalue there increases by $\lambda$.

For the calibration data above, $h=2/3$, $c=1$, and $\bar{x}=0$. Setting $\lambda=1/3$ gives $w=1$ and $a=7/3$. The squared residual sum is now $2/3$, giving data loss $1/9$. The penalty equals $1/6$, for total objective $5/18$. At the ordinary least-squares solution the same penalised objective is $1/36+(1/3)(3/2)^2/2=29/72$, which is greater than $5/18=20/72$. The ridge solution has increased training error yet decreased the criterion it was actually asked to minimise. For a fair optimisation comparison, evaluate both candidate fits under the same objective.

A penalty on a numeric coefficient depends on how its input is measured. With $x'=1000x$, the equivalent penalty on $w'=w/1000$ has coefficient $10^6\lambda$. Alternatively, learn the centre and scale on the training data, transform later observations with those same constants, and apply the penalty in the standardised coordinates. The choice of $\lambda$ encodes a tradeoff and normally calls for validation on a separate set of runs, preferably grouped or ordered as they will be encountered during operation.

## 4. Logistic loss and cross-entropy

### Derive the gradient from the likelihood

Consider four labelled batches with feature values $x=(-1,0,1,2)$ and defect labels $y=(0,0,1,1)$. This is a separate example from the displacement experiment. In a Bernoulli model $p_i=\sigma(z_i)$ is the conditional defect probability, where $z_i=a+wx_i$ and $\sigma(z)=1/(1+e^{-z})$. For an observation $y_i$, its negative log-likelihood is

$$
\ell(z_i,y_i)=-y_i\log p_i-(1-y_i)\log(1-p_i)=\log(1+e^{z_i})-y_i z_i.
$$

Averaging these losses gives binary cross-entropy. An incorrect confident prediction has high loss because the probability assigned to the observed class is small. This objective uses predicted probabilities continuously. Converting probabilities to class labels too early discards information needed to fit the model. Choice of a final decision threshold, including the relative cost of a missed defect and a false alarm, is a separate engineering decision.

The score derivative is $p_i-y_i$ and the second derivative is $p_i(1-p_i)$. Thus $\nabla L=X^\top(p-y)/n$ and $H=X^\top W X/n$, with $W$ diagonal and $W_{ii}=p_i(1-p_i)$. Each weight is at most $1/4$. The local curvature becomes small for very large absolute logits, even if a confident prediction is wrong. A naive computation of $e^z$ may overflow, and rounding $p$ to 0 or 1 before taking logarithms may produce an infinite loss. The lab computes the softplus of $t=z$ for $y=0$ or $t=-z$ for $y=1$ as $\max(0,t)+\log(1+e^{-|t|})$, using `log1p` for small arguments.

### Compare one gradient step with one Newton step

At $(a,w)=(0,0)$, all probabilities equal $1/2$. Mean cross-entropy is $\log 2\approx0.693147$. Summing the four feature-weighted residuals gives $g=(0,-1/2)^\top$. The Hessian is

$$
H=\begin{pmatrix}1/4&1/8\\1/8&3/8\end{pmatrix}.
$$

A unit gradient step gives $(0,0.5)$ with loss $0.488641$. Solving $H\Delta=-g$ gives the Newton displacement $(-0.8,1.6)$, whose loss is $0.228968$. The non-zero intercept displacement comes from the off-diagonal curvature, despite a zero intercept gradient at the starting point. Both calculations assume the same averaging convention. These two loss changes describe this first update on this dataset. They are not a general ranking of algorithms by accuracy or computational cost.

All four labels can be separated by the score $x-0.5$. Multiplying its intercept and slope by any positive $t$ preserves their threshold classifications, and as $t\to\infty$ the cross-entropy tends to zero. No finite coefficient vector attains zero because a finite sigmoid gives probabilities strictly between zero and one. Consequently a solver may keep increasing the coefficient norm even though classification accuracy has already reached 100%. A positive quadratic penalty on the slope, together with the presence of both classes, gives a finite minimiser in this example. In a plant, apparent separation in a tiny sample warrants more labelled batches, especially near the decision boundary.

## 5. Stochastic gradients and sampling design

For $F(\theta)=n^{-1}\sum_i\ell_i(\theta)$, draw an index $I$ uniformly from the training records. Conditional on the current $\theta$ and an independent fresh draw, $E[\nabla\ell_I(\theta)\mid\theta]=\nabla F(\theta)$. This unbiasedness concerns the finite training objective. A dataset containing many correlated parts from one production run can still poorly represent performance on a new run. For non-uniform sampling with selection probability $q_i>0$, an unbiased single-record estimator for the uniform objective is $\nabla\ell_i(\theta)/(nq_i)$. Oversampling defects without adjusting weights intentionally changes the objective and potentially the calibration of the resulting probabilities.

Return to squared-error calibration and start at $(0,0)$. The three per-record slope derivatives are $1,0,-4$. Their mean is $-1$, matching the full slope gradient. Their population variance at the fixed initial parameter is $[(1+1)^2+(0+1)^2+(-4+1)^2]/3=14/3$. With two independent uniform draws *with replacement*, the average of their gradients has variance $7/3$. With two distinct uniform draws *without replacement*, the three unordered pair means are $0.5,-1.5,-2$, whose variance is $7/6$. The sampling protocol accounts for the difference, even though both batch sizes equal two.

The update $\theta_{k+1}=\theta_k-\alpha_k g_k$ trades off computation and noise. With a fixed non-zero step, random gradients may continue to move a parameter after the full gradient is close to zero. For these least-squares records the residuals at the optimum are not all zero, so some individual gradients remain non-zero. A declining step can reduce late variation. The familiar conditions $\sum_k\alpha_k=\infty$ and $\sum_k\alpha_k^2<\infty$ appear in convergence results under further assumptions on noise, objective regularity and stability. A finite run requires an empirical check of its budget, termination rule and dependence on the random seed. Compare runs at the same number of records processed when the cost of a batch increases with its size.

## 6. Nonsmooth penalties and proximal updates

Absolute-value penalties can produce coefficients that are exactly zero. For $F(a,w)=L(a,w)+\lambda|w|$, the derivative of $|w|$ is 1 for $w>0$ and $-1$ for $w<0$. At zero its convex subdifferential is the entire interval $[-1,1]$. After profiling out the intercept, the slope must satisfy $0\in hw-c+\lambda\partial|w|$. If $|c|\le\lambda$, zero satisfies this inclusion. Otherwise the optimum is

$$
w^*=\frac{S_\lambda(c)}{h},\qquad S_\tau(v)=\operatorname{sign}(v)\max\{|v|-\tau,0\},\quad h>0.
$$

For the calibration data $h=2/3$, $c=1$. At $\lambda=0.5$, the fitted slope is $0.5/(2/3)=0.75$. When $\lambda\ge1$, the slope becomes zero. The intercept remains $7/3$ because the feature is centred. Unlike ridge, whose finite penalty leaves a non-zero slope whenever $c\ne0$, the absolute-value penalty has a finite threshold for exclusion. A zero coefficient is a property of the specified data, units and penalty. It is not a physical demonstration that a sensor carries no useful information.

A proximal-gradient step first follows the gradient of the smooth loss and then solves a small nonsmooth minimisation. For the slope, write $v=w-\alpha\nabla_w L(a,w)$ and minimise $\tfrac12(u-v)^2+\alpha\lambda|u|$ in $u$. If $v>\alpha\lambda$, the positive-branch derivative gives $u=v-\alpha\lambda$. If $v<-\alpha\lambda$, the negative branch gives $u=v+\alpha\lambda$. Between those limits, the subgradient at zero contains zero. This proves that $u=S_{\alpha\lambda}(v)$. The intercept receives an ordinary gradient step. For convex smooth $L$ with Lipschitz gradient, $\alpha\le1/L_{\mathrm{grad}}$ is a sufficient fixed step for the usual descent guarantee.

At $a=7/3,w=0$, choose $\lambda=0.5$ and $\alpha=1$, valid here since the largest full Hessian eigenvalue is 1. The smooth slope gradient is $-1$, so $v=1$ and the first slope is $0.5$. The next smooth gradient is $(2/3)(0.5)-1=-2/3$. Its trial value $7/6$ shrinks to $2/3$, moving towards $0.75$. At $w=0.75$ the smooth gradient is $-0.5$, yet the proximal update returns the same slope. Monitoring the smooth gradient norm alone would misdiagnose a failure to converge.

## 7. Check numerical convergence and predictive performance

A directional gradient check compares $g^\top d$ with $[F(\theta+\epsilon d)-F(\theta-\epsilon d)]/(2\epsilon)$. Choose the same data and deterministic model state for both evaluations. If $F$ has a bounded third derivative along the line, the truncation error is of order $\epsilon^2$. The subtraction also loses significant digits when $\epsilon$ is very small, so check several increments before interpreting a discrepancy. At $(a,w)=(0.2,-0.4)$ and $d=(0.6,-0.8)$ on the four-batch logistic example, $\epsilon=10^{-5}$ gives $0.49736058$ to eight displayed decimal places by both methods. This checks one direction at one point. Testing other directions, parameter values and exceptional inputs complements it. At a nonsmooth kink, use a subgradient or proximal check in place of differentiating through the kink.

For smooth unconstrained optimisation record objective value, full gradient norm, step size and parameter change. For smooth constrained optimisation also record primal violation and a stationarity or projected-gradient residual. For an L1 problem with update map $T_\alpha$, use $G_\alpha(\theta)=(\theta-T_\alpha(\theta))/\alpha$. A zero mapping satisfies the first-order inclusion for the convex composite objective. Monitor the data and penalty terms separately so that changes in regularisation cannot be mistaken for mere numerical improvement. Very small parameter changes accompanied by a large stationarity residual are a reason to inspect step size and scaling.

To examine prediction, keep entire future batches or runs separate when the intended deployment involves new production conditions. As an arithmetic illustration, suppose a later observation at $x=2$ has measured displacement 4 µm. Ordinary least squares predicts $16/3$ µm and incurs squared error $16/9$ µm². The ridge fit with $\lambda=1/3$ predicts $13/3$ µm and incurs $1/9$ µm². Both training problems were solved exactly. One later point is useful for showing how to calculate a held-out error, but cannot establish a stable ranking. If this observation influenced the choice of $\lambda$, it belongs to validation and a fresh evaluation set is needed for an independent final comparison.

## Solved exercises

1. **Constant input settings.** All calibration runs use $x=2$ and the average measurement is 6 µm. Characterise the least-squares solutions and the ridge solution with an unpenalised intercept. **Solution.** All predictions are the constant $a+2w$. Their squared error is minimised at the observed mean, so every $(a,w)$ on $a+2w=6$ fits equally well. Any positive slope penalty selects $w=0,a=6$. Repeating runs at the same setting improves evidence about the mean there but does not estimate an unpenalised slope.
2. **Change the units consistently.** If the setting is expressed as $x'=1000x$, find an equivalent ridge coefficient for $\lambda=1/3$ and an equivalent L1 coefficient for $\lambda=0.5$. **Solution.** Since $w'=w/1000$, equality of $\lambda' (w')^2/2$ and $\lambda w^2/2$ requires $\lambda'=10^6/3$. Equality of $\lambda'|w'|$ and $\lambda|w|$ instead requires $\lambda'=500$. Quadratic and absolute penalties transform differently.
3. **Observe a confident logistic error.** A classifier gives a logit of $z=1000$ to a good part, $y=0$. Approximate its loss, score derivative and curvature. **Solution.** The stable loss is $1000+\log(1+e^{-1000})\approx1000$. The score derivative is $\sigma(1000)-0\approx1$ while curvature $\sigma(1000)(1-\sigma(1000))\approx0$. A very small curvature on this observation coexists with a large loss and a substantial derivative.
4. **Sample with unequal probabilities.** At the initial calibration parameter, sample the observations $(-1,1),(0,2),(1,4)$ with probabilities $(1/4,1/4,1/2)$. Find the expected uncorrected slope gradient and the corrected estimator. **Solution.** The uncorrected mean is $(1/4)(1)+(1/4)(0)+(1/2)(-4)=-7/4$. Weighting by $1/(3q_i)$ gives possible slope estimates $4/3,0,-8/3$. Their expectation is $1/3-4/3=-1$, the uniform full gradient.
5. **Diagnose an L1 iterate.** At $a=7/3,w=0.5$, compute the slope component of the proximal-gradient mapping for $\alpha=1,\lambda=0.5$. **Solution.** The next slope is $2/3$, so the mapping is $0.5-2/3=-1/6$. At the optimum $w=0.75$ this mapping is zero. The example distinguishes the size of the remaining step from the change in loss, which measures a different quantity.
6. **Check a scaling error in code.** A colleague minimises the sum of three half-squared errors plus $\lambda w^2/2$ while using the $\lambda=1/3$ intended for the mean loss. What slope does this code return? **Solution.** Divide the whole implemented objective by three. Its effective coefficient beside the mean loss is $1/9$, giving $w=1/(2/3+1/9)=9/7$, instead of 1. To implement the intended mean-loss ridge in sum form, multiply the original penalty by three.
