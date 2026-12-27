# Part II. Discrete Mathematics

A decision has two possible outcomes, one task can depend on another, and a delivery route can pass through several junctions. Finite objects like these let engineers specify what a system should do, check whether its requirements are consistent and find a workable plan. The five lessons move from a single decision to an entire transport network.

## Lesson 6. Propositions, sets and the specification of a decision

### From an operating requirement to a formula

An inspection station should accept a record when a request has been made, the record identifier is valid and the item code can be checked. The code can be checked against an online catalogue or a local copy that is still valid. Let $R$ mean ‘a request has been made’, $I$ ‘the identifier is valid’, $D$ ‘the online catalogue is accessible’ and $V$ ‘a valid local copy is available’. Each variable takes the value 0 or 1. Let $A$ mean ‘accept the record’. The complete specification gives both necessary and sufficient conditions:

$$
A \;\Longleftrightarrow\; R\land I\land(D\lor V).
$$

The ‘or’ is inclusive. Requiring exactly one source would reject a valid record whenever the connection was working and the local copy was still valid. The implication $A\Rightarrow I$ is a weaker requirement. It prevents acceptance of an invalid identifier, but a program that rejects every record also satisfies it. Testing the program therefore requires occasions on which it *must* accept a record.

### Counting states and finding counterexamples

The state space is $\Omega=\{0,1\}^4$. Identify each proposition with the set of states that make it true. Then $\land$ corresponds to intersection, $\lor$ to union, and negation to the complement in $\Omega$. When $R=I=1$, the four pairs $(D,V)$ are $(0,0),(0,1),(1,0),(1,1)$. The last three lead to acceptance. Every state with $R=0$ or $I=0$ leads to rejection. Thus three of the sixteen possible states are accepted. To turn this count into the probability of acceptance in service, one would need the distribution of operating states.

Suppose a programmer writes $B=(R\land I\land D)\lor V$. At $(0,1,0,1)$, $A=0$ but $B=1$. To find *all* discrepancies, split the states according to $V$. If $V=0$, the expressions agree. If $V=1$, $B$ is always true, whereas $A$ requires $R=I=1$. Three pairs $(R,I)$ violate that condition, and $D$ can take either value. The faulty expression $B$ accepts six extra states and misses none of the required acceptances. A single counterexample disproves equivalence. Partitioning the states shows exactly where the expressions disagree.

### Exercises and solutions

1. **Design a rejection message.** Write the rejection condition and list the reasons the operator could see. If two reasons apply, does the formula determine which should appear first?

   *Solution.* By De Morgan's laws, $\neg A=\neg R\lor\neg I\lor(\neg D\land\neg V)$. The reasons are a missing request, an invalid identifier, and the unavailability of both reference sources. Several reasons can hold at once. The display order requires a separate priority rule.

2. **Test with dependent inputs.** In one test session, $V=1$ always implies $I=1$. How many of the six incorrect acceptances remain possible?

   *Solution.* Only $(R,I)=(0,1)$ remains possible with $V=1$. The two choices of $D$ give two states. The test condition masks the other four discrepancies.

### Equivalence, implications and a rule-based classifier

The truth set $T(P)$ of a formula $P$ consists of all assignments on which it is true. Logical equivalence means equality of truth sets. Implication $P\Rightarrow Q$ means $T(P)\subseteq T(Q)$. These definitions give a useful method for proving a rewrite. To show equality prove both inclusions, and to disprove an inclusion exhibit one assignment in the proposed smaller set but outside the larger one. When the intended domain is a proper subset $H$ of all assignments, equivalence on that domain only requires $T(P)\cap H=T(Q)\cap H$. State this restriction explicitly whenever it comes from how features have been encoded.

Consider a classifier for deciding whether a specimen image should enter a manual review queue. Its recorded features are a binary indicator $s$ for a surface mark, $d$ for a dimensional mismatch and $h$ for a reliable measurement. Suppose the rule is $P=(s\land h)\lor(d\land h)$. By distributivity this has the equivalent form $h\land(s\lor d)$. To prove the forward implication without appealing to the name of the law, take any accepted image. At least one conjunction in $P$ is true, so $h$ is true and at least one of $s,d$ is true. Conversely, if $h$ and one or both of $s,d$ are true, one or both of the original conjunctions hold. The reformulation applies the reliability check once and shows exactly which observations can enter the queue.

