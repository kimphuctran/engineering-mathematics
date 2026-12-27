# The mathematics of machine learning

A predictive model maps a representation of a measurement to an output. Three questions precede algorithm selection. Which directions in the data can be identified? What discrepancy is being minimised? Which future observations is the experiment meant to represent? This chapter works through matrix geometry, dimension reduction and generalisation. The [companion program](../../labs/en/09_linear_algebra_for_learning.py) reproduces the three cases.

## Lesson 19. Vectors, projections and identifiable regression coefficients

### Rows, columns and units

A design matrix $X\in\mathbb R^{n\times d}$ places one observation in each row and one feature in each column. The product $Xw$ has one prediction per row. If a column is pressure in kPa and the target is thickness in mm, its coefficient in a linear model has units mm/kPa. A constant column models an intercept. Transposing the matrix changes the meaning of multiplication; $X^\top r$ gives one residual–feature inner product per column. Before differentiating, check that the resulting gradient has the same number of entries as $w$.

Two vectors are orthogonal when their inner product is zero. Projecting a measurement vector $y$ onto the column space of $X$ means finding a vector $Xw$ such that the residual $r=y-Xw$ is orthogonal to every column. For any proposed displacement $v$,

$$
\|y-X(w+v)\|_2^2=\|r\|_2^2-2v^\top X^\top r+\|Xv\|_2^2.
$$

If $X^\top r=0$, no displacement lowers the loss. Conversely, if $X^\top r\ne0$, taking a sufficiently small positive multiple of $X^\top r$ for $v$ lowers it. Thus the normal equations $X^\top Xw=X^\top y$ exactly characterise least-squares minimisers. This argument proves optimality directly, and also explains which changes leave the objective unchanged: any $v$ in the null space of $X$ has no effect on fitted values.

### Worked calibration example

Three calibration inputs are $x=(-1,0,1)$, with measured responses $y=(1,2,6)$. Fit $a+bx$ using a constant column and a slope column. The columns are orthogonal because $\sum x=0$. Consequently

$$
X^\top X=\begin{pmatrix}3&0\\0&2\end{pmatrix},\qquad
X^\top y=\begin{pmatrix}9\\5\end{pmatrix}.
$$

The solution is $a=3$, $b=5/2$. Fitted responses are $(1/2,3,11/2)$ and residuals are $(1/2,-1,1/2)$. Their sum is zero, their dot product with $x$ is zero and their squared norm is $3/2$. For a different pair $(3+u,5/2+v)$ the squared loss is exactly $3/2+3u^2+2v^2$. The two coefficients have different curvatures because the columns have different squared lengths.

Now add a duplicate feature $2x$. Predictions become $a+(b+2c)x$. The data determine $b+2c=5/2$ and $a=3$. They cannot distinguish $(b,c)=(5/2,0)$ from $(1/2,1)$. The fitted response is unique, but an interpretation assigning a separate contribution to each channel needs additional information. Near duplication gives almost the same ambiguity in the presence of measurement noise.

### Singular directions and numerical conditioning

If $X=U\Sigma V^\top$, each right singular direction $v_i$ is mapped to $\sigma_i u_i$. For nonzero singular values, the minimum-norm solution has component $u_i^\top y/\sigma_i$ along $v_i$. A small $\sigma_i$ can magnify a small perturbation of $y$. For $X=\operatorname{diag}(1,0.01)$, replacing $y=(1,0.01)$ by $(1,0.011)$ moves the second coefficient from 1 to 1.1. The input perturbation has size 0.001 while the coefficient change has size 0.1. A coefficient can be unstable even if the reconstruction error of the measured data remains small.

In exact arithmetic the normal equations are an elegant characterisation. For full column rank, the spectral condition number of $X^\top X$ is $\kappa_2(X)^2$ because its eigenvalues are $\sigma_i^2$. QR factorisation instead writes $X=QR$, with orthonormal columns in $Q$ and a triangular $R$, and solves $Rw=Q^\top y$. SVD is valuable when diagnosing rank or choosing a regularisation strength. An explicit matrix inverse is unnecessary for any of these approaches.

### Exercises with solutions

1. **Shift the feature origin.** Replace every $x$ by $x'=x+10$. **Solution.** Since $x=x'-10$, the same fitted line has equation $-22+(5/2)x'$. The intercept changes and the fitted values do not. If the intercept is omitted, the two fits need not agree.
2. **Choose a minimum-norm solution.** Among all $b+2c=5/2$, minimise $b^2+c^2$. **Solution.** The shortest vector in that affine line lies in the direction $(1,2)$. Write $(b,c)=t(1,2)$, so $5t=5/2$ and $(b,c)=(1/2,1)$. This is a geometric convention that selects one representative.
3. **Weight a repeated measurement.** Give the middle calibration point twice the weight of the other points. **Solution.** The weighted columns remain orthogonal. The intercept is $(1+2(2)+6)/4=11/4$, and the slope remains $(6-1)/2=5/2$. Weighting changes the inner product that defines orthogonality.

