"""Exact finite controls for cards/prime-square.md. Python 3.10+.

Find all ten-symbol patterns admitting some reversible order-two recurrence
at Q=25, A=5. This checks possible symbolic data, not actual basin labels.
"""

from itertools import product
from math import comb


def reversible_quadratic(u):
    """Solve a*x + b*y = -z over rationals in every consecutive triple.

    Return an integer polynomial (c0, c1, c2) proportional to (a,b,1)
    with c0 nonzero if a solution exists, otherwise None.
    """
    equations = [(x, y, -z) for x, y, z in zip(u, u[1:], u[2:])]
    row = next((e for e in equations if e[0] or e[1]), None)
    if row is None:
        return (1, 0, 1) if not any(u) else None
    x, y, z = row
    for a, b, c in equations:
        det = x * b - y * a
        if det:
            out = z * b - y * c, x * c - z * a, det
            break
    else:
        # The left side has rank one. Retain a nonzero constant term
        # whenever the equation leaves that term free.
        out = (y, z - x, y) if y else (z, 0, x)
    c0, c1, c2 = out
    if not c0 or any(c0 * a + c1 * b != c2 * c for a, b, c in equations):
        return None
    return out


def check_alphabet():
    d = 2
    N = comb(d + 2, 3) + 3 * d
    assert N == 10
    Q, A = 25, 5
    factors = [A * Q**k - 1 for k in range(N)]
    fitted = set()
    for signs in product((-1, 0, 1), repeat=N):
        u = [a * b for a, b in zip(factors, signs)]
        rec = reversible_quadratic(u)
        if rec and any(u):
            c0, c1, c2 = rec
            assert c0 == Q * c2
            assert abs(c1) == (Q + 1) * abs(c2)
            fitted.add(signs)
    assert fitted == {
        tuple(sign * phase**k for k in range(N))
        for sign in (-1, 1) for phase in (-1, 1)
    }
    assert reversible_quadratic([1] + [0] * (N - 1)) is None
    print(f"{3**N} patterns examined, {len(fitted)} nonzero reversible fits")
    print("Every nonzero fit uses the forbidden constant or alternating pair")


def shortcut(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def sigma(n):
    result, p = 1, 2
    while p * p <= n:
        total = 1
        while n % p == 0:
            n //= p
            total = p * total + 1
        result *= total
        p += 1
    return result * (1 if n == 1 else 1 + n)


def check_projection():
    for r in range(1, 1201, 12):
        assert shortcut(shortcut(r)) == shortcut(shortcut(3 * r + 1))
        for p in (5, 7, 11, 13):
            t = r
            while t % p == 0:
                t //= p
            A = p * (r // t)
            for k in range(4):
                x = r * p**(2 * k)
                assert x % 12 == 1
                assert sigma(3 * x) * (p - 1) == sigma(3 * t) * (A * p**(2*k) - 1)
    print("100 tripling comparisons and 1,600 exact divisor identities passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active")
    check_alphabet()
    check_projection()