A proposed replacement $Q=(s\land h)\lor d$ routes every dimensional mismatch to review. Here $P\Rightarrow Q$ on all eight binary triples, but $Q\Rightarrow P$ fails. The entire disagreement set is $d\land\neg h$ with $s$ arbitrary. Imagine a synthetic audit of 100 distinct images. Forty have unreliable measurements, of which six have a dimensional mismatch; of the sixty with reliable measurements, twenty have a surface mark or a dimensional mismatch. Under $P$ the queue receives twenty images; under $Q$ it receives twenty-six. The observed disagreement rate is $6/100$; among images flagged by $Q$, the fraction affected by the rule change is $6/26$. Neither quantity measures error against a defect label. That requires an independently observed outcome. The distinction matters in a deployment review: the software change can be described exactly even when the accuracy of the changed decisions is still unknown.

Equivalence can also be studied one observation at a time through the contrapositive. $P\Rightarrow Q$ and $\neg Q\Rightarrow\neg P$ have the same single forbidden outcome, namely $P=1,Q=0$. Their common truth table is different from that of the converse $Q\Rightarrow P$. In the classifier, a specimen ignored by $Q$ will also be ignored by $P$, but a specimen accepted by $Q$ may be rejected by $P$. This one-sided conclusion tells a reviewer where to look for changed decisions.

### Further exercises and solutions

3. **Prove a domain-dependent simplification.** An input device promises that $d\Rightarrow h$. Prove that $P$ and $Q$ agree on all data from a device obeying the promise. A later firmware version uses $d=1,h=0$ to signal a failed dimensional check. What changes in the proof?

   *Solution.* Under the promise, $d$ and $d\land h$ are equivalent. Substitute the latter for $d$ in $Q$ to obtain $P$. The later firmware admits exactly the kind of observation excluded by the proof. At $(s,d,h)=(0,1,0)$ the new encoding gives $Q=1$ and $P=0$. A test with this row detects the difference.

4. **Produce a decision table.** A new policy asks for review if at least two of $s,d,h$ are true. Give a formula using only conjunction and disjunction. Does this policy contain all cases reviewed by $P$? Identify every additional case.

   *Solution.* The required formula is $(s\land d)\lor(s\land h)\lor(d\land h)$. If two indicators are true, their pair appears in one term; if a term holds, two indicators are true. The final two terms form $P$. The only new triple is $s=d=1,h=0$. The triple with all three true was already accepted by $P$.

**Practical work.** The function `accept_record` in the [practical code](../../labs/en/02_discrete_mathematics.py) implements the specification. The loop in `main` considers all sixteen states. Include $V\Rightarrow I$ in the count and check your result against Exercise 2. In the classifier example, record how many audited images lie in each of the eight feature cells. Multiply each cell count by its disagreement indicator and add the results. This weighted truth table separates an exact statement about the rule from the empirical frequency with which a difference is encountered.

## Lesson 7. Partial orders and task schedules

### From immediate predecessors to a partial order

Let $X$ be the set of tasks in an acceptance test. Draw an arc $u\to v$ if $u$ must finish before $v$ starts. The predecessor list usually contains only direct constraints. If it contains $u\to v$ and $v\to w$, the precedence of $u$ over $w$ already follows. Define $u\preceq v$ if $u=v$ or there is a directed path from $u$ to $v$. Equality makes the relation reflexive, and joining paths makes it transitive. On an acyclic graph it is also antisymmetric. If two distinct tasks could each reach the other, the two paths together would contain a directed cycle. Hence $\preceq$ is a partial order.

For two tasks incomparable under $\preceq$, there are valid orderings in which either task comes first. Running them in parallel is a separate matter and requires suitable staff and equipment. In the following example, assume sufficient resources for each task to start as soon as its predecessors finish. Set the time origin to zero. Durations are known, fixed and non-negative.

### An earliest schedule for an acceptance test

| Task | Operation | Predecessors | Duration (h) | Earliest start–finish (h) |
|---|---|---|---:|---|
| A | Load the diagram | — | 2 | 0–2 |
| B | Adjust the camera | A | 5 | 2–7 |
| C | Mount the specimen | A | 3 | 2–5 |
| D | Photograph the specimen | B, C | 4 | 7–11 |
| E | Cross-check the specimen record | C | 2 | 5–7 |
| F | Complete acceptance testing | D, E | 1 | 11–12 |

Let $s_v,f_v,t_v$ denote the earliest start, earliest finish and duration of task $v$. Take $s_v=0$ if $v$ has no predecessor. For every other task,

$$
s_v=\max_{u\to v} f_u,\qquad f_v=s_v+t_v.
$$

A feasible start must allow the last predecessor to finish. Since resources are sufficient, starting at that very instant is feasible. Processing the tasks in topological order, with every predecessor processed before the task that depends on it, gives the table above. For instance, $s_D=\max(7,5)=7$. The chain $A,B,D,F$ takes 12 hours in total. Every feasible schedule must carry out these four tasks in order, so 12 hours is a lower bound. The schedule attains it. This identifies a critical path and proves the minimum completion time under the model.

### Exercises and solutions

