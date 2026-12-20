"""Exact controls for strict joins and for the conditional-pair inequality."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def step(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def advance(x, k):
    for _ in range(k):
        x = step(x)
    return x


def route(m, r, w):
    assert m > 1 and 0 < r < w and r % 2 and 3*r < 8*m + 1
    if 3*r < m:
        return 'source'
    if r % 8 == 7:
        q = (r - 1) // 2
        assert 0 < (q - 1)//2 < m
        assert advance(3*r, 3) == advance(q, 2)
        # Exact compressed alternative in PowerSixTriple.triple.
        t = (q + 1) // 2
        k = (t & -t).bit_length() - 1
        v = 3**k * (t >> k)
        assert advance(q, k) == 2*v - 1
        assert advance(q//2, k) == v - 1
        assert advance(r, k) == 4*v - 1
        if v % 4 == 3:
            assert advance(q, k+3) == advance(q//2, k+2)
            return 'seven-left'
        assert advance(q, k+3) == advance(r, k+4)
        return 'seven-right'

    paired = r % 8 == 3
    if paired:
        y = (9*r + 5) // 8
        assert advance(r, 3) == y and advance(3*r, 2) == 2*y - 1
        assert y < 3*m + 1
    else:
        y = (3*r + 1) // 4
        assert advance(r, 2) == y < 2*m + 1
    assert y < 6*w + 1 and y % 3 == 1
    while y > 1 and y % 4 == 1:
        yy = (3*y + 1)//4
        assert advance(y, 2) == yy < y
        assert advance(2*y - 1, 2) == 2*yy - 1
        y = yy
    if y == 1:
        return 'unit'
    if y % 2 == 0:
        a = (y - 1)//3
        assert 0 < a < m and step(a) == step(y)
        return 'even'
    u = (y - 1)//6
    assert y == 6*u + 1 and u % 2 and 0 < u < min(m, w)
    if paired:
        assert advance(2*y - 1, 3) == advance(3*u, 1)
    else:
        assert 3*u < m
    return 'conditional' if 3*u >= m else 'paid'


def pair_controls(n):
    # The complete graph has normalized Laplacian gap n/(n-1).
    d = n - 1
    gap = Fraction(n, d)
    cases = 0
    for values in product((0, 1), repeat=n):
        S = {i for i, val in enumerate(values) if val}
        F = set(range(n)) - S
        c = []
        for i in range(n):
            nbrs = set(range(n)) - {i}
            pairs = list(combinations(sorted(nbrs), 2))
            # Every logically valid implication is kept for this control.
            keep = [(a, b) for a, b in pairs if i in S or a in F or b in F]
            independent = [A for k in range(1, n) for A in combinations(nbrs, k)
                           if all(a not in A or b not in A for a, b in keep)]
            c.append(Fraction(max(map(len, independent)), d))
            if i in F:
                assert len(S) <= c[-1] * d
        p, q = Fraction(len(S), n), Fraction(len(F), n)
        assert gap * p * q <= sum(c[i] for i in F) / n
        for r in range(n):
            rho = Fraction(r, d)
            upper = rho*q + sum(max(x - rho, 0) for x in c) / n
            assert gap*p*q <= upper
            cases += 1
    return cases


if __name__ == '__main__':
    counts = Counter(route(m, r, r+2) for m in range(2, 320)
                     for r in range(1, 8*m//3+1, 2))
    assert counts['conditional'] and counts['seven-left'] and counts['seven-right']
    for k in range(1, 100):
        assert route(48*k+15, 128*k+27, 128*k+29) == 'conditional'
    # At m=15, r=41 the base argument y<2m+1 fails at equality.
    assert (3*41 + 1)//4 == 2*15 + 1 == 6*5 + 1 and 3*5 == 15
    print(f'{sum(counts.values())} priced rules, {counts["conditional"]} conditional payments')
    print(f'{sum(pair_controls(n) for n in range(3, 8))} finite conditional-pair bounds')
