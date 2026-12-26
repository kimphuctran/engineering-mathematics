"""Năm thí nghiệm tối ưu hoá với dữ liệu minh hoạ. Chạy bằng Python 3.8+."""

from fractions import Fraction
from math import hypot, isclose, isfinite


def production_vertices(machine_hours=10, inspection_hours=8):
    """Các đỉnh chính xác với 2x+y <= M, x+2y <= I, x,y >= 0."""
    m, i = Fraction(machine_hours), Fraction(inspection_hours)
    if min(m, i) < 0:
        raise ValueError("Số giờ phải không âm.")
    candidates = {
        (Fraction(0), Fraction(0)),
        (min(m / 2, i), Fraction(0)),
        (Fraction(0), min(m, i / 2)),
        ((2 * m - i) / 3, (2 * i - m) / 3),
    }
    return sorted((x, y) for x, y in candidates if x >= 0 and y >= 0)


def production_plan(machine_hours=10, inspection_hours=8, profit=(5, 4)):
    """Trả về một đỉnh tối ưu cùng giá trị mục tiêu."""
    vertices = production_vertices(machine_hours, inspection_hours)

    def margin(point):
        return profit[0] * point[0] + profit[1] * point[1]

    best = max(vertices, key=margin)
    return best, margin(best)


def shadow_certificate(prices, capacities=(10, 8), profit=(5, 4)):
    """Chứng nhận đối ngẫu cho mô hình sản xuất, có kiểm tra tính khả thi."""
    u, v = map(Fraction, prices)
    if min(u, v) < 0 or 2 * u + v < profit[0] or u + 2 * v < profit[1]:
        raise ValueError("Giá tài nguyên không thoả mô hình đối ngẫu.")
    return capacities[0] * u + capacities[1] * v


def calibration_loss(a, b):
    """Sai số chuẩn hoá ở hai kênh."""
    return ((a - 3) ** 2 + 4 * (b + 1) ** 2) / 2


def gradient_trace(step, iterations, start=(0.0, 0.0)):
    """Dãy (a, b, tổn thất, chuẩn gradient), kể cả điểm ban đầu."""
    if not isfinite(step) or step <= 0 or iterations < 0:
        raise ValueError("Bước phải dương, hữu hạn và số vòng phải không âm.")
    a, b = start
    trace = []
    for k in range(iterations + 1):
        da, db = a - 3, 4 * (b + 1)
        trace.append((a, b, calibration_loss(a, b), hypot(da, db)))
        if k < iterations:
            a, b = a - step * da, b - step * db
    return trace


def flow_allocation(capacity):
    """Trả về (x, y, lambda, mu_x, mu_y, tổn thất) với số hữu tỉ."""
    d = Fraction(capacity)
    if d < 0:
        raise ValueError("Công suất phải không âm.")
    lagrange = max(Fraction(0), (6 - d) / 2, 4 - d)
    x, y = max(Fraction(0), 4 - lagrange), max(Fraction(0), 2 - lagrange)
    mu_x, mu_y = x - 4 + lagrange, y - 2 + lagrange
    loss = ((x - 4) ** 2 + (y - 2) ** 2) / 2
    return x, y, lagrange, mu_x, mu_y, loss


def maintenance_plan(items, budget):
    """items gồm (tên, chi phí nguyên dương, lợi ích); bỏ hạng mục sau nếu hoà."""
    if not isinstance(budget, int) or budget < 0:
        raise ValueError("Ngân sách phải là số nguyên không âm.")
    if any(not isinstance(cost, int) or cost <= 0 for _, cost, _ in items):
        raise ValueError("Chi phí phải là số nguyên dương.")
    table = [[0] * (budget + 1)]
    for _, cost, value in items:
        prev = table[-1]
        row = prev.copy()
        for b in range(cost, budget + 1):
            row[b] = max(prev[b], prev[b - cost] + value)
        table.append(row)

    chosen = []
    b = budget
    for i in range(len(items), 0, -1):
        if table[i][b] != table[i - 1][b]:
            name, cost, _ = items[i - 1]
            chosen.append(name)
            b -= cost
    return table[-1][budget], list(reversed(chosen))


def main():
    point, optimum = production_plan()
    assert point == (4, 2) and optimum == 28
    assert shadow_certificate((2, 1)) == optimum
    assert production_plan(11, 8)[1] == 30
    assert production_plan(17, 8)[1] == 40
    print("Bài 11 | Đỉnh tối ưu (x, y) = (%s, %s), lãi góp = %s" % (*point, optimum))
    print("Bài 12 | Giá cận biên (2, 1), chặn trên =", shadow_certificate((2, 1)))

    trace = gradient_trace(0.25, 2)
    assert isclose(trace[1][2], 2.53125)
    assert isclose(trace[2][2], 1.423828125)
    print("Bài 13 | k     a         b       f        ||grad||")
    for k, (a, b, loss, grad_norm) in enumerate(trace):
        print(f"         {k}  {a:7.4f}  {b:7.4f}  {loss:7.4f}  {grad_norm:7.4f}")

    for d in (0, 1, 2, 4, 5, 6, 8):
        x, y, lam, mx, my, loss = flow_allocation(d)
        assert x + y <= d and min(x, y, lam, mx, my) >= 0
        assert (x - 4 + lam - mx, y - 2 + lam - my) == (0, 0)
        assert lam * (x + y - d) == mx * x == my * y == 0
        print(f"Bài 14 | D={d}, (x, y)=({x}, {y}), lambda={lam}, J={loss}")

    items = [("A", 2, 3), ("B", 3, 4), ("C", 4, 7), ("D", 5, 8)]
    value, selected = maintenance_plan(items, 7)
    assert (value, selected) == (11, ["B", "C"])
    assert maintenance_plan(items, 8) == (12, ["B", "D"])
    print(f"Bài 15 | Ngân sách 7, chọn {', '.join(selected)}, lợi ích = {value}")


if __name__ == "__main__":
    main()
