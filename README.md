# Engineering Mathematics

English · [Tiếng Việt](README.vi.md) · [Français](README.fr.md) · [Nederlands](README.nl.md)

**Kim Phuc Tran** · Probability and Statistics, Discrete Mathematics and Optimisation

[Read the English PDF (159 pages)](https://kimphuctran.github.io/engineering-mathematics/pdf/Engineering_Mathematics_EN.pdf?rev=8e1fc29628e0) · [Download the English PDF](https://github.com/kimphuctran/engineering-mathematics/raw/refs/heads/master/pdf/Engineering_Mathematics_EN.pdf) · [Read the English chapters online](https://kimphuctran.github.io/engineering-mathematics/notes/en/)

[Read the Vietnamese PDF (148 pages)](https://kimphuctran.github.io/engineering-mathematics/pdf/Engineering_Mathematics_VI.pdf?rev=dbc14dad0e43) · [Download the Vietnamese PDF](https://github.com/kimphuctran/engineering-mathematics/raw/refs/heads/master/pdf/Engineering_Mathematics_VI.pdf) · [Read the Vietnamese chapters online](https://kimphuctran.github.io/engineering-mathematics/notes/vi/)

[Download the teaching slides (93 slides, PowerPoint)](slides/Engineering_Mathematics_EN.pptx) · [View the slides (PDF)](slides/Engineering_Mathematics_EN.pdf) · [Browse the English Python labs](https://github.com/kimphuctran/engineering-mathematics/tree/master/labs/en)

[LaTeX source (English)](pdf/Engineering_Mathematics_EN_LaTeX.zip) · [LaTeX source (Tiếng Việt)](pdf/Engineering_Mathematics_VI_LaTeX.zip)

The parallel English and Vietnamese textbooks each have 39 numbered lessons, specialist chapters on graph models and learning algorithms, two industrial signal-processing studies, and two inspection-planning problems. The original course brings together probability and statistics, discrete mathematics and optimisation. The 2026 edition develops their applications in computer science, machine learning and digital signal processing.

To study vibration monitoring, work through sampling, filters, Fourier transforms and feature extraction in Lessons 22–26. The synthetic motor experiment compares a fixed 32 Hz feature with one that tracks twice the shaft frequency. For implementation and inference, use the computer science, matrix geometry and optimisation chapters alongside the signal practicals.

## Three alarms, twelve minutes. Which fabric should you inspect?

A mill has a short production break. Checking batch A takes 7 minutes for an expected gain of 7 units. B and C each take 6 minutes for a gain of 5.

[![In 12 minutes, inspecting A earns 7 expected units and leaves 5 minutes unused. Inspecting B and C takes all 12 minutes and earns 10 units.](teaching-figures/inspect-time.svg)](https://kimphuctran.github.io/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE/figures/?lang=en#inspect-time)

Compare A with B and C together. Then allow one extra minute and see which combinations become possible.

[View the figure](https://kimphuctran.github.io/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE/figures/?lang=en#inspect-time) · [Try the exercise](https://kimphuctran.github.io/engineering-mathematics/notes/en/#unit-17)

## From statistical process monitoring to HCLM

Kim Phuc Tran's research on measurement error in control charts and observable changes in learning systems anchors the 2026 revision. Start with repeated yarn measurements, derive a waiting-time distribution, and ask what a fixed predictor can actually observe. In the final weaving case, a rule that maximises expected benefit for the shift must also satisfy a finite-sample limit on missed faults in each operating regime. All case data are synthetic.

[What changes when a control chart signals?](notes/en/11-monitoring-and-feedback.md) · [The mathematics of Human-Centered Learning Mechanics](notes/en/12-hclm-mathematical-foundations.md) · [From a vibration trace to an auditable inspection decision](notes/en/13-hclm-decision-lab.md)

The [paired quartic network study](https://kimphuctran.github.io/engineering-mathematics/notes/en/#quartic-networks) gives a four-variable energy whose global minimum students can prove by hand. Tran developed this research direction in 2009–2018 and completed the [research manuscript](https://arxiv.org/abs/2612.26112v1) for its December 2026 release.

[Optimisation research from 2009 onwards](https://kimphuctran.github.io/engineering-mathematics/notes/en/#optimisation-history) connects published research on statistical design, industrial optimisation and constrained learning. [Publication data (CSV)](data/optimisation-publications.csv)

## Industrial SPM and Six Sigma

Use subgroup means and ranges to distinguish a shift from a change in spread, estimate capability, and reconcile first-pass yield with defect opportunities. This worked case draws on the author's collaborations with industrial partners. These questions led him to focus on SPC for nearly three years during his PhD in Nantes. He pursued quality control, predictive maintenance and industrial AI over the following two years at Grenoble and Vannes. These applications informed his contribution to founding a company and the technology portfolio he has developed with his partners. [Industrial process monitoring and Six Sigma](https://kimphuctran.github.io/engineering-mathematics/notes/en/#industrial-spm-six-sigma) · [Python](labs/en/20_spm_six_sigma.py) · [CSV](data/spm-thickness.csv)

## Courses taught in Vietnam

From 2009 to 2018, I taught the following courses at Phan Chau Trinh University (PCT) and Dong A University (UDA).

- [Engineering Mathematics](https://github.com/kimphuctran/engineering-mathematics)
- [Circuit Theory](https://github.com/kimphuctran/automatic-control-theory/tree/master/circuit-theory)
- [Automatic Control Theory](https://github.com/kimphuctran/automatic-control-theory)
- [Industrial Automatic Control Devices](https://github.com/kimphuctran/industrial-automatic-control-devices)
- [Digital Signal Processing and Telecommunications (including information theory)](https://github.com/kimphuctran/digital-signal-processing-telecommunications)

[Teaching record, §1.2.1 (PDF)](https://lilloa.univ-lille.fr/bitstream/handle/20.500.12210/74884/HDR_TRAN_Kim-Phuc.pdf#page=22)

## Course history

| Period | Contribution by Kim Phuc Tran |
|---|---|
| 2009 | First prepared the Engineering Mathematics lectures. |
| 2009–2012 | Taught the course. |
| 2014–2018 | Kim Phuc Tran edited the manuscript and brought the textbook to completion. |
| 2026 | Kim Phuc Tran polished the text, updated selected topics to reflect current practice and published the English and Vietnamese editions. |

The foreword records the course history and includes further reading. [Read the foreword](notes/en/00-foreword.md)

## Project history

My research on measurement error in 2016–2023 helped me connect probability and optimisation in the classroom. In the 2026 edition and its accompanying labs, I ask students to decide which fabric to inspect first when several alarms sound and time is short.

— Kim Phuc Tran

## Lectures and labs

| Lessons | Mathematical topics | Worked engineering application | Materials in English |
|---|---|---|---|
| 1–5 | Conditional probability, distributions, dependence, sampling, confidence intervals, tests and regression | Interpret alarms and estimate measurement uncertainty | [Notes](notes/en/01-probability-and-statistics.md) · [Python](labs/en/01_probability_and_statistics.py) |
| 6–10 | Logic, partial orders, counting, induction, recurrences and graphs | Check acceptance rules, schedule dependent tasks and route a shipment | [Notes](notes/en/02-discrete-mathematics.md) · [Python](labs/en/02_discrete_mathematics.py) |
| 11–15 | Linear and integer programming, duality, gradient descent, constrained optimisation and dynamic programming | Allocate machine hours, calibrate equipment and select maintenance jobs | [Notes](notes/en/03-optimisation.md) · [Python](labs/en/03_optimisation.py) |
| Graph models | Matching and vertex-cover certificates, maximum flow and minimum cut, graph Laplacian | Assign inspectors and infer scores on a similarity graph | [Notes](notes/en/05-discrete-structures.md) · [Python](labs/en/02_discrete_mathematics.py) |
| 16–18 | Specifications, invariants, divide and conquer, streaming and floating-point arithmetic | Prove a search routine and audit numerical sensor variance | [Notes](notes/en/07-mathematics-for-computer-science.md) · [Python](labs/en/07_computer_science.py) |
| 19–21 | Linear algebra, least squares, PCA, empirical risk and grouped evaluation | Identify sensor disagreement and evaluate predictions on new runs | [Notes](notes/en/09-linear-algebra-for-learning.md) · [Python](labs/en/09_linear_algebra_for_learning.py) |
| Optimisation for learning | Conditioning, ridge, cross-entropy, stochastic gradients and proximal steps | Fit, regularise and diagnose calibration and classification models | [Notes](notes/en/06-optimisation-for-learning.md) · [Python](labs/en/06_optimisation_for_learning.py) |
| 22–26 | Sampling and aliasing, FIR and IIR filters, DFT/FFT, spectral leakage and order tracking | Classify synthetic motor vibration under a change in shaft speed | [Notes](notes/en/08-digital-signal-processing.md) · [Python](labs/en/08_digital_signal_processing.py) |
| Industrial signal processing | Matched filtering, time-delay estimation, anti-aliasing and decimation | Locate a textile registration mark and select a filter before reducing a sampling rate | [Notes](notes/en/10-signal-applications.md) · [Python](labs/en/10_signal_applications.py) |
| 27–30 | [Linear and integer programming in the workshop](notes/en/14-linear-and-integer-programming.md) | Simplex pivots, dual certificates, prices, transport and branch-and-bound. | [Python](labs/en/14_planning_methods.py) |
| 31–33 | [Optimisation under uncertainty](notes/en/15-optimisation-under-uncertainty.md) | Weighted projection, SQP, robust budgets, two-stage recourse and tail risk. | [Python](labs/en/14_planning_methods.py) |
| 34–36 | [Mathematical foundations of machine learning](notes/en/16-mathematical-foundations-of-ml.md) | SVD and ridge, backpropagation through a two-layer classifier, gradient descent, calibration and decision costs. | [Python](labs/en/16_ml_foundations.py) |
| 37–39 | [Applied probability and statistics for a winding line](notes/en/17-applied-probability-and-statistics.md) | Sampling units, finite-lot inspection, paired estimation, randomisation tests and experimental design. | [Python](labs/en/17_applied_statistics.py) |
| Capstone | Bayesian updating and discrete resource allocation | Choose which of four batches to inspect in six minutes with one reagent vial | [Problem and solution](notes/en/04-inspection-capstone.md) · [Python](labs/en/04_inspection_capstone.py) |
| Monitoring and feedback | Measurement error, Markov run lengths, Lyapunov and stochastic dynamics | Distinguish sensor noise from yarn variability and compute the value of a second inspection | [What changes when a control chart signals?](notes/en/11-monitoring-and-feedback.md) |
| Mathematical foundations of HCLM | Information theory, readout geometry, feasible update directions, finite-sample risk | Find how much a representation can change at fixed predictions and which updates remain admissible | [The mathematics of Human-Centered Learning Mechanics](notes/en/12-hclm-mathematical-foundations.md) |
| Weaving inspection case | Fourier analysis, Bayesian updating, discrete optimisation and exact binomial bounds | Allocate a twelve-minute stop and test whether the policy can be used in both speed regimes | [From a vibration trace to an auditable inspection decision](notes/en/13-hclm-decision-lab.md) · [Python](labs/en/13_hclm_decision_lab.py) |

Follow the weights through a forward pass, a backward pass and one simultaneous update in [Lesson 35](https://kimphuctran.github.io/engineering-mathematics/notes/en/#lesson-35). Vary the learning rate in the [interactive gradient descent lab](https://kimphuctran.github.io/engineering-mathematics/labs/gradient-descent.html).

## Run the labs

Run the following commands from the repository root with Python 3.9 or later. The labs require only the Python standard library. Each program prints its worked examples. Numbers in the labs are teaching data.

```sh
python3 labs/en/01_probability_and_statistics.py
python3 labs/en/02_discrete_mathematics.py
python3 labs/en/03_optimisation.py
python3 labs/en/06_optimisation_for_learning.py
python3 labs/en/07_computer_science.py
python3 labs/en/09_linear_algebra_for_learning.py
python3 labs/en/08_digital_signal_processing.py
python3 labs/en/10_signal_applications.py
python3 labs/en/04_inspection_capstone.py
python3 labs/en/13_hclm_decision_lab.py
python3 labs/en/14_planning_methods.py
python3 labs/en/16_ml_foundations.py
python3 labs/en/17_applied_statistics.py
python3 labs/en/18_quartic_networks.py
```

The slide deck includes classroom questions, worked answers and teaching notes. The [figure generator](typesetting/build_figures.py) recreates the book illustrations with Matplotlib. To rebuild the English PowerPoint, install `python-pptx` and run `python3 slides/build_slides_en.py`. To rebuild the book, run `python3 typesetting/build_book.py --language en` with the dependencies listed in the [build script](typesetting/build_book.py).

[Browse the Vietnamese edition](README.vi.md) · [Browse the English chapters on GitHub](https://github.com/kimphuctran/engineering-mathematics/blob/master/notes/en/README.md)
