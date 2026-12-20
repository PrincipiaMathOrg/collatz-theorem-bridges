"""Local identity and cutoff checks for the one-price corollary.

Run with python checks/path_edges.py. This checks arithmetic and coverage,
without testing whether an arbitrary retained site has a winning path.
"""

from pathlib import Path
from runpy import run_path

helpers = run_path(str(Path(__file__).with_name('unary_extension.py')))
right_fork, walk = helpers['right_fork'], helpers['walk']


def join(r):
    return 6 * r + 1


def one_mod(y, m, w):
    assert y % 3 == 1 and 0 < y < 2 * m + 1 and w > 4 * m
    while y > 1:
        if y % 2 == 0:
            z = (y - 1) // 3
            assert 0 < z < m and walk(z) == walk(y)
            return
        if y % 4 == 1:
            new = walk(y, 2)
            assert 0 < new < y and new % 3 == 1
            y = new
        else:
            a = y // 6
            assert a % 2 and join(a) == y and 3 * a < m and a < w
            return


def small(s, m, w):
    assert s % 2 and 0 < 2 * s <= 3 * m + 1
    if s < m:
        return True
    if s % 4 == 1:
        one_mod(walk(s, 2), m, w)
    elif s % 8 == 3:
        one_mod(walk(s, 3), m, w)
    elif s % 3 == 1:
        one_mod(s, m, w)
    elif s % 3 == 2 and 2 * s < 3 * m + 1:
        z = (2 * s - 1) // 3
        assert 0 < z < m and walk(z) == s
    else:
        return False
    return True


def lift(s):
    r = 4 * s + 1
    assert walk(r, 3) == walk(s)
    assert right_fork(3 * s) == right_fork(3 * r)
    assert 3 * r // 2 == join(s)
    return r


def sixteen(r, m, w):
    assert r % 16 == 1 and 4 * m < r < 8 * m + 5 and w > r
    a = b = (r - 1) // 16
    assert 0 < 2 * a <= m
    k = 4
    while b % 4 == 0:
        b = 3 * b // 4
        k += 2
    assert walk(r, k) == 9 * b + 1
    assert walk(3 * r, k) == walk(18 * b + 1)
    if b % 2 == 0:
        s = 3 * b // 2
        assert s % 2 and 0 < s < m and s < r < w
        assert 9 * b + 1 == join(s) and walk(18 * b + 1, 3) == walk(3 * s)
    else:
        s = 3 * b
        assert 0 < 2 * s <= 3 * m and s < r < w
        assert walk(9 * b + 1) == walk(s) and 18 * b + 1 == join(s)
        if s % 8 == 7:
            assert 0 < (s - 3) // 4 < m
        else:
            assert small(s, m, w)


def seven(r, m, w):
    assert r % 8 == 7 and 4 * m < r < 6 * m + 5 and r < w
    s, q = (r - 3) // 4, (r - 1) // 2
    assert 2 * q + 1 == r and q // 2 == s
    assert walk(3 * r, 3) == walk(q, 2)
    if s == m:
        assert q == 2 * m + 1
        return False
    if right_fork(q) or small(s, m, w):
        return False
    assert m < s and 2 * s < 3 * m + 1 and s % 24 == 15
    if s % 16 == 7:
        h = (s + 1) // 8
        assert h % 2 and 27 * h % 4 == 3
        assert walk(s, 4) == (27 * h - 1) // 2
        if 27 * s + 3 < 32 * m:
            one_mod(walk(s, 4), m, w)
            return False
    else:
        u = (9 * s + 7) // 2
        assert u % 8 == 7 and 8 * u == 9 * r + 1
        assert walk(3 * r, 3) == u and walk(join(r), 3) == join(u)
        assert (u - 1) // 2 == walk(s, 2)
        assert walk(3 * u, 3) == walk(s, 4)
        if u <= w:
            return False
    assert w > 4 * m + 195
    if 27 * r < 128 * m + 69:
        assert s % 48 == 15 and 9 * r + 1 > 8 * w
    return True


def main():
    for m, steps, y in ((15, 7, 10), (63, 54, 61), (111, 31, 61)):
        assert walk(m, steps) == y < m
    for s in range(1, 4096, 2):
        for _ in range(5):
            s = lift(s)
    survivors = 0
    for m in range(159, 4096, 48):
        for r in range(4 * m + 1, 8 * m + 5, 2):
            if r % 16 == 1:
                sixteen(r, m, r + 2)
            if r % 8 == 7 and r < 6 * m + 5:
                u = (9 * r + 1) // 8
                for w in (r + 2, 4 * m + 195, u, u + 2, 6 * m + 5):
                    if w > r and w % 2:
                        survivors += seven(r, m, w)
    assert survivors > 0  # The wider band is a restriction, not a full cover.
    print("Passed small starts, repeated lifts, strict price cases and band checks.")


if __name__ == "__main__":
    main()
