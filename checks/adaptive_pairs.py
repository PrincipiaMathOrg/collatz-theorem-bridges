"""Check the small arithmetic identities used in the adaptive pair argument."""

from fractions import Fraction
from itertools import combinations
from math import gcd


def trace(x, steps):
    weight = 0
    for _ in range(steps):
        weight += x % 2
        x = (3*x + 1)//2 if x % 2 else x//2
    return x, weight


def check_prefixes():
    # Bases and odd counts determine affine functions on the full binary class.
    for k, r, w, o in ((2, 1, 1, 1), (3, 2, 1, 1), (22, 34815, 39703, 14)):
        assert trace(r, k) == (w, o)
        assert trace(3*r-1, k) == (3*w-1, o)
    assert 3**14 > 2**22
    assert trace(11, 6) == (5, 3) and trace(32, 6) == (2, 1)
    assert trace(4, 3) == (2, 1) and trace(13, 3) == (5, 1)
    assert trace(1, 1) == (2, 1) and trace(2, 1) == (1, 0)
    assert trace(3, 4) == (2, 2) and trace(8, 4) == (2, 1)


def check_translations():
    def a(x):
        return (3*x+1)/4

    def c(x):
        return (3*x+2)/8

    for x in (Fraction(0), Fraction(1)):
        assert a(c(x)) - c(a(x)) == Fraction(3, 32)
    count = 0
    for d in range(2, 501):
        if gcd(d, 6) != 1:
            continue
        count += 1
        seen, pending = {0}, [0]
        while pending:
            x = pending.pop()
            for y in ((3*x+1)*pow(4, -1, d), (3*x+2)*pow(8, -1, d)):
                if y % d not in seen:
                    pending.append(y % d)
                    seen.add(y % d)
        assert len(seen) == d
    print(f"Three ordered loops, reversal, return and translation, {count} moduli")


def check_steering():
    # Independent residue bitset implementation of the finite input from
    # Svenullrich, n-5b1de89ac5, Section 1.
    m, k = 3**9, 2**14
    offsets = {sum((1 << e)*3**(8-i) for i, e in enumerate(word))
               for word in combinations(range(14), 9)}
    residues = {a % m for a in offsets}
    mask = (1 << m)-1
    bits = sum(1 << r for r in residues)
    differences = 0
    for r in residues:
        differences |= (bits >> r) | ((bits << (m-r)) & mask)
    assert (len(offsets), len(residues), differences.bit_count()) == (2002, 1215, m)
    assert 0 < min(offsets) <= max(offsets) < 32*m
    assert min(k, m-k)*192 > 32*m
    for d in range(2, 192):
        lower_gaps = sorted(range(1, d), key=lambda h: abs(k*d-m*h))
        assert any(a+k*d-m*h in offsets for h in lower_gaps for a in offsets)
    print(f"Steering differences cover all {m} classes, all 190 small gaps checked")


if __name__ == "__main__":
    check_prefixes()
    check_translations()
    check_steering()
