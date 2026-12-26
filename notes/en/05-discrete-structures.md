# Discrete structures for assignment, transport and learning

Three tasks in a production laboratory lead to three quite different questions about the same mathematical object, a graph. Which inspectors can be assigned distinct workstations? How many specimen carriers can pass through a network in one hour? Given labels on a few previously inspected items, what numerical scores should be assigned to similar unlabelled items? In the first problem an edge grants permission, in the second it carries capacity, and in the third it measures similarity. Choosing the meaning of an edge is the first modelling step. This chapter develops a small instance of each problem far enough to calculate an answer and check why it is optimal.

## Matching people to distinct stations

A bipartite graph has two disjoint vertex sets $U$ and $V$ and edges only between them. Here $U$ consists of inspectors and $V$ of stations. An edge means that an inspector is qualified at a station. A *matching* is a subset of edges no two of which share an endpoint. Its cardinality is the number of simultaneous assignments. A *vertex cover* is a set of vertices meeting every edge. For every matching $M$ and every vertex cover $K$,

$$
|M|\le |K|.
$$

Indeed, each edge of $M$ must touch at least one member of $K$. Two different matching edges cannot touch the same cover vertex, since they have no shared endpoint. This proves an upper bound on the number of assignments. If one can exhibit a matching and a cover of equal size, their sizes are respectively the maximum matching size and minimum cover size. No search transcript is needed to verify that certificate.

Consider four inspectors and four stations with this qualification table.

| Inspector | Stations for which the inspector is qualified |
|---|---|
| U | J, K |
| V | J, K |
| W | K |
| X | L, M |

![The solid edges form a matching. The three circled vertices cover every edge.](figures/matching.png)

Assign U to J, V to K and X to L. The three recorded edges are disjoint. The set consisting of stations J and K and inspector X covers all qualifications; in particular, X covers both edges to L and M. Its size is three, proving that three is the largest possible number of assignments. The bottleneck can also be expressed as a necessary condition for assigning everyone. The three inspectors U, V and W together can reach only two stations. More generally, if $S$ is a set of inspectors and $N(S)$ the set of their eligible stations, assigning every member of $S$ requires $|N(S)|\ge|S|$. Counting all four stations in this example would obscure the local shortage.

An *augmenting path* starts at an unmatched inspector, ends at an unmatched station, and alternates between edges outside and inside the current matching, beginning and ending outside it. Switch the status of each edge on the path. At an interior vertex one edge is removed and one added; at each endpoint an edge is added. The new edge set is consequently still a matching, with one more edge in total. Using the three-edge matching above, suppose W acquires a qualification at L. The path W–L–X–M reaches the free station M by following the matched L–X edge backwards. Switching along this path leaves U and V in place, assigns W to L and moves X to M. Four people can now work simultaneously. Looking only for an unoccupied station immediately available to W would miss this improvement.

There is a constructive reason why searches of this kind can also yield a cover. From all unmatched inspectors, traverse unmatched edges from the inspectors to stations and matched edges from stations to inspectors. Let $Z_U$ and $Z_V$ be the reachable vertices in the respective parts. If no free station is reached, form $K=(U\setminus Z_U)\cup Z_V$. Any edge with its inspector outside $Z_U$ is covered. For a reachable inspector, every incident unmatched edge leads to a reachable station. Its matched edge, if present, must have been how that inspector was reached. Thus its matched station is also reachable. This proves that $K$ covers every edge.

For a matched pair the two endpoints are either both reachable or both unreachable: one direction follows from the preceding argument, the other from the allowed traversal from a reachable station to its matched inspector. Exactly one endpoint from each matched pair therefore belongs to $K$. All unmatched inspectors are reachable, and no unmatched station is reachable under the stated condition. Consequently $K$ has exactly as many elements as the matching. On the original assignment, starting at W reaches K, V, J and U, but neither X nor L or M. The construction returns precisely $\{\text{X},\text{J},\text{K}\}$. This establishes the matching–cover equality for finite bipartite graphs by a procedure that either augments a matching or certifies its optimality.