1. **A delay in mounting the specimen.** Increase the duration of C to 6 hours. How much later does the test finish? Why is the delay less than 3 hours?

   *Solution.* C finishes at hour 8. D runs from 8 to 12, E from 8 to 10, and F from 12 to 13. Completion is delayed by one hour. In the original schedule C finished at hour 5, while D was waiting for B until hour 7. That gap absorbs the first two hours of delay.

2. **An additional dependency.** Restore the original durations. What happens to the completion time if E must also wait for B? What if the planner mistakenly records that A must wait for F?

   *Solution.* With $B\to E$, E runs from 7 to 9. F still waits for D until hour 11, and the project finishes at hour 12. The arc $F\to A$ creates a cycle through A, B, D and F. The positive durations around the cycle make the timing constraints inconsistent.

### Why a topological ordering exists

A finite directed acyclic graph (DAG) always contains a vertex with no incoming arcs. If every vertex had a predecessor, start at any vertex and repeatedly follow a predecessor backwards. A finite graph cannot supply a new vertex indefinitely. Revisiting a vertex produces a directed cycle, contradicting acyclicity. Remove a vertex with no incoming arcs and remove its outgoing arcs. The remaining graph is still acyclic and has one fewer vertex. Repeating the argument yields an ordering in which the tail of every arc appears before its head. Conversely, if such an ordering exists, following any directed arc strictly increases the position in the order, making a directed cycle impossible. Existence of a topological ordering therefore characterises finite DAGs.

This proof becomes an algorithm if one stores the number of unprocessed predecessors of each vertex. Initially put every vertex with count zero on a ready list. Taking a vertex off that list reduces the count of each of its successors by one. A successor joins the list when its count reaches zero. Each vertex is removed once and each arc triggers one decrement. With adjacency lists the work is $O(|V|+|E|)$, including initialisation. Different ready-list policies can produce different valid orders. A lack of ready vertices while tasks remain certifies that some unresolved dependency is cyclic. A task left behind may merely depend on a cycle; it need not itself belong to that cycle.

### Evaluating a learning model with a shared intermediate

Consider a small prediction program with values $x=3,w=2,b=-1,y=4$. Its intermediate expressions are $u=wx$, $z=u+b$, $r=z-y$, and the loss is $\ell=r^2/2$. Suppose the monitoring code also computes $m=z^2$. Make one graph vertex for each input or intermediate and draw an arc from each operand to the result that uses it. The inputs have no predecessors. One permissible order of the derived values is $u,z,r,\ell,m$ and another is $u,z,m,r,\ell$. Both give $u=6,z=5,r=1,\ell=1/2,m=25$. The shared predecessor $z$ is computed once. Computing $m$ does not change $z$ or its contribution to $\ell$, an assumption that would fail if either branch modified stored values in place.

A reverse pass through the same graph gives derivatives. For a scalar output $F=\ell+m$, let $\bar v=\partial F/\partial v$ for each intermediate $v$. A local use $a=g(v)$ contributes $\bar a\,g'(v)$ to $\bar v$. Sum the contributions from all immediate consumers. Here the loss branch contributes $r=1$ to $\bar z$, and the monitor branch contributes $2z=10$. Thus $\bar z=11$, $\bar u=11$, and $\bar w=11x=33$. For the different output $F=\ell$ only the first branch contributes and $\partial\ell/\partial w=3$. The choice of output changes which vertices matter in the reverse traversal. Checking the result directly, $F=(wx+b-y)^2/2+(wx+b)^2$ gives $\partial F/\partial w=x[(wx+b-y)+2(wx+b)]$, also 33 at the stated inputs.

### Further exercises and solutions

3. **Count execution orders.** Suppose all four inputs are already available. How many valid orders are there for the five derived values $u,z,r,\ell,m$? Which of those values are incomparable?

   *Solution.* The first two values must be $u,z$. The remaining three satisfy only $r\prec\ell$; $m$ can occur before $r$, between $r$ and $\ell$, or after $\ell$. There are three orders. The incomparable pairs are $(m,r)$ and $(m,\ell)$.

4. **Choose a consistent update convention.** A calibration program uses $a_{t+1}=2b_t$ and $b_{t+1}=a_t+1$. Explain why drawing only the names $a,b$ gives a cycle, yet the calculation is possible. Compute two steps from $(a_0,b_0)=(0,1)$.

   *Solution.* The coarse graph collapses old and new values into the same vertices. With time-indexed vertices, all arcs go from layer $t$ to layer $t+1$. The first update gives $(2,1)$ and the second $(2,3)$. Updating $a$ in place before reading it to form $b$ would implement a different recurrence. The dependency graph is part of the mathematical specification.