## Lesson 20. Covariance geometry and principal components

### From a cloud of measurements to a direction

Let $Z$ be the matrix of centred observations. For this finite dataset define $C=Z^\top Z/n$. If estimating a population covariance from an iid sample with estimated mean, $1/(n-1)$ instead gives the usual unbiased estimator. The two conventions yield the same eigenvectors here. For a unit vector $u$, the variance of its scores $Zu$ under the empirical distribution is $u^\top Cu$. It is a scalar with squared measurement units.

To maximise $u^\top Cu$ over $\|u\|_2=1$, diagonalise the symmetric positive semidefinite matrix $C$. Writing $u=\sum_i a_i v_i$ in an orthonormal eigenbasis gives $u^\top Cu=\sum_i\lambda_i a_i^2$, with $\sum_i a_i^2=1$. The maximum is the largest eigenvalue, achieved by a leading eigenvector. The result also minimises rank-one squared reconstruction error: $\|z-(z^\top u)u\|_2^2=\|z\|_2^2-(z^\top u)^2$. If the two largest eigenvalues coincide, there can be many equally good directions.

### Two sensors sharing a common mode

Four centred observations from two sensors in the same units are $(2,1),(-2,-1),(1,2),(-1,-2)$. Compute the empirical covariance:

$$
C=\begin{pmatrix}2.5&2\\2&2.5\end{pmatrix}.
$$

The common direction $(1,1)/\sqrt2$ has eigenvalue 4.5, while the difference direction $(1,-1)/\sqrt2$ has eigenvalue 0.5. The common component accounts for $4.5/(4.5+0.5)=90\%$ of the variance. Projecting $(2,1)$ onto it gives score $3/\sqrt2$ and reconstruction $(1.5,1.5)$. Every observation has squared reconstruction error 0.5, hence the four-record total is 2. A model that records only the projection has lost the sign of the sensor disagreement.

![Centred sensor pairs, their common direction and rank-one reconstructions.](figures/pca.png)

Suppose a class label is one precisely when the first sensor exceeds the second. Then examples $(2,1)$ and $(1,2)$ have opposite labels but the same retained score. The lower-variance difference component predicts the class perfectly in this small example. Explained variance measures reconstruction of inputs. It does not measure discrimination of a target that never entered the objective. This distinction matters in condition monitoring when a fault first appears as weak disagreement between redundant measurements.

### Scaling, leakage and principal subspaces

Multiplying the second channel by ten changes the covariance to $\left(\begin{smallmatrix}2.5&20\\20&250\end{smallmatrix}\right)$. A leading component in raw numerical units will now emphasise the second coordinate. Whether to standardise both channels is an engineering choice. Correlation-based PCA gives equal marginal variances, useful when numerical units are arbitrary. A noisy low-variance channel may get undue weight after division by its small standard deviation. Determine centring, scaling and principal directions using the training data, and apply those stored values to new records.

For more channels, retaining $k$ orthonormal directions with largest eigenvalues gives average squared reconstruction loss $\sum_{i>k}\lambda_i$ under the stated convention. A large gap between $\lambda_k$ and $\lambda_{k+1}$ can make the retained subspace easier to estimate, while directions associated with nearly tied eigenvalues may rotate from sample to sample. Since $u$ and $-u$ represent the same principal direction, signed loadings from two fits cannot be compared before choosing a sign convention.

### Exercises with solutions

1. **Unbiased convention.** Recalculate the eigenvalues with denominator $n-1$. **Solution.** Multiply both by $4/3$, obtaining 6 and $2/3$. The variance share remains $90\%$, and projection coordinates are unchanged.
2. **Detect disagreement.** A new centred reading is $(3,-3)$. Find its common score and its rank-one reconstruction error. **Solution.** Its common score is zero. Its reconstruction is $(0,0)$ and its squared residual is 18. A monitor that examines only score magnitude would miss this unusual pattern.
3. **Is rank one enough?** For the four records, the mean squared Euclidean reconstruction error must be below 0.4. **Solution.** Rank one loses 0.5 per record on average, above the tolerance. Rank two reconstructs the centred training points exactly. New-record performance requires a separate check.

## Lesson 21. Empirical risk, validation units and decision loss

