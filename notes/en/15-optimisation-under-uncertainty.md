# Choosing an optimisation model when the data can change

A nominal production plan assumes every coefficient is known. In practice, three different difficulties arise. A proposed correction may move too far from a calibrated operating point. Processing times may vary within engineering tolerances, with little evidence for a probability law. Demand may be uncertain now but observable before an emergency order is placed. These difficulties call for different models. In each lesson, specify what is known at decision time, which choices may depend on later information and what evidence would invalidate the model.

## Lesson 31. Quadratic programming, projection and a local nonlinear model

Two controls are expressed in dimensionless calibrated units. A learning procedure proposes $a=(3,1)$, but an engineer imposes $x+y\leq2$ with $x,y\geq0$. The second control costs four times as much to move away from its proposal in squared units. The decision is the feasible point closest to the proposal in a declared metric. Its strictly convex quadratic programme is

$$
\min_{x,y}\ \tfrac12(x-3)^2+2(y-1)^2,\qquad
x+y\leq2,\quad x,y\geq0.
$$

The unconstrained minimiser $(3,1)$ is infeasible. Test a solution on the resource boundary with both coordinates positive. With multiplier $\lambda\geq0$ for $x+y-2$, stationarity gives $x=3-\lambda$ and $y=1-\lambda/4$. Setting their sum to 2 gives $\lambda=8/5$, hence $(x,y)=(7/5,3/5)$ with objective $8/5$. Both variables are positive, the resource row is tight and complementary slackness holds. These conditions are sufficient because the objective is convex and constraints are affine. Strict convexity gives uniqueness. A Euclidean projection would have produced $(2,0)$. The weighted projection preserves more of the costly second adjustment.

For a new budget $b$ near 2, the budget derivative of the minimum cost is $-\lambda$. This sign is worth checking: relaxing a minimisation constraint cannot increase the optimal cost. At $b=2$, an extra hundredth of a unit is worth about 0.016 units of correction cost. For an exact check on the range where both variables are positive and the sum constraint is active, solve $4-5\lambda/4=b$. The value becomes $2(4-b)^2/5$. Its derivative at 2 is $-8/5$. At $b\geq4$ the proposal itself is feasible and the value becomes zero.

**From a QP to sequential quadratic programming.** Suppose a second limit is the nonlinear condition $g(x,y)=x^2+y-2\leq0$. Around a current point $v$ a sequential quadratic programming (SQP) subproblem uses a quadratic local model of the objective or Lagrangian and the inequalities $g(v)+\nabla g(v)^\top d\leq0$ for the step $d$. Take $v=(1,1)$, on the boundary. The direction $d=(0.2,-0.4)$ satisfies the linearised constraint with equality, yet $g(v+d)=0.04$. Even $g(v+td)=0.04t^2>0$ for every $t>0$. Simply halving this *tangent* step never recovers feasibility. A second-order correction to $d_y=-0.44$ restores the exact equality at the full step, or a method can seek a direction with a strictly inward margin. The same issue arises for a protected risk in HCLM: the exact finite-step check depends on curvature. An accepted geometric move still needs appropriate data to establish its operational risk.

**Exercise.** Change the metric weights to $(1,1)$. Determine the nearest point, then test whether the original weighted projection is still optimal under the new metric. **Solution.** The Euclidean projection onto the sum boundary subtracts 1 from each coordinate and gives $(2,0)$. Its half-squared distance is 1. At $(1.4,0.6)$ the Euclidean objective is 1.36. Feasibility carries over under a change of metric; optimality here does not.

## Lesson 32. Robust optimisation and an uncertainty budget

At nominal production levels the first row is $2x+y\leq10$. An adverse perturbation can add up to half a machine-hour per tonne of A and one per tonne of B. The engineering team warrants a set of simultaneous perturbations, represented by $0\leq z_1,z_2\leq1$ and $z_1+z_2\leq1$. This last inequality is the uncertainty budget. The maximum row loss at a fixed nonnegative plan is

$$
\max_{z_1,z_2\geq0,\ z_1+z_2\leq1}
(0.5x)z_1+yz_2=\max(0.5x,y).
$$

All the uncertainty budget can be assigned to the larger coefficient, which proves attainability. The robust row $2x+y+\max(0.5x,y)\leq10$ is equivalent to imposing both $(5/2)x+y\leq10$ and $2x+2y\leq10$. Keep $x+2y\leq8$ for inspection. The nominal optimum $(4,2)$ would require 12 machine-hours in a permitted adverse case. At the intersection of the two new rows the plan is $(10/3,5/3)$ and the margin is $70/3$. Inspection uses $20/3$ hours. Multiplying the robust rows by $2/3$ and $5/3$, respectively, gives $5x+4y\leq70/3$, a global optimality certificate. The nominal margin of 28 falls by $14/3$. That difference pays for a guarantee over the stated set.