**Practical work.** The function `earliest_schedule` in the [practical code](../../labs/en/02_discrete_mathematics.py) counts each task's remaining predecessors. When that count reaches zero, the earliest start has been determined. If unfinished tasks remain when no task is ready, the function reports a cycle. The extended example also enumerates the three valid evaluation orders of the learning model and checks the derivative against the explicit expression. Try attaching a second consumer to the residual. Identify the point in the reverse traversal at which contributions must be added together.

## Lesson 8. Counting and the inclusion–exclusion principle

### Deciding what counts as an outcome

A laboratory has six distinct sensors and needs two of them. If the first is to serve as a reference and the second as a comparator, there are $6\cdot5=30$ assignments. If the two sensors are simply packed in the same box, reversing their order makes no difference, and there are $30/2=15$ possible pairs. In general, the number of ordered sequences of $k$ distinct objects drawn from $n$ without replacement is $n!/(n-k)!$. Each group of $k$ objects produces exactly $k!$ sequences, giving $\binom{n}{k}=n!/[k!(n-k)!]$ groups. Counts from different categories can be added directly when the categories are disjoint.

In quality control, a record can carry several flags. Let $A,B,C$ be the sets of record identifiers flagged for a dimensional defect, a surface scratch and a missing mark, respectively. Summing the column counts gives the number of flag occurrences. To find the workload for review, count the distinct identifiers in the union. For three sets the inclusion–exclusion principle gives

$$
|A\cup B\cup C|=|A|+|B|+|C|-|A\cap B|-|A\cap C|-|B\cap C|+|A\cap B\cap C|.
$$

A record with one flag is counted once in the first sum. A record with two flags is counted twice and subtracted once. A record with three flags is counted three times, subtracted three times and added back once. Every record in the union therefore has coefficient 1, and every record outside it has coefficient 0. This argument also explains why the count labelled ‘both A and B’ must include records that have C as well.

### Reconciling an inspection tally

Among 120 distinct records, 26 have flag A, 18 have B and 14 have C. The pairwise intersections AB, AC and BC contain 8, 5 and 4 records respectively. Two records carry all three flags. Thus $26+18+14-8-5-4+2=43$ records have at least one flag, and $120-43=77$ have none. If reviews are allocated according to the number of defect types, exactly two flags occur on $(8-2)+(5-2)+(4-2)=11$ records. Exactly one occurs on $43-11-2=30$ records. As a cross-check, $30+2\cdot11+3\cdot2=58$ equals the original total of $26+18+14$ flag occurrences.

### Exercises and solutions

1. **Choosing instruments.** Two of the six sensors measure temperature. How many two-sensor boxes contain exactly one temperature sensor? If all possible boxes are equally likely, what is the probability of this event?

   *Solution.* Choose one of the two temperature sensors and one of the other four sensors. This gives $2\cdot4=8$ boxes. There is no factor of two to remove, since each sensor has a uniquely determined category. With fifteen equally likely boxes the probability is $8/15$.

2. **Reading column headings.** Suppose the counts 8, 5 and 4 refer to records with *exactly* the indicated pair of flags. Two records still have all three flags and the single-column totals are unchanged. Recalculate the number of records with at least one flag.

   *Solution.* The inclusive pairwise intersections now contain 10, 7 and 6 records. Hence $58-(10+7+6)+2=37$. Equivalently, deduct one duplicate for each record with exactly two flags and two duplicates for each record with all three, obtaining $58-17-4=37$.

### Counting categorical features and admissible splits

A model that receives one of four machine types, one of three shift labels and one of two tool states has $4\cdot3\cdot2=24$ possible joint categories if every combination can occur. The product follows by choosing the type, then the shift, then the state. If one machine type never runs on the night shift, its two tool-state combinations must be removed, leaving 22. This describes the size of the possible input table. It gives no guarantee that a finite training sample covers each feasible cell. Encoding the three variables by one-hot indicators would create nine columns, but treating all nine bits as independently switchable would count $2^9$ bit strings, most violating the one-hot condition. The distinction matters when enumerating test cases or allocating enough observations for each combination.

Consider a decision-tree node splitting a single nominal predictor with $k$ distinct observed values into two nonempty groups. A subset to send left has $2^k-2$ choices after excluding the empty and full subsets. If the two child nodes can be exchanged without changing the partition, each partition has exactly two descriptions, a subset and its complement. Thus there are $2^{k-1}-1$ candidate partitions. To enumerate without duplication, require a designated first category to lie on the left. There are $2^{k-1}$ subsets containing it and one of them is the full set. If categories have a natural order and the model permits only threshold cuts between successive levels, there are just $k-1$ candidates. These counts describe different model classes.

### Selecting a split on four machine types

