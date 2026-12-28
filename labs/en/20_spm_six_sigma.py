"""Reproduce the industrial SPM and Six Sigma case with Python's standard library.

From the course repository root:
    python labs/en/20_spm_six_sigma.py
    python labs/en/20_spm_six_sigma.py --language vi

Exercise: compare the frozen charts for groups B and C. Then change --lsl and
--usl and record which outputs change. Exercise the subgroup plan and defect
definitions separately before translating either calculation to a real line.
Bài tập: so sánh nhóm B và C trên biểu đồ với giới hạn cố định. Thay đổi --lsl
và --usl rồi ghi nhận các kết quả thay đổi. Trước khi áp dụng vào sản xuất,
kiểm tra cách lập nhóm đo và định nghĩa mỗi cơ hội phát sinh lỗi.
"""
import argparse
import csv
from dataclasses import dataclass
from math import isclose, isfinite
from pathlib import Path
from statistics import mean

# Five consecutive pieces per rational subgroup. Rounded chart factors for n=5.
A2, D3, D4, D2_EXPECTED_RANGE = 0.577, 0.0, 2.115, 2.326
MEASUREMENTS = tuple(f"x{i}_um" for i in range(1, 6))
DATA = Path(__file__).resolve().parents[2] / "data" / "spm-thickness.csv"


@dataclass(frozen=True)
class Group:
    label: str
    measurements: tuple

    @property
    def average(self):
        return mean(self.measurements)

    @property
    def span(self):
        return max(self.measurements) - min(self.measurements)


@dataclass(frozen=True)
class Reference:
    center: float
    average_range: float

    @property
    def mean_limits(self):
        margin = A2 * self.average_range
        return self.center - margin, self.center + margin

    @property
    def range_limits(self):
        return D3 * self.average_range, D4 * self.average_range

    @property
    def within_sigma(self):
        return self.average_range / D2_EXPECTED_RANGE


def load_groups(path):
    groups = {"I": [], "II": []}
    seen = set()
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        if rows.fieldnames != ["phase", "group", *MEASUREMENTS]:
            raise ValueError("CSV requires phase, group and five measurements x1_um through x5_um.")
        for line, row in enumerate(rows, start=2):
            phase, label = row["phase"], row["group"]
            if phase not in groups or not label or (phase, label) in seen:
                raise ValueError(f"Unknown phase or missing/duplicate subgroup at CSV line {line}.")
            try:
                values = tuple(float(row[key]) for key in MEASUREMENTS)
            except (TypeError, ValueError) as error:
                raise ValueError(f"Expected five numeric thicknesses at CSV line {line}.") from error
            if None in row or not all(isfinite(x) for x in values):
                raise ValueError(f"Invalid record at CSV line {line}.")
            groups[phase].append(Group(label, values))
            seen.add((phase, label))
    if len(groups["I"]) < 2 or not groups["II"]:
        raise ValueError("Provide at least two reference groups and one monitoring group.")
    return groups["I"], groups["II"]


def fit_reference(groups):
    reference = Reference(mean(g.average for g in groups), mean(g.span for g in groups))
    if reference.average_range == 0:
        raise ValueError("Zero reference range: check instrument resolution and the grouping plan.")
    return reference


def signals(group, reference):
    lower_r, upper_r = reference.range_limits
    lower_x, upper_x = reference.mean_limits
    return (group.average < lower_x or group.average > upper_x,
            group.span < lower_r or group.span > upper_r)


def capability(reference, lsl, usl):
    if not (isfinite(lsl) and isfinite(usl) and lsl < usl):
        raise ValueError("Specification limits must be finite and LSL must be below USL.")
    sigma = reference.within_sigma
    cp = (usl - lsl) / (6 * sigma)
    cpl = (reference.center - lsl) / (3 * sigma)
    cpu = (usl - reference.center) / (3 * sigma)
    return cp, cpl, cpu, min(cpl, cpu)


