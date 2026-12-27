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

### Model structure, feasible directions and limits of the vertex argument

A linear programme can be written $\max c^\top z$ subject to $Az\le b$ and $z\ge0$. Column $j$ of $A$ describes one unit of activity $j$. Row $i$ describes consumption of resource $i$. In the workshop, column A is $(2,1)^\top$ and row 1 is $(2,1)$ as well, but these have different meanings. Their entries happen to coincide. In a larger model it is useful to label columns by activity and rows by resource before entering any numbers. Scaling an entire row, including its right-hand side, by a positive constant changes its unit of measurement and leaves its feasible half-space unchanged. Scaling only part of the row describes a different physical process.

An inequality is *active* at a plan when it holds with equality. At the intersection $(4,2)$ the two resource rows are linearly independent. There is no non-zero direction along which both equations remain equalities. By contrast, a feasible point in the interior can be moved a short distance in either direction of any line while staying feasible. If the objective increases in such a direction, an interior point cannot be optimal. If it stays constant along the line, the point may be optimal but another optimal point can be reached nearer the boundary. This geometric reasoning explains why a vertex search works on the bounded polygon above. Before applying it elsewhere, establish feasibility and the existence of a finite maximum. For instance, requiring six tonnes of A already needs twelve machine-hours and makes the original feasible set empty. Removing all capacity constraints lets the contribution margin grow without bound.

### Second worked case: blend two feedstocks to a specification

A blending vessel must contain exactly 10 kg of liquid. Feedstock L contains 20% active ingredient by mass and costs 2 currency units per kg. Feedstock H contains 80% active ingredient and costs 5 units per kg. There are at most 5 kg of H available. The final batch must contain at least 44% active ingredient by mass. Assume the material mixes uniformly, the stated concentrations are exact and there are no losses. These assumptions allow a linear mass balance even though the quality specification is stated as a percentage.

Let $l,h$ be kg of the two feedstocks. The active ingredient requirement is $0.20l+0.80h\ge0.44(10)=4.4$ kg. The equality $l+h=10$ fixes the denominator of the concentration, so the percentage inequality becomes a linear inequality in the ingredient masses. Substituting $l=10-h$ gives $2+0.60h\ge4.4$, hence $h\ge4$. Cost reduces to $2(10-h)+5h=20+3h$. Since each extra kg of H raises cost by three units, the least expensive feasible choice is $h=4,l=6$. The total cost is 32 units, the active ingredient mass is $1.2+3.2=4.4$ kg and 1 kg of H remains. Enforcing the quality threshold at equality happened to give the right answer here because H is more expensive. If H were cheaper than L, a cost-minimising blend could exceed the threshold.

It is easy to enter $0.20l+0.80h\ge0.44$ into software by copying a percentage straight into a table. That left-hand side is a mass in kg and the right-hand side is a fraction. The resulting plan would pass the programmed test even at the 20% concentration of pure L. A practical model review should take the recommended masses, reconstruct the physical batch and recompute its concentration before approving the plan.

The [extended lab](../../labs/en/03_optimisation.py) function `blending_plan` recomputes the optimal blend using rational input, for example a mass fraction of 44/100.

### Two further solved exercises

3. **Vary the concentration specification.** Write $q$ for a required mass fraction between 0 and 1. For which $q$ is a 10 kg batch feasible, and what is its minimum cost? **Solution.** The largest attainable active mass is $0.2(5)+0.8(5)=5$ kg. Thus $q\le0.5$ is necessary and sufficient. The least feasible amount of H is $h^*=\max\{0,(10q-2)/0.6\}$ and the minimum cost is $20+3h^*$. At $q=0.50$, all 5 kg of H are needed and cost is 35 units. At $q=0.56$ even the richest available blend fails.
4. **Recover a decision from a continuous solution.** Suppose H can be dispensed only in sealed 1 kg units, L remains divisible and the specification is 45%. What should the operator use? **Solution.** The continuous threshold is $h\ge(4.5-2)/0.6=25/6$ kg. Rounding to the nearest integer gives 4 kg, which produces only 44% active ingredient. The smallest feasible integer amount is 5 kg, with 5 kg of L and cost 35. Here rounding up works because there is one monotone scalar constraint after mass balance. General integer programmes need a search or another exact argument.