Four machine types A, B, C and D each contribute ten observations. In those groups respectively, 1, 2, 8 and 9 observations have positive class labels. The pooled proportion is $20/40=1/2$. Define binary Gini impurity at a positive proportion $p$ as $G(p)=1-p^2-(1-p)^2=2p(1-p)$. For a split, weight the child impurities by their fractions of the forty observations. The parent impurity is $1/2$. Splitting AB from CD gives proportions $3/20$ and $17/20$. Each child has impurity $2(3/20)(17/20)=51/200$. The impurity reduction is therefore $1/2-51/200=49/200=0.245$.

Is this the best available partition? The seven distinct candidates may be labelled by their smaller side, resolving the two-against-two symmetry by placing A first. Isolating A or D gives the same weighted impurity in either case: the A child contributes $(1/4)2(1/10)(9/10)=0.045$, while the other child contributes $(3/4)2(19/30)(11/30)=209/600$, and the total is $59/150$, approximately $0.3933$. Isolating B or C gives $(1/4)2(2/10)(8/10)+(3/4)2(18/30)(12/30)=0.44$. The remaining pairings AC and BD give proportions $9/20$ and $11/20$ and an impurity of $0.495$; AD and BC each give $1/2$, for impurity $0.5$. The AB versus CD candidate minimises impurity over the seven. The search used the same forty labels to choose and evaluate the split. Estimating its predictive performance requires fresh observations or an appropriate validation design.

### Further exercises and solutions

3. **Exclude incompatible category combinations.** In the original 24-cell table, forbid machine A on the night shift and forbid the worn tool state on any night shift. How many feasible cells remain?

   *Solution.* The first restriction excludes two cells. The second excludes four, one per machine. Their intersection is the single cell for A on the night shift with a worn tool. Inclusion–exclusion therefore leaves $24-(2+4-1)=19$ cells.

4. **Restrict the split search.** Suppose machine types are ordered A, B, C, D and a cut must split that sequence into two contiguous blocks. List the candidates. Reorder the machine types A, C, B, D. Can a single threshold in this order produce AB versus CD?

   *Solution.* For the original order the cuts are A versus BCD, AB versus CD and ABC versus D. For the reordered sequence neither AB nor CD is a contiguous prefix or suffix, so the partition cannot be obtained. Assigning arbitrary integer codes to nominal categories can therefore remove a useful split.

**Practical work.** The function `count_flags` in the [practical code](../../labs/en/02_discrete_mathematics.py) takes three sets of record identifiers, applies inclusion–exclusion and checks the result by visiting each identifier in their union. The example uses synthetic identifiers chosen to reproduce the stated counts. The function `categorical_split_scores` calculates all seven candidate scores with rational arithmetic. Before running it, write down the partition represented by a one-element left child and the equivalent representation with a three-element left child. This explains why the code designates the first category before enumerating other possible members.

## Lesson 9. Induction and recurrence relations

### A binary string as a sampling schedule

In each of $n$ time slots, a receiver can take a measurement (1) or rest (0). Successive measurements require at least one intervening rest slot. Assume the receiver is ready at the start and the sequence may end immediately after the final measurement. Counting valid schedules helps decide whether a short experiment can examine all of them or whether an indirect calculation is needed. Let $a_n$ be the number of length-$n$ strings containing no consecutive ones. Set $a_0=1$, since there is exactly one empty schedule. The schedules 0 and 1 give $a_1=2$.

For $n\ge2$, partition the schedules by their final slot. Removing a final 0 gives a valid schedule of length $n-1$, and appending 0 to any such schedule reverses the operation. If the final slot is 1, the last two slots must be 01. Removing them gives a valid schedule of length $n-2$, and appending 01 to any such schedule is always permissible. Both deletion operations have inverses and the two classes are disjoint. Hence

$$
a_n=a_{n-1}+a_{n-2},\qquad (a_0,a_1)=(1,2).
$$

It matters that we can append the suffix again. Deleting a suffix merely defines a map, which by itself gives no equality of counts. The 0 preceding the final 1 separates that measurement from any measurements in the prefix.

### Turning the proof into an algorithm

In order, $a_0,\dots,a_6$ are $1,2,3,5,8,13,21$. For five slots there are 13 valid schedules amongst $2^5=32$ bit strings. One could filter all 32 candidates, but as $n$ grows, each additional slot doubles the number of strings to inspect. Evaluating the recurrence takes $n$ additions and two stored integers. The integers grow with $n$, so the count of $n$ additions does not account for the bit cost of each addition.

To verify the loop, initialise a pair $(p,q)$ to $(1,2)$ and update it simultaneously to $(q,p+q)$. The invariant is that after $j$ updates the pair equals $(a_j,a_{j+1})$. This holds at $j=0$. If it holds at $j$, the recurrence gives $p+q=a_{j+2}$, so it also holds at $j+1$. By induction the first component after $n$ updates is the desired answer. Sequential assignments that use the new $p$ when calculating $q$ would invalidate this step.

