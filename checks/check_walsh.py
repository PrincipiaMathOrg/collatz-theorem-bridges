"""Exact finite checks for docs/arguments/walsh.md. Run with Python 3.10+.

No asymptotics, floating point, random sampling or outside packages.
"""

from collections import Counter


def sign(x, mask):
    return 1 - 2 * ((x & mask).bit_count() & 1)


def direct(h, b, n, mask, m, prefix):
    """Numerator on a mesh cell, denominator h * 2**(n-m)."""
    first = prefix << (n - m)
    return sum(
        sign(z, mask) * sign((h * z + c) >> b, mask)
        for z in range(first, first + (1 << (n - m)))
        for c in range(h)
    )


def carries(h, b, n, mask, m, prefix):
    """Sum over all inputs by carrying the signed counts forward."""
    counts = [1] * h
    for r in range(n + b):
        if r < n - m:
            bits = (0, 1)
        else:
            bits = ((prefix >> (r - (n - m))) & 1,)
        a = (mask >> r) & 1
        aa = (mask >> (r - b)) & 1 if r >= b else 0
        nxt = [0] * h
        for c, count in enumerate(counts):
            for bit in bits:
                exponent = (aa & c) ^ ((a ^ aa) & bit)
                nxt[(c + h * bit) // 2] += count * (1 - 2 * exponent)
        counts = nxt
    return sum(counts)


def check_carries():
    ncases = 0
    for h, shifts in [(3, (1, 2)), (9, (3, 4)), (27, (4, 5))]:
        child_pairs = Counter(
            tuple(sorted((c // 2, (c + h) // 2))) for c in range(h)
        )
        cycle = Counter(
            tuple(sorted((j, (j + (h - 1) // 2) % h))) for j in range(h)
        )
        assert child_pairs == cycle
        for b in shifts:
            for n in (3, 5, 6):
                for m in (0, 1, 2):
                    for prefix in range(1 << m):
                        for mask in range(1 << n):
                            args = h, b, n, mask, m, prefix
                            assert direct(*args) == carries(*args), args
                            ncases += 1
    return ncases


def step(x, t=1):
    return (3 * x + t) // 2 if x % 2 else x // 2


def check_flips():
    for n in range(2, 13):
        N = 1 << n
        costs = 0
        for x in range(N):
            assert (x % 5 == 0) == (step(x, 5) % 5 == 0)
            for i in range(n):
                y = x ^ (1 << i)
                costs += (x % 5 == 0) != (y % 5 == 0)
                if x == 0 or x >= y:
                    continue
                u, v, odd = x, y, 0
                for _ in range(i):
                    assert u % 2 == v % 2
                    odd += u % 2
                    u, v = step(u), step(v)
                assert v - u == 3**odd
        assert costs == 2 * n * ((N - 1) // 5 + 1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active")
    print(f"{check_carries()} exact signed carry tests and 3 cycle checks passed")
    check_flips()
    print("Shared-prefix and 3x+5 controls passed for 2 to 12 bits")
