"""Arithmetic controls for free-remainders.md, with small exact replays."""

from fractions import Fraction
from itertools import combinations
from math import comb


def constants():
    assert 2*4096 < 3*2966 and 5*2301 > 3*3647
    assert 5*16*(12+1) <= 2**12
    assert 2*3**2 > 4**2 and 3**2 > 2**3
    assert 10**2 * 4096 > 601**2
    for A in (4096, 4097, 8191, 8192, 9999, 10**6):
        a = (A**16-1).bit_length()
        assert 5*a <= A and A**16 <= 2**a < 2*A**16
        assert 2+A*(1+1200*A**14) < 2*601*A**15
        assert A**8 * 2**a <= 3**a
    print('Checked the parameter and growth inequalities.')


def rotation(r, j):
    return r[j:] + r[:j]


def canonical(r):
    return min(rotation(r, j) for j in range(len(r)))


def products(r):
    p = [Fraction(1)]
    for b in r:
        p.append(p[-1] * Fraction(3 if b == '1' else 1, 2))
    return p


def check_case(m, w, a):
    # The small run lengths here test the construction independently of
    # the asymptotic choice of a. They need not give a useful cutoff.
    A, k = m+a, w+a
    gamma = Fraction(3**k, 2**A)
    assert gamma < 1 and 2*w >= m and 3*w < 2*m
    excluded = 0
    classes = {}
    for support in combinations(range(m), w):
        r = ''.join('1' if i in support else '0' for i in range(m))
        if '1'*a in r+r:
            excluded += 1
            continue
        p = products(r)
        i = min(range(m), key=p.__getitem__)
        rotated = rotation(r, i)
        assert rotated[-1] == '0' and max(products(rotated[::-1])) == 1
        u = '1'*a + rotated
        assert max(products(u[::-1])) == 1
        assert u not in (u+u)[1:-1]
        key = canonical(u)
        assert classes.setdefault(key, canonical(r)) == canonical(r)
        p = 0
        for j, b in enumerate(u):
            if b == '1':
                p = 3*p + 2**j
        x = Fraction(p, 2**A - 3**k)
        assert (1-gamma)*x >= gamma*(1-Fraction(2, 3)**a)
        q = x.denominator
        assert q * (1+k/(2*(1-gamma))) >= 2**a
    assert excluded <= comb(m, w) * m * Fraction(w, m)**a
    assert len(classes)*m >= comb(m, w)-excluded
    assert comb(m, w)*2**a >= comb(A, k)
    return len(classes)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to keep assertions enabled.')
    constants()
    total = sum(check_case(*args) for args in
                [(6, 3, 2), (8, 4, 2), (10, 5, 3), (12, 6, 4),
                 (14, 7, 4), (15, 8, 3)])
    print(f'Checked {total} small cyclic words reconstructed from free remainders.')