## Lesson 12. Duality, optimality certificates and shadow prices

### From production planning to resource pricing

Return to the original resource requirements and margins in Lesson 11. Another department offers to buy all the available machine and inspection time at prices $u,v$ million VND per hour. If $2u+v\ge5$ and $u+2v\ge4$, the resources required for one tonne of either product are valued at least as highly as its contribution margin. Since $x,y,u,v$ are non-negative, every feasible production plan satisfies

$$
5x+4y\le (2u+v)x+(u+2v)y=u(2x+y)+v(x+2y)\le10u+8v.
$$

This chain of inequalities is **weak duality** for the workshop. Each feasible price pair provides an independently verifiable upper bound. To obtain the tightest bound, minimise $10u+8v$ over the stated price conditions and $u,v\ge0$. This is the dual of the linear programme in Lesson 11.

To match the margin of the plan $(4,2)$, both product-pricing inequalities must be equalities because the workshop produces positive amounts of A and B. Solving gives $u=2$, $v=1$. The combined value of the resources is $10(2)+8(1)=28$. The primal plan achieves 28 and the dual bound is also 28. Checking feasibility and these two values certifies optimality. A resource with unused capacity in an optimal plan must have zero price in a corresponding optimal dual solution. Otherwise the last inequality would be strict. A fully used resource can also have zero price.

### What is an extra machine-hour worth?

![Feasible plans for one shift and the optimal margin as machine capacity changes.](figures/capacity.png)

Set machine availability to $10+\delta$ and keep inspection time at 8 hours. If both resources are still fully used, solving their two equations gives

$$
x=4+\frac{2\delta}{3},\qquad y=2-\frac{\delta}{3}.
$$

Both quantities are non-negative when $-6\le\delta\le6$. Throughout this range the plan earns $28+2\delta$ million VND and the price pair $(2,1)$ yields the same bound. Starting at 10 machine-hours, one extra hour adds 2 million VND if both production quantities can be adjusted. An increase of 7 hours exceeds the valid range. Inspection then becomes the bottleneck, and the plan $(8,0)$ earns 40 million VND. Prices $(0,5)$ give the matching bound $8(5)=40$ while extrapolating the old price would give 42.

### Lab and solved exercises

Use `shadow_certificate` to check a price pair and compare its bound with `production_plan` in the [lab](../../labs/en/03_optimisation.py). Reduce machine availability from 10 hours to 4, then to 3. At 3 hours the old prices still give a valid upper bound, but the gap between the bound and the optimum is positive.

1. **The workshop can rent an extra inspection-hour for 0.7 million VND.** Should it do so? **Solution.** Capacities become $(10,9)$ and the new plan $(11/3,8/3)$ earns 29 million VND before rent. Prices $(2,1)$ certify the bound of 29. After paying rent, the workshop retains 28.3 million VND, an improvement of 0.3 million.
2. **The new product margins are $(7,3)$.** Find a plan and an optimality certificate. **Solution.** Five tonnes of A earn 35 million VND. Choose $(u,v)=(7/2,0)$. Then $2u+v=7$ and $u+2v=3.5\ge3$. The upper bound is 35, so $(5,0)$ is optimal. The three unused inspection-hours have no marginal value in this plan.

### A gap certificate for any feasible plan

In matrix notation, let $z\ge0$ satisfy $Az\le b$ and let $p\ge0$ satisfy $A^\top p\ge c$. The *duality gap* splits into two non-negative terms:

$$
b^\top p-c^\top z=p^\top(b-Az)+z^\top(A^\top p-c).
$$

The first term prices unused capacity. The second weights the excess resource valuation of each product by its production quantity. This identity follows simply by expanding both products and cancelling $p^\top Az=z^\top A^\top p$. It provides more information than the difference of two objective values: it identifies which row or column accounts for that difference. Since every summand is non-negative, a zero gap requires each product of a variable and its corresponding slack to vanish. These are the complementary slackness conditions. Conversely, if feasible vectors satisfy all these conditions, their objectives agree and both are optimal.

