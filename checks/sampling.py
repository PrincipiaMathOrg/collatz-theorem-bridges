"""Finite controls for three different transfers. No large-coefficient growth claim."""
from fractions import Fraction
from itertools import combinations
from math import lcm


def norm(a, c):
    while a % 2 == 0:
        if c % 2:
            a, c = 3 * a // 2, (3 * c + 1) // 2
        else:
            a, c = a // 2, c // 2
    return a, c


def inverse_residues(h, e):
    mod = 3 ** e
    return {
        sum(3 ** j * pow(2, -i, mod) for j, i in enumerate(pos)) % mod
        for pos in combinations(range(1, h + 1), e)
    }


def fibonacci(i):
    a, b = 0, 1
    for _ in range(i):
        a, b = b, a + b
    return a


def columns():
    assert 3 ** 14 * 20 ** 25 > 37 ** 25
    assert norm(8, 4) == norm(8, 5) == (3, 2)
    cases = 0
    for b, levels in [(2, 12), (3, 7), (6, 4), (12, 3)]:
        for k in range(1, levels + 1):
            q = b ** k
            h = (q & -q).bit_length() - 1
            m = q >> h
            res = {e: inverse_residues(h, e) for e in range(1, h + 1)}
            for A, D in [(1, 1), (3, 12), (10, 9), (43, 64)]:
                d, _ = norm(D, A)
                forms = {norm(D * q, D * r + A) for r in range(q)}
                assert len(forms) >= m * fibonacci(h + 1)
                if not h:
                    assert len(forms) == q
                for e, R in res.items():
                    points = [c for a, c in forms if a == 3 ** e * d * m]
                    assert {c % 3 ** e for c in points} == R
                    assert len(points) >= m * len(R)
                cases += 1
    print(f"Digit columns passed on {cases} progressions and levels")


def cosets():
    # Signed cancellation: 1_even + 1_(0 mod 8) - the four classes mod 32.
    # The last four cosets cancel the middle term. Truncation produces a 2.
    N = 2 ** 12
    terms = [(1, 2, 0), (1, 8, 0)] + [(-1, 32, i) for i in range(0, 32, 8)]
    H = 16
    short = [t for t in terms if t[1] <= H]
    Q = lcm(*(d for _, d, _ in short))

    def signed(ts, n):
        return sum(a for a, d, r in ts if n % d == r)

    S, approx, dropped = set(), set(), set()
    for n in range(1, N + 1):
        val = signed(terms, n)
        assert val in (0, 1)
        if val:
            S.add(n)
        if signed(short, n) == 1:
            approx.add(n)
        if any(n % d == r for _, d, r in terms if d > H):
            dropped.add(n)
        assert signed(short, n) == signed(short, n + Q)
    assert signed(short, 8) == 2
    assert S ^ approx <= dropped
    assert len(dropped) * H <= len(terms) * N
    assert len(S) == N // 2 and Q == 8
    print("Signed truncation, indicator repair and support bounds passed")


def automaton():
    # States 1,2 (phase A) and 3,4 (phase B) alternate. State 0 is transient.
    transition = [(0, 1), (3, 4), (4, 4), (1, 2), (1, 1)]
    v = [Fraction(i) for i in (0, 0, 1, 0, 0)]
    for _ in range(16):
        v = [(v[a] + v[b]) / 2 for a, b in transition]
    assert v[3] == v[4] == 0
    assert abs(v[1] - v[2]) <= Fraction(1, 2 ** 8)
    assert v[1] > Fraction(1, 10)
    # Bare o(N) absolute error can absorb every sampled power of two.
    for j in (10, 20, 30):
        assert Fraction(j, 2 ** j) < Fraction(1, 100)
    print("Cyclic subclass and sparse-denominator controls passed")


if __name__ == "__main__":
    columns()
    cosets()
    automaton()
