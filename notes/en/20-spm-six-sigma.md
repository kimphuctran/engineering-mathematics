# Industrial process monitoring and Six Sigma on a coating line

Five fresh pieces of coated web can each meet the customer's thickness specification while providing strong evidence that the line has moved. What should the technician do with those five pieces, the roll produced since the previous check and the machine setting? These are three different decisions. Statistical process monitoring (SPM) supplies a time-ordered account of what changed. Statistical process control (SPC) couples that evidence to a reaction plan. Six Sigma supplies a project method for investigating a cause, testing an improvement and sustaining the gain.

### Why I chose SPC at Nantes

Those industrial questions led me to devote nearly three years of my doctoral work at the Université de Nantes to statistical process control (SPC). In my thesis, *Surveillance de procédés de type mélange*, defended on 29 September 2016, I studied how to monitor the ratio of two quality measurements and the composition of a mixture. A recipe can keep its total mass while the proportions of its ingredients drift. A chart that records only the total will miss that change.

Over the following two years I pursued three related interests: quality control, predictive maintenance and industrial AI. At GIPSA-lab in Grenoble I worked on detecting and identifying wind-turbine faults from spectra. At Université Bretagne Sud in Vannes I worked on machine learning and computer vision for smart manufacturing with industrial partners. Across these projects the engineering question changed from “Has the process moved?” to “Does the available evidence justify an inspection, a maintenance intervention or a change to the model?” [Doctoral thesis, Nantes](https://archive.bu.univ-nantes.fr/pollux/fichiers/download/f99d4bb6-59a8-4858-bf0b-19cd1a2001a4) · [Research record, §§1.1.2–1.1.3](https://lilloa.univ-lille.fr/bitstream/handle/20.500.12210/74884/HDR_TRAN_Kim-Phuc.pdf#page=21)

Working with industrial partners brought me back to decisions like these: when should we hold a roll, release a lot or change an inspection rule? These applications of SPM and Six Sigma helped shape my contribution to founding a company and the technology portfolio I have developed with my partners. The coating and camera data below are teaching examples.

### Define the measurement and the decision

Consider a synthetic coating line with a nominal dry thickness of $100$ micrometres. Product engineering specifies $96$ to $105$ micrometres for an individual piece. At a fixed sampling interval a technician takes five successive pieces from the same lane, after drying, under one recipe. The pieces should be close enough in time to share operating conditions, yet far enough apart for their thickness errors to be approximately independent. The team records the roll, lane, time, speed, recipe, gauge and calibration status. Five readings at the same spot would estimate gauge repeatability. Five pieces taken from five lanes would also reflect cross-web differences. Neither sampling scheme answers the same question as this one.

Write a measured thickness as $Y=X+b+e$, with true thickness $X$, gauge bias $b$ and random error $e$. A bias that is constant during one short run shifts its centre. With independent, zero-mean measurement error, $\operatorname{Var}(Y)=\operatorname{Var}(X)+\operatorname{Var}(e)$. A drifting gauge can therefore trigger a mean signal, and poor repeatability inflates the apparent within-process variation. Before changing the machine, measure a check standard and compare repeated blinded measurements of representative pieces across operators. A point measurement also leaves some of the roll unsampled. [NIST guidance on gauge repeatability and reproducibility](https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm)

### Phase I. Build a reference from short subgroups

For subgroup $i$, calculate its mean $\bar x_i$ and its range $R_i=\max_j x_{ij}-\min_j x_{ij}$. Subgroup 1 contains $100,97,100,98,99$ micrometres. Its mean is $98.8$ and its range is $3$. The complete teaching dataset has $m=20$ historical subgroups of $n=5$ pieces. Its two summaries are

$$
\bar{\bar x}=\frac{1}{20}\sum_{i=1}^{20}\bar x_i=99.95,\qquad
\bar R=\frac{1}{20}\sum_{i=1}^{20}R_i=2.8.
$$

Under independent normal within-subgroup errors with a common scale, $\mathbb E[R_i]=d_2\sigma$ and the standard deviation of a subgroup mean is $\sigma/\sqrt{5}$. Hence $\hat\sigma_w=\bar R/d_2$ estimates within-subgroup spread and $3\hat\sigma_w/\sqrt{5}$ is the approximate half-width of the mean chart. For five pieces use $d_2=2.326$, $A_2=0.577$, $D_3=0$ and $D_4=2.115$. The constants are rounded.

The range limits are $D_3\bar R$ and $D_4\bar R$. The mean limits are $\bar{\bar x}\pm A_2\bar R$. All four limits and both centre lines are expressed in micrometres.

| Chart | Lower limit | Centre | Upper limit |
| --- | ---: | ---: | ---: |
| Range | 0 | 2.8 | 5.922 |
| Mean | 98.3344 | 99.95 | 101.5656 |

Examine the range chart before interpreting the mean limits, because those limits rely on a stable scale. Follow the subgroups in time, looking for changes in material, maintenance and operating conditions. With the single-point rule used here, no baseline group falls outside its limits. Twenty deliberately constructed subgroups illustrate the arithmetic. In a plant, evidence across shifts and rolls and a check for serial dependence would be necessary before adopting a reference. Investigate an unusual subgroup and document any assignable cause before deciding whether it belongs in the reference. [NIST construction and constants for mean and range charts](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc321.htm)

### Phase II. Freeze the limits and read both charts

Treat the three future subgroups as independent scenarios, each scored against the same Phase I limits. Keep the unrounded limits between calculation steps. A signal in this exercise is a point strictly outside the corresponding interval.

| Subgroup | Five thicknesses (micrometres) | Mean | Range | Chart signal |
| --- | --- | ---: | ---: | --- |
| A | 99, 100, 101, 100, 100 | 100.0 | 2 | Neither |
| B | 102, 103, 103, 102, 104 | 102.8 | 2 | Mean only |
| C | 96, 104, 100, 101, 99 | 100.0 | 8 | Range only |

In scenario B the mean rises above 101.5656 even though all five pieces meet the individual specification. Record the time, check the gauge and review the coating setting, speed and material change log. In scenario C, averaging nearly cancels the low and high readings. Inspect the individual pieces, the gauge and possible variation in the delivery of the coating. Contain material according to the agreed control plan while an authorised person reviews release. A crossing identifies when to investigate. The measurements alone cannot identify the physical cause or determine the status of an entire roll.

There is a price to repeatedly checking a process. For one mean chart with a known baseline, independent Gaussian subgroup means and exact three-standard-deviation limits, the chance of crossing at one check is about $0.0027$. Across 100 independent checks, the chance of at least one crossing rises to $1-(1-0.0027)^{100}\approx0.237$. These are reference-model calculations. Monitoring two charts, estimating limits from finite data or adding run rules changes the alarm frequency. A practical specification should state which rule generated the alert and what an investigation costs.

![Baseline groups 1–20 and three future subgroups. B crosses the upper mean limit. C crosses the upper range limit. Dashed lines are the frozen control limits, and the dotted line is the centre.](figures/spm-six-sigma.png)

### Capability. Compare process spread with the customer's tolerance

With $L=96$, $U=105$ and $\hat\sigma_w=2.8/2.326=1.2038$ micrometres, the within-subgroup estimates for Phase I are

$$
\widehat C_p=\frac{U-L}{6\hat\sigma_w}=1.2461,\qquad
\widehat C_{pk}=\min\!\left\{\frac{U-\bar{\bar x}}{3\hat\sigma_w},\frac{\bar{\bar x}-L}{3\hat\sigma_w}\right\}=1.0938.
$$

$C_p$ uses only the available width. $C_{pk}$ also uses the distance to the nearer specification, here the lower limit. The midpoint of the specifications is $100.5$ micrometres, while the nominal target is $100$. Alignment with a physical target and centring within an asymmetric specification can be different engineering objectives. An overall-performance index such as $P_{pk}$ uses the overall sample standard deviation and can change when shifts or roll-to-roll differences are present. A prediction of the fraction outside specification additionally requires a representative stable process, suitable measurement and a credible distributional model. Check the tails and uncertainty before quoting expected defect rates. [NIST discussion of process capability](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm)

### Six Sigma. Count the right event

In a **separate synthetic audit**, 1,000 pieces each undergo two prescribed checks, one for thickness and one for a surface defect. Each check can contribute at most one defect. Sixteen pieces fail first pass and 18 defects are observed before rework. First-pass yield (FPY) is the proportion of units that pass both checks on their first attempt. Defects per million opportunities (DPMO) divides the defect count by the total number of completed opportunities.

$$
\mathrm{FPY}=\frac{1000-16}{1000}=98.4\%,\qquad
\mathrm{DPMO}=10^6\frac{18}{1000\times 2}=9000.
$$

Two pieces must have failed both checks, since $18-16=2$. Reporting $16{,}000$ nonconforming pieces per million units answers a different question from reporting $9{,}000$ defects per million opportunities. Keep the opportunity definitions fixed when comparing weeks. A new inspection camera can change the number detected even when the underlying process is unchanged.

A centred normal characteristic with limits at $\mu\pm6\sigma$ has $2\Phi(-6)\times10^6\approx0.00197$ expected exceedances per million observations. If a convention allows the mean to move $1.5\sigma$ while holding those limits fixed, the distances become $4.5\sigma$ and $7.5\sigma$. The resulting rate is $10^6[\Phi(-4.5)+\Phi(-7.5)]\approx3.4$. Here $\Phi$ is the standard normal distribution function. The shift is a modelling convention. Neither the chart estimates nor the audit establish such a shift for this line.

### Turn a signal into a controlled improvement

**Define.** Agree on the affected roll, the thickness requirement and the cost of rework. **Measure.** Freeze the sampling plan and check the gauge using the same materials and operators as on the line. **Analyse.** Align time stamps for the alarms, recipe changes, pump speed and gauge checks. Use these associations to select causes to test. **Improve.** Compare two settings in random order within comparable rolls, allowing time for the machine to settle. Summarise the change by roll and use independent rolls for replication. **Control.** Set an owner, a reaction plan and criteria for reopening or ending containment. Document the evidence for a new baseline after a verified process change. [ASQ description of DMAIC](https://asq.org/quality-resources/dmaic)

A monitoring tool can store the five raw measurements, baseline version, computed limits, reason for the alert, operator assessment and eventual disposition under one roll identifier. This makes it possible to review whether a rule detected useful changes and how often it caused unnecessary holds. For an industrial AI extension, a regression fitted to historical data could first predict thickness given the recipe and speed, then a chart could monitor the residual. Keep the gauge identifier and model version, check the residuals by recipe, and evaluate a revised system prospectively on other rolls. This connects the chapter to HCLM through the practical distinction between estimating a change and authorising action on that evidence.

### When a camera changes the reported defect rate

A line produces 10,000 pieces. Suppose an independent reference inspection would classify 1% as defective. A camera detects 90% of these pieces and flags 1% of the good pieces. It will flag an expected $100(0.90)+9900(0.01)=189$ pieces. After a lighting change, suppose the false-positive probability becomes 3%, with production quality and sensitivity unchanged. Expected flags rise to $100(0.90)+9900(0.03)=387$. A chart of the camera's flag rate could signal a real change in the *inspection system*. Counting those 387 flags as confirmed product defects would send the improvement team to the wrong process.

This example identifies three engineering contributions behind a monitoring system. The measurement record preserves the reference versus camera decision for the same piece, together with the lighting and model version. The monitoring rule distinguishes an alert about product thickness from one about the inspector's error rate. The release procedure records who reviewed the evidence and what happened to the lot. To estimate missed defects as well as false alarms, draw independent verification samples from both flagged and unflagged pieces. If the sampling rates differ, weight the two strata back to their production shares. These distinctions also matter when a learned inspection model replaces an earlier version. [Monitoring and measurement error](11-monitoring-and-feedback.md) · [HCLM decision laboratory](13-hclm-decision-lab.md)

### Exercises with solutions

1. **Sample design.** A new software release replaces five consecutive pieces with five rapid readings of one piece. Which terms in the measurement model can still vary? **Solution.** The true thickness is fixed for that piece. Repeatability can contribute, and a time-varying gauge or setup can add further variation. The estimated range no longer describes piece-to-piece process variation, so the former mean limits cannot be derived from this design.
2. **Off-centre process.** Assume the stable mean could be moved to $100.5$ with unchanged spread. Predict $C_{pk}$. **Solution.** Each specification is then $4.5$ micrometres from the mean. Thus $C_{pk}=4.5/(3\hat\sigma_w)=C_p=1.2461$. Product engineering would first have to agree that the shift away from the nominal target is acceptable.
3. **Changing denominators.** Suppose 200 of the 1,000 pieces missed the surface check. All underwent the thickness check. **Solution.** There were 1,800 completed check opportunities. If the same 18 defects were observed, the observed-check rate is $10^6(18/1800)=10{,}000$. First-pass yield for a fully checked unit cannot be reconstructed from these totals. Compare identical inspection scopes or report the missing coverage explicitly.

### Reproduce the case and challenge one assumption

From the repository root, run the standard case first. Then change only the customer specifications.

```sh
python labs/en/20_spm_six_sigma.py --language en
python labs/en/20_spm_six_sigma.py --language en --lsl 97 --usl 104
```

Before running the second command, circle the quantities that must stay fixed. The same 20 reference subgroups give the same mean and range limits. B still signals a change in location and C in spread. Narrowing the individual-piece specification, however, lowers the estimated capability and changes the count of pieces outside tolerance. For example, the 96-micrometre reading in C is now below the lower specification. At these limits, $C_p=7/(6\hat\sigma_w)$ and $C_{pk}=2.95/(3\hat\sigma_w)$. Does the independent inspection ledger change? Its definition and observations are fixed, so its reported FPY and DPMO are unchanged. Reclassifying historical production under a new specification would require its original individual measurements.

[Five measurements per subgroup (CSV)](../../data/spm-thickness.csv) · [Executable Python practical](../../labs/en/20_spm_six_sigma.py)
