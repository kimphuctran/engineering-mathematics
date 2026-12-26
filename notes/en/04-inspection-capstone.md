# Capstone. Which batches should get the last six minutes of inspection?

### The decision and the data

Near the end of a shift, four batches have passed through an automated screening station. A technician has six minutes before dispatch and one vial of reagent left. Any batch selected for inspection must be inspected in full. Batches B and D each require one vial, while A and C can be checked optically. Which batches should the technician inspect to achieve the greatest reduction in expected loss across the shipment?

All the data are hypothetical and were chosen for this exercise. Assume the batches are independent, so each screening result updates only the defect probability for its own batch. Under the model, confirmatory inspection detects any defect in an inspected batch and allows the technician to correct it before dispatch. Losses from missed defects are additive, in a common cost unit. The available time and reagent limit what the technician can do.

| Batch | Prior defect probability | Sensitivity | Specificity | Result | Loss if a defect is missed | Minutes |
|---|---:|---:|---:|---|---:|---:|
| A | 1/10 | 9/10 | 9/10 | Positive | 22 | 4 |
| B | 1/5 | 4/5 | 4/5 | Positive | 18 | 3 |
| C | 1/10 | 4/5 | 4/5 | Positive | 26 | 3 |
| D | 2/5 | 3/4 | 3/4 | Negative | 22 | 2 |

### From a screening result to the value of inspection

Let $p$ be the prior probability of a defect, $s$ the sensitivity and $c$ the specificity. Bayes' rule gives the probability of a defect after a positive result as $q_+=ps/[ps+(1-p)(1-c)]$. After a negative result, the numerator becomes $p(1-s)$ and the denominator becomes $p(1-s)+(1-p)c$. For batch D, for example, the probability of both a defect and a negative result is $(2/5)(1/4)=1/10$. The probability of a negative result is $1/10+(3/5)(3/4)=11/20$. Even after its negative result, batch D has a defect probability of $2/11$.

The posterior probabilities for A, B, C and D are $1/2,1/2,4/13,2/11$, respectively. Inspecting batch $i$ avoids loss $L_i$ if the batch is defective and avoids zero loss if it is sound. The expected values $v_i=q_iL_i$ are therefore 11, 9, 8 and 4. Dispatching all four batches immediately would give a total expected loss of 32.

### A decision over a finite set

Write $x_i=1$ if batch $i$ is inspected and $x_i=0$ if it is dispatched immediately. The objective is to maximise $11x_A+9x_B+8x_C+4x_D$. The reagent and time constraints are

$$
x_B+x_D\le 1,\qquad 4x_A+3x_B+3x_C+2x_D\le 6.
$$

Four binary variables give $2^4=16$ subsets. Every triple takes more than six minutes. Among the pairs, A with either B or C takes seven minutes, while B with D needs two vials. This leaves the following feasible choices and their values.

| Choice | None | A | B | C | D | A, D | B, C | C, D |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Expected loss avoided | 0 | 11 | 9 | 8 | 4 | 15 | 17 | 12 |

Inspecting B and C uses six minutes and one vial, leaving expected loss $32-17=15$. Choosing the batch with the highest individual value first would lead to A. Only D could then be added, for a combined value of 15. The opportunity cost of the four minutes spent on A becomes apparent when the technician considers the pair of inspections those minutes would rule out.

### Sensitivity exercise

At the end of the month, the estimated prior probability of a defect in C is revised from $1/10$ to $1/20$. Keep its positive screening result and all other data unchanged. Find the new plan and the prior probability at which the technician should switch plans.

*Solution.* Write $p$ for C's prior defect probability. After its positive screening result, $q_C=4p/(1+3p)$. Among plans containing C, adding B gives the highest value, $9+26q_C$. Among plans omitting C, A together with D gives 15. Choose B and C when $9+26q_C>15$, or equivalently when $p>3/43$. The two plans tie at $3/43$. At $p=1/20$, we have $q_C=4/23$, and the value of B and C is $9+104/23\approx13.52$. The technician should switch to A and D.

**Computational check.** The [practical code](../../labs/en/04_inspection_capstone.py) enumerates every subset and independently computes the optimal value by dynamic programming over time and the number of vials. Run `python3 labs/en/04_inspection_capstone.py` from the repository root to see the cases above, at and below the switching threshold.
