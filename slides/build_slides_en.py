"""Rebuild the English PowerPoint with python-pptx. Run from any directory."""
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from english_extensions import CASES
from research_cases import ENGLISH, INDUSTRIAL_HISTORY, render_industrial_history
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


LESSONS = [
    dict(title="Bayes’ rule and defect alarms",
         intro="A sensor checks 10,000 parts. Its probability of raising an alarm depends on whether the part is defective.",
         rows=[["Incoming defect rate", "Sensitivity", "False alarm rate on good parts"], ["1%", "95%", "3%"]],
         question="Among the parts that trigger an alarm, what proportion are actually defective?",
         answer="About 24% of the rejected parts are defective",
         lines=["100 defective parts × 0.95 = 95 true alarms", "9,900 good parts × 0.03 = 297 false alarms", "P(defective ∣ alarm) = 95 / (95 + 297) ≈ 24.23%"],
         meaning="These are expected counts. The denominator for this conditional probability includes every part that triggers an alarm.",
         cue="Distinguish two questions: how many defective parts trigger an alarm, and how many alarms correspond to defective parts? Ask students to name the denominator first."),
    dict(title="Lot acceptance based on a defect count",
         intro="Inspect 10 independent parts, each with the same defect probability p. Accept the lot if the sample contains at most one defect.",
         rows=[["Process condition", "Defect probability p", "Acceptance criterion"], ["Usual", "0.02", "X ≤ 1"], ["Deteriorated", "0.20", "X ≤ 1"]],
         question="How often will the same acceptance rule accept a lot under each condition?",
         answer="Lot acceptance depends on the defect rate",
         lines=["X is binomial with n = 10 and defect probability p.", "P(X ≤ 1) = (1 − p)¹⁰ + 10p(1 − p)⁹", "p = 0.02 gives 98.38%.     p = 0.20 gives 37.58%."],
         meaning="Add the probabilities of zero and exactly one defect. Sampling without replacement from a finite lot may require the hypergeometric model.",
         cue="Ask students to count where a single defective part could occur among the ten observations. This accounts for the factor of ten."),
    dict(title="The standard error of a sample mean",
         intro="Individual packages have a mean mass of 500 g and a standard deviation of 4 g. Select 64 independent, identically distributed packages.",
         rows=[["Sample size", "Process mean", "Threshold for the sample mean"], ["64", "500 g", "501 g"]],
         question="Using a normal approximation, what is the probability that the sample mean exceeds 501 g?",
         answer="501 g is two standard errors above the mean",
         lines=["SE = σ / √n = 4 / 8 = 0.5 g", "z = (501 − 500) / 0.5 = 2", "P(sample mean > 501 g) ≈ 1 − Φ(2) ≈ 2.28%"],
         meaning="The central limit theorem supports the approximation under suitable conditions. Dependence between packages can change the standard error.",
         cue="Ask students to predict the effect of positive correlation between successive packages before expanding the variance of their sum."),
    dict(title="A confidence interval for the mean diameter",
         intro="Measure five independent diameters from a normal process with unknown standard deviation. Measurements are in millimetres.",
         rows=[["Part 1", "Part 2", "Part 3", "Part 4", "Part 5"], ["50.1", "49.9", "50.0", "50.2", "49.8"]],
         question="Use the Student t critical value of 2.7764 with 4 degrees of freedom to construct a 95% confidence interval.",
         answer="A Student t interval for the mean diameter",
         lines=["Sample mean = 50.000 mm", "s = √(0.10 / 4) = 0.1581 mm", "50 ± 2.7764 × 0.1581 / √5 ≈ [49.804, 50.196] mm"],
         meaning="Under the stated assumptions, about 95% of the intervals constructed by repeating this sampling procedure would contain the process mean.",
         cue="Ask students to distinguish this interval for the mean from a tolerance imposed on each individual part."),
    dict(title="A defect-rate test and a calibration line",
         intro="The inspection station tests 20 independent parts with a common defect probability. A separate calibration experiment measures displacement against voltage.",
         rows=[["Data", "Observations"], ["Defect count", "4 defective parts out of 20"], ["Voltage x (V)", "1, 2, 3, 4, 5"], ["Displacement y (µm)", "4, 5, 7, 8, 11"]],
         question="At the 5% significance level, is there evidence that the defect rate exceeds 5%? What displacement does the fitted line predict at 4 V?",
         answer="The defect test and the fitted line",
         lines=["At p = 0.05, P(at least 4 defects) = 0.015902.", "Since 0.015902 < 0.05, reject H₀: p ≤ 0.05.", "Least squares gives ŷ = 1.9 + 1.7x."],
         meaning="At 4 V the prediction is 8.7 µm. The measured value is 8 µm, so the residual is −0.7 µm.",
         cue="Calculate the slope from Sxy = 17 and Sxx = 10. For the hypothesis test, explain why the tail probability is evaluated at the boundary of the null hypothesis."),
    dict(title="Propositions and a record acceptance rule",
         intro="An inspection desk accepts a record when a request exists, the ID is valid and at least one reference source is available.",
         rows=[["Symbol", "Meaning"], ["R and I", "A request exists and its record ID is valid"], ["D or V", "An online catalogue or a valid local copy is available"]],
         question="Write the acceptance condition. How many of the 16 states of the four Boolean variables satisfy it?",
         answer="Three input states satisfy the acceptance rule",
         lines=["A ⇔ R ∧ I ∧ (D ∨ V)", "Both R and I must be 1.", "(D,V) can be (0,1), (1,0) or (1,1)."],
         meaning="The alternative rule (R ∧ I ∧ D) ∨ V incorrectly accepts (0,1,0,1). One counterexample disproves equivalence.",
         cue="Invite students to propose a state that the alternative rule accepts and the intended specification rejects."),
    dict(title="Precedence constraints and the critical path",
         intro="A commissioning task can start when all its predecessors have finished. Each task has sufficient personnel and equipment.",
         rows=[["Task", "A", "B", "C", "D", "E", "F"], ["Duration (hours)", "2", "5", "3", "4", "2", "1"], ["Predecessors", "—", "A", "A", "B, C", "C", "D, E"]],
         question="Starting at hour 0, what is the earliest finish time of F? Which chain determines that time?",
         answer="The A, B, D, F chain determines the 12-hour finish",
         lines=["A finishes at hour 2. B and C finish at hours 7 and 5.", "D finishes at max(7, 5) + 4 = 11. E finishes at hour 7.", "F finishes at max(11, 7) + 1 = 12."],
         meaning="Every schedule must execute A, B, D and F in sequence for 2 + 5 + 4 + 1 = 12 hours. The earliest-start schedule attains this bound.",
         cue="Ask why extending C by two hours leaves the start time of D unchanged."),
    dict(title="Counting records with overlapping quality flags",
         intro="There are 120 distinct inspection records. A, B and C are quality flags. Each pairwise intersection includes records carrying all three flags.",
         rows=[["Flag set", "A", "B", "C", "AB", "AC", "BC", "ABC"], ["Records", "26", "18", "14", "8", "5", "4", "2"]],
         question="How many distinct records need review? How many carry exactly two flags?",
         answer="43 records need review, 11 carry two flags",
         lines=["Total flag assignments = 26 + 18 + 14 = 58.", "Distinct flagged records = 58 − 8 − 5 − 4 + 2 = 43.", "Exactly two flags: (8 − 2) + (5 − 2) + (4 − 2) = 11."],
         meaning="A record carrying all three flags was counted three times in the first sum and subtracted three times in the intersections. Add it back once.",
         cue="Follow one record bearing all three flags and ask for its coefficient after each part of the calculation."),
    dict(title="A recurrence for a measurement schedule",
         intro="A time slot records 1 for a measurement and 0 for rest. At least one rest slot must separate two measurements. The first slot may contain a measurement.",
         rows=[["Number of slots", "Valid schedules", "Count"], ["0", "Empty schedule", "1"], ["1", "0 or 1", "2"]],
         question="Without listing all 32 binary strings, count the valid schedules for five slots.",
         answer="Five slots admit 13 valid schedules",
         lines=["Ends in 0: remove it to get a schedule of length n − 1.", "Ends in 1: remove the final 01 to get length n − 2 (n ≥ 2).", "aₙ = aₙ₋₁ + aₙ₋₂. From a₀ to a₅: 1, 2, 3, 5, 8, 13."],
         meaning="The two cases are disjoint. Restoring the suffix 0 or 01 reverses each deletion and establishes the required bijections.",
         cue="Ask what changes when the device repeats the schedule cyclically and its final slot is adjacent to its first."),
    dict(title="Shortest paths in a transport network",
         intro="Directed arcs carry non-negative travel times in minutes. Find the shortest route from store S to test bench T.",
         rows=[["From", "Destinations and travel times in minutes"], ["S, B", "S: A(4), B(2)       B: A(1), C(5), D(8)"], ["A, C", "A: C(2), D(7)       C: D(1), T(6)"], ["D", "T(3)"]],
         question="While scanning the outgoing arcs of C, Dijkstra’s algorithm first labels T with 11. Can it stop at this point?",
         answer="Settle T at 9 minutes after scanning D",
         lines=["Settling order: S(0), B(2), A(3), C(5), D(6), T(9).", "An optimal route visits S, B, A, C, D and T, in order.", "Total time = 2 + 1 + 2 + 1 + 3 = 9 minutes."],
         meaning="T first receives a tentative label of 11. Scanning the arc from D to T reduces the label to 9. Settling T certifies the optimum.",
         cue="Ask students to distinguish assigning a tentative label from settling the unsettled vertex with the smallest label."),
    dict(title="Allocate machine time with a linear programme",
         intro="A workshop has 10 machine-hours and 8 inspection-hours. It can process fractional tonnes of materials A and B and sell all its output.",
         rows=[["Per tonne", "Material A", "Material B"], ["Machine-hours", "2", "1"], ["Inspection-hours", "1", "2"], ["Contribution margin (million VND)", "5", "4"]],
         question="Write the two resource constraints and find the production quantities that maximise contribution margin.",
         answer="Process 4 tonnes of A and 2 tonnes of B",
         lines=["Maximise 5x + 4y with 2x + y ≤ 10, x + 2y ≤ 8, x,y ≥ 0.", "Vertices: (0,0), (5,0), (4,2) and (0,4).", "Their margins are 0, 25, 28 and 16 million VND, respectively."],
         meaning="At (4,2) both resource constraints are tight. A linear objective attains its maximum at a vertex of this bounded feasible polygon.",
         cue="Ask students to draw the objective contours through (5,0) and (4,2) and compare their values."),
    dict(title="Duality and the shadow price of capacity",
         intro="Keep the workshop’s original requirements. Let u and v price a machine-hour and an inspection-hour, respectively, in millions of VND.",
         rows=[["Resource", "Machine time", "Inspection time"], ["Capacity", "10 hours", "8 hours"], ["Proposed price", "u = 2", "v = 1"]],
         question="How can the proposed prices certify that 28 million VND is optimal without checking all the vertices again?",
         answer="Resource prices certify the optimal margin",
         lines=["For A: 2u + v = 5. For B: u + 2v = 4.", "5x + 4y = 2(2x + y) + (x + 2y) ≤ 2 × 10 + 8 = 28.", "The plan (4,2) attains the upper bound of 28 million VND."],
         meaning="Starting at 10 machine-hours, one extra hour adds 2 million VND. With inspection fixed at 8 hours, these prices apply from 4 to 16 machine-hours.",
         cue="Ask for a feasible plan worth 30 million VND when machine time rises from ten hours to eleven."),
    dict(title="Gradient descent for two calibration channels",
         intro="The normalised errors are a − 3 and b + 1. Squared error in the second channel carries four times the weight of the first.",
         rows=[["Loss function", "Initial point", "Step size α"], ["f = [(a − 3)² + 4(b + 1)²] / 2", "(0,0)", "1/4"]],
         question="After one step in the negative gradient direction, what are the calibration coefficients and the loss?",
         answer="The second channel reaches its target in one step",
         lines=["∇f = (a − 3, 4(b + 1)). At (0,0), ∇f = (−3, 4).", "(0,0) − (1/4)(−3,4) = (0.75, −1).", "The loss falls from 6.5 to 2.53125."],
         meaning="Each step multiplies the first channel’s error by 3/4. The corresponding factor for the second channel is 1 − 4α = 0.",
         cue="Write the update for each coordinate. If the step size changes to 1/2, what happens to coordinate b?"),
    dict(title="Allocate flow under a total capacity limit",
         intro="Two branches have target flows of 4 and 2 normalised units. The pump capacity is D = 4 and the flows x and y must be non-negative.",
         rows=[["Loss to minimise", "Capacity constraint"], ["J = [(x − 4)² + (y − 2)²] / 2", "x + y ≤ 4"]],
         question="Use the Karush–Kuhn–Tucker conditions to find the optimal flows and the shadow price of capacity.",
         answer="Each branch gives up one unit of flow",
         lines=["With x,y > 0, stationarity gives x = 4 − λ, y = 2 − λ.", "Capacity is fully used: 6 − 2λ = 4, hence λ = 1.", "The allocation (3,1) has J = 1 and satisfies all KKT conditions."],
         meaning="For 2 ≤ D ≤ 6 the minimum loss is (6 − D)² / 4. Its slope at D = 4 is −1, so at this capacity an increase initially reduces loss at unit rate.",
         cue="Ask students to check feasibility, the multiplier signs and complementary slackness at the proposed allocation."),
    dict(title="Choose maintenance projects under a budget",
         intro="The budget is 7 units. Each project must be accepted or rejected in full. Costs and benefits add across the selected projects.",
         rows=[["Project", "A", "B", "C", "D"], ["Cost", "2", "3", "4", "5"], ["Benefit points", "3", "4", "7", "8"]],
         question="Find two optimal plans. Why can selecting projects by decreasing benefit per unit of cost give a lower score?",
         answer="B with C and A with D both earn 11 points",
         lines=["Ratio rule: select C, then A. Cost 6, benefit 10.", "Omit D: B and C cost 3 + 4 = 7 and earn 4 + 7 = 11.", "Select D: spend the last 2 units on A and earn 8 + 3 = 11."],
         meaning="Dynamic programming compares omitting and selecting each project. On selection, read the best previous-row value for the remaining budget.",
         cue="Ask why using the current row in the recurrence can inadvertently select the same project more than once."),
]

