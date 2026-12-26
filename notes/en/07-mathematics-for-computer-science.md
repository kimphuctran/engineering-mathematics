# Mathematics for computer science

A mathematical formula and a program that appears to implement it can fail in different ways. A search can return a plausible record yet lose the first of several equal readings. A correct recurrence can have an impractical storage cost. A mathematically exact identity can destroy all useful digits when evaluated on a computer. These lessons connect a specification, a proof, a cost model and a numerical check. Each case can be run in the [computer science practical](../../labs/en/07_computer_science.py).

## Lesson 16. Specifications, invariants and termination

### Searching a calibration table with repeated values

A controller stores a non-decreasing array $a[0],\ldots,a[n-1]$ of measurement thresholds. For a reading $t$, return the first index at which the stored threshold is at least $t$. If no threshold qualifies, return $n$. Define the result by

$$
i^\star=\min\big(\{i:0\le i<n,\ a[i]\ge t\}\cup\{n\}\big).
$$

The minimum of the set always exists because the sentinel $n$ is present, even when the array is empty. The precondition is that values are comparable and already sorted. A function that checks sortedness by scanning the entire input pays linear time; a function that assumes the table was previously checked has a different contract. Numerical missing-value codes with unordered comparisons require a specified policy before invoking the mathematical model.

Keep two integer boundaries $l,h$, initially $0,n$. Before each step maintain these three statements:

1. $0\le l\le h\le n$.
2. Every index $i<l$ has $a[i]<t$.
3. Every index $i\ge h$ within the array has $a[i]\ge t$.

The candidate answer is in the **closed** interval $[l,h]$; the positions we still need to examine are in the **half-open** interval $[l,h)$. This distinction explains why a return value equal to $n$ works without indexing the sentinel.

If $l<h$, let $m=l+\lfloor(h-l)/2\rfloor$. Then $l\le m<h$. When $a[m]<t$, sortedness shows that every index up to $m$ can join the excluded prefix. Assign $l=m+1$. Otherwise $m$ and all subsequent positions satisfy the threshold test, so assign $h=m$. Both cases preserve all three statements. At initialisation the prefix and suffix are empty, hence their universal statements hold. On termination $l=h$, the invariant places all smaller values before $l$ and every remaining array value at or above the target. Thus $l=i^\star$.

For termination use the non-negative integer $h-l$. After either update it decreases strictly. This is separate from preservation: replacing $l=m+1$ by $l=m$ in the first case can preserve the three statements but stall forever on a one-element interval. When the table is $[4,7,7,13,16,22]$ and $t=7$, the inspected positions are 3, 1, 0, with values 13, 7, 4. The answer is index 1. Returning immediately on equality would be insufficient on arrays where the first match examined is a later duplicate.

### What testing contributes

The lab enumerates sorted arrays of up to six values over $\{0,1,2,3\}$, including the empty array and all-equal arrays. Its independent reference count is $\sum_i\mathbf{1}\{a[i]<t\}$. Because the array is sorted, this count equals $i^\star$. Small exhaustive tests can expose implementation mistakes at boundaries. The invariant and termination argument establish correctness over the full mathematical domain. Performance measurements answer a further question: whether the running time on the actual device meets a deadline.

### Exercises with solutions

1. **Change the specification.** Return the first element strictly greater than $t$. **Solution.** Exclude a prefix with $a[i]\le t$; the suffix must satisfy $a[i]>t$. Replace the branch test by $a[m]\le t$. On $[4,7,7,13,16,22]$ the result for 7 is index 3. Subtracting the two returned indices gives the multiplicity of 7.
2. **Disprove a universal claim.** Is the given program correct for an arbitrary array? **Solution.** For $[2,1]$ and $t=2$, it first examines index 1, discards both positions and returns 2, although index 0 is valid. The step that extended a statement about one position to an entire prefix used sortedness.
3. **Empty and missing targets.** Run the program on an empty array, and on $[1,2,3]$ with $t=4$. **Solution.** The empty array gives $l=h=0$. No iteration occurs and the sentinel is zero. In the second case the whole array becomes the excluded prefix and the result is 3. Neither case reads a sentinel element.

## Lesson 17. Cost models, divide and conquer, and streaming computation

### Counting work before measuring time