If the two coefficients may attain their worst values simultaneously, the budget must admit $(1,1)$. The row becomes $(5/2)x+2y\leq10$, giving $5x+4y\leq20$. The feasible plan $(4,0)$ attains 20. The change from $70/3$ to 20 reveals which assumption merits measurement at the plant: can both operations really slow down together? An uncertainty set expresses allowed combinations. A probability of violating it would need supporting statistical evidence. In the Bertsimas–Sim model the budget extends to many coefficients; the counterpart derived above is its elementary two-coefficient case. [Bertsimas and Sim, 2004](https://doi.org/10.1287/opre.1030.0065)

**Exercise.** Keep the single-deviation budget but allow 12 machine-hours. Does the earlier nominal plan $(4,2)$ now pass the robust checks? **Solution.** Both robust rows equal 12 and inspection uses eight hours. Multiplying the robust rows by the same nonnegative weights gives the upper bound $12(7/3)=28$, reached by this plan. A two-hour reserve exactly recovers the original output mix in this instance.

## Lesson 33. Two-stage planning, expected loss and tail risk

Before the shift, reserve $q\in[0,12]$ units of finishing capacity at cost 2 per unit. After demand $D$ is known, buy emergency capacity at 5 per missing unit. Unused reservations have no salvage value. Suppose $D$ takes the values 4, 8 and 12 with probabilities 0.5, 0.3 and 0.2. At the first stage the same $q$ must be used in every scenario. At the second stage, separate quantities $y_d$ may depend on the observed demand. The deterministic-equivalent LP has objective $2q+5\sum_d p_d y_d$ with constraints $y_d\geq d-q$ and $y_d\geq0$. Positive emergency cost gives $y_d=(d-q)_+$, where $(u)_+=\max(u,0)$.

For $q$ between two successive demands the expected-cost slope is $2-5\Pr(D>q)$. Below 4 it is $-3$, between 4 and 8 it is $-0.5$, and between 8 and 12 it is $1$. Thus an expected-cost minimiser reserves eight units. An analyst who selects $q=d$ separately in each scenario computes a perfect-information benchmark: its expected cost is $2\mathbb E[D]=13.6$. The decision maker who must reserve before seeing demand pays 20. Perfect information would therefore be worth at most 6.4 per shift under this model.

| $q$ | $C(q,4)$ | $C(q,8)$ | $C(q,12)$ | $\mathbb E[C]$ | $\mathrm{CVaR}_{0.8}(C)$ |
|---:|---:|---:|---:|---:|---:|
| 4 | 8 | 28 | 48 | 22 | 48 |
| 8 | 16 | 16 | 36 | 20 | 36 |
| 12 | 24 | 24 | 24 | 24 | 24 |

The final column is the mean cost in the worst 20% of outcomes, counting a proportional part of an atom at the quantile if necessary. Here the most demanding scenario already has weight 0.2. For a general finite distribution of losses $C_d$, introduce a threshold $t$ in cost units and excesses $u_d\geq C_d-t$, $u_d\geq0$. The Rockafellar–Uryasev expression for conditional value-at-risk is

$$
\mathrm{CVaR}_\alpha(C)=\min_t\left[t+\frac{1}{1-\alpha}\sum_d p_d(C_d-t)_+\right],\qquad 0<\alpha<1.
$$

Minimising expected cost reserves 8. Minimising this tail criterion reserves 12. A manager can state an intermediate requirement, for example $\mathrm{CVaR}_{0.8}\leq30$. On $8\leq q\leq12$ the worst cost is $2q+5(12-q)=60-3q$. The constraint requires $q\geq10$. Expected cost on that interval equals $12+q$, so the cheapest feasible reservation is 10, with expectation 22 and tail loss 30. A stated tail cap produces an interpretable trade-off between average and exceptional shifts. It still depends on the scenario probabilities; estimating these is a separate task. [Rockafellar and Uryasev, 2000](https://doi.org/10.21314/JOR.2000.038)

**Exercise.** Replace the hard cap by the weighted objective $(1-\lambda)\mathbb E[C]+\lambda\mathrm{CVaR}_{0.8}$ with $0\leq\lambda\leq1$. Where does the decision change? **Solution.** For $q$ between 8 and 12 the slope is $(1-\lambda)-3\lambda=1-4\lambda$. Below 8 both components decrease. The optimum is 8 when $\lambda<1/4$, 12 when $\lambda>1/4$, and every reservation between 8 and 12 ties at equality. A quoted compromise should specify either this preference or an explicit cap.

**Computational work.** Run the [planning lab](../../labs/en/14_planning_methods.py). Compare the robust plan and the two-stage plan before interpreting the numbers. The former protects feasibility against a specified set. The latter reserves capacity before uncertainty is resolved and pays recourse costs afterwards. They answer different questions even when both fit in an LP solver.