### Exercises and solutions

1. **A cyclic schedule.** A receiver repeats a five-slot schedule indefinitely. Which of the thirteen linear schedules can be repeated without violating the rest requirement? How many are there?

   *Solution.* Exclude schedules that both start and end with 1. In those schedules the second and fourth slots must be 0, and the middle slot has two possible values. Thus $13-2=11$ schedules can be repeated, treating the starting position of the cycle as fixed.

2. **Exactly two measurements.** For $n=6$, how many schedules take exactly two measurements? Derive a formula for exactly $k$ measurements.

   *Solution.* Write the measurement positions as $1\le i_1<\cdots<i_k\le n$. The condition $i_{r+1}\ge i_r+2$ is equivalent to the transformed positions $j_r=i_r-(r-1)$ being strictly increasing integers in the range from 1 to $n-k+1$. The inverse $i_r=j_r+(r-1)$ reconstructs the schedule. The number of schedules is $\binom{n-k+1}{k}$ for $1\le k\le\lceil n/2\rceil$, one for $k=0$, and zero for $k>\lceil n/2\rceil$. For six slots and two measurements the result is $\binom52=10$.

### Strong induction and the cost of divide and conquer

In ordinary induction one proves a statement at a base index and derives the next index from a preceding one. Strong induction permits all smaller indices as hypotheses. It is particularly convenient when an algorithm reduces an input of size $n$ to two inputs near $n/2$. The mechanism is the same: if a statement ever fails, the least failing index has no smaller failing index. A correct base case and induction step together rule out that possibility. The argument requires both that recursive calls go to smaller valid inputs and that all terminal input sizes are covered.

Suppose two sorted arrays of combined length $n$ are merged by comparing the current first remaining items. Each comparison places one item in its final position and advances one pointer. After at most $n-1$ comparisons one array is empty, and the remaining items can be copied without further comparisons. On $n=2^k$ distinct items, balanced merge sort therefore has worst-case comparison recurrence $C(1)=0$, $C(n)=2C(n/2)+n-1$. The upper bound is attainable: put alternating ranks in the two halves so the final merge must compare until a single item remains. Within each half arrange its values recursively to attain the same property. The relative ranks inside each half determine its own comparison count, so these two requirements are compatible.

A recursion tree at depth $j$ has $2^j$ subproblems, each of size $n/2^j$. The merge comparisons on that level sum to $2^j(n/2^j-1)=n-2^j$. The $k$ non-leaf levels thus give $C(n)=kn-(2^k-1)=n\log_2 n-n+1$. For eight records the three levels contribute 7, 6 and 4 comparisons, making 17. Verify by substitution: twice the formula at $n/2$, plus $n-1$, simplifies to $n\log_2 n-n+1$; the expression vanishes at $n=1$. The closed form uses balanced powers of two. For other lengths the split sizes are $\lfloor n/2\rfloor$ and $\lceil n/2\rceil$ and the recurrence must reflect both of them.

### Overlapping states in a sampling controller

The recurrence for valid sampling schedules has a different cost profile. A literal recursive evaluator computing both $a_{n-1}$ and $a_{n-2}$ anew repeats subproblems. If each call counts once, including calls at lengths zero and one, its cost satisfies $K_0=K_1=1$ and $K_n=1+K_{n-1}+K_{n-2}$. For $n=2,3,4,5,6$ this gives $3,5,9,15,25$ calls. The numerical answer for six slots is 21 schedules, a different quantity from the 25 calls made to obtain it. Memoisation evaluates at most $n+1$ distinct states; iteration also removes the need to keep a recursion stack. Reducing the number of evaluations does not itself solve the separate task of printing every schedule. Printing $a_n$ distinct strings takes at least $a_n$ output events even if the count is available instantly.

The two recurrences illustrate why a divide-and-conquer method cannot be analysed merely by counting calls in a function definition. Balanced merge sort works on disjoint portions, whereas adjacent recursive calls in the scheduling problem share entire suffix-counting subproblems. A program that stores those counts benefits because the state completely summarises the information needed for the remaining calculation. If a sensor must additionally observe a quota of exactly three measurements, the number of slots alone no longer describes the state; one must track how many measurements remain as well.

### Further exercises and solutions

3. **Unequal halves.** Calculate the worst-case number of comparisons for five items split into groups of two and three. Show the subproblem sizes explicitly.

   *Solution.* The base costs are $C(1)=0$ and $C(2)=1$. Three items split into one and two, so $C(3)=0+1+2=3$. The root merge takes at most four comparisons, hence $C(5)=1+3+4=8$. Interleaved ranks allow each merge to attain its bound.

