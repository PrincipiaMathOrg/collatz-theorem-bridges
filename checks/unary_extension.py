"""Exact local arithmetic checks for docs/arguments/unary-extension.md.

No search for a winning path, retained site, or universal Collatz proof.
"""


def walk(n, k=1):
    for _ in range(k):
        n = (3 * n + 1) // 2 if n % 2 else n // 2
    return n


def right_fork(q):
    """Test the explicit walk from odd q to 2q+1, also checking the other fork."""
    assert q > 0 and q % 2
    e = ((q + 1) & -(q + 1)).bit_length() - 1
    v = 3 ** (e - 1) * ((q + 1) >> e)
    assert walk(q, e - 1) == 2 * v - 1
    assert walk(2 * q + 1, e - 1) == 4 * v - 1
    if v % 4 == 1:
        assert walk(q, e + 2) == walk(2 * q + 1, e + 3) == 9 * (v // 4) + 2
        return True
    assert walk(q // 2, e - 1) == v - 1
    assert walk(q, e + 2) == walk(q // 2, e + 1) == (3 * v - 1) // 4
    return False


def earlier(m, w, u, c, off, r):
    return r < w or (m <= r and (r < u or (off and r < c)))


def check(r):
    # Least integer m > 1 with r < 4m+1. All size bounds relax for larger m.
    m = max(2, (r - 1) // 4 + 1)
    assert r < 4 * m + 1
    direct = right_fork(3 * r)
    if r % 8 == 3 or r % 16 == 9:
        assert direct
    elif r % 8 == 7:
        assert not direct
        q, s = (r - 1) // 2, (r - 3) // 4
        assert 0 < s < m and 2 * s == q - 1 and 2 * q + 1 == r
        assert walk(3 * r, 3) == walk(q, 2) == (9 * r + 1) // 8
        right_fork(q)
    elif r % 8 == 5:
        s = (r - 1) // 4
        assert 0 < s < m and s % 2 and walk(r, 3) == walk(s)
    elif r > 1:
        assert r % 16 == 1
        b = (r - 1) // 16
        assert 4 * b < m
        assert walk(r, 4) == 9 * b + 1
        assert walk(3 * r, 4) == walk(18 * b + 1) == 27 * b + 2
        while b % 4 == 0:
            new = 3 * b // 4
            assert 0 < new < b
            assert walk(9 * b + 1, 2) == 9 * new + 1
            assert walk(18 * b + 1, 2) == 18 * new + 1
            b = new
        valuation = ((r - 1) & -(r - 1)).bit_length() - 1
        assert (b % 2 == 0) == (valuation % 2 == 1)
        if b % 2:
            s = 3 * b
            assert 0 < 4 * s < 3 * m and walk(9 * b + 1) == walk(s)
        else:
            s = 3 * b // 2
            assert s % 2 and 0 < 8 * s < 3 * m and s < r
            assert 9 * b + 1 == 6 * s + 1 and 18 * b + 1 == 12 * s + 1
            assert walk(12 * s + 1, 3) == walk(3 * s) == (9 * s + 1) // 2
            assert 0 < 16 * (3 * s // 2) < 9 * m
            if not right_fork(3 * s):
                # The opposite orientation can additionally use the helper license.
                for w in (s, s + 1, (3 * m + 7) // 8, r + 1):
                    for off in (False, True):
                        assert earlier(m, w, r + 1, r + 2, off, s) == (s < w)
                    assert 8 * w < 3 * m or s < w


def main():
    for r in range(1, 2**16, 2):
        check(r)
    for t in range(1, 41):
        for a in (1, 2, 3, 6):
            check(16 * 4**t * a + 1)
        # Additional long odd-prefix forks, for either final orientation.
        for h in (1, 3):
            right_fork(2**t * h - 1)
    for k in range(1, 101):
        assert right_fork(3 * (128 * k + 27))
    assert right_fork(3 * 41)
    assert not right_fork(3 * 21) and 3 * 21 == 63
    assert earlier(63, 227, 226, 229, False, 21)
    assert not earlier(63, 21, 226, 229, True, 21)
    assert not right_fork(117) and 117 // 2 < 111 < 117
    assert earlier(111, 39, 421, 425, False, 417)
    assert not earlier(111, 39, 421, 425, True, 39)
    assert not right_fork(3 * 61) and (61 - 1) // 4 == 15
    print("Passed 32,768 odd rows, long reductions and boundary checks.")


if __name__ == "__main__":
    main()
