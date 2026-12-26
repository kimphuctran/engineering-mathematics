# Part III. Optimisation in engineering

A production plan raises two questions. Can the operator carry it out with the resources available? If so, how much improvement is still possible? The five lessons in this part use small models so that either question can be answered by hand. All numerical data are illustrative. The [Part III lab](../../labs/en/03_optimisation.py) implements the calculations.

## Lesson 11. From a workshop description to a linear programme

### Build the model from its units

A workshop processes two materials, A and B. It plans in tonnes and can accept part of an order. One tonne of A requires two machine-hours and one inspection-hour. One tonne of B requires one machine-hour and two inspection-hours. Each shift has 10 machine-hours, pooled across machines, and 8 inspection-hours. After variable costs, the contribution margins are 5 and 4 million Vietnamese dong (VND) per tonne, respectively. Assume that the workshop can sell all its output and that the resource requirements per tonne remain constant throughout the shift.

Let $x,y$ denote tonnes of A and B. For each resource, multiply the hours per tonne by the corresponding quantity and sum over products. Both sides of a resource constraint are in hours. The shift's total contribution margin is in millions of VND. The linear programme is

$$
\max_{x,y} 5x+4y,\qquad 2x+y\le10,\quad x+2y\le8,\quad x,y\ge0.
$$

The inequalities allow the workshop to leave some capacity idle. An equality would force it to use every hour, even if doing so reduced the margin. A fixed start-up cost for A, incurred even for a very small order, would require a change to the objective. A binary variable indicating whether the machine is started would turn this into a mixed-integer model.

### Why search the vertices?

The feasible region is a bounded convex polygon. Its sides lie on the two coordinate axes and the two resource lines. If $z=\theta p+(1-\theta)q$ lies on the segment between two feasible plans, the linear objective at $z$ is the same weighted average of its values at $p$ and $q$. At least one endpoint therefore matches or exceeds the value at $z$. Every point in the polygon is a convex combination of vertices, so it suffices to find a best vertex. If an objective contour coincides with an optimal edge, every point on that edge is optimal.

In order around the boundary, the vertices are $(0,0),(5,0),(4,2),(0,4)$. Solving $2x+y=10$ and $x+2y=8$ gives the third vertex. The corresponding contribution margins are $0,25,28,16$ million VND. The workshop should process **4 tonnes of A and 2 tonnes of B**, earning **28 million VND**. The checks $2(4)+2=10$ and $4+2(2)=8$ show that both resources are fully used. Producing only A, which has the higher margin per tonne, earns 25 million VND. The workshop runs out of machine time while inspection capacity remains.

### Lab and solved exercises

In the [lab](../../labs/en/03_optimisation.py), `production_vertices` computes intersections using exact rational arithmetic and `production_plan` evaluates the margin at each vertex. Before running it, sketch the polygon and draw the objective contours through $(5,0)$ and $(4,2)$.

1. **A contract requires at least 3 tonnes of B.** Find the new plan. **Solution.** For $3\le y\le4$, the inspection constraint gives $x\le8-2y$, which is tighter than the machine constraint. For each $y$, choose $x=8-2y$ because the coefficient of $x$ is positive. The resulting margin $40-6y$ is largest at $y=3$. The plan $(2,3)$ earns 22 million VND and uses 7 machine-hours.
2. **The margin on A rises to 8 million VND per tonne.** Find the entire optimal set. **Solution.** The objective is now $4(2x+y)$, bounded above by 40. Every feasible point on $2x+y=10$ attains this bound. These points form the segment from $(4,2)$ to $(5,0)$. To reserve the most inspection time for another order, the workshop could choose $(5,0)$.

## Lesson 12. Duality, optimality certificates and shadow prices

### From production planning to resource pricing

Return to the original resource requirements and margins in Lesson 11. Another department offers to buy all the available machine and inspection time at prices $u,v$ million VND per hour. If $2u+v\ge5$ and $u+2v\ge4$, the resources required for one tonne of either product are valued at least as highly as its contribution margin. Since $x,y,u,v$ are non-negative, every feasible production plan satisfies

$$
5x+4y\le (2u+v)x+(u+2v)y=u(2x+y)+v(x+2y)\le10u+8v.
$$

