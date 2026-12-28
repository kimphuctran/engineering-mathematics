# Foreword

An inspection station flags a component. How likely is it that the component is faulty? The shift ends in six minutes. Which batches should the inspection team recheck before dispatch? The first question calls for probabilities and measurements. The second requires a choice among feasible actions. If the alarm itself was triggered by a vibration signal, a third question arises: what information about the machine actually survived sampling and filtering?

This course follows that chain from measurement to inference, computation and decision. It starts with probability and statistics, discrete mathematics and optimisation. It then develops the mathematics of algorithms and machine learning and applies those ideas to digital signals. The worked examples are small enough to reproduce by hand. The accompanying Python programs extend the calculations to larger sets of inputs and show what changes when an assumption fails.

The industrial application in the 2026 edition follows a coating roll from the first measurement to a release decision. Questions raised by my industrial partners led me to focus on SPC for nearly three years during my doctorate in Nantes. In the following two years I pursued quality control, predictive maintenance and industrial AI, first in Grenoble and then in Vannes. This experience also informed the technology portfolio I developed with my partners. [Industrial process monitoring and Six Sigma](20-spm-six-sigma.md)

### Course history

| Period | Teaching and authorship |
|---|---|
| 2009 | Kim Phuc Tran first prepared the *Engineering Mathematics* lectures. |
| 2009–2012 | Kim Phuc Tran taught the course. |
| 2014–2018 | Kim Phuc Tran edited the manuscript and brought the textbook to completion. |
| 2026 | Kim Phuc Tran polished the text, updated selected topics to reflect current practice and published the English and Vietnamese editions. |

### How to study the book

The English and Vietnamese texts share 39 numbered lessons and the same worked cases. The examples on checking a neural-network update and designing a batch experiment, together with the connections to HCLM, illustrate the topics refreshed for the 2026 public edition.

The prerequisites are school algebra, elementary differentiation and familiarity with functions. Matrix, graph and Fourier notation are introduced where used. Before running a program, write the quantity to be computed, its units, the underlying assumptions and a range of plausible answers. For a probability, identify which event was observed. For an algorithm, state what remains true after an iteration. For an optimum, find a certificate or a bound. For a sampled signal, write down the sampling rate and record length before interpreting a spectral peak.

| Learning path | Start with | Then use the mathematics to |
|---|---|---|
| Inference and decision | Lessons 1–5, 11–12 and 15 | Combine inspection evidence with time and reagent constraints in the closing case. |
| Discrete structures and computing | Lessons 6–10 and 16–18, plus the graph chapter | Certify an allocation, prove a search routine and account for time, memory and rounding. |
| Machine learning | Lessons 3–5, 13–14 and 19–21, plus the chapter on optimisation for learning | Diagnose unstable regression, derive a gradient and evaluate performance on genuinely new runs. |
| Digital signal processing | Lessons 17–20 and 22–26, plus the signal applications | Design a sampling scheme, explain filtering delay, detect spectral leakage and track a rotating machine across speeds. |
| Workshop planning under uncertainty | Lessons 11–15 and 27–33 | Pivot a simplex basis, price one more machine-hour, then compare integer, robust and two-stage plans. |
| Mathematical foundations of learning | Lessons 19–21 and 34–36 | Choose a spectral filter, backpropagate through a two-layer classifier, check the gradient and take a descent step. |
| Applied probability and statistics | Lessons 1–5 and 37–39 | Distinguish repeated measurements from independent batches, compute a paired interval and test a change using the actual randomisation. |

In each path, first solve a worked problem with its solution covered. Then change one quantity with physical meaning, such as a prior defect probability, a machine-hour budget or a shaft speed. Predict the direction of change before calculating. Finally, compare two methods on the same input. A primal and a dual value, a direct and a fast transform, or a hand calculation and an exact program make a stronger check than two displays of the same output.

For a quick experiment, vary the learning rate in the [interactive gradient descent lab](https://kimphuctran.github.io/engineering-mathematics/labs/gradient-descent.html). Predict whether the error will change sign before displaying the next iterate. In Lesson 35 the same update is applied to an entire network after the backward pass.

### From chart design to controlled learning

Two of my research problems began with a measurement whose meaning was easy to overstate. In work on process monitoring, a larger coefficient of variation could indicate a more variable production process or a less repeatable measuring instrument. In Human-Centered Learning Mechanics (HCLM), a smaller covariance determinant can occur while every predicted score stays the same. In the first problem we can take two readings of the same specimen to separate two sources of variance. In the second we can hold the readout fixed and calculate which directions it cannot see. These are different models, but the habit of asking for a discriminating observation is the same. [Measurement-error study](https://doi.org/10.1007/s00170-019-03987-6) · [HCLM preprint, version 4](https://arxiv.org/abs/2605.22940v4)

The three chapters on monitoring and HCLM were written for the 2026 edition. They revisit ideas from the original course in the order an engineer might need them. Each tradition below answers a different question.

| Mathematical tradition | A question to solve |
|---|---|
| Probability, statistical inference and statistical process monitoring | How does sensor noise enter the measured variability? What is the distribution of the first signal? |
| Feedback control, Lyapunov analysis and stochastic dynamics | What quantity decays, what remains under persistent noise, and does the implemented step preserve the bound? |
| Variational analysis and optimal transport | How can a probability density evolve under drift and diffusion? Which equilibrium variance can be derived a second way? |
| Information theory and matrix geometry | How much feature variation can disappear while every declared prediction remains fixed? |
| Constrained optimisation and statistical learning | Do task progress, compression and protected-risk limits allow a common update? What fresh evidence justifies using it? |
| Statistical decision theory and discrete optimisation | How does a posterior probability become the value of an inspection when several jobs compete for the same twelve minutes? |

On a first reading, work the [yarn measurement example](11-monitoring-and-feedback.md), then the [two-coordinate representation](12-hclm-mathematical-foundations.md), then the [weaving inspection problem](13-hclm-decision-lab.md). For each, change one assumption that the proof uses. Correlate the repeated measurements, rotate the readout, or reduce the evidence available in one operating regime. Identify the first conclusion that no longer follows.

The [quartic network study](18-quartic-networks.md) revisits my work on nonconvex optimisation. I developed this research direction in 2009–2018 and completed the manuscript for its public arXiv release in December 2026. A two-site calculation shows how to certify a global minimum and why a full Newton step may increase the energy.

### Further reading

- *Introductory Statistics 2e* (OpenStax) offers additional exercises on random variables, confidence intervals, hypothesis tests and regression. [Book](https://openstax.org/details/books/introductory-statistics-2e)
- *Mathematics for Computer Science*, MIT OpenCourseWare, 6.042J, Spring 2015. The material on proofs, partial orders, counting and graphs extends the discrete and algorithmic lessons. [Course materials](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/)
- Stephen Boyd and Lieven Vandenberghe, *Convex Optimization*, Cambridge University Press. Chapters 4 and 5 develop convex optimisation problems and duality in greater depth. [Authors’ book page](https://web.stanford.edu/~boyd/cvxbook/)
- Marc Peter Deisenroth, A. Aldo Faisal and Cheng Soon Ong, *Mathematics for Machine Learning*. The matrix and learning chapters complement the treatments of least squares and principal components. [Authors’ book page](https://mml-book.github.io/)
- MIT OpenCourseWare, *Signals and Systems*, 6.003. Use the Fourier and sampling lectures alongside the vibration and sensor acquisition examples. [Course materials](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/)
