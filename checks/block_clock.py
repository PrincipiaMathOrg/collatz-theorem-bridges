"""Small controls for phase-preserving one-per-block tests, including even moduli."""
from collections import Counter
from fractions import Fraction as Q


def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def path(n, t):
    r = 0
    for _ in range(t):
        r += n % 2
        n = T(n)
    return n, r


def tv(s, t):
    a, b = Counter(s), Counter(t)
    return sum(abs(Q(a[v], len(s)) - Q(b[v], len(t))) for v in a.keys() | b.keys()) / 2


def control(j, q, first, L):
    N = 2 ** j
    times = 5 * j
    ell = (q & -q).bit_length() - 1
    v, r = path(first, ell)
    D = 3 ** r * (q >> ell)
    assert D % 2 == 1 and v <= 2 * D
    xs = list(range(first, N + 1, q))
    M = len(xs)
    assert [path(n, ell) for n in xs] == [(v + i * D, r) for i in range(M)]
    ys = [path(n, times)[0] for n in xs]
    assert ys == [path(v + i * D, times - ell)[0] for i in range(M)]
    changes = sum(a != b for a, b in zip(ys, ys[1:]))
    blocks = [ys[i:i + L] for i in range(0, M - L + 1, L)]
    if blocks:
        # Deliberately use different data-dependent choices.
        for choose in (min, max):
            selected = [choose(block) for block in blocks]
            assert tv(selected, ys) <= Q(changes, len(blocks)) + Q(M % L, M)
    s = (M.bit_length() - 1) // 2
    residues = [(v + i * D) % 2 ** s for i in range(2 ** s)]
    assert len(set(residues)) == 2 ** s
    return changes


if __name__ == "__main__":
    cases = changes = 0
    for j in range(5, 11):
        for q in (1, 2, 3, 6, 8, 12, 15, 20, 21):
            for first in range(1, q + 1):
                changes += control(j, q, first, 3)
                cases += 1
    assert changes > 0
    print(f"Passed {cases} conditioned columns, including {changes} actual output changes")