For example, consider the proposed production plan $(3,2)$ at the original capacities, with the price pair $(2,1)$. Machine usage is $8$ hours, inspection usage is $7$ hours, and margin is 23 million VND. The unused hours are worth $2(10-8)+1(8-7)=5$ million VND. Both product inequalities are exact at these prices, so the entire gap of 5 comes from idle resources. The current plan is at most 5 million VND below the optimum. The feasible plan $(4,2)$ establishes that this particular bound is attained. If a team supplies a price vector violating even one product inequality, the decomposition can contain a negative term, and the purported upper bound needs to be discarded.

### Second worked case: trace the entire value of machine capacity

Fix inspection availability at eight hours and let machine time $M$ vary over all non-negative values. The optimal value $V(M)$ changes slope when the mix changes. For $0\le M\le4$, produce only B: $(x,y)=(0,M)$. It consumes $2M\le8$ inspection-hours, earns $4M$, and is certified by prices $(4,0)$. For $4\le M\le16$, both resources are binding. The solution $((2M-8)/3,(16-M)/3)$ is non-negative, earns $2M+8$ and has certificate $(2,1)$. For $M\ge16$, make $(8,0)$ and earn 40. Inspection alone limits the margin and $(0,5)$ is a matching certificate. Therefore

$$
V(M)=\min\{4M,\ 2M+8,\ 40\},\qquad M\ge0.
$$

Each affine function here comes from a distinct feasible price vector. Their pointwise minimum is concave. For an explicit proof, take any two capacities and mix their optimal production plans in proportions $\theta$ and $1-\theta$. The mixed plan fits the mixed capacities and produces the same weighted average of margins. The optimal margin at the mixed capacity must be at least that average. Thus marginal gains can fall as one resource becomes less scarce. With integer or indivisible activities the mixed plan may cease to be feasible, so this particular concavity argument no longer applies.

At exactly $M=4$, one more machine-hour adds 2 million VND while losing one machine-hour costs 4 million. Both price vectors $(4,0)$ and $(2,1)$ certify the same margin of 16 at the breakpoint. Any convex combination also certifies it there. A report that quotes a single price at this capacity must specify whether it concerns an increase or a decrease. In practice the size of the intended capacity change matters as well: for a large change, calculate the entire difference $V(M+\Delta)-V(M)$ across all relevant segments.

The [extended lab](../../labs/en/03_optimisation.py) function `production_plan` checks each regime of the piecewise capacity curve by an independent vertex calculation.

### Two further solved exercises

3. **Change two resources simultaneously.** Machine availability falls from 10 to 9 hours and inspection availability increases from 8 to 10 hours. Can the margin stay at 28? **Solution.** Solving $2x+y=9$ and $x+2y=10$ gives $(8/3,11/3)$. Both quantities are non-negative. The margin is $(40+44)/3=28$ million VND. The old prices still certify the plan, with bound $2(9)+10=28$. The two changes offset at the original prices because the same pair of resource constraints remains active.
4. **Price a change at the second breakpoint.** At $M=16$, an external unit offers to buy one machine-hour for 1.5 million VND. Would the workshop sell? What if it could buy one extra hour for the same price? **Solution.** $V(15)=38$ while $V(16)=40$. Selling recovers 1.5 but sacrifices 2, leaving a net loss of 0.5 million. Buying raises capacity to 17, where $V(17)=40$ still. Paying 1.5 for that hour also reduces net margin. The left slope at 16 is 2 and the right slope is zero.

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

### Directional derivatives, curvature and a descent model

For a differentiable objective, the directional derivative at $z$ along a unit vector $d$ is $\nabla f(z)^\top d$. The Cauchy–Schwarz inequality bounds this below by $-\|\nabla f(z)\|$. When the gradient is non-zero, choosing $d=-\nabla f(z)/\|\nabla f(z)\|$ attains the bound. Steepest descent is therefore steepest with respect to the chosen Euclidean units. Rescaling one coordinate changes the unit sphere and can change the physical direction of the update even if the underlying calibration task stays the same.

For a quadratic $f(z)=\tfrac12(z-z^*)^\top H(z-z^*)$ with symmetric positive-definite $H$, the gradient is $H(z-z^*)$ and the gradient iteration satisfies $e_{k+1}=(I-\alpha H)e_k$ with $e_k=z_k-z^*$. Eigenvectors of $H$ form an orthonormal basis. In a direction with eigenvalue $\lambda$, an error coefficient is multiplied by $1-\alpha\lambda$. For eigenvalues between $\mu$ and $L$, the worst possible error factor is at most $\max\{|1-\alpha\mu|,|1-\alpha L|\}$. A large condition number $L/\mu$ creates a practical conflict: steps short enough for a sharply curved direction may advance the shallow direction very slowly. Strong convexity and smoothness play different roles in that statement. Without a positive lower bound $\mu$, there may be flat or even unidentifiable parameter directions.