This chain of inequalities is **weak duality** for the workshop. Each feasible price pair provides an independently verifiable upper bound. To obtain the tightest bound, minimise $10u+8v$ over the stated price conditions and $u,v\ge0$. This is the dual of the linear programme in Lesson 11.

To match the margin of the plan $(4,2)$, both product-pricing inequalities must be equalities because the workshop produces positive amounts of A and B. Solving gives $u=2$, $v=1$. The combined value of the resources is $10(2)+8(1)=28$. The primal plan achieves 28 and the dual bound is also 28. Checking feasibility and these two values certifies optimality. A resource with unused capacity in an optimal plan must have zero price in a corresponding optimal dual solution. Otherwise the last inequality would be strict. A fully used resource can also have zero price.

### What is an extra machine-hour worth?

Set machine availability to $10+\delta$ and keep inspection time at 8 hours. If both resources are still fully used, solving their two equations gives

$$
x=4+\frac{2\delta}{3},\qquad y=2-\frac{\delta}{3}.
$$

Both quantities are non-negative when $-6\le\delta\le6$. Throughout this range the plan earns $28+2\delta$ million VND and the price pair $(2,1)$ yields the same bound. Starting at 10 machine-hours, one extra hour adds 2 million VND if both production quantities can be adjusted. An increase of 7 hours exceeds the valid range. Inspection then becomes the bottleneck, and the plan $(8,0)$ earns 40 million VND. Prices $(0,5)$ give the matching bound $8(5)=40$ while extrapolating the old price would give 42.

### Lab and solved exercises

Use `shadow_certificate` to check a price pair and compare its bound with `production_plan` in the [lab](../../labs/en/03_optimisation.py). Reduce machine availability from 10 hours to 4, then to 3. At 3 hours the old prices still give a valid upper bound, but the gap between the bound and the optimum is positive.

1. **The workshop can rent an extra inspection-hour for 0.7 million VND.** Should it do so? **Solution.** Capacities become $(10,9)$ and the new plan $(11/3,8/3)$ earns 29 million VND before rent. Prices $(2,1)$ certify the bound of 29. After paying rent, the workshop retains 28.3 million VND, an improvement of 0.3 million.
2. **The new product margins are $(7,3)$.** Find a plan and an optimality certificate. **Solution.** Five tonnes of A earn 35 million VND. Choose $(u,v)=(7/2,0)$. Then $2u+v=7$ and $u+2v=3.5\ge3$. The upper bound is 35, so $(5,0)$ is optimal. The three unused inspection-hours have no marginal value in this plan.

## Lesson 13. Smooth convex optimisation and gradient descent

### A calibration loss for two measurement channels

A test bench has two dimensionless calibration coefficients $a,b$. After normalising the measurements, the first channel has error $a-3$ and the second has error $b+1$. The procedure weights the loss on the second channel four times as heavily as the loss on the first. The objective is to minimise

$$
f(a,b)=\tfrac12\big[(a-3)^2+4(b+1)^2\big].
$$

Both weights are positive, so $(3,-1)$ is the unique minimiser. Knowing the answer in advance makes it possible to study the behaviour of the algorithm. The gradient is $(a-3,4(b+1))$ and the Hessian is diagonal with entries $1,4$. The largest curvature $L=4$ means that the same displacement changes the gradient faster in the $b$ direction. The smallest curvature $\mu=1$ gives strong convexity.

Gradient descent uses $z_{k+1}=z_k-\alpha\nabla f(z_k)$, where $\alpha$ controls the step size. For an objective whose gradient is Lipschitz with constant $L$, integrating the derivative along the segment from $z$ to $z+s$ gives $f(z+s)\le f(z)+\nabla f(z)^\top s+L\|s\|^2/2$. Substituting $s=-\alpha\nabla f(z)$ yields

$$
f(z_{k+1})\le f(z_k)-\alpha(1-L\alpha/2)\|\nabla f(z_k)\|^2.
$$

Thus any $0<\alpha<2/L$ reduces the objective when the gradient is non-zero. Taking $\alpha=1/L$ is convenient when a reliable curvature bound is available.

### Track the error and choose a stopping criterion