PARTS = [
    ("Probability and statistics", "255E54", "01-probability-and-statistics.md"),
    ("Discrete mathematics", "354E85", "02-discrete-mathematics.md"),
    ("Optimisation", "91452E", "03-optimisation.md"),
]

FONT = "Liberation Sans"
TITLE_FONT = "Liberation Serif"
ACCENT = "374C59"
INK = "1C1C1C"
PAPER = "FFFFFF"
WHITE = "FFFFFF"
MUTED = "40464B"
W = 13.333333
H = 7.5


def colour(code):
    return RGBColor.from_string(code)


def text(slide, name, value, x, y, w, h, size, ink=INK, bold=False):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    box.name = name
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.margin_left = frame.margin_top = frame.margin_right = frame.margin_bottom = 0
    p = frame.paragraphs[0]
    p.text = value
    p.font.name = TITLE_FONT if name in {"Title", "Phần", "Subject"} else FONT
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = colour(ink)
    return box


def bar(slide, x, y, w, h, ink):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = colour(ink)
    shape.line.fill.background()


def base(prs, bg):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = colour(bg)
    return slide


def notes(slide, cue, source):
    frame = slide.notes_slide.notes_text_frame
    frame.text = "Teaching cue"
    frame.paragraphs[0].font.bold = True
    frame.add_paragraph().text = cue
    frame.add_paragraph()
    p = frame.add_paragraph()
    p.text = "Source"
    p.font.bold = True
    frame.add_paragraph().text = source