A *line search* tests a proposed step using a computed objective value. The Armijo decrease condition for the direction $-g$, where $g=\nabla f(z)$, is $f(z-\alpha g)\le f(z)-c\alpha\|g\|^2$ with $0<c<1$. Starting from a trial step, multiply it by a fixed factor between zero and one until the condition holds. For a smooth objective with non-zero gradient the first-order expansion guarantees acceptance of a sufficiently small step. The test costs extra function evaluations but avoids requiring an exact value of $L$. If trial values are evaluated on a different random sample each time, changes in the estimated objective can be dominated by sample variation.

### Second worked case: a coupled calibration

Two adjustment knobs now interact. Let $z^*=(2,0)$ and

$$
H=\begin{pmatrix}5&3\\3&5\end{pmatrix},\qquad f(z)=\tfrac12(z-z^*)^\top H(z-z^*).
$$

The unit directions proportional to $(1,1)$ and $(1,-1)$ have eigenvalues 8 and 2, respectively. Along the first direction the two adjustments reinforce each other. Along the second they partially cancel. At the origin, $f=10$ and $g=(-10,-6)$. A step $\alpha=1/8$ reaches $(1.25,0.75)$. The error $(-0.75,0.75)$ has no component in the eigenvalue-8 direction. Its loss is $\tfrac12(2)(0.75^2+0.75^2)=1.125$. Reading only the diagonal entries of $H$ would miss the coupling and would give the wrong curvature bound for a common step size.

Here the objective along the negative gradient is exactly $10-136\alpha+520\alpha^2$, since $\|g\|^2=136$ and $g^\top Hg=1040$. An Armijo search using $c=1/2$, initial step $1/2$, and halving gives trial losses $72$, $8.5$ and $1.125$. The step $1/4$ lowers the loss from 10 to 8.5, yet fails the required decrease $10-(1/2)(1/4)(136)=-7$. At $1/8$ the right-hand side is 1.5, so the step passes. Requiring a fraction of the predicted linear decrease can rule out a weak improvement that consumes most of a long step in re-crossing a narrow valley.

The [extended lab](../../labs/en/03_optimisation.py) function `coupled_line_loss` evaluates the exact quadratic along the first gradient direction, including rejected line-search trials.

### Two further solved exercises

3. **Choose the exact line minimiser.** Starting at the origin of the coupled calibration, minimise the one-dimensional loss over $\alpha$. Does one such step reach $z^*$? **Solution.** Differentiating $10-136\alpha+520\alpha^2$ gives $\alpha=136/1040=17/130$. The new point is $(17/13,51/65)$, with positive second coordinate, so it differs from $(2,0)$. Exact line search optimises only along the current line. The Hessian maps different error components to different scaled gradients.
4. **Choose a fixed step for both eigenmodes.** Minimise the worst contraction factor for eigenvalues 2 and 8. **Solution.** Make the two extreme factors equal in magnitude with opposite signs: $1-2\alpha=-(1-8\alpha)$, so $\alpha=1/5$. The factors are $0.6$ and $-0.6$. A smaller step worsens the first factor, and a larger one worsens the magnitude of the second. For this quadratic, Euclidean error contracts by a factor $0.6$ per step. The fastest fixed worst-case step and the best first line-search step answer different questions.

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

### Normal directions and feasibility at an optimum

At an unconstrained smooth minimum the gradient vanishes. At a constrained minimum a non-zero gradient can point towards an infeasible improvement. For a differentiable convex $J$ over a convex set $C$, a point $z^*\in C$ minimises $J$ exactly when $\nabla J(z^*)^\top(z-z^*)\ge0$ for every $z\in C$. Necessity follows by moving from $z^*$ towards $z$ along the feasible segment and taking the right derivative at its starting point. For sufficiency, use the tangent inequality $J(z)\ge J(z^*)+\nabla J(z^*)^\top(z-z^*)$. In the flow example, at $(3,1)$ the gradient is $(-1,-1)$. Every feasible direction from this point has component sum at most zero. Their inner product with the gradient is therefore non-negative, as required. Testing for a zero unconstrained gradient would wrongly reject the optimal allocation.

