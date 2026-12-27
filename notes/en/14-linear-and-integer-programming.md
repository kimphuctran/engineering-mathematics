# Linear and integer programming in the workshop

A production manager asks three questions about a weaving order. What is the greatest contribution margin attainable this shift? What is an extra machine-hour worth? If an order must be accepted in whole lots, can the continuous solution still be delivered? Work on the same small instance until the answer to each question can be defended with a calculation that someone else can check. The data are synthetic. Units of margin are millions of VND, hours refer to one shift and production quantities start as tonnes. Lessons 11–12 introduced the model and its dual. Here we derive the algorithm, diagnose failure, calculate the range of a price and change the type of decision.

## Lesson 27. The simplex method, from resources to a certificate

Let $x,y$ denote tonnes of products A and B. The columns of the resource matrix give the machine and inspection hours consumed per tonne. Assume products are divisible, coefficients stay fixed and unsold stock has no additional effect during this shift. Introduce slacks $s_1,s_2$ in hours. They measure real unused capacity and supply an immediate starting basis.

$$
\max z=5x+4y,\qquad
2x+y+s_1=10,\quad x+2y+s_2=8,\qquad x,y,s_1,s_2\geq0.
$$

At the initial vertex $x=y=0$ the two slacks are 10 and 8. Choose $x$ to enter the basis. With $y=0$, a one-tonne increase in $x$ uses two machine-hours and one inspection-hour. The ratio test gives $\min(10/2,8/1)=5$. Slack $s_1$ reaches zero first. Solving its equation for $x$ gives the first dictionary.

$$
x=5-\tfrac12 y-\tfrac12s_1,\qquad
s_2=3-\tfrac32 y+\tfrac12s_1,\qquad z=25+\tfrac32 y-\tfrac52s_1.
$$

Setting both nonbasic variables to zero gives $(x,y)=(5,0)$ and $z=25$. The coefficient $3/2$ of $y$ is its reduced cost in this maximisation dictionary. Moving along the machine boundary, one tonne of B displaces half a tonne of A and gains $4-5/2=3/2$. Inspection slack permits $3/(3/2)=2$ such tonnes, while $x$ would permit ten. Thus $s_2$ leaves and $y$ enters. The second dictionary is

$$
x=4-\tfrac23s_1+\tfrac13s_2,\qquad
y=2+\tfrac13s_1-\tfrac23s_2,\qquad z=28-2s_1-s_2.
$$

Every feasible plan has nonnegative slacks. The last identity bounds every plan by 28, attained by $(4,2)$. It gives the physical interpretation of the proof: twice the machine constraint plus once the inspection constraint pays for the entire margin. Multipliers $(2,1)$ form a feasible dual solution with that value. A solver result can be checked by recomputing primal residuals, dual feasibility and the gap in the original units. At a degenerate vertex a basic variable can be zero, so a change of basis need not change the plan. A rule such as Bland's tie-breaking rule prevents cycling in exact arithmetic.

**Exercise.** Let B earn 5 instead of 4. Which step first changes? **Solution.** Starting with A remains a valid choice at the initial tie. Its ratio test is unchanged. The reduced gain of B becomes $5-5/2=5/2$; the resource bounds still permit two tonnes. At $(4,2)$ the dual prices solving $2u+v=5$ and $u+2v=5$ are both $5/3$. They are feasible and certify the new value 30.

## Lesson 28. Sensitivity, feasibility and an interior route

Write $b$ for available machine-hours, holding inspection at eight hours. As long as both original resource rows bind, solving their equalities gives $x=(2b-8)/3$, $y=(16-b)/3$. This basis is feasible precisely for $4\leq b\leq16$. Inside that interval the objective equals $2b+8$ and the marginal value of machine time is 2. Outside it the same formula can recommend a negative production quantity. For every $b\geq0$, combining the three regimes yields

$$
V(b)=\begin{cases}
4b & 0\leq b\leq4,\\
2b+8 & 4\leq b\leq16,\\
40 & b\geq16.
\end{cases}
$$

For $b<4$, all capacity goes to B, which earns 4 per machine-hour against 2.5 for A. For $b>16$, all inspection time goes to A, which earns 5 per inspection-hour against 2 for B. At $b=16$ the value of losing an hour is 2 and the value of gaining one is zero. A single price quoted without the direction or allowable change can therefore misprice a contract.

**Distinguishing two failure reports.** A new contract demands $x\geq6$ at $b=10$. Multiplying $-x\leq-6$ by two and adding $2x+y\leq10$ yields $y\leq-2$, contradicting $y\geq0$. Those multipliers constitute an infeasibility certificate. An unbounded objective is a different situation. Remove the machine row and allow unlimited inspection overtime $t\geq0$ at zero cost, with $x+2y\leq8+t$. Starting from zero, increase $(x,y,t)$ along $(1,0,1)$ without limit. All constraints remain satisfied and the margin increases by 5 each step. For a maximisation LP written as $Az\leq b,\ z\geq0$, a feasible starting point and a direction $d\geq0$ with $Ad\leq0$ and $c^\top d>0$ certify unboundedness. In both cases the certificate helps locate the modelling decision that created the problem.

**A second algorithm.** Interior-point optimisation follows strictly feasible points. For a positive parameter $\mu$, minimise minus the margin plus a logarithmic barrier inside $x,y,s_1,s_2>0$. With $a_1=(2,1)^\top$, $a_2=(1,2)^\top$, $c=(5,4)^\top$ and $v=(x,y)^\top$, the barrier is

$$
F_\mu(v)=-c^\top v-\mu(\log x+\log y+\log s_1+\log s_2).
$$

