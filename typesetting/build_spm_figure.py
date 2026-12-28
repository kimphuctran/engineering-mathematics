"""Generate the mean and range charts for the coating-line case from the published CSV."""
import csv
from pathlib import Path
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parents[1]
LABELS = {
    "en": ("Historical subgroups", "Future scenarios", "Mean (µm)", "Range (µm)",
           "Subgroup", "Scenario", "Centre", "Control limits", "Signal"),
    "vi": ("Các nhóm mẫu lịch sử", "Tình huống tương lai", "Trung bình (µm)",
           "Khoảng biến thiên (µm)", "Nhóm mẫu", "Tình huống", "Đường tâm",
           "Giới hạn kiểm soát", "Tín hiệu"),
}


def read_groups():
    with (ROOT / "data/spm-thickness.csv").open(newline="", encoding="utf-8") as file:
        return [(row["phase"], row["group"], [int(row[f"x{k}_um"]) for k in range(1, 6)])
                for row in csv.DictReader(file)]


def draw(language, labels, groups):
    past_title, future_title, mean_axis, range_axis, past_axis, future_axis, centre, limits, signal = labels
    baseline = [values for phase, _, values in groups if phase == "I"]
    future = [(key, values) for phase, key, values in groups if phase == "II"]
    historical = [[mean(x) for x in baseline], [max(x) - min(x) for x in baseline]]
    scenarios = [[mean(x) for _, x in future], [max(x) - min(x) for _, x in future]]
    xbar, rbar = (mean(vals) for vals in historical)
    bands = [(xbar - 0.577*rbar, xbar, xbar + 0.577*rbar), (0, rbar, 2.115*rbar)]
    ink, point, alarm = "#30343B", "#225E68", "#9D392D"
    fig, axes = plt.subplots(2, 2, sharey="row", figsize=(6.3, 3.9),
                             gridspec_kw={"width_ratios": (3, 1.15)})
    fig.subplots_adjust(left=.15, right=.985, bottom=.22, top=.91, wspace=.10, hspace=.29)
    axes[0, 0].set_title(past_title, fontsize=11)
    axes[0, 1].set_title(future_title, fontsize=10)
    for n, (left, right) in enumerate(axes):
        low, middle, high = bands[n]
        for ax in (left, right):
            ax.axhline(middle, linestyle=":", color=ink, linewidth=1)
            for value in (low, high):
                ax.axhline(value, linestyle="--", color=ink, linewidth=1)
            ax.spines[["top", "right"]].set_visible(False)
            ax.tick_params(labelsize=9, length=3)
        left.plot(range(1, 1+len(baseline)), historical[n], "-o", color=point, ms=3, lw=1.1)
        left.set_xlim(.5, len(baseline)+.5)
        left.set_xticks([1, 5, 10, 15, 20])
        left.set_ylabel((mean_axis, range_axis)[n], fontsize=10)
        right.set_xticks(range(len(future)), [key for key, _ in future])
        right.set_xlim(-.48, len(future)-.52)
        right.tick_params(axis="y", left=False)
        right.spines["left"].set_visible(False)
        for i, value in enumerate(scenarios[n]):
            crossed = value < low or value > high
            right.plot(i, value, marker="D" if crossed else "o", ms=6 if crossed else 4,
                       color=alarm if crossed else point)
    axes[0, 0].set(ylim=(97.8, 103.4), yticks=[98, 100, 102])
    axes[1, 0].set(ylim=(-.5, 8.7), yticks=[0, 2, 4, 6, 8])
    axes[1, 0].set_xlabel(past_axis, fontsize=10)
    axes[1, 1].set_xlabel(future_axis, fontsize=10)
    legend = [Line2D([], [], color=ink, ls=":", lw=1.4, label=centre),
              Line2D([], [], color=ink, ls="--", lw=1.2, label=limits),
              Line2D([], [], color=alarm, ls="", marker="D", ms=5, label=signal)]
    fig.legend(handles=legend, loc="lower center", ncol=3, frameon=False, fontsize=9)
    target = ROOT / "notes" / language / "figures" / "spm-six-sigma.png"
    target.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(target, dpi=220, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    groups = read_groups()
    for lang, labels in LABELS.items():
        draw(lang, labels, groups)
