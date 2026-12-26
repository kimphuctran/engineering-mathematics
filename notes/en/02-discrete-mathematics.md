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

**Practical work.** The function `accept_record` in the [practical code](../../labs/en/02_discrete_mathematics.py) implements the specification. The loop in `main` considers all sixteen states. Include $V\Rightarrow I$ in the count and check your result against Exercise 2.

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

**Practical work.** The function `earliest_schedule` in the [practical code](../../labs/en/02_discrete_mathematics.py) counts each task's remaining predecessors. When that count reaches zero, the earliest start has been determined. If unfinished tasks remain when no task is ready, the function reports a cycle.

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

**Practical work.** The function `count_flags` in the [practical code](../../labs/en/02_discrete_mathematics.py) takes three sets of record identifiers, applies inclusion–exclusion and checks the result by visiting each identifier in their union. The example uses synthetic identifiers chosen to reproduce the stated counts.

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

**Practical work.** The function `count_schedules` in the [practical code](../../labs/en/02_discrete_mathematics.py) uses the loop invariant above. The example compares it with direct enumeration for every length from zero to eight, including the empty schedule.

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

**Practical work.** The function `shortest_route` in the [practical code](../../labs/en/02_discrete_mathematics.py) returns a travel time and the vertex sequence of one route. Reverse the query to ask for a route from T to S and explain the result from the arc list.