## Sending specimen carriers through a capacitated network

A directed arc $(u,v)$ can now carry a non-negative flow $f_{uv}$ subject to a capacity $c_{uv}$. At an intermediate junction, total inflow must equal total outflow. At the source $s$, the net outward flow is the value of the flow; by conservation this equals the net inward flow at the sink $t$. Suppose capacities are carriers per hour and stations can sustain the following steady flows. We omit arcs which do not exist.

| Arc | Capacity | Proposed flow |
|---|---:|---:|
| $s\to a$ | 4 | 4 |
| $s\to b$ | 4 | 1 |
| $a\to c$ | 3 | 3 |
| $a\to d$ | 1 | 1 |
| $b\to c$ | 1 | 0 |
| $b\to d$ | 1 | 1 |
| $c\to t$ | 3 | 3 |
| $d\to t$ | 4 | 2 |

Check each intermediate vertex. At $a$ the incoming 4 splits as 3 and 1; at $b$ the incoming 1 leaves for $d$. Junction $c$ receives and sends 3. Junction $d$ receives 1 from each of $a,b$ and sends 2. Hence the proposed flow is feasible and carries five units per hour.

A cut separates vertices into a set $S$ containing the source and its complement containing the sink. Its capacity is the sum of capacities on arcs directed *out* of $S$. To prove it bounds every feasible flow, sum the net outflows of vertices in $S$. All internal arc terms cancel. Every vertex of $S$ except the source contributes zero by conservation. What remains is the flow value, equal to total flow out across the cut less total flow back across it. Each outward term is bounded by its capacity, and subtracting the non-negative return terms can only reduce the result. Take $S=\{s,a,b,c\}$. The outward arcs $a\to d$, $b\to d$ and $c\to t$ have capacities $1+1+3=5$. The displayed feasible flow attains this bound. This single comparison proves both that the flow is maximum and that the cut has minimum capacity.

A residual network describes the next possible changes to a feasible flow. For each arc with current flow $f$, a forward residual capacity $c-f$ is available, and a reverse residual capacity $f$ permits cancelling earlier flow. Along a source-to-sink path of positive residual capacities, change every arc by the smallest residual capacity on the path, adding in the forward direction and subtracting in the reverse direction. Conservation survives at every intermediate vertex. Reverse arcs give the calculation the freedom to reconsider an earlier routing choice. They need no physical return conveyor: a reverse adjustment cancels a planned forward shipment.

If the sink is unreachable in the residual network, let $S$ be the residual-reachable vertices from the source. Every original outward arc of this cut is saturated, since otherwise its head would be reachable. Every original arc from the complement back into $S$ carries zero, since positive reverse residual capacity would similarly give a way out of $S$. The net flow across this cut is exactly its capacity, producing the certificate just derived. For integer capacities, starting from zero and augmenting on positive residual paths maintains integer flows and increases the value by at least one each time. The total capacity out of the source is finite, so this procedure terminates and yields a maximum flow. This argument proves termination for the integer setting used here; it does not estimate running time solely in terms of vertex and edge counts.

## Smoothing numerical labels on an undirected similarity graph

An edge weight can instead express confidence that two observations should have similar scores. Let $w_{ij}=w_{ji}>0$ on each undirected edge and zero elsewhere. Let $W=(w_{ij})$, let $D$ be diagonal with $D_{ii}=\sum_j w_{ij}$, and define the graph Laplacian $L=D-W$. For a real score vector $z$, expand the quadratic form and group the two orientations of each edge to find

$$
z^\mathsf{T}Lz=\sum_{\{i,j\}\in E}w_{ij}(z_i-z_j)^2.
$$

Every summand is non-negative. The expression vanishes precisely when adjacent vertices have equal scores, equivalently when the scores are constant on each connected component. To interpolate fixed labels, keep labelled vertices at their given scores and minimise $E(z)=z^\mathsf{T}Lz/2$ over all other vertices. Differentiating with respect to a free score gives $\partial E/\partial z_i=\sum_j w_{ij}(z_i-z_j)$. At a minimum each free score equals its neighbours' weighted average. If every connected component contains an anchored label, two feasible vectors can differ only by a vector vanishing on the anchors. Any non-zero such difference has positive Laplacian energy, by the characterisation above. This gives strict convexity in the free coordinates and a unique solution to the linear stationarity equations. An unanchored component can be shifted by any constant without changing the objective.

