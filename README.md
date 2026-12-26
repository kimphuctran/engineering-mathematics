# Engineering Mathematics

English · [Tiếng Việt](README.vi.md) · [Français](README.fr.md) · [Nederlands](README.nl.md)

**Kim Phuc Tran** · Probability and Statistics, Discrete Mathematics and Optimisation

[Read the lecture book (PDF)](pdf/Engineering_Mathematics_EN.pdf) · [Download the teaching slides (PowerPoint)](slides/Engineering_Mathematics_EN.pptx) · [Browse the English Python labs](labs/en/)

The 2026 English edition includes 15 lessons, 30 exercises with worked solutions, 32 editable teaching slides and an integrated inspection-planning problem. The book moves from interpreting a sensor alarm to choosing which batches to inspect under a time limit. Students derive the results by hand and use the Python programs to test how their answers change with the assumptions.

## Course history

| Period | Contribution by Kim Phuc Tran |
|---|---|
| 2009 | First prepared the Engineering Mathematics lectures. |
| 2009–2012 | Taught the course. |
| 2026 | Edited and completed the present teaching edition. |

The foreword records the course history and includes further reading. [Read the foreword](notes/en/00-foreword.md)

## Lectures and labs

| Lessons | Mathematical topics | Worked engineering application | Materials in English |
|---|---|---|---|
| 1–5 | Conditional probability, distributions, dependence, sampling, confidence intervals, tests and regression | Interpret alarms and estimate measurement uncertainty | [Notes](notes/en/01-probability-and-statistics.md) · [Python](labs/en/01_probability_and_statistics.py) |
| 6–10 | Logic, partial orders, counting, induction, recurrences and graphs | Check acceptance rules, schedule dependent tasks and route a shipment | [Notes](notes/en/02-discrete-mathematics.md) · [Python](labs/en/02_discrete_mathematics.py) |
| 11–15 | Linear and integer programming, duality, gradient descent, constrained optimisation and dynamic programming | Allocate machine hours, calibrate equipment and select maintenance jobs | [Notes](notes/en/03-optimisation.md) · [Python](labs/en/03_optimisation.py) |
| Capstone | Bayesian updating and discrete resource allocation | Choose which of four batches to inspect in six minutes with one reagent vial | [Problem and solution](notes/en/04-inspection-capstone.md) · [Python](labs/en/04_inspection_capstone.py) |

## Run the labs

Run the following commands from the repository root with Python 3.8 or later. Each program uses the standard library and prints its worked examples. Numbers in the labs are teaching data.

```sh
python3 labs/en/01_probability_and_statistics.py
python3 labs/en/02_discrete_mathematics.py
python3 labs/en/03_optimisation.py
python3 labs/en/04_inspection_capstone.py
```

Each classroom problem is followed by a slide with a worked answer. To rebuild the English PowerPoint, install `python-pptx` and run `python3 slides/build_slides_en.py`. To rebuild the book, run `python3 typesetting/build_book.py --language en` with the dependencies listed in the [build script](typesetting/build_book.py).

[Browse the Vietnamese edition](README.vi.md)