def first_pass(defects_per_unit):
    """Each position represents 0, 1 or 2 defects on two prescribed binary checks."""
    if len(defects_per_unit) != 3 or any(type(n) is not int or n < 0 for n in defects_per_unit):
        raise ValueError("Provide nonnegative integer unit counts for zero, one and two defects.")
    units = sum(defects_per_unit)
    if not units:
        raise ValueError("An inspection log needs at least one unit.")
    defects = sum(count * units_with_count for count, units_with_count in enumerate(defects_per_unit))
    return defects_per_unit[0] / units, defects / (2 * units) * 1_000_000


def verify_example(baseline, monitoring, reference):
    assert len(baseline) == 20
    assert isclose(reference.center, 99.95) and isclose(reference.average_range, 2.8)
    assert all(not any(signals(g, reference)) for g in baseline)
    assert isclose(reference.mean_limits[0], 98.3344) and isclose(reference.mean_limits[1], 101.5656)
    assert isclose(reference.range_limits[1], 5.922)
    assert {g.label: signals(g, reference) for g in monitoring} == {
        "A": (False, False), "B": (True, False), "C": (False, True)}
    cp, _, _, cpk = capability(reference, 96, 105)
    assert isclose(cp, 1.2460714285714285) and isclose(cpk, 1.09377380952381)
    assert first_pass((984, 14, 2)) == (0.984, 9000.0)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--language", choices=["en", "vi"], default="en")
    parser.add_argument("--data", type=Path, help="Override the synthetic course CSV.")
    parser.add_argument("--lsl", type=float, default=96, help="Lower specification limit (µm).")
    parser.add_argument("--usl", type=float, default=105, help="Upper specification limit (µm).")
    args = parser.parse_args()
    vi = args.language == "vi"
    try:
        baseline, monitoring = load_groups(args.data or DATA)
        reference = fit_reference(baseline)
        indices = capability(reference, args.lsl, args.usl)
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")
    # Apply the known numerical checks only to the reference teaching file.
    if args.data is None:
        verify_example(baseline, monitoring, reference)

    print("Nhóm chuẩn pha I" if vi else "Phase I reference groups", len(baseline))
    print(f"X̄̄ = {reference.center:.4f} µm   R̄ = {reference.average_range:.4f} µm")
    for label, (lo, hi) in (("X̄", reference.mean_limits), ("R", reference.range_limits)):
        print(f"{label}  LCL = {lo:.4f} µm   UCL = {hi:.4f} µm")
    alarms = [g.label for g in baseline if any(signals(g, reference))]
    print("Nhóm chuẩn vượt giới hạn:" if vi else "Reference groups outside a limit:", ", ".join(alarms) or "0")
    print("Pha II | nhóm | trung bình | khoảng biến thiên | cảnh báo | ngoài dung sai"
          if vi else "Phase II | group | mean | range | signal | outside specification")
    for g in monitoring:
        mean_signal, range_signal = signals(g, reference)
        names = [name for name, flag in (("X̄", mean_signal), ("R", range_signal)) if flag]
        violations = sum(not args.lsl <= x <= args.usl for x in g.measurements)
        print(f"{g.label:>3}   {g.average:>6.2f} µm   {g.span:>5.2f} µm   "
              f"{'+'.join(names) or ('không' if vi else 'none')}   {violations}")
    print("Độ lệch chuẩn nội nhóm" if vi else "Within-subgroup sigma", f"{reference.within_sigma:.4f} µm")
    if alarms:
        print("Cần điều tra tín hiệu pha I trước khi diễn giải chỉ số năng lực."
              if vi else "Investigate the Phase I signals before interpreting capability indices.")
    print("  ".join(f"{key} = {value:.4f}" for key, value in zip(("Cp", "Cpl", "Cpu", "Cpk"), indices)))
    fpy, dpmo = first_pass((984, 14, 2))
    print("Sổ kiểm tra riêng, hai cơ hội lỗi trên mỗi sản phẩm"
          if vi else "Separate inspection log, two opportunities per unit")
    print(f"FPY = {100*fpy:.1f}%   DPMO = {dpmo:.0f}")


if __name__ == "__main__":
    main()
