"""Finite controls for pooled realizations, capped paths and sparse collision tests."""
from collections import Counter
from fractions import Fraction


def shortcut(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def terminal(n, cap, step=shortcut):
    """The last vertex of a first exit or the least state on a repeated cycle."""
    assert 0 < n <= cap
    seen = {}
    path = []
    while n not in seen:
        seen[n] = len(path)
        path.append(n)
        nxt = step(n)
        if nxt > cap:
            return ("exit", n)
        n = nxt
    return ("cycle", min(path[seen[n]:]))


def toy(n):
    # Multiples of three escape. The two other classes feed distinct cycles.
    if n % 3 == 0:
        return n + 3
    if n <= 2:
        return n + 3
    return n - 3


def terminal_controls():
    for B in (90, 301, 1001):
        end = Counter(terminal(n, B, toy) for n in range(1, B + 1))
        assert end[("exit", B - B % 3)] == B // 3
        assert end[("cycle", 1)] == (B + 2) // 3
        assert end[("cycle", 2)] == (B + 1) // 3
    # An orbit's transient minimum need not lie on its cycle.
    assert terminal(1, 12, {1: 9, 9: 10, 10: 9}.__getitem__) == ("cycle", 9)
    # The shortcut passes above the cap though it later comes back.
    assert terminal(7, 10) == ("exit", 7)
    assert terminal(7, 100) == ("cycle", 1)
    # First-exit counts and least-vertex labels give the same partition.
    for B in (16, 37, 63, 127, 257, 521):
        groups = [{n} for n in range(1, B + 1)]
        for n in range(1, B + 1):
            y = shortcut(n)
            if y <= B:
                merged = groups[n - 1] | groups[y - 1]
                for z in merged:
                    groups[z - 1] = merged
        names = [(min(groups[n - 1]), terminal(n, B)) for n in range(1, B + 1)]
        assert len(set(names)) == len({a for a, _ in names}) == len({b for _, b in names})


def realized_landing(v, j):
    X = 1 << j
    from math import isqrt
    B = isqrt(X)
    assert B < 2 * v <= 2 * B and v % 3
    m = 0
    while 1024 * v * (1 << m) <= 729 * X:
        m += 1
    assert j // 2 <= m <= j
    a = next(a for a in range(486) if (v * 2**m - 276 - 2**a) % 729 == 0)
    z = (v * 2**m - 2**a) // 3
    q = 1024 * ((z - 92) // 243) + 385
    assert X <= q < 2 * X and q % 128 == 1
    for start in (q, 3 * q):
        n = start
        for i in range(m + 10):
            assert n > B
            n = shortcut(n)
            if i == 9:
                assert n == z
        assert n == v


def shell_controls():
    from math import isqrt
    assert len({pow(2, a, 729) for a in range(486)}) == 486
    count = 0
    for j in (1000, 1001, 1327):
        B = isqrt(2**j)
        for d in (1, 2, 3, 4, 5, 6):
            for v in (B // 2 + d, B - d + 1):
                if v % 3:
                    realized_landing(v, j)
                    count += 1
    # Coupling after t steps preserves the full terminal label for each survivor.
    tested = 0
    for Y in (192, 384, 1536, 3072):
        t = (Y.bit_length() - 1) // 3
        for k in (0, Y.bit_length()):
            B = Y << k
            for n in range(Y // 2 + 1, Y + 1):
                y, keep = n, True
                for _ in range(t):
                    y = shortcut(y)
                    keep = keep and y <= B
                if k:
                    assert keep
                if keep:
                    assert terminal(n << k, B) == terminal(y, B)
                    tested += 1
    return count, tested


def incidence_controls():
    tests = 0
    for p in (2, 3, 5, 7, 11, 13):
        M = p * p
        rows = [{x * p + (a * x + b) % p for x in range(p)}
                for a in range(p) for b in range(p)]
        assert all(len(r) == p for r in rows)
        assert all(sum(c in r for r in rows) == p for c in range(M))
        for i, r in enumerate(rows):
            for j, s in enumerate(rows):
                expected = p if i == j else int(i // p != j // p)
                assert len(r & s) == expected
        for d in range(2, 11):
            left = [(i * i + d * i + 1) % d for i in range(M)]
            right = [(i // p + i**3 + 2) % d for i in range(M)]
            hits = sum(left[i] == right[j] != 0 for i, r in enumerate(rows) for j in r)
            prod = sum(left.count(c) * right.count(c) for c in range(1, d))
            assert (Fraction(hits, M * p) - Fraction(prod, M * M))**2 * p <= 1
            tests += 1
    # A matching can hide overlapping unmarked halves.
    left, right = [0, 0, 1, 1], [1, 1, 0, 0]
    assert sum(a == b != 0 for a, b in zip(left, right)) == 0
    assert left.count(1) * right.count(1) == 4
    return tests


if __name__ == "__main__":
    terminal_controls()
    hits, survivors = shell_controls()
    tests = incidence_controls()
    print(f"Terminal controls passed, {hits} joint landings, {survivors} survivors, {tests} pair tests")
