"""Reproduce the workshop plans in Lessons 27–33 using exact arithmetic."""
import argparse
from fractions import Fraction as F
from itertools import combinations, product


def vertices(rows):
    """Intersect boundary pairs, then retain only feasible intersections."""
    constraints = [*rows, (-1, 0, 0), (0, -1, 0)]
    points = set()
    for (a, b, r), (c, d, s) in combinations(constraints, 2):
        determinant = a*d - b*c
        if determinant:
            x, y = F(d*r-b*s, determinant), F(a*s-c*r, determinant)
            if all(p*x + q*y <= t for p, q, t in constraints):
                points.add((x, y))
    return points


def margin(plan):
    x, y = plan
    return 5*x + 4*y


def transport():
    supply, demand = (4, 5), (3, 2, 4)
    costs = ((1, 4, 3), (3, 1, 2))
    candidates = []
    for row in product(*(range(d+1) for d in demand)):
        if sum(row) == supply[0]:
            other = tuple(d-r for d, r in zip(demand, row))
            plan = (row, other)
            cost = sum(sum(c*q for c, q in zip(cs, qs)) for cs, qs in zip(costs, plan))
            candidates.append((cost, plan))
    cost, plan = min(candidates)
    u, v = (1, 0), (0, 1, 2)
    assert all(u[i]+v[j] <= costs[i][j] for i in range(2) for j in range(3))
    assert cost == sum(a*b for a,b in zip(u, supply)) + sum(a*b for a,b in zip(v,demand))
    return cost, plan


def reservation(q):
    scenarios = [(4, F(1,2)), (8, F(3,10)), (12, F(1,5))]
    loss = [(2*q+5*max(d-q, 0), p) for d, p in scenarios]
    expectation = sum(c*p for c,p in loss)
    tail_cost = min(t+5*sum(p*max(c-t, 0) for c,p in loss) for t,_ in loss)
    return expectation, tail_cost


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--language', choices=['en','vi'], default='en')
    vi = parser.parse_args().language == 'vi'

    def show(en, vn, value):
        print(f"{vn if vi else en}: {value}")

    inspection = (1, 2, 8)
    rows = [(2, 1, 10), inspection]
    path = [(0, 0), (5, 0), (4, 2)]
    feasible = vertices(rows)
    assert all(point in feasible for point in path)
    assert max(map(margin, feasible)) == margin(path[-1]) == 28
    show('Simplex (x, y, margin)', 'Đơn hình (x, y, lãi góp)', [(x,y,margin((x,y))) for x,y in path])
    for b in range(21):
        optimum = max(map(margin, vertices([(2,1,b), inspection])))
        assert optimum == min(4*b, 2*b+8, 40)
    cost, plan = transport()
    assert (cost, plan) == (14, ((3,0,1),(0,2,3)))
    show('Transport (plan, cost)', 'Vận tải (phương án, chi phí)', (plan,cost))
    rows = [(2,1,11),inspection]
    for branch, bound in [([],30), ([(1,0,4)],28), ([(-1,0,-5)],29)]:
        assert max(map(margin, vertices(rows+branch))) == bound
    integer = [(x,y) for x in range(6) for y in range(5) if 2*x+y <= 11 and x+2*y <= 8]
    best = max(integer, key=margin)
    assert best == (5,1) and max(margin(p)-3*(p[1]>0) for p in integer) == 26
    show('Integer optimum', 'Nghiệm nguyên', (best, margin(best)))
    multiplier = F(8,5)
    x, y = 3-multiplier, 1-multiplier/4
    assert x+y == 2 and ((x-3)**2+4*(y-1)**2)/2 == multiplier
    show('Weighted projection', 'Phép chiếu có trọng số', f'({x}, {y})')
    dx = F(1,5)
    violation = lambda dy: (1+dx)**2 + (1+dy)-2
    assert violation(-2*dx) == F(1,25) and violation(-2*dx-dx**2) == 0
    protected = [(F(5,2),1,10),(2,2,10),inspection]
    robust_plan = max(vertices(protected), key=margin)
    assert robust_plan == (F(10,3),F(5,3)) and margin(robust_plan) == F(70,3)
    assert max(map(margin,vertices([(F(5,2),2,10),inspection]))) == 20
    show('Robust plan and margin', 'Phương án vững và lãi góp', f'({robust_plan[0]}, {robust_plan[1]}), {margin(robust_plan)}')
    for q, target in [(4,(22,48)),(8,(20,36)),(10,(22,30)),(12,(24,24))]:
        mean, tail = reservation(q)
        assert (mean,tail) == target
        show('Reservation / expected cost / tail cost','Mức đặt trước / chi phí kỳ vọng / chi phí đuôi',f'{q} / {mean} / {tail}')


if __name__ == '__main__':
    main()
