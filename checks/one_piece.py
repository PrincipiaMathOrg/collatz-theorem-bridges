"""Exact checks for one-piece.md. Run Python 3.10+ with assertions enabled."""

from fractions import Fraction
from itertools import product


def root(w):
    """Affine fixed point of a nonempty binary word."""
    p = k = 0
    for j, bit in enumerate(w):
        if bit == '1':
            p = 3 * p + 2**j
            k += 1
    return Fraction(p, 2**len(w) - 3**k)


def slope(bit):
    return Fraction(3 if bit == '1' else 1, 2)


def prefix_products(w):
    p = [Fraction(1)]
    for bit in w:
        p.append(p[-1] * slope(bit))
    return p


def check_comparison(x, y, length, X):
    assert x != y and y.denominator % 2 == 1
    q, d, p = x.denominator, y.denominator, y.numerator
    difference = q * d * (x - y)
    assert difference.denominator == 1
    assert difference.numerator % 2**length == 0
    assert q * (d * X + abs(p)) >= 2**length


def check_short_words():
    cuts = 0
    prefixes = 0
    repeated = 0
    for A in range(3, 10):
        for bits in product('01', repeat=A):
            w = ''.join(bits)
            # One representative of each primitive cyclic word.
            rotations = [w[i:] + w[:i] for i in range(A)]
            if min(rotations) != w or len(set(rotations)) < A:
                continue
            k = w.count('1')
            gamma = Fraction(3**k, 2**A)
            if k == 0 or gamma >= 1:
                continue
            prefixes_w = prefix_products(w)
            best = min(range(A), key=prefixes_w.__getitem__)
            phases = [root(r) for r in rotations]
            assert len(set(phases)) == A
            assert len({x.denominator for x in phases}) == 1
            q = phases[0].denominator
            bounds = []
            for i, r in enumerate(rotations):
                M = max(prefix_products(r[::-1]))
                assert i != best or M == 1
                X = k * M / (2 * (1 - gamma))
                x = phases[i]
                assert 0 < x <= X
                bounds.append(X)
                cuts += 1
                for length in range(1, A):
                    prefix = r[:length]
                    check_comparison(x, root(prefix), length, X)
                    # A second odd-denominator comparison. Prescribe a
                    # negative terminal point and use the inverse branches.
                    y = Fraction(-1, 5)
                    for bit in prefix[::-1]:
                        y = (2 * y - 1) / 3 if bit == '1' else 2 * y
                    check_comparison(x, y, length, X)
                    prefixes += 1
            for i, r in enumerate(rotations):
                for j, s in enumerate(rotations[:i]):
                    L = next(t for t in range(A) if r[t] != s[t])
                    if L:
                        delta = q * (phases[i] - phases[j])
                        assert delta.denominator == 1 and delta.numerator % 2**L == 0
                        assert q * max(bounds[i], bounds[j]) >= 2**L
                        repeated += 1
    print(f'Checked {cuts} cuts, two comparisons at each of {prefixes} '
          f'prefixes, and {repeated} repeated prefixes.')


def check_family():
    n = 600
    assert 4**3 * 2**2 > 3**5 and 4 * 2 < 3 * 3
    assert 2**(2*n - 3) > (n * (1 + n * (1 + 1200 * (3*n)**14)))**3
    assert (n + 1)**48 < 4 * n**48
    assert 4**(2*n - 9) > (2*n)**3 and 4**2 * n**3 > (n+1)**3
    g = 1 - Fraction(1, 10**7)
    assert g*g * (1 - Fraction(2, 3)**2) > 10**6 * (1-g)
    assert Fraction(3, 2) * Fraction(3, 4)**2 < 1

    count = 0
    for n in range(6, 11):
        # Find floor(n c) by integer comparison with (4/3)^n.
        a = max(i for i in range(n+1) if 3**(n+i) < 4**n * 2**i)
        assert 3*a > 2*n - 3 and a < n
        seen = set()
        for B in product(('10', '01'), repeat=n-2):
            w = '1' * a + ''.join(B) + '1010'
            A = len(w)
            k = w.count('1')
            assert k == a + n and A == a + 2*n
            rotations = [w[i:] + w[:i] for i in range(A)]
            assert len(set(rotations)) == A
            assert min(rotations) not in seen
            seen.add(min(rotations))
            gamma = Fraction(3**k, 2**A)
            assert Fraction(2, 3) < gamma < 1
            assert max(prefix_products(w[::-1])) == 1
            x = root(w)
            X = k / (2*(1-gamma))
            check_comparison(x, Fraction(-1), a, X)
            assert (1-gamma)*x >= gamma*(1-Fraction(2, 3)**a)
            assert min(root(r) for r in rotations) >= gamma*x
            count += 1
        assert len(seen) == 2**(n-2)
    print(f'Checked constants and {count} small words with free pairs.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to keep assertions enabled.')
    check_short_words()
    check_family()
