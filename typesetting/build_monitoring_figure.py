"""Generate the run-length distributions used in the two textbooks."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

NOTES = Path(__file__).resolve().parents[1] / "notes"
LABELS = {
    "en": ("Readings since startup", "Probability of a signal by this reading",
           "In control", "After a shift"),
    "vi": ("Số lần lấy mẫu kể từ lúc khởi động", "Xác suất đã có tín hiệu",
           "Trong kiểm soát", "Sau dịch chuyển"),
}


def signal_probabilities(p, horizon):
    clear, pending = 1.0, 0.0
    probabilities = [0.0]
    for _ in range(horizon):
        clear, pending = (clear + pending) * (1 - p), clear * p
        probabilities.append(1 - clear - pending)
    return probabilities


def main():
    for lang, (xlabel, ylabel, baseline, shift) in LABELS.items():
        fig, ax = plt.subplots(figsize=(6.3, 3.2), layout="constrained")
        for p, label, colour, style in [(0.1, baseline, "#18685d", "-"),
                                        (0.3, shift, "#9d3e28", "--")]:
            curve = signal_probabilities(p, 40)
            ax.plot(range(41), curve, style, color=colour, linewidth=2,
                    label=f"{label} ($p = {p:.1f}$)")
            ax.scatter(10, curve[10], color=colour, s=22, zorder=3)
            ax.annotate(f"{curve[10]:.1%}", (10, curve[10]),
                        xytext=(5, -12), textcoords="offset points", color=colour)
        ax.set(xlabel=xlabel, ylabel=ylabel, xlim=(0, 40), ylim=(0, 1))
        ax.yaxis.set_major_formatter(PercentFormatter(1))
        ax.grid(axis="y", alpha=0.25)
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(loc="lower right", frameon=False)
        dest = NOTES / lang / "figures" / f"run-length-{lang}.png"
        dest.parent.mkdir(exist_ok=True)
        fig.savefig(dest, dpi=165, facecolor="white")
        plt.close(fig)


if __name__ == "__main__":
    main()
