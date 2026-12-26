"""Five optimisation experiments with illustrative data. Run with Python 3.8+."""

from fractions import Fraction
from math import hypot, isclose, isfinite


def production_vertices(machine_hours=10, inspection_hours=8):
    """Exact vertices satisfying 2x+y <= M, x+2y <= I, x,y >= 0."""
    m, i = Fraction(machine_hours), Fraction(inspection_hours)
    if min(m, i) < 0:
        raise ValueError("Available hours must be non-negative.")
    candidates = {
        (Fraction(0), Fraction(0)),
        (min(m / 2, i), Fraction(0)),
        (Fraction(0), min(m, i / 2)),
        ((2 * m - i) / 3, (2 * i - m) / 3),
    }
    return sorted((x, y) for x, y in candidates if x >= 0 and y >= 0)


def production_plan(machine_hours=10, inspection_hours=8, profit=(5, 4)):
    """Return one optimal vertex and its objective value."""
    vertices = production_vertices(machine_hours, inspection_hours)

    def margin(point):
        return profit[0] * point[0] + profit[1] * point[1]

    best = max(vertices, key=margin)
    return best, margin(best)


def shadow_certificate(prices, capacities=(10, 8), profit=(5, 4)):
    """Return a dual upper bound for the production model after checking feasibility."""
    u, v = map(Fraction, prices)
    if min(u, v) < 0 or 2 * u + v < profit[0] or u + 2 * v < profit[1]:
        raise ValueError("Resource prices are infeasible for the dual model.")
    return capacities[0] * u + capacities[1] * v


def calibration_loss(a, b):
    """Weighted loss of the two normalised channel errors."""
    return ((a - 3) ** 2 + 4 * (b + 1) ** 2) / 2


def gradient_trace(step, iterations, start=(0.0, 0.0)):
    """Sequence of (a, b, loss, gradient norm), including the initial point."""
    if not isfinite(step) or step <= 0 or iterations < 0:
        raise ValueError("Step size must be positive and finite, and iterations non-negative.")
    a, b = start
    trace = []
    for k in range(iterations + 1):
        da, db = a - 3, 4 * (b + 1)
        trace.append((a, b, calibration_loss(a, b), hypot(da, db)))
        if k < iterations:
            a, b = a - step * da, b - step * db
    return trace


def flow_allocation(capacity):
    """Return (x, y, lambda, mu_x, mu_y, loss) in exact rational arithmetic."""
    d = Fraction(capacity)
    if d < 0:
        raise ValueError("Capacity must be non-negative.")
    lagrange = max(Fraction(0), (6 - d) / 2, 4 - d)
    x, y = max(Fraction(0), 4 - lagrange), max(Fraction(0), 2 - lagrange)
    mu_x, mu_y = x - 4 + lagrange, y - 2 + lagrange
    loss = ((x - 4) ** 2 + (y - 2) ** 2) / 2
    return x, y, lagrange, mu_x, mu_y, loss


def maintenance_plan(items, budget):
    """Items are (name, positive integer cost, benefit). Skip the later item on ties."""
    if not isinstance(budget, int) or budget < 0:
        raise ValueError("Budget must be a non-negative integer.")
    if any(not isinstance(cost, int) or cost <= 0 for _, cost, _ in items):
        raise ValueError("Costs must be positive integers.")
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
    print("Lesson 11 | Optimal vertex (x, y) = (%s, %s), margin (million VND) = %s" % (*point, optimum))
    print("Lesson 12 | Shadow prices (2, 1), upper bound (million VND) =", shadow_certificate((2, 1)))

    trace = gradient_trace(0.25, 2)
    assert isclose(trace[1][2], 2.53125)
    assert isclose(trace[2][2], 1.423828125)
    print("Lesson 13 | k     a         b       f        ||grad||")
    for k, (a, b, loss, grad_norm) in enumerate(trace):
        print(f"         {k}  {a:7.4f}  {b:7.4f}  {loss:7.4f}  {grad_norm:7.4f}")

    for d in (0, 1, 2, 4, 5, 6, 8):
        x, y, lam, mx, my, loss = flow_allocation(d)
        assert x + y <= d and min(x, y, lam, mx, my) >= 0
        assert (x - 4 + lam - mx, y - 2 + lam - my) == (0, 0)
        assert lam * (x + y - d) == mx * x == my * y == 0
        print(f"Lesson 14 | D={d}, (x, y)=({x}, {y}), lambda={lam}, J={loss}")

    items = [("A", 2, 3), ("B", 3, 4), ("C", 4, 7), ("D", 5, 8)]
    value, selected = maintenance_plan(items, 7)
    assert (value, selected) == (11, ["B", "C"])
    assert maintenance_plan(items, 8) == (12, ["B", "D"])
    print(f"Lesson 15 | Budget 7, select {', '.join(selected)}, benefit = {value}")


if __name__ == "__main__":
    main()
