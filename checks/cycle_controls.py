"""Exact replay of the examples and short-word controls in the cycle arguments.

Use Python 3.10+ with assertions enabled. All comparisons are integer or rational.
This is a finite check. It cannot certify the proposed asymptotic estimates.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd


def primitive(word):
    return word not in (word + word)[1:-1]


@lru_cache(None)
def affine(word):
    """Return X,Y,P in B(x) = (Y*x+P)/X for the prescribed shortcut bits."""
    X, Y, P = 1, 1, 0
    for bit in word:
        if bit == "1":
            P, Y = 3 * P + X, 3 * Y
        X *= 2
    return X, Y, P


def prefix_sum(word):
    k = word.count("1")
    indices = (i for i, bit in enumerate(word) if bit == "1")
    return sum(2**s * 3**(k - j - 1) for j, s in enumerate(indices))


@lru_cache(None)
def C(word):
    X, Y, P = affine(word)
    return Fraction(P, X - Y)


@lru_cache(None)
def term(block, connector):
    """Fixed point C and its image B* at the end of the connector."""
    fixed = C(block)
    X, Y, P = affine(connector)
    return fixed, (Y * fixed + P) / X


def norm(x):
    return max(abs(x.numerator), x.denominator)


def minimum(word):
    rotations = [C(word[i:] + word[:i]) for i in range(len(word))]
    m = min(rotations)
    p, q = m.numerator, m.denominator
    assert gcd(6, p * q) == 1
    assert all(x.denominator == q for x in rotations)
    assert word[rotations.index(m)] == "1"
    return p, q


def short_checks():
    words = splits = 0
    for A in range(3, 12):
        for bits in product("01", repeat=A):
            word = "".join(bits)
            k = word.count("1")
            X, Y, P = affine(word)
            assert P == prefix_sum(word)
            if not (k < A < 2 * k and X > Y and primitive(word)):
                continue
            words += 1
            p, q = minimum(word)
            assert q == (X - Y) // gcd(X - Y, P)
            for i in range(1, A):
                for j in range(i, A):
                    for h in range(j + 1, A + 1):
                        U, E, V, F = word[:i], word[i:j], word[j:h], word[h:]
                        c1, b1 = term(U, E)
                        c2, b2 = term(V, F)
                        x, y, _ = affine(U + E)
                        z2, z3 = Fraction(x, y), Fraction(X, Y)
                        assert z2 * b1 - c1 + z3 * b2 - z2 * c2 == Fraction(P, Y)
                        assert b1 != c2 or b2 != c1
                        L, B = min(len(U), len(V)), max(len(E), len(F))
                        H = max(norm(c1), norm(c2))
                        assert 2 ** (5 * L) <= 2 ** (3 * B) * (H * (p + q)) ** 8
                        T = abs(b1 - c2) + abs(b2 - c1)
                        assert T > 0 and T * 2**B <= 6 * H * 3**B
                        # The first forward block has slope y/x. Rotate at its
                        # exit if y/x is the smaller of the two prefix products.
                        block, fixed = (V, c2) if y < x else (U, c1)
                        assert (X * q * fixed.denominator * T.numerator >=
                                (X - Y) * 2**len(block) * T.denominator)
                        splits += 1
    print(f"Checked {words} oriented primitive words and {splits} two-piece cuts.")


def factor_checks():
    for t in range(1, 21):
        s, b, a = 3 * t, 2 * t, 5 * t
        U = "1" * s + "0" * b
        V = "0" * b + "1" * s
        word = U + V + V + U
        assert primitive(word)
        assert (word + word[0]).count("01") == 3
        X, Y = 2**a, 3**s
        x, y, P = affine(word)
        assert (x, y) == (X**4, Y**4)
        assert P == prefix_sum(word)
        assert P == affine(U)[2] * (Y**3 + X**3) + affine(V)[2] * (X * Y**2 + X**2 * Y)
        assert gcd(x - y, P) % (X + Y) == 0
        assert X + Y > 2 ** (len(word) // 4)
        for r in range(1, 8):
            x, y, P = affine(U * r)
            common, rem = divmod(x - y, X - Y)
            assert rem == 0 and gcd(x - y, P) % common == 0
    print("Checked 20 primitive three-valley examples and 140 powers.")


def cut_example():
    assert Fraction(9, 8)**8 < Fraction(8, 3) < Fraction(9, 8)**9
    for n in range(1, 21):
        j = 8 * n
        while 9 ** (j + 1) * 3**n < 8 ** (j + n + 1):
            j += 1
        assert 8 * n <= j < 9 * n
        U, V = "110" * j, "100" * n
        assert primitive(U + V)
        assert C(U) == -5 and C(V) == Fraction(1, 5)
        X, Y, _ = affine(U + V)
        assert 8 * X < 9 * Y and X > Y

    n = 600
    L, H, k, A = 3 * n, 5, 19 * n, 30 * n
    assert 10**8 * 2 ** (5 * L) > k**4 * (H * (1 + 400 * k * A**14))**8
    assert (n + 1)**124 < 2 * n**124
    print("Checked the cut example and its integer threshold at n = 600.")


def higher_abc_checks():
    assert 400 * 2**14 * 6**33 < 10**34
    base = "11100"
    p, q = minimum(base)
    assert (p, q) == (19, 5)
    assert [C(base[i:] + base[:i]) for i in range(3)] == [Fraction(x, 5) for x in (19, 31, 49)]
    word = base * 1000
    k, A = word.count("1"), len(word)
    assert not primitive(word) and C(word) == Fraction(p, q)
    radical = 2 * 3 * 5 * 19
    assert (k * 2**A * p)**32 > 3 ** (32 * k) * radical**33
    assert 100 * q**2 < k
    print("Checked the height constants and failure of (H) without primitivity.")


def rotated_example():
    count = 0
    for n in range(3, 9):
        for bits in product("01", repeat=n):
            if not primitive("".join(bits)):
                continue
            pieces = [u for bit in bits for u in ("110" * (n + 1 + int(bit)), "100" * n)]
            word = "".join(pieces)
            A, k = len(word), word.count("1")
            X, Y, _ = affine(word)
            assert k < A < 2 * k and primitive(word) and 2 * Y < X
            fixed = [C(u) for u in pieces]
            assert max(map(norm, fixed)) == 5
            assert min(map(len, pieces)) == 3 * n
            assert sum(abs(x - y) for x, y in zip(fixed, fixed[1:] + fixed[:1])) == Fraction(52 * n, 5)
            q = C(word).denominator
            assert q * 52 * n * X >= 2**(3 * n) * (X - Y)
            assert q * 104 * n > 2**(3 * n) > 104 * n
            count += 1
    print(f"Checked {count} primitive strings in the growing-piece family.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that assertions are enabled.")
    higher_abc_checks()
    factor_checks()
    cut_example()
    rotated_example()
    short_checks()