At a regular optimum, KKT represents the negative gradient as a non-negative combination of outward normals to the active inequality surfaces, together with a linear combination of equality normals. For differentiable convex inequalities and affine equalities, a strictly feasible point satisfying the equalities is a common sufficient condition for the existence of multipliers (Slater's condition). The sufficiency of a verified KKT certificate does not require the reader to establish that condition anew. What changes without an appropriate constraint qualification is whether a solution must admit a certificate in the stated form. For a non-convex objective, a feasible stationary KKT point can be a maximum or a saddle. One must examine the particular objective and constraints before interpreting a solver's stationarity message.

### Second worked case: a third cooling branch reaches its lower bound

A pump with four units of capacity supplies branches with targets $(5,3,1)$. Minimise half the sum of squared deviations subject to non-negative flows $x_i$ and $\sum_i x_i\le4$. When a branch is positive, stationarity gives $x_i=t_i-\lambda$, where $t_i$ is its target. When it is zero, its lower-bound multiplier must be $\mu_i=\lambda-t_i\ge0$. Both cases can be expressed by a common rule

$$
x_i=\max(0,t_i-\lambda).
$$

Setting all three flows positive would give $\lambda=(9-4)/3=5/3$, which makes the third flow negative. Set the third flow to zero and solve $(5-\lambda)+(3-\lambda)=4$ instead. This gives $\lambda=2$ and $x=(3,1,0)$. The lower-bound multipliers are $(0,0,1)$, all non-negative. The capacity constraint is active, and squared deviations of $4,4,1$ give total loss $9/2$. For the inactive third branch, increasing its flow by a small amount would require taking the same amount from one of the first two. Its immediate gain per unit is only 1, whereas the branch donating that unit would incur marginal loss 2. That one-unit difference is the lower-bound multiplier.

For a larger system, sort targets or solve the scalar equation $\sum_i\max(0,t_i-\lambda)=D$. Its left-hand side is continuous, non-increasing and piecewise linear in $\lambda$. At any fixed set of positive branches its slope equals minus the number of such branches. This observation gives an efficient way to recompute the allocation when the target or pump rating changes. If $D=7$ in the three-branch case, all branches are positive and $\lambda=2/3$. The flows $(13/3,7/3,1/3)$ sum to 7, and all lower-bound multipliers vanish. An active-set calculation must recheck the signs following every proposed change of regime.

The [extended lab](../../labs/en/03_optimisation.py) function `allocate_branches` finds the common capacity price for any list of non-negative target flows and returns the lower-bound multipliers.

### Two further solved exercises

3. **Examine a degenerate capacity.** In the original two-branch problem set $D=0$. Is the allocation unique? Are the multipliers unique? **Solution.** Feasibility forces $x=y=0$. For any $\lambda\ge4$, choose $\mu_x=\lambda-4$ and $\mu_y=\lambda-2$. These values satisfy stationarity, dual feasibility and complementary slackness. Thus the allocation is unique while the multipliers are not. The right-hand derivative of the optimal loss at zero is $-4$, obtained from the positive-capacity regime, so only the smallest possible $\lambda$ describes that one-sided rate.
4. **Certify the loss of a near-optimal plan.** For $D=4$ the operator proposes $(2.5,1.5)$. Bound its loss above the minimum using $\lambda=1$ and zero lower-bound multipliers. **Solution.** The feasible plan has $J=(1.5^2+0.5^2)/2=1.25$. The Lagrangian $J+x+y-4$ is minimised over all $x,y$ at $(3,1)$, with value 1. This gives a lower bound of 1 on every feasible objective, so the proposed plan's excess loss is at most $0.25$. Since $(3,1)$ is feasible, the bound is exact. Checking the resource limit alone would have missed the opportunity to rebalance the flows.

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

### State design and the meaning of the cache

A dynamic programme replaces many histories with a smaller set of states. This replacement is valid only when future choices and rewards depend on a history through its stored state. In the one-budget model, two different selections from the first $i$ projects can be compared at the same remaining budget because all later project costs are fixed and there are no prerequisites. Keeping just the more valuable feasible prefix loses nothing. If a later project requires a particular earlier repair, two prefixes using the same budget can have different sets of permitted next actions. The state must then record whether the prerequisite has been completed, or the model must represent the dependency in another way.

Three details matter in implementing the one-budget recurrence. First, the initial values are zero for *at most* $b$ spent: doing nothing is feasible for every capacity. An exact-spend problem has a different initial row, with only budget zero reachable initially. Second, starting from the last cell, an equal value in the previous row means that at least one optimal solution omits the latest item. To enumerate every optimal solution one must branch on ties and retain both choices. Third, replacing the full table by a single array preserves optimal values if the budget loop runs downwards. It generally discards the information needed to reconstruct a chosen subset unless extra predecessor data or a recomputation strategy is provided. Representation decisions can determine what evidence is available when the recommended plan is audited.

### Second worked case: budget and skilled-labour constraints

Suppose the original maintenance projects require $(2,1,3,2)$ technician-shifts as well as costing $(2,3,4,5)$ budget units. Only 3 technician-shifts and 7 budget units are available. Both former optimal solutions now require four shifts: B with C uses $1+3$, and A with D uses $2+2$. A budget-only plan is therefore insufficient. Let $F_i(b,t)$ be the largest benefit obtainable from the first $i$ projects with at most $b$ budget units and $t$ technician-shifts. For project $i$ with cost $c_i$, labour $a_i$ and benefit $v_i$, the select branch is available only when both resources suffice. In that case the recurrence is

$$
F_i(b,t)=\max\{F_{i-1}(b,t),\,v_i+F_{i-1}(b-c_i,t-a_i)\}.
$$

With D omitted, C needs all three shifts and can earn 7 points alone. Omitting C leaves A with B, which uses 5 budget units and 3 shifts and also earns 7. Selecting D leaves 2 budget units and 1 shift. A needs two shifts, B costs three units and C needs both more money and more labour, so D must stand alone. It earns 8, hence D alone is optimal. Raising labour availability from 3 to 4 shifts restores both 11-point plans. The example illustrates why pricing one extra unit of an indivisible resource by a smooth derivative can be misleading.

The two-resource table contains $(n+1)(B+1)(T+1)$ cells when costs and labour are non-negative integers. Rounding measured durations to fit that integer grid can change which plans are feasible. If a nominal 1.1-hour job must reserve whole-hour slots, rounding its requirement down can create a schedule that cannot be executed. Rounding up gives a conservative plan but might forgo useful work. State the interpretation of a unit and compare the resulting schedule with actual resource requirements. For a small number of jobs, enumeration gives a convenient independent check on the recurrence even when it would be too expensive for a production instance.

The [extended lab](../../labs/en/03_optimisation.py) function `two_resource_score` builds the budget-by-labour table and reproduces the increase from 8 to 11 points.

### Two further solved exercises

3. **Identify a subtle loop-order error.** There is only one item with cost 2 and benefit 3. Show what happens to a zero-initialised one-dimensional table of capacities 0 through 4 if the update runs upwards. **Solution.** At budget 2 the table stores 3. At budget 4 the algorithm reads this already updated entry and stores $3+3=6$, although only one item exists. Running downwards reads the old zero at budget 2 before that cell is updated, so the best value at budget 4 stays 3.
4. **Plan against score uncertainty.** Return to the single-budget instance. Each selected project's actual score may differ by up to one point from its listed value, independently of the others. What is the greatest guaranteed score at budget 7? **Solution.** For any fixed plan, the worst case subtracts one point per selected project. Use benefits $(2,3,6,7)$ in the same recurrence. B with C gives $3+6=9$, and A with D gives $2+7=9$. No three-item plan fits. The other feasible pair A with C earns 8 in the worst case, A with B earns 5, and the best single project earns 7. Thus 9 is the largest guaranteed score. This guarantee depends on the specified uncertainty set allowing all selected benefits to take their lower endpoints simultaneously.

### An empty feasible set has an engineering interpretation

A descent direction for the training loss may violate a protected outcome. Interpret the directional derivative of each protected loss as a linear inequality in the proposed update. Intersect these inequalities with a bound on the update length. An empty intersection asks the engineer to revise the request or keep the current model. [Compute a feasible interval for an HCLM update](12-hclm-mathematical-foundations.md)
