"""Exact finite controls for the phase envelope and selection of scale weights."""
from fractions import Fraction as Q
from itertools import product


def profile(m, x):
    return min(1 - (1-m)/x, 3*m/x)


def phase_checks():
    grid = [Q(i, 16) for i in range(16, 49)]
    count = 0
    for a in range(9):
        m = Q(a, 8)
        assert profile(m, 1) == profile(m, 3) == m
        assert profile(m, 1 + 2*m) == 3*m/(1 + 2*m)
        for x in grid:
            if 0 < m < 1 and 1 < x < 3:
                assert profile(m, x) > m
            for y in grid:
                scale = y/x if y >= x else 3*y/x
                assert 0 <= scale*profile(m, y)-profile(m, x) <= scale-1
                count += 1
    return count


def sampling_checks():
    means = [Q((i*11+7) % 17, 17) for i in range(12)]
    count = 0
    for h in (1, 2, 3, 4, 6):
        for choice in product(range(h), repeat=len(means)//h):
            weights = [h*int(choice[i//h] == i % h) for i in range(len(means))]
            prefixes = [sum(weights[:i])-i for i in range(1, len(means)+1)]
            assert prefixes[-1] == 0 and max(map(abs, prefixes)) <= h-1
            lhs = sum((w-1)*m for w, m in zip(weights, means))
            rhs = sum(p*(x-y) for p, x, y in zip(prefixes, means, means[1:]))
            assert lhs == rhs
            count += 1
    return count


if __name__ == '__main__':
    print(f'Checked {phase_checks()} circular inequalities and {sampling_checks()} scale selections')
