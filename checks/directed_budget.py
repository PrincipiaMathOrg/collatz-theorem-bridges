"""Exact small controls for the one-way weighted comparison criterion."""

from fractions import Fraction as Q
from itertools import product


def audit(w, mark):
    size = len(w)
    assert size == len(mark) and all(len(row) == size for row in w)
    gap = 2 - sum(x*x for row in w for x in row)

    def deficit(matrix):
        return Q(sum(max(0, 1-sum(row)) for row in matrix), size)

    a, b = deficit(w), deficit(zip(*w))
    share = Q(sum(mark), size)
    cut = sum(w[i][j] for i in range(size) for j in range(size)
              if mark[i] and not mark[j]) / Q(size)
    assert cut+a*(1-share)+b*share >= gap*share*(1-share)/2
    return gap, a, b, cut


def trajectory(n, steps):
    path = [n]
    for _ in range(steps):
        n = (3*n+1)//2 if n % 2 else n//2
        path.append(n)
    return path


def main():
    paths = [trajectory(n, t) for n, t in enumerate((1, 0, 4, 1, 3, 5), 1)]
    assert all(path[-1] == 2 for path in paths)
    assert trajectory(2, 2) == [2, 1, 2]
    visits = [5 in path for path in paths]
    assert visits == [False, False, True, False, True, True]
    group = [1, 1, 0, 2, 2, 0]
    w = [[Q(int((j-i) % 3 != 2), 4) for j in group] for i in group]
    assert audit(w, visits) == (Q(1, 2), 0, 0, Q(5, 24))
    assert audit(w, [1]*6) == (Q(1, 2), 0, 0, 0)
    # Dual test with all twelve row and column potentials equal.
    dual = sum((Q(1, 12)+Q(1, 12))**2 for row in w for weight in row if weight)
    assert dual == Q(2, 3)
    for bits in product((0, 1), repeat=6):
        audit(w, bits)
    trap = [[Q(1, 3)]*3+[0] for _ in range(4)]
    assert audit(trap, [1, 1, 1, 0]) == (Q(2, 3), 0, Q(1, 4), 0)
    for t in [Q(0), Q(1, 2), Q(1, 17), Q(1, 10**6)]:
        h = [[(t if i//3 != j//3 else 1-t)/3 for j in range(6)] for i in range(6)]
        assert audit(h, [1]*3+[0]*3) == (4*t*(1-t), 0, 0, t/2)
    # All 2×2 signed matrices on a small grid, before and after clipping.
    for weights in product([Q(-1, 4), 0, Q(1, 3), Q(1, 2), 1], repeat=4):
        rows = [weights[:2], weights[2:]]
        pos = [[max(wij, 0) for wij in row] for row in rows]
        for mark in product((0, 1), repeat=2):
            g, a, b, _ = audit(rows, mark)
            gp, ap, bp, _ = audit(pos, mark)
            assert gp >= g and ap <= a and bp <= b
    print("Directed weights: 24 arrows, cost 3/2, visits-5 cut 5/24. Boundary and signed controls passed.")


if __name__ == '__main__':
    main()