A worst-case comparison count $T(n)$ describes an algorithm on inputs of size $n$. An upper bound for that algorithm, a lower bound for all algorithms in a particular comparison model and a measured response time in milliseconds are different claims. Comparing two fixed-width readings is often treated as constant cost. Comparing arbitrarily long records, reading blocks from storage or transmitting them over a slow link can dominate the arithmetic.

To merge two sorted, nonempty lists of total size $n$, compare their first unconsumed values until one list empties, then copy the rest. Each comparison places one value permanently. At most $n-1$ comparisons are needed; alternating values can attain that bound for equally sized lists. For balanced mergesort on powers of two, the exact worst-case count satisfies $T(1)=0$ and $T(n)=2T(n/2)+n-1$. At depth $j$ the total merge contribution is $n-2^j$. Summing depths $0$ through $\log_2 n-1$ gives

$$
T(n)=n\log_2 n-(n-1).
$$

Sorting eight items therefore costs at most 17 comparisons in this model. A separate lower bound applies to **any comparison sort on distinct keys**: the decision tree must have at least $n!$ leaves, one for each possible ordering. A binary tree of worst-case depth $d$ has at most $2^d$ leaves, so $d\ge\lceil\log_2(n!)\rceil$. For eight distinct items this lower bound is 16. It does not assert that every comparison sort attains 16, nor account for memory or moves. A small fixed alphabet can be processed using counts under a different model.

The radix-two FFT in Lesson 24 uses the same divide-and-conquer shape with different algebra. A computation splits a sampled waveform into even and odd indices, rather than splitting a list into sorted halves. It has $N/2$ butterflies per stage, not $n-2^j$ merge comparisons at depth $j$. Reusing a recurrence pattern requires specifying what work is counted at an internal node.

### Streaming sums with a bounded buffer

A sensor produces readings $x_0,x_1,\ldots$. To report a sum over the most recent $W$ samples, recomputing each window costs $W-1$ additions per output. If the previous sum and oldest reading are available, a single update is

$$
S_t=S_{t-1}-x_{t-W}+x_t,\qquad t\ge W.
$$

Before the first full window, accumulate the readings so far. Immediately after processing $t$, the buffer contains exactly the last $\min(W,t+1)$ readings in temporal order, and, in exact arithmetic, its sum equals the stored accumulator. With binary64 input $(10^{16},1,1,1)$ and width two, the running update can report 1 for the last two windows, whose exact sum is 2. Lesson 18 explains where the missing unit went. Dropping the oldest when full and appending the new item preserves the invariant. For input $(2,5,-1,4,0,3)$ and $W=3$, the four results are 6, 8, 3 and 7. A queue of $W$ items bounds memory independently of the stream duration. The computation uses $O(1)$ arithmetic updates per item and $O(W)$ storage. If the complete input is already available in random-access memory, individual outgoing values can instead be looked up by index.

There are engineering consequences even for this elementary recurrence. With $W=256$ at 1,024 samples/s, a full initial window occupies a quarter of a second of samples on the usual block-duration convention. The first output becomes possible upon receipt of sample 255. A constant-time update cannot eliminate this initial data requirement. A moving median requires different data structures, since its previous scalar value and the entering and leaving readings do not in general determine the new median.

### Exercises with solutions

1. **Computational budget.** For $n=1024$ distinct readings, evaluate the balanced mergesort comparison formula. **Solution.** $1024(10)-1024+1=9217$. This is a worst-case count. An implementation with a faster clock but slow data movement can still take longer than another with the same comparison count.
2. **Amortisation.** An array starts with capacity 1 and doubles whenever it fills. How many previously stored elements are copied by the time 16 items have been inserted? **Solution.** Copies occur on growth from capacities 1, 2, 4 and 8. The sum is 15. With the 16 writes for the inserted items the total is 31 writes, although a particular insertion can cost nine writes. An amortised bound on a sequence supplies no individual real-time deadline.
3. **Unsigned storage.** A stream of 12-bit unsigned readings feeds a 256-point window. How many unsigned accumulator bits are sufficient for the exact sum? **Solution.** The worst sum is $256(4095)=1,048,320<2^{20}$. Twenty bits suffice. If the code adds the next reading before subtracting the oldest, an intermediate sum of 257 maximal readings exceeds that bound. The update order in the displayed recurrence avoids the extra peak.

## Lesson 18. Floating-point error, conditioning and stable computation

### Representation sets a local resolution

