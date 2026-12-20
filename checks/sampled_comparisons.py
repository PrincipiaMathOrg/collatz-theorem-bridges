"""Finite row sampling checks. These matrices are arbitrary bits."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def check(rows, r):
    n, d = len(rows), len(rows[0])
    agree = [sum(row[a] == row[b] for row in rows)
             for a, b in combinations(range(d), 2)]
    loss = 0
    success = 0
    counts = [sum(row[a] == 1 and row[b] == 0 for row in rows)
              for a, b in ((0, 1), (1, 0))]
    for drawn in product(rows, repeat=r):
        columns = tuple(zip(*drawn))
        unique = len(set(columns))
        loss += d-unique
        signed_max = sum(max(prod(1+s*(2*g-1) for s, g in zip(signs, col))
                             for col in columns) for signs in product((-1, 1), repeat=r))
        assert signed_max == (2**r)*unique
        success += int(all(z[0] <= z[1] for z in drawn) or all(z[1] <= z[0] for z in drawn))
    assert max(agree)**r <= loss <= sum(a**r for a in agree)
    assert (n-min(counts))**r <= success <= sum((n-c)**r for c in counts)
    return Q(loss, n**r)


def main():
    two = [(0, 0), (0, 1), (1, 0), (1, 1)]
    three = [(0, 0, 0), (0, 1, 0), (1, 0, 1), (1, 1, 1)]
    for r in range(1, 6):
        assert check(two, r) == Q(1, 2**r)
        assert check(three, r) == 1+Q(1, 2**r)
    for bits in product((0, 1), repeat=6):
        check([bits[:3], bits[3:]], 3)
    print("Sampled patterns: distinct-string counts, sign maxima, and direction bounds passed.")


if __name__ == '__main__':
    main()
