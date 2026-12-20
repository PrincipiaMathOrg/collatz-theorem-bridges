"""Integer replay of the near-unit cycle family. Python 3.10+.

Check exact constants in the universal estimates, then a few small words.
The latter check the rational dynamics and do not prove the universal bounds.
"""

from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd


def constants():
    assert 8**8 * 8 > 9**8 * 3
    assert 8**9 * 8 < 9**9 * 3
    n = 200
    k_min = 17 * n**2
    assert 52 * n**2 * (1 + 1200 * (30 * n**2)**14) < 2**(3*n)
    assert (n + 1)**30 < 2 * n**30
    assert 2048 * 2**3647 > 2049 * 3**2301
    assert k_min >= 257 * 2301 and 8 * 257 > 2048
    assert 8 * 2301 > 17 * 955
    assert 9**6 * 10**6 < 8**6 * (10**6 + 2 * k_min)
    assert 8 * k_min > 3 * 10**6
    assert 19 * 3**2 < 4**(8*3) and 4**8 > 4
    assert (Fraction(26, 5) * Fraction(7, 8) * 9 * Fraction(8, 9)**6) > 20
    assert 20 * 50001 - 5 > 10**6
    print("Checked the parameter, phase and denominator constants.")


@lru_cache(maxsize=None)
def floor_h(m):
    """Floor of m log(8/3)/log(9/8) by exact integer comparisons."""
    if m == 0:
        return 0
    lo, hi = 8*m, 9*m
    while hi > lo + 1:
        mid = (lo + hi)//2
        if 9**mid * 3**m < 8**(mid + m):
            lo = mid
        else:
            hi = mid
    assert 9**lo * 3**m < 8**(lo + m)
    assert 9**hi * 3**m > 8**(hi + m)
    return lo


def exponents(n, signs):
    js = [floor_h(i*n) - floor_h((i-1)*n) for i in range(1, n+1)]
    js[0] -= 3
    js[1] += 3
    for i, sign in enumerate(signs, 1):
        js[2*i] += sign
        js[2*i+1] -= sign
    assert js[0] < min(js[1:]) and min(js) > n
    assert sum(js) == floor_h(n*n)
    return js


def check_word(n, signs):
    js = exponents(n, signs)
    blocks = ["110" * j + "100" * n for j in js]
    word = "".join(blocks)
    assert word not in (word + word)[1:-1]
    A, k = len(word), word.count("1")
    J = sum(js)
    assert k == 2*J + n*n and A == 3*(J+n*n)
    assert (word + word[0]).count("11") == J
    assert 17*n*n <= k < 19*n*n and k < A < 2*k
    X, Y = 2**A, 3**k
    assert 8*X < 9*Y and Y < X < 2*Y
    prefixes = [Fraction(1)]
    for j in js:
        prefixes.append(prefixes[-1] * Fraction(9, 8)**j * Fraction(3, 8)**n)
    assert prefixes[-1] == Fraction(Y, X)
    assert min(prefixes) > Fraction(8, 9)**4 and max(prefixes) <= Fraction(9, 8)
    for left, right in product(range(n), repeat=2):
        factor = prefixes[right] / prefixes[left]
        if left > right:
            factor *= prefixes[-1]
        assert factor > Fraction(8, 9)**6

    # W(x) = (3^k x + P)/2^A. Recover the exact initial rational value p/q.
    P = 0
    for i, bit in enumerate(word):
        if bit == "1":
            P = 3*P + 2**i
    D = X - Y
    g = gcd(P, D)
    p, q = P//g, D//g
    assert q * 52 * n * X >= 2**(3*n) * D
    current = p
    for j, block in zip(js, blocks):
        start = current
        for bit in block:
            assert current > (20*n - 5) * q
            assert current % 2 == int(bit)
            current = (3*current + q)//2 if bit == "1" else current//2
        gamma = Fraction(9, 8)**j * Fraction(3, 8)**n
        increase = Fraction(26, 5) * (1 - Fraction(3, 8)**n)
        assert current + 5*q == gamma*(start + 5*q) + increase*q
    assert current == p


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that assertions are enabled.")
    constants()
    count = 0
    for n in range(3, 11):
        for signs in product((-1, 1), repeat=n//2-1):
            check_word(n, signs)
            count += 1
    print(f"Checked {count} small words with 3 through 10 pairs of pieces.")