4. **Prove a complexity bound.** Show by induction that the literal recursive evaluation of a length-$n$ sampling schedule count makes at least $2^{\lfloor n/2\rfloor}$ calls.

   *Solution.* The bound holds at $n=0,1$. The call counts are non-decreasing by the recurrence. Thus, for $n\ge2$, $K_n=1+K_{n-1}+K_{n-2}\ge2K_{n-2}$. Applying the induction hypothesis gives $K_n\ge2^{1+\lfloor(n-2)/2\rfloor}=2^{\lfloor n/2\rfloor}$. This lower bound suffices to show exponential growth without deriving a closed form.

**Practical work.** The function `count_schedules` in the [practical code](../../labs/en/02_discrete_mathematics.py) uses the loop invariant above. The example compares it with direct enumeration for every length from zero to eight, including the empty schedule. In `merge_comparison_bound` both subproblem sizes are integers even when the input length is odd. Verify the values at lengths seven, eight and nine. Explaining the change between these consecutive lengths requires tracking which branches of the recursion tree gain an additional level.

## Lesson 10. Weighted graphs and shortest paths

### Modelling a transport network

A vehicle carries specimens from a store S to a test bench T. Junctions are vertices, permitted directions of travel are arcs, and arc weights are travel times in minutes. Assume the times are fixed, non-negative and additive along a route. In the table, travel in the reverse direction requires a separate arc. T has no outgoing arcs.

| From | Destinations and travel times (minutes) |
|---|---|
| S | A (4), B (2) |
| B | A (1), C (5), D (8) |
| A | C (2), D (7) |
| C | D (1), T (6) |
| D | T (3) |

A route with fewer arcs can take longer. For instance, $S,A,C,T$ has three arcs but takes $4+2+6=12$ minutes. To minimise total time, Dijkstra's algorithm keeps a tentative label $d(v)$ equal to the length of the shortest route *found so far* to $v$. Initialise $d(S)=0$ and all other labels to $+\infty$. At each iteration settle the unsettled vertex with the smallest finite label. Call it $u$. For every outgoing arc $(u,v)$ of weight $w(u,v)$, replace $d(v)$ by $d(u)+w(u,v)$ if this is smaller, and record $u$ as the predecessor of $v$.

### Why can a label be settled?

Suppose the labels of all settled vertices are optimal. Consider any path from S to $u$ and let $x$ be its first unsettled vertex. After the initial iteration at S, the vertex immediately before $x$ on this path is settled, so the arc leading into $x$ has already been considered. Hence $d(x)$ is no greater than the length of the path prefix from S to $x$. By the choice of $u$, $d(u)\le d(x)$. The remaining arc weights are non-negative, so the complete path is at least as long as the prefix ending at $x$ and therefore at least as long as $d(u)$. The finite label $d(u)$ is also the length of a route actually found. Together these bounds prove that the label of $u$ is optimal. The initial case holds for S since the empty path has length zero.

### Tracing the algorithm

| Vertex settled | Label when settled | Labels improved by examining outgoing arcs |
|---|---:|---|
| S | 0 | A = 4, B = 2 |
| B | 2 | A = 3, C = 7, D = 10 |
| A | 3 | C = 5 |
| C | 5 | D = 6, T = 11 |
| D | 6 | T = 9 |
| T | 9 | Stop |

Stopping when T first *receives* a finite label would give 11 minutes. Optimality is established when T is *settled*. Trace the predecessors from T to S and reverse the sequence to obtain $S,B,A,C,D,T$, with total time $2+1+2+1+3=9$ minutes. If the queue empties before T is settled, the supplied arcs offer no route from S to T.

### Exercises and solutions

1. **A one-way closure.** If the arc $C\to D$ closes, how long does it take to reach T?

   *Solution.* C can still be reached in 5 minutes along $S,B,A,C$. The earliest arrival at D is at minute 10, by $S,B,D$ or $S,B,A,D$. The best times through the two incoming arcs to T are $5+6=11$ and $10+3=13$. Take $S,B,A,C,T$.

2. **Two equally good routes.** Reopen $C\to D$ and reduce the time on $S\to A$ from 4 to 3. Find two optimal routes. What should the algorithm record if all optimal routes are required?

   *Solution.* Both $S,A$ and $S,B,A$ reach A in 3 minutes, and $A,C,D,T$ takes another 6. Both routes therefore take 9 minutes. When a candidate ties the existing label, retain the additional predecessor. With the positive weights in this example, distances strictly decrease when tracing back, so the trace cannot cycle.

### What a shortest-path certificate must show