Consider four specimens A–B–C–D along a chain with edge weights 2, 1 and 2. Anchor $z_A=0$ and $z_D=1$. The first-order equations for $b=z_B,c=z_C$ are $2(b-0)+(b-c)=0$ and $(c-b)+2(c-1)=0$, giving $3b-c=0$ and $3c-b=2$. Substitute $c=3b$ in the second equation to obtain $b=1/4,c=3/4$. The energy is $[2(1/4)^2+(1/2)^2+2(1/4)^2]/2=1/4$. The larger change falls across the weaker central edge. Reversing that intuition, making the central edge stronger should draw the two free scores together. With central weight 3, the equations become $5b-3c=0$ and $5c-3b=2$, giving $b=3/8,c=5/8$.

These scores interpolate the two supplied labels for the chosen similarity weights. Treating them as calibrated probabilities of a defect would require a separate statistical argument. A threshold of $1/2$ suggests different predicted classes at B and C in both examples, yet the distances from the threshold shrink as the central similarity increases. Reporting the continuous scores retains information lost by thresholding. Because every free value is a weighted average, the solution is also sensitive to high-weight connections to incorrectly labelled examples. Feature scaling, choices of neighbours and the reliability of the anchors are therefore modelling decisions with consequences one can test.

## Exercises and worked solutions

1. **Allocate one training place.** In the original qualification table, management can train W at J, W at L, or X at J. Which single addition raises the number of simultaneous assignments?

   *Solution.* W at L permits the four-edge matching U–J, V–K, W–L, X–M. With either of the other additions, the three inspectors U, V and W are still restricted to stations J and K. At most two of them can be assigned, so at most three people in total can work. The original size-three matching remains feasible.

2. **Choose a capacity investment.** In the carrier network, consider raising $s\to b$ from 4 to 5 or raising $b\to d$ from 1 to 2. Find the new optimum in each case.

   *Solution.* The first change leaves the capacity-five cut unchanged; the feasible five-unit flow still proves optimality. For the second change increase $f_{sb},f_{bd},f_{dt}$ by one. This remains feasible and sends six units. The same cut now has capacity $1+2+3=6$, certifying the new optimum. Saturation of a single arc is insufficient evidence that increasing its capacity improves throughput; a feasible rerouting and a new bound establish the actual effect.

3. **Vary the central similarity.** In the chain with endpoint anchors 0 and 1, keep the outer weights at 2 and replace the central weight by $k>0$. Derive $b,c$ and describe the limits for small and large $k$.

   *Solution.* Reflection about the centre combined with replacing every score by $1-z$ preserves the optimisation problem. Uniqueness gives $c=1-b$. The equation at B is $2b+k(b-c)=0$. Substitution gives $b=k/[2(1+k)]$ and $c=(2+k)/[2(1+k)]$. As $k$ tends to zero, the values tend to 0 and 1. As $k$ grows without bound, both tend to $1/2$. For finite $k$, the exact separation is $1/(1+k)$.

4. **Detect a missing anchor.** Add a separate edge E–F of weight 3 to the four-specimen graph. Neither of the new vertices has a label. Characterise every minimiser, then repeat when F is anchored at $0.7$.

   *Solution.* The new component adds $3(z_E-z_F)^2/2$ to the objective. All pairs $z_E=z_F$ minimise that term, independently of the original chain. Anchoring F at $0.7$ forces the unique optimal value $z_E=0.7$. The other component retains its original solution.

**Practical work.** Run `python3 labs/en/02_discrete_mathematics.py` from the repository root. The [practical code](../../labs/en/02_discrete_mathematics.py) checks matching and cover certificates against the qualification table, enumerates cuts for the carrier network, verifies flow conservation and checks the graph-smoothing equations using exact rational arithmetic.
