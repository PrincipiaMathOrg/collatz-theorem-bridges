"""Exact finite checks for the paired clock and signed steering notes."""


def step(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def at(n, k):
    for _ in range(k):
        n = step(n)
    return n


def path(n):
    xs = [n]
    while xs[-1] != 1:
        if len(xs) > 10_000:
            raise RuntimeError("replay exceeded the finite check budget")
        xs.append(step(xs[-1]))
    return xs


def tau(n):
    return len(path(n)) - 1


def pair(s):
    a = 81 * s + 2
    return a, 9 * a + 2


def odd_count(z, k):
    count = 0
    for _ in range(k):
        count += z % 2
        z = step(z)
    return count


def affine_word(c, stride, k):
    """Exact output coefficients for all v >= 0 on n = c + stride * v."""
    for _ in range(k):
        assert stride % 2 == 0
        stride = stride // 2 * (3 if c % 2 else 1)
        c = step(c)
    return c, stride


def main():
    # All v at once.  Each step consumes one bit of a known stride.
    w = 2**14
    assert affine_word(1, w, 8) == affine_word(2, 81 * 128, 1) == (1, 64 * 81)
    assert affine_word(2, 3 * w, 13) == affine_word(20, 729 * 128, 6) == (1, 2 * 3**7)
    for z, counts in [(1, (8, 8)), (32769, (9, 7))]:
        assert (odd_count(z, 16), odd_count(3 * z - 1, 16)) == counts
    z = 1 + 5 * w
    a, b = pair(5 * 128)
    assert (tau(z), tau(3 * z - 1), tau(a), tau(b)) == (45, 164, 38, 157)

    # The minus-one-third lag example, including its original auxiliary arm.
    k, d = 16, 7405
    t, u = (2**k * d - 1) // 3, (2 ** (k - 2) * d - 1) // 3
    assert at(t, 3) == step(u) == 2 ** (k - 3) * d
    assert at(9 * t + 2, k) == 3 ** (k + 1) * d - 1
    assert at(9 * u + 2, k - 2) == 3 ** (k - 1) * d - 1
    v = at(9 * u + 2, k)
    assert tuple(map(tau, [t, u, 9 * t + 2, 9 * u + 2, v, 9 * v + 2])) == (
        102, 100, 113, 192, 176, 95
    )

    # Replay of the single charged path at 2**80 from rStation paper 345.
    t = 1461718235434490904014494
    a, b = pair(t)
    z, y = at(a, 62), at(b, 62)
    assert z == 25673729 and (z - 1) // 128 == 200576
    assert at(3 * z - 1, 208) == at(y, 208) == 1010
    assert all(at(a, j) != at(b, j) for j in range(272))

    # A graph using the first 5j steps distinguishes this false coloring.
    s = 17536
    j = s.bit_length() - 1
    a, b = (path(n) for n in pair(s))
    assert (len(a) - 1, len(b) - 1) == (46, 68)
    assert max(len(a), len(b)) <= 5 * j + 1
    assert 5 in a and 5 not in b
    assert 5 not in path(85) and 85 not in path(5)
    print("Paired clock: both affine identities, two words, two lag controls,")
    print("the 2**80 steering path, and the predecessor-of-5 control passed.")


if __name__ == "__main__":
    main()