For a fixed source, write a potential $\pi(v)$ at each vertex with $\pi(S)=0$. Suppose every arc obeys $\pi(v)-\pi(u)\le w(u,v)$. Summing these inequalities along any route from S to T cancels the intermediate potentials and proves $\pi(T)\le$ the cost of that route. A feasible potential therefore gives a lower bound. If a proposed route has exactly that cost it is optimal. In the transport example take the settled labels $(0,3,2,5,6,9)$ in vertex order $(S,A,B,C,D,T)$. On $S\to A$ the increase is 3 against weight 4; on $B\to D$ it is 4 against weight 8; on $C\to T$ it is 4 against weight 6. The remaining arcs also satisfy their inequalities, with equality on every arc of the nine-minute route. This provides a compact certificate that can be checked without replaying the queue operations.

When an arc has negative weight, these potential inequalities still certify an optimal feasible route if a matching lower bound is found. Dijkstra's settling argument, however, uses non-negative remaining weights and can fail. For example, take $S\to T$ of weight 2, $S\to A$ of weight 3, and $A\to T$ of weight $-3$. Settling T upon its first removal gives 2, whereas $S,A,T$ has cost 0. No negative cycle is needed for this failure. In a travel-time model negative duration would be a modelling error. In a cost model it might describe a credit, requiring an algorithm with different assumptions.

### Connecting inspection stations at minimum total cost

Suppose four stations A, B, C and D need a connected undirected cable network. The installation costs are AB = 1, AC = 2, BC = 2, BD = 3, CD = 4 and AD = 6. We pay for each link once regardless of how many paths use it. A connected network with a cycle can have one edge removed from that cycle and remain connected. With these positive costs, an optimum therefore has no cycle and is a spanning tree. A tree on four vertices has three edges: repeatedly delete a leaf and its one incident edge until one vertex remains, decreasing both counts by one each time.

Kruskal's algorithm considers edges in order of increasing cost and accepts an edge when its endpoints belong to different connected components. Here it accepts AB, then AC (or BC if the tie is broken the other way). The unused edge of triangle ABC is then rejected because it would create a cycle. The edge BD adds the fourth station for a total of $1+2+3=6$. To justify the greedy rule, assume an optimal tree contains the previously accepted forest. If the next accepted edge $e$ is absent, insert it into that tree to create one cycle. The path around the cycle must leave the current forest component containing one endpoint of $e$. Some edge $f$ crossing that component therefore lies on the cycle and is outside the accepted forest. Any such crossing edge has weight at least that of $e$: a lighter edge joining distinct current components would already have been accepted. Remove $f$ to obtain a tree no dearer that retains the accepted edges and now includes $e$. Induction from the empty forest proves optimality.

In a graph built from distances between observations, keeping a minimum spanning tree and removing its largest links gives one way to explore single-linkage clusters. In this example removing BD splits $\{A,B,C\}$ from $\{D\}$. This is a property of the specified distances; a single spurious low-cost link between two groups can connect them early. A minimum spanning tree optimises a network-wide sum and need not minimise travel cost from a chosen station to every other station.

### Further exercises and solutions

3. **Check a lower bound after a closure.** When $C\to D$ closes in the specimen network, use the potentials in vertex order $(S,A,B,C,D,T)$ given by $(0,3,2,5,10,11)$. Prove that 11 is the optimal travel time.

   *Solution.* The potential increases on the outgoing arcs from S are 3 and 2, bounded by 4 and 2. From B the increases to A, C and D are 1, 3 and 8, bounded by 1, 5 and 8. From A they are 2 and 7, exactly the arc weights. From C to T the increase is 6, and from D to T it is 1 against a weight of 3. Every arc passes. The route $S,B,A,C,T$ has cost 11, meeting the lower bound.

4. **Separate connectivity from routing.** Use the minimum spanning tree AB, AC, BD. Is the path from B to C shortest in the full undirected cable graph? Would raising BC from 2 to 5 destroy the optimality of the chosen tree?

   *Solution.* In the tree B to C costs $1+2=3$ via A, while the direct link BC costs 2. Raising the cost of BC leaves the chosen tree's cost unchanged. Every competing tree has unchanged or increased cost, so the chosen tree remains optimal. The tied alternative using BC becomes more expensive.

**Practical work.** The function `shortest_route` in the [practical code](../../labs/en/02_discrete_mathematics.py) returns a travel time and the vertex sequence of one route. Reverse the query to ask for a route from T to S and explain the result from the arc list. The function `minimum_spanning_tree` solves the separate cable installation problem. Count the components after each accepted edge, starting with four singleton stations. Repeat after exchanging the two equal edge weights in the tie order; the selected links may differ while their total cost remains six.

### A discrete decision changes the risk

An inspection plan is a subset of jobs. A monitoring flag belongs to one job, yet whether that job is inspected can depend on the flags of two *other* jobs. Construct two three-flag patterns with the same first flag for which the first job receives different decisions. [Use the twelve-minute weaving case](13-hclm-decision-lab.md)