### What is the unit of prediction?

Let $f_\theta$ be a candidate model and $\ell(f_\theta(x),y)$ a specified loss. Empirical risk is the mean loss on a finite sample. Population risk is its expectation under a named future distribution. A set of independent production runs and a set of overlapping windows from one run define different sampling mechanisms. Increasing the number of windows may improve measurement precision within a run without increasing the number of machines represented in a study.

For squared error and a new pair $(X,Y)$ with finite second moments, define $m(X)=E[Y\mid X]$. Expanding $(Y-f(X))^2$ around $m(X)$ and taking the conditional expectation removes the cross-term, since $E[Y-m(X)\mid X]=0$. It follows that

$$
E[(Y-f(X))^2]=E[\operatorname{Var}(Y\mid X)]+E[(m(X)-f(X))^2].
$$

The first term is uncertainty remaining at a given input representation, and the second measures approximation or estimation error of the predictor. An additional sensor can change both terms by changing the information on which we condition. Under a different target loss, a different conditional summary is optimal, for example a conditional median for absolute error.

### Worked counterexample to window-level evaluation

Four synthetic runs have identifiers $r=0,1,2,3$. For teaching purposes their labels alternate $0,1,0,1$. Each produces two nearly identical feature values $r$ and $r+0.01$. Fit a nearest-neighbour predictor using the first value of every run and test it on the second. Every test value is distance 0.01 from a training example with the same label. The apparent accuracy is 4/4.

Now hold out one entire run at a time and train on both values of each other run. Each nearest neighbour comes from an adjacent run and consequently has the opposite label. The aggregate accuracy is 0/8. Both calculations are correct for the question asked. Only the grouped split addresses performance on a new run. The two data points share a run-specific signature; the example shows exactly how a model exploits it even without being given the literal run identifier.

Training, model selection and final evaluation have distinct jobs. Estimate preprocessing parameters inside each training fold. Choose feature definitions and hyperparameters using a development procedure that represents deployment. Finally evaluate once on an independent test set with the chosen rule frozen. If deployment is on a future machine, chronological separation and grouping by machine may both matter. In that case random folds over runs from the same few machines still measure the wrong quantity.

### Probability, classification and action

A probability forecast $p$ for a binary label may guide more than one decision. With probabilities calibrated for the target population, zero cost for correct decisions, false-alarm cost $c_F>0$ and missed-event cost $c_M>0$, acting has conditional cost $(1-p)c_F$ and waiting costs $pc_M$. Act when $p\ge c_F/(c_F+c_M)$ if ties are resolved by acting. With costs 1 and 9 the threshold is 0.1. This is a decision threshold derived from losses; a raw neural-network score on an arbitrary scale need not support that interpretation.

To see the effect of prevalence, consider sensitivity 0.9 and a false positive rate of 0.05. In a population of 10,000 with event prevalence 2%, the expected counts are 180 true positives, 20 false negatives, 490 false positives and 9,310 true negatives. Positive predictive value is only $180/670\approx26.9\%$. A fixed review capacity can therefore become a binding constraint even when both class-conditional rates appear good. The inspection capstone shows one way to express that constraint mathematically.

### Exercises with solutions

1. **Expected cost.** With the preceding expected counts, let a miss cost 9 and a false alarm cost 1. **Solution.** Expected total cost is $9(20)+490=670$ units, or 0.067 per item. Never acting costs $9(200)=1800$. The improvement depends on the specified costs and target prevalence.
2. **Fit preprocessing once?** A study estimates its mean, standard deviation and PCA using all records before cross-validation. **Solution.** Each held-out record influences the transformation of its own features. Refit all three transformations using only training-fold records before applying them to validation data. A frozen calibration from an earlier independent study could be used as supplied.
3. **Unequal run lengths.** Run A provides 100 windows, of which 95 are correctly classified. Run B provides ten, with five correct. **Solution.** Window-weighted accuracy is $100/110=90.9\%$. If the next run is equally likely to come from either regime and each run is to count equally, average the two run rates to obtain $(0.95+0.5)/2=72.5\%$. The desired prediction unit decides which weighting is appropriate.

For additional background, see Deisenroth, Faisal and Ong, *Mathematics for Machine Learning*, especially the treatments of matrix decompositions, linear regression and principal component analysis. [Authors’ book page](https://mml-book.github.io/)

### What the readout can identify

The null space in Lesson 19 reappears when the columns describe a learned representation. A fixed readout constrains only the features it can see. Calculate the covariance before and after a contraction in a null direction, and test which predictions change. [Work the fixed-readout example](12-hclm-mathematical-foundations.md)