Starting at $(0,0)$ with $\alpha=1/4$, the first gradient is $(-3,4)$ and the new point is $(0.75,-1)$. Loss falls from $6.5$ to $2.53125$. The next step reaches $(1.3125,-1)$ with loss approximately $1.424$. The second channel reaches its target in one step. The updates satisfy $a_{k+1}-3=(1-\alpha)(a_k-3)$ and $b_{k+1}+1=(1-4\alpha)(b_k+1)$. At the chosen step size, the first error shrinks by a factor $3/4$ and the second vanishes. The level curves are ellipses with axes parallel to the channel coordinates.

If the bench reports $\|\nabla f(z_k)\|\le10^{-3}$, then $\|z_k-(3,-1)\|\le10^{-3}$. The squared gradient norm is $(a-3)^2+16(b+1)^2$, at least the squared distance to the solution. For a differentiable $\mu$-strongly convex objective with an unconstrained minimiser, the gradient norm divided by $\mu$ bounds the distance to the minimiser. Looking only at the change in loss between consecutive iterations could stop the procedure too early if the step size is very small.

### Lab and solved exercises

In the [lab](../../labs/en/03_optimisation.py), `gradient_trace` reports the coordinates, loss and gradient norm at each iteration. Compare the traces for $\alpha=0.25$, $0.4$ and $0.5$ from the same starting point.

1. **Take $\alpha=0.4$.** How do the two channels approach their targets? **Solution.** The error factors are $0.6$ and $-0.6$. The Euclidean distance contracts by a factor of $0.6$ each step, while the second channel's error changes sign. Loss decreases by a factor of $0.36$ per step.
2. **Take $\alpha=0.5$ and start at $(0,0)$.** Does the algorithm reach the solution? **Solution.** The first error halves each step. The second error is multiplied by $-1$, so $b$ alternates between $0$ and $-2$. Loss tends to 2 and the distance to the solution tends to 1. This is the limiting step size $2/L$.

## Lesson 14. Constrained optimisation and the Karush–Kuhn–Tucker conditions

### Allocate flow under a total capacity limit

Two branches of a cooling system have target flows of 4 and 2 normalised units, respectively. The pump has total capacity $D$. Assuming the same penalty for positive and negative deviations from a branch's target, solve

$$
\min_{x,y}\ J=\tfrac12[(x-4)^2+(y-2)^2],\qquad x+y\le D,\quad x,y\ge0.
$$

Geometrically, this projects the target $(4,2)$ onto the feasible flow region. For $D\ge0$, that region is non-empty, closed, bounded and convex. Continuity gives existence and strict convexity gives uniqueness. At $D=4$ the two target flows must be cut by a total of two units. Cutting one unit from each equalises their marginal losses. Lagrange multipliers let us check this argument and extend it to the case where a branch reaches zero.

Write all constraints as $g\le0$. Associate non-negative multipliers $\lambda,\mu_x,\mu_y$ with $x+y-D,-x,-y$, respectively. The Lagrangian is $\mathcal L=J+\lambda(x+y-D)-\mu_x x-\mu_y y$. Taking partial derivatives in the two flows and writing the complementary slackness equations gives

$$
x-4+\lambda-\mu_x=0,\qquad y-2+\lambda-\mu_y=0,
$$

$$
\lambda(x+y-D)=0,\qquad \mu_x x=0,\qquad \mu_y y=0.
$$

The KKT conditions comprise these equations, primal feasibility and non-negativity of the multipliers. In this convex problem, any tuple satisfying all the conditions certifies a global optimum. Stationarity minimises the convex Lagrangian over $x,y$. At the proposed solution, complementary slackness gives $\mathcal L=J$. At every feasible flow, $\mathcal L\le J$. Combining these relations certifies the minimum.

### From the active constraints to sensitivity

When both flows are positive and total capacity is fully used, $\mu_x=\mu_y=0$. Hence $x=4-\lambda$, $y=2-\lambda$ and $\lambda=(6-D)/2$. At $D=4$ the result is $(3,1)$, with $\lambda=1$ and $J=1$. The same formulas produce feasible flows and non-negative multipliers throughout $2\le D\le6$. On this interval the optimal loss is $J^*(D)=(6-D)^2/4$, whose slope is $-\lambda$. The negative sign reflects the reduction in loss that an increase in capacity can allow.

When $0\le D<2$, the two-branch formula gives $y<0$, outside the physical limit. Set $y=0$, allocate $x=D$ and take $\lambda=4-D$, $\mu_x=0$, $\mu_y=2-D$. For $D\ge6$ the target itself is feasible and all multipliers may be zero. At $D=2$ and $D=6$ the set of active constraints changes.