Integers and real numbers in a proof have different representations on a processor. In binary64 with 53 significant binary bits, round-to-nearest and ties to even, adjacent representable numbers from $2^{53}$ upwards initially differ by 2. Thus the exact real value $2^{53}+1$ is halfway between $2^{53}$ and $2^{53}+2$. It rounds to $2^{53}$. Consequently the floating-point expression $(2^{53}+1)-2^{53}$ evaluates to zero. Reordering the additions as $(2^{53}-2^{53})+1$ yields one. Over finite precision even algebraically equivalent parenthesisations can produce different results.

For a normal-range operation rounded to nearest, a standard model is $\operatorname{fl}(a\circ b)=(a\circ b)(1+\delta)$ with $|\delta|\le u$, where $u=2^{-53}$ for binary64, subject to the usual range assumptions. This is a local rounding guarantee. Cancellation can expose much larger relative error inherited from earlier rounding. The conditioning of a mathematical problem describes how much the exact output changes when its input changes. Stability describes whether the particular numerical procedure introduces avoidable additional error.

For addition of two measured quantities, small independent relative perturbations bounded by $\epsilon$ produce an absolute change at most $\epsilon(|a|+|b|)$. If $a+b$ is nonzero, a corresponding relative condition factor is $(|a|+|b|)/|a+b|$. Nearly opposite numbers may therefore produce a physically uncertain difference even when the final subtraction itself is exactly representable. Using more digits can reduce rounding error, but cannot undo the measurement error already present in $a,b$.

### A stable one-pass variance

Suppose a large baseline is added to three readings, giving $(10^9+1,10^9+2,10^9+3)$. Their mean is $10^9+2$ and their sample variance is 1. An algebraic identity says the numerator of the sample variance equals $\sum x_i^2-(\sum x_i)^2/n$. Both terms in this example are of order $10^{18}$, and their true difference is 2. Evaluating each large term in binary64 before subtracting can obliterate the difference. The lab compares this implementation with an update based on centred differences.

Let $m_n$ be the running mean and $M_n=\sum_{i=1}^{n}(x_i-m_n)^2$. Given the next value $x$, set $\delta=x-m_n$ and $m_{n+1}=m_n+\delta/(n+1)$. Shifting the old terms from centre $m_n$ to $m_{n+1}$ adds $n(m_n-m_{n+1})^2$ because the old centred deviations sum to zero. Including the new term gives

$$
M_{n+1}=M_n+\delta(x-m_{n+1}).
$$

Start with $M_1=0$. For the three offset readings, the second mean ends at $10^9+1.5$ and $M_2=0.5$. The final addition to $M$ is $1.5(1)=1.5$, giving $M_3=2$ and sample variance $M_3/(3-1)=1$. This algorithm typically handles large baselines better because it updates on the scale of the variation. It still uses finite precision; the incoming samples must themselves retain the differences of interest.

A related example in machine learning is evaluating $\log(\sum_i e^{z_i})$ for large scores. Let $m=\max_i z_i$. Factoring out $e^m$ gives $m+\log(\sum_i e^{z_i-m})$. At least one exponential equals one and the others have non-positive exponents. For scores $(1000,999)$ the result is $1000+\log(1+e^{-1})\approx1000.31326$. Directly evaluating $e^{1000}$ overflows in ordinary binary64. The shifted formula evaluates the same mathematical expression at a better numerical scale.

### Exercises with solutions

1. **Sample versus population variance.** For the three offset readings, what is the empirical population variance? **Solution.** The squared-deviation sum is 2. Dividing by 3 gives $2/3$, whereas the usual unbiased sample variance divides by 2 and gives 1. This distinction is mathematical, independent of how each expression is evaluated.
2. **Error near zero.** A computed residual should vanish. Is a relative tolerance alone suitable? **Solution.** Relative error with denominator zero is undefined. A test such as $|r-\hat r|\le a+b\max(|r|,|\hat r|)$ uses an absolute tolerance $a$ in the physical units of the residual and a dimensionless relative tolerance $b$. Choose both using the calculation's scale and required accuracy.
3. **Overflow in a classifier.** Compute the softmax probability of the larger of scores 1000 and 999. **Solution.** After subtracting 1000 from both scores, $p=1/(1+e^{-1})\approx0.73106$. The subtraction leaves the probability unchanged because the common exponential factor cancels.

For related proof methods see Lehman, Leighton and Meyer, *Mathematics for Computer Science*, on induction and state machines. MIT's *Introduction to Algorithms* develops asymptotic analysis and data structures. [Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/) · [Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)
