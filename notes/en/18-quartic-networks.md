# Research study. How can we certify the minimum of a paired quartic network?

**Author’s note.** I developed this line of research between 2009 and 2018. I completed the research manuscript in 2026. Its first arXiv version was submitted on 16 December 2026. Its question connects two subjects in this course. Newton’s method proposes a candidate equilibrium. A global lower bound tells us how much better another equilibrium could be. The two-site example below was constructed for this edition. [Kim Phuc Tran, arXiv:2612.26112v1](https://arxiv.org/abs/2612.26112v1)

### Two displacements at one site

Imagine a pair of opposed strips whose signed displacements are $x_i^+$ and $x_i^-$. Write $h_i=(x_i^++x_i^-)/2$ for the motion they share, and $t_i=(x_i^+-x_i^-)/2$ for the displacement in opposition. Adding the same amount to both readings changes $h_i$ alone. The field acts on $t_i$, while a connection to another site transmits $h_i$. This distinction determines which variables a sparse certificate needs to retain.

Take two identical sites with coefficients $a=d=1$, $b=2$ in equation (1) of the preprint. Use the interaction matrix with all four entries equal to one half. In these scaled coordinates the site energy and the network energy are

$$
P(h,t)=\tfrac12 h^4+3h^2t^2+\tfrac12 t^4+h^2+t^2-4t,
$$

$$
E=P(h_1,t_1)+P(h_2,t_2)-\tfrac12(h_1+h_2)^2.
$$

### An equilibrium that comes with its own proof

The common motion vanishes at $h_1=h_2=0$. Along that slice the site energy is $f(t)=t^4/2+t^2-4t$. Its derivative is $2(t^3+t-2)$, so $t=1$ is stationary. Two sites at this state give $E=-5$. This feasible value is an **upper** bound on the minimum. To show that the full four-dimensional problem attains exactly this value, first factor

$$
f(t)+\tfrac52=\tfrac12(t^2-1)^2+2(t-1)^2.
$$

Gathering the terms in the two means now gives an identity on the whole space:

$$
E+5=\tfrac12(h_1-h_2)^2+\sum_{i=1}^{2} S(h_i,t_i),
$$

$$
S(h,t)=\tfrac12(h^2)^2+3(ht)^2+\tfrac12(t^2-1)^2+2(t-1)^2.
$$

Every coefficient on the right is positive. Consequently $E\geq-5$ for every real choice of displacements. Equality forces $h_i=0$ from the quartic squares and $t_i=1$ from the last square. We have both a global lower bound and a unique feasible point attaining it. Each site certificate uses two variables and the edge term uses only the two means. If our best feasible energy had instead been $-1$, the interval $[-5,-1]$ would have bounded what remained to be gained.

### What changes when the sparse lower bound is loose?

On a larger network the site energies may differ. In the connected, sign-switchable class studied in the preprint, the interaction can be made attractive by a consistent choice of signs for the means. Eliminating each contrast gives a function of $p_i=h_i^2$. Replacing that function by its lower convex envelope yields a tractable bound. The replacement can leave a gap if a relaxed optimum sits where the envelope falls strictly below the site energy.

Section 3 of the preprint asks how to spend a budget of three variables on one edge in such a case. Let $\theta_i$ be the slope of the lower convex envelope at zero, and let $J$ be the interaction matrix after the change of signs. If $\operatorname{diag}(\theta)-J$ is positive semidefinite, the base bound is already exact. Otherwise this matrix has a negative eigenvalue, and Theorem 2 gives a unique, strictly positive relaxed solution. In this latter case let $\hat p_i>0$ denote the relaxed squared amplitude and $q_i$ the point at which the linear part of the site envelope meets its curved branch. Compute $v_i=\max(1,q_i/\hat p_i)-1$. A block on the oriented edge $i\to j$ uses $(h_i,h_j,t_j)$. Under the theorem’s assumptions, that single block strictly improves the base lower bound exactly when $v_i<v_j$. The direction chooses which end supplies the contrast. It does not assert that physical forces have that direction. A strict improvement can still leave a residual gap. [Section 3, Theorem 4](https://arxiv.org/html/2612.26112v1#S3)

### Newton steps and objective values

Return to one site with $h=0$. Newton’s method for stationarity applies to $r(t)=t^3+t-2$. Its update is $t_{\mathrm{new}}=t-r(t)/(3t^2+1)$. Starting at zero, the full step takes $t$ to $2$. Although the curvature is positive everywhere, the energy increases from $f(0)=0$ to $f(2)=4$. Halving that step gives $t=1$ and $f(1)=-5/2$. Computing a Newton direction, choosing a step length and proving global optimality are three separate calculations. In Section 5 the preprint compares a paired Newton iteration with a specified difference-of-convex iteration under explicit coefficient and initialisation hypotheses. Our scalar step illustrates why it matters to state such hypotheses when comparing algorithms.

### Exercises with solutions

1. Displace only the common mode of site 1. Set $(h_1,h_2,t_1,t_2)=(1,0,1,1)$. How much energy can still be saved? **Solution.** The edge square contributes $1/2$, the site 1 terms contribute $1/2+3$, and the site 2 terms vanish. Thus $E+5=4$, or $E=-1$. Returning to the certified optimum saves exactly four energy units.
2. Suppose the relaxation of another admissible instance returns $(q_i,\hat p_i)=(1,2)$ and $(q_j,\hat p_j)=(3,2)$. Which contrast should the certificate retain? **Solution.** The mismatch values are $0$ and $1/2$. Retain $t_j$ with the two means. The theorem predicts a strict improvement for $i\to j$. These ratios alone do not quantify the improvement.
3. At $t=0$, gradient descent on the site energy uses $t_{\mathrm{new}}=0-\eta f'(0)=4\eta$. Which learning rate lands on the minimiser in one step? **Solution.** $\eta=1/4$. The larger value $\eta=1/2$ reaches $2$ and raises the energy. For a new energy function one must recompute the gradient and check the resulting step.

The [Python practical](../../labs/en/18_quartic_networks.py) evaluates the energy and its certificate independently in exact rational arithmetic. The identity above supplies the proof for all real inputs. The finite checks help find sign or copying errors in an implementation.