def data_table(slide, rows, accent, y=2.76):
    # Allocate editable table columns using the largest cell in each column.
    column_count = len(rows[0])
    sizes = [5 + max(len(str(row[j])) for row in rows) ** 0.94 for j in range(column_count)]
    h = len(rows) * 0.52
    obj = slide.shapes.add_table(len(rows), column_count, Inches(0.78), Inches(y),
                                 Inches(W - 1.56), Inches(h))
    obj.name = "Problem data"
    table = obj.table
    table.first_row = True
    for j, width in enumerate(sizes):
        table.columns[j].width = Inches((W - 1.56) * width / sum(sizes))
    for i, row in enumerate(rows):
        table.rows[i].height = Inches(0.52)
        for j, value in enumerate(row):
            cell = table.cell(i, j)
            cell.fill.solid()
            cell.fill.fore_color.rgb = colour(accent if i == 0 else ("FFFFFF" if i % 2 else "EDEFF0"))
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.12)
            cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.012)
            cell.text = value
            p = cell.text_frame.paragraphs[0]
            p.font.name = FONT
            p.font.size = Pt(17)
            p.font.bold = i == 0
            p.font.color.rgb = colour(WHITE if i == 0 else INK)
            p.alignment = PP_ALIGN.LEFT


def lecture_pair(prs, n, data):
    if "part" in data:
        part, accent, source = data["part"]
        n = data["number"]
    else:
        part, accent, source = PARTS[(n - 1) // 5]
    section = part.upper() if n is None else f"{part.upper()}     /     LESSON {n:02d}"
    source_note = source.replace("../../", "") if source.startswith("../../") else f"notes/en/{source}"
    if n is not None:
        source_note += f", Lesson {n}."
    accent = ACCENT
    setup = base(prs, PAPER)
    text(setup, "Section", section, .78, .38, 12, .36, 14, accent, True)
    text(setup, "Title", data["title"], .76, .93, 12.0, .74, 32, INK, True)
    text(setup, "Subtitle", data["intro"], .78, 1.78, 11.8, .91, 20, MUTED)
    data_table(setup, data["rows"], accent)
    bar(setup, .78, 5.29, .065, 1.2, accent)
    text(setup, "Panel heading", "Class question", 1.02, 5.23, 11.3, .39, 16, accent, True)
    text(setup, "Question", data["question"], 1.02, 5.71, 11.35, 1.11, 23, INK)
    notes(setup, data["cue"], source_note)
    solve = base(prs, WHITE)
    text(solve, "Section", section + "     /     WORKED SOLUTION", .78, .38, 12, .36, 14, accent, True)
    text(solve, "Title", data["answer"], .76, .93, 12.0, .74, 30, INK, True)
    extended = "part" in data
    for k, line in enumerate(data["lines"], 1):
        y = 2.04 + (k - 1) * (1.03 if extended else .88)
        text(solve, f"Step {k}", f"{k:02d}", .8, y + .04, .63, .49, 18, accent, True)
        text(solve, f"Calculation {k}", line, 1.55, y, 10.97, .86 if extended else .68, 21 if extended else 23, INK)
        bar(solve, .8, y + (.87 if extended else .64), 11.75, .012, "CBD4D1")
    text(solve, "Interpretation", data["meaning"], .8, 5.58 if extended else 5.22, 11.7, 1.36, 21, accent)
    notes(solve, data["cue"], source_note)


def signal_chart(prs, lesson):
    slide = base(prs, WHITE)
    accent = ACCENT
    text(slide, "Section", f"DIGITAL SIGNAL PROCESSING     /     LESSON {lesson}",
         .78, .38, 12, .36, 14, accent, True)
    chart_data = CategoryChartData()
    if lesson == 25:
        title = "The same off-grid tone under two windows"
        subtitle = "One-sided amplitude estimates for a unit 10.5 Hz cosine sampled at 64 Hz."
        chart_data.categories = ["9 Hz", "10 Hz", "11 Hz", "13 Hz", "16 Hz"]
        chart_data.add_series("Rectangular", [0.20324, 0.62738, 0.64610, 0.13722, 0.06835])
        chart_data.add_series("Periodic Hann", [0.16973, 0.84886, 0.84880, 0.02427, 0.00199])
        axis_title, maximum, step = "Peak amplitude estimate", 1, 0.2
        prompt = "At which bins does the Hann window increase the estimate? At which does it reduce it?"
    else:
        title = "Order tracking recovers 15 of 16 positive runs"
        subtitle = "Held-out synthetic runs at 20 or 24 revolutions per second. Each class contains 16 runs."
        chart_data.categories = ["True negative", "False positive", "False negative", "True positive"]
        chart_data.add_series("Fixed 32 Hz", [16, 0, 16, 0])
        chart_data.add_series("Twice shaft speed", [14, 2, 1, 15])
        axis_title, maximum, step = "Number of runs", 16, 4
        prompt = "Why do the two rules have different false-alarm costs on this common set of held-out runs?"
    text(slide, "Title", title, .76, .93, 12.0, .74, 32, INK, True)
    text(slide, "Subtitle", subtitle, .78, 1.78, 11.8, .70, 19, MUTED)
    chart = slide.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(.8), Inches(2.40),
                                   Inches(11.7), Inches(4.10), chart_data).chart
    chart.font.name = FONT
    chart.font.size = Pt(16)
    chart.has_title = False
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.TOP
    chart.legend.include_in_layout = False
    chart.value_axis.minimum_scale = 0
    chart.value_axis.maximum_scale = maximum
    chart.value_axis.major_unit = step
    chart.value_axis.has_title = True
    chart.value_axis.axis_title.text_frame.text = axis_title
    chart.value_axis.axis_title.text_frame.paragraphs[0].font.name = FONT
    chart.value_axis.axis_title.text_frame.paragraphs[0].font.size = Pt(15)
    for series, ink in zip(chart.series, ("9DAEB8", accent)):
        series.format.fill.solid()
        series.format.fill.fore_color.rgb = colour(ink)
    text(slide, "Question", prompt, .83, 6.68, 11.7, .55, 17, accent, True)
    notes(slide, prompt, "notes/en/08-digital-signal-processing.md, Lesson " + str(lesson))