### Lab and solved exercises

The [lab](../../labs/en/03_optimisation.py) function `flow_allocation` returns the flows, three multipliers and loss. Check stationarity, multiplier signs and complementary slackness in all three capacity regimes.

1. **Reduce $D$ to 1.** Find the full KKT solution. **Solution.** $x=1,y=0,\lambda=3,\mu_x=0,\mu_y=1$, giving $J=13/2$. For the second branch, $0-2+3-1=0$. The positive lower-bound multiplier reflects the binding physical limit on that branch.
2. **Increase $D$ from 4 to 5.** Compare the actual reduction with the first-order approximation. **Solution.** At $D=5$, $(x,y)=(7/2,3/2)$ and $J=1/4$. The actual reduction is $3/4$. The shadow price at 4 predicts a reduction of $1$. As capacity increases by that unit, the multiplier falls linearly from $1$ to $1/2$, with average $3/4$.

## Lesson 15. Integer decisions and dynamic programming for the knapsack problem

### Select maintenance projects

A workshop has 7 budget units for a maintenance round. Projects A, B, C and D cost $(2,3,4,5)$ and have estimated benefits of $(3,4,7,8)$ points. Each project delivers its benefit only if fully completed. Assume that the benefits add and that no project depends on another. Let $z_i\in\{0,1\}$ indicate selection, $c_i$ denote cost and $v_i$ denote benefit. The model is

$$
\max \sum_{i=1}^{n} v_i z_i,\qquad \sum_{i=1}^{n} c_i z_i\le B,\qquad z_i\in\{0,1\}.
$$

Ranking by benefit per unit of cost gives C, D, A, B. Selecting C leaves 3 units. The rule skips D as too expensive, takes A, and finishes with 10 points. Selecting B and C uses exactly 7 units and yields 11 points. With indivisible projects, an early choice can consume the budget another combination needs.

### Derive the recurrence and recover the selected projects

Let $F_i(b)$ denote the largest benefit obtainable from the first $i$ projects with an integer budget of at most $b$. Set $F_0(b)=0$. If $c_i>b$, the value is $F_{i-1}(b)$. For $c_i\le b$, compare omitting and selecting project $i$ to obtain

$$
F_i(b)=\max\{F_{i-1}(b),\,F_{i-1}(b-c_i)+v_i\}.
$$

These two cases cover every plan. When project $i$ is selected, the remaining projects must form an optimal solution using the first $i-1$ projects and budget $b-c_i$. If a better combination existed for that subproblem, substituting it would improve the whole plan, contradicting optimality. Both cases read from the **previous row** of the table to prevent project $i$ being selected more than once.

In the last cell, omitting D gives $F_3(7)=11$ from B and C. Selecting D also gives $F_3(2)+8=3+8=11$ from A and D. If ties favour omitting the later project, backtracking from $(4,7)$ skips D, then selects C and B. The table contains $(n+1)(B+1)$ cells and each takes a constant number of operations. Storing the full table requires $O(nB)$ time and space. This is pseudo-polynomial complexity because the number of digits needed to encode $B$ grows only as $\log B$. When the actual project list matters, the stored rows allow direct backtracking.

### Lab and solved exercises

In the [lab](../../labs/en/03_optimisation.py), `maintenance_plan` returns the optimal benefit and one feasible list. Under a different tie-breaking rule the value may stay the same while the machines selected for maintenance change.

1. **Increase the budget to 8.** Select a plan and prove optimality. **Solution.** Omitting D gives $F_3(8)=11$ because all three of A, B and C cost 9. Selecting D gives $8+F_3(3)=8+4=12$, so choose B and D. Raising the budget from 7 to 8 adds one benefit point, whereas raising it from 8 to 9 allows C and D, worth 15. The gain from each budget unit depends on the combinations it makes feasible.
2. **Allow fractional projects as a relaxation.** Use it to certify the optimum at $B=7$. **Solution.** In the fractional problem, reallocating budget from a lower-ratio project to a higher-ratio project that has not been fully selected increases benefit. Take all of C and use the remaining 3 units to buy $3/5$ of D. The fractional optimum is $7+24/5=11.8$. Every integer plan is feasible in the relaxation and has an integer score, so it earns at most 11. B and C together attain 11, completing the certificate.
