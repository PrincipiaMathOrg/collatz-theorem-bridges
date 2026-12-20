"""Finite controls for the logarithmic obstruction. No floating-point estimates."""
from fractions import Fraction as F
from itertools import product
from math import comb

D = 3 ** 42


def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def constants():
    assert 3 ** 5 < 2 ** 8
    assert (3 ** 11 + 2 ** 17) * 3 ** 30 < D
    assert F(8, 3) ** 3 * F(8, 15) ** 5 < F(97, 100) ** 5
    assert 32 * F(5, 8) ** 29 * F(100, 3) < F(1, 500)
    # The deliberately larger series also bounds exact short partial sums.
    for d in range(31, 60):
        upper = (3 * d - 1) // 5
        total = sum(2 ** a * (1 + 2 ** b) * comb(d - 30 + c, c)
                    for a in range(upper + 1) for b in range(upper + 1 - a)
                    for c in range(upper + 1 - a - b))
        assert F(total, 3 ** d) < 32 * F(5, 8) ** 29 * F(97, 100) ** d


def reverse(word, x):
    for bit in word:
        x = (2 * x - 1) / 3 if bit else 2 * x
    return x


def offsets():
    signatures = set()
    for length in range(12):
        for digits in product((0, 1), repeat=length):
            m = sum(digits)
            z = length - m
            b = -reverse(digits, F(0)) * 3 ** m
            assert b.denominator == 1 and 0 <= b < 3 ** m * 2 ** z
            key = (m, z, b)
            assert key not in signatures
            signatures.add(key)
            assert -reverse(digits, F(-7)) * 3 ** m == 2 ** length * 7 + b
            tail = (1, 0, 1, 1, 0)
            y = -reverse(digits + tail, F(-7)) * 3 ** (m + 3)
            tail_offset = -reverse(tail, F(0)) * 3 ** 3
            assert y == 2 ** len(tail) * (2 ** length * 7 + b) + 3 ** m * tail_offset
    return len(signatures)


def earlier(q, H, c):
    x = D * q - c
    assert (x + 1) % (2 ** H) == 0
    v = x
    for i in range(H + 1):
        assert v == 3 ** i * ((x + 1) // 2 ** i) - 1 and v > 2
        level = {v}
        for _ in range(H + 1):
            nxt = set()
            for w in level:
                if (w + c) % D == 0 and 0 < w < x:
                    return True
                nxt.add(2 * w)
                if w % 3 == 2:
                    nxt.add((2 * w - 1) // 3)
            level = nxt
        v = T(v)
    return False


def lifts():
    count = 0
    for H in range(1, 7):
        for c in (1, 5, 3 ** 11):
            binary = (c - 1) * pow(D, -1, 2 ** H) % (2 ** H)
            for j in range(3 ** H):
                q = 6 ** H + binary + 2 ** H * j
                if q % 3:
                    assert not earlier(q, H, c)
                    count += 1
                if c == 5 and q % 9 == 0 and H >= 3:
                    assert earlier(q, H, c)
    return count


if __name__ == '__main__':
    constants()
    print(f'Checked generating constants, {offsets()} offsets, {lifts()} unit lifts')
