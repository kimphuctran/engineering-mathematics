# Engineering Mathematics

English · [Tiếng Việt](README.vi.md) · [Français](README.fr.md) · [Nederlands](README.nl.md)

**Kim Phuc Tran** · Probability and Statistics, Discrete Mathematics and Optimisation

[Read the lecture book (PDF)](pdf/Engineering_Mathematics_VI.pdf) · [Download the teaching slides (PowerPoint)](slides/Engineering_Mathematics_VI.pptx) · [Browse the Python labs](labs/)

The 2026 Vietnamese teaching edition includes 15 lessons, 30 exercises with worked solutions, 32 editable teaching slides and an integrated inspection-planning problem. The book moves from interpreting a sensor alarm to choosing which batches to inspect under a time limit. Students derive the results by hand and use the Python programs to test how their answers change with the assumptions.

## Course history

| Period | Contribution by Kim Phuc Tran |
|---|---|
| 2009 | First prepared the Engineering Mathematics lectures. |
| 2009–2012 | Taught the course. |
| 2026 | Edited and completed the present teaching edition. |

The Vietnamese foreword records the course history and includes further reading. [Read the foreword](notes/00-loi-noi-dau.md)

## Lectures and labs

| Lessons | Mathematical topics | Worked engineering application | Materials in Vietnamese |
|---|---|---|---|
| 1–5 | Conditional probability, distributions, dependence, sampling, confidence intervals, tests and regression | Interpret alarms and estimate measurement uncertainty | [Notes](notes/01-xac-suat-thong-ke.md) · [Python](labs/01_xac_suat_thong_ke.py) |
| 6–10 | Logic, partial orders, counting, induction, recurrences and graphs | Check acceptance rules, schedule dependent tasks and route a shipment | [Notes](notes/02-toan-roi-rac.md) · [Python](labs/02_toan_roi_rac.py) |
| 11–15 | Linear and integer programming, duality, gradient descent, constrained optimisation and dynamic programming | Allocate machine hours, calibrate equipment and select maintenance jobs | [Notes](notes/03-toi-uu-hoa.md) · [Python](labs/03_toi_uu_hoa.py) |
| Capstone | Bayesian updating and discrete resource allocation | Choose which of four batches to inspect in six minutes with one reagent vial | [Problem and solution](notes/04-bai-tap-tong-hop.md) · [Python](labs/04_bai_tap_tong_hop.py) |

## Run the labs

Run the following commands from the repository root with Python 3.8 or later. Each program uses the standard library and prints its worked examples. Numbers in the labs are teaching data.

```sh
python3 labs/01_xac_suat_thong_ke.py
python3 labs/02_toan_roi_rac.py
python3 labs/03_toi_uu_hoa.py
python3 labs/04_bai_tap_tong_hop.py
```

The slides pair each classroom problem with a worked answer. To teach from an editable copy, open the PowerPoint in the first link row. To rebuild it from source, install `python-pptx` and run `python3 slides/build_slides.py`. The [book build script](typesetting/build_book.py) lists the separate tools needed to typeset the Markdown notes.