The log arguments can be scaled by fixed unit references, which changes only an additive constant. Differentiating gives a resource-price contribution $\mu a_i/s_i$ for row $i$ and a lower-bound contribution $-\mu/v_j$ in coordinate $j$. For an exact minimiser define $u_i=\mu/s_i$ and $r_j=\mu/v_j$. Stationarity gives $A^\top u-c=r\geq0$. The associated dual gap equals $u^\top s+r^\top v=4\mu$. Thus solving the barrier problem at $\mu=0.01$ certifies a gap of 0.04 margin units at its exact minimiser. In a numerical implementation also check stationarity and feasibility tolerances. A Newton step solves a linear system with the Hessian, followed by a line search keeping all four log arguments positive. The method is useful on large sparse systems, whereas the simplex dictionary exposes changes of basis and prices directly.

**Exercise.** A quote offers three extra hours when $b=15$ for a total of 3 units. **Solution.** $V(15)=38$ and $V(18)=40$. Only the first added hour has value here. The gain of 2 does not cover the quoted cost of 3.

## Lesson 29. A transportation LP and its network certificate

Two warehouses must supply three finishing lines. Supplies are 4 and 5 rolls. Demands are 3, 2 and 4 rolls. Shipping costs per roll appear below. Every row must ship its supply, every column must receive its demand and shipment quantities $q_{ij}$ are nonnegative. Minimising $\sum_{ij}c_{ij}q_{ij}$ yields a transportation LP with one redundant balance equation, because total supply equals total demand.

| $c_{ij}$ | 1 | 2 | 3 |
|---|---:|---:|---:|
| A | 1 | 4 | 3 |
| B | 3 | 1 | 2 |

$$
Q^*=\begin{pmatrix}3&0&1\\0&2&3\end{pmatrix}.
$$

The candidate ships all nine rolls at total cost 14. For a lower bound, choose unrestricted warehouse potentials $u=(1,0)$ and line potentials $v=(0,1,2)$. For every arc check $u_i+v_j\leq c_{ij}$. Multiplying each inequality by a nonnegative shipment and summing gives a lower bound of $4(1)+5(0)+3(0)+2(1)+4(2)=14$ for *any* plan. All used arcs are tight, so the lower bound is attained. The two unused arcs A–2 and B–1 have reduced costs 2 and 3. Check A–2 by sending one more roll there, reducing A–3 and B–2 by one and increasing B–3 by one: the extra cost is $4-3-1+2=2$.

For integer supplies and demands, a balanced transportation problem without side constraints admits an integral optimal basic solution when feasible. One way to see the source of integrality is that a cycle of positive shipments allows a small alternating adjustment in both directions. The positive support of a basic solution is therefore a forest. Remove a leaf in each component: its single shipment equals its integer remaining supply or demand. Subtract this integer from the adjacent balance and repeat. Extra constraints shared by several arcs can destroy this argument.

**Exercise.** How far can the A–2 cost drop before this certificate fails? **Solution.** The potential sum on A–2 is 2. A drop from 4 to 2 leaves the certificate valid and creates an alternative optimum via the cycle adjustment. At cost 1 a one-roll adjustment costs one unit less than the original plan.

## Lesson 30. Whole lots, relaxation and branch-and-bound

Return to the workshop. Set machine capacity to 11, inspection to eight and require $x,y$ to be nonnegative integers. The continuous relaxation has $(14/3,5/3)$ and value 30. Rounding both quantities to the nearest integer gives $(5,2)$, which violates both limits. Rounding both down gives $(4,1)$ and only 24. A relaxation is an upper bound for this maximisation problem; a feasible integer plan supplies a lower bound.

Branch on $x$ at its fractional value. Every integer solution belongs to exactly one child. In the child $x\leq4$, the inequality $3x+2(x+2y)\leq12+16=28$ bounds the original objective; $(4,2)$ attains 28. In the child $x\geq5$, combine $4(2x+y)\leq44$ with $-3x\leq-15$. The objective is at most 29, attained at $(5,1)$. Both children are solved, so 29 is the global integer optimum. The root relaxation gap was one margin unit. The certificate consists of a partition covering every integer plan and a valid bound for each part.

For mixed-integer linear programming (MILP), some quantities remain continuous while a binary variable records a discrete commitment. Suppose a finishing process incurs a setup cost $F$ whenever $y>0$. Introduce $d\in\{0,1\}$, replace the objective by $5x+4y-Fd$ and impose $y\leq4d$. The constant 4 is valid because eight inspection-hours imply $y\leq4$. A needlessly large constant weakens the continuous relaxation. If $F>0$, using $d=1$ when $y=0$ is dominated in this model. A minimum production lot, if required, is a separate constraint $y\geq \ell d$ with a specified $\ell>0$.

**Exercise.** If $F=3$ under the same whole-lot model, should the shop open the finishing process? **Solution.** Every plan with positive $y$ loses exactly 3 from its former margin. Its best value is $29-3=26$. With $y=0$, at most five lots of A fit, earning 25. Opening remains worthwhile by one unit. At $F=4$ the two choices tie. A production manager can use this break-even value even before knowing the final setup invoice.

**Reproduce the calculations.** The bilingual [Python lab](../../labs/en/14_planning_methods.py) lists the exact simplex vertices, checks the transportation and integer certificates, and compares robust and stochastic decisions from the next chapter. For further reading, see the linear programming and integer optimisation lectures in [MIT OpenCourseWare 15.053](https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/) and the barrier treatment in [Boyd and Vandenberghe, chapter 11](https://web.stanford.edu/~boyd/cvxbook/).