def build():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(W), Inches(H)
    prs.core_properties.title = "Engineering Mathematics"
    prs.core_properties.author = "Kim Phuc Tran"
    prs.core_properties.subject = "Probability and Statistics, Discrete Mathematics and Optimisation"

    cover = base(prs, WHITE)
    text(cover, "Section", "LECTURE SLIDES", .84, .71, 11.6, .48, 17, MUTED, True)
    text(cover, "Title", "Engineering Mathematics", .77, 1.94, 12, 1.25, 45, INK, True)
    text(cover, "Subtitle", "Probability and Statistics\nDiscrete Mathematics and Optimisation",
         .84, 3.29, 11.6, 1.08, 26, INK)
    bar(cover, .84, 4.77, 1.04, .06, ACCENT)
    text(cover, "Author", "Kim Phuc Tran", .84, 5.09, 11.7, .66, 26, INK, True)
    text(cover, "Edition", "2026 public edition", .84, 5.96, 11.7, .55, 17, MUTED)
    notes(cover, "Ask when an engineer needs inference from data, when a proof is required and when the task calls for an optimal plan.", "Course history supplied by Kim Phuc Tran.")

    contents = base(prs, PAPER)
    text(contents, "Title", "Course outline and teaching history", .76, .73, 12, .76, 35, INK, True)
    outline = [("01–05", "Probability and statistics", "255E54"),
               ("06–10", "Discrete mathematics", "354E85"),
               ("11–15", "Optimisation", "91452E"),
               ("16–18", "Mathematics for computer science", "485676"),
               ("19–21", "Mathematics for machine learning", "24625B"),
               ("22–26", "Digital signal processing", "734163")]
    for i, (span, name, shade) in enumerate(outline):
        y = 1.74 + i * .65
        text(contents, "Lesson range", f"LESSONS {span}",
             .80, y+.055, 2.25, .38, 14, ACCENT, True)
        text(contents, "Subject", name, 3.14, y, 9.2, .50, 21, INK)
        bar(contents, .81, y+.50, 11.64, .014, "BEC9C6")
    text(contents, "History", "2009  First prepared  ·  2009–2012  Taught  ·  2014–2018  Edited and completed\n2026  Polished, selectively updated and published",
         .81, 6.05, 11.77, .8, 17, MUTED)
    notes(contents, "The 2026 edition adds computer science, learning and signal processing to the original course. Cases on graph methods, learning objectives and inspection allocation follow the core lessons.", "Course structure and teaching history supplied by the author.")
    for number, lesson in enumerate(LESSONS, 1):
        lecture_pair(prs, number, lesson)
    for data in CASES:
        lecture_pair(prs, data["number"], data)
        if data["number"] in (25, 26):
            signal_chart(prs, data["number"])
    for data in ENGLISH:
        if data.get("industrial_history"):
            render_industrial_history(base(prs, WHITE), INDUSTRIAL_HISTORY["en"], text, data_table, notes)
        lecture_pair(prs, None, data)
    output = Path(__file__).with_name("Engineering_Mathematics_EN.pptx")
    prs.save(output)
    print(output)


if __name__ == "__main__":
    build()
