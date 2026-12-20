"""Finite controls for the two-date and weighted-visit arguments. No asymptotic claims."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def trajectory(n, t):
    xs = [n]
    for _ in range(t):
        n = n // 2 if n % 2 == 0 else (3 * n + 1) // 2
        xs.append(n)
    return xs


def phase_check():
    cases = 0
    for period in range(1, 12):
        for bits in product(range(2), repeat=period):
            # Only use the necessary ratio inequality, not an assumed real cycle.
            odds = sum(bits)
            if 2 ** period * 3 ** odds >= 10 ** odds:
                continue
            assert 2 * odds > period
            for h in range(period):
                assert any(bits[i] and bits[(i + h) % period] for i in range(period))
                cases += 1
    # Three arbitrary dates can cover the abstract pattern 110.
    assert 2 ** 3 * 3 ** 2 < 10 ** 2
    assert all(any((i + h) % 3 == 2 for h in range(3)) for i in range(3))
    return cases


def weighted_visit_check():
    inputs = [trajectory(x, 95) for x in range(1, 513)]
    cases = 0
    dates = [2, 5, 14, 22, 46, 54, 92]
    for menu in combinations(dates, 3):
        for w in ((1, 1, 1), (1, 3, 1), (11, 1, 2)):
            for R in (8, 26, 105):
                total = 0
                counts = Counter()
                largest_visit_count = 0
                for path in inputs:
                    low = [2 < n <= R for n in path]
                    transient = [n for n in path if n > 2]
                    assert len(set(transient)) == len(transient)
                    largest_visit_count = max(largest_visit_count, sum(low))
                    for t, weight in zip(menu, w):
                        counts[t] += low[t]
                        total += weight * low[t]
                mean = F(total, len(inputs) * sum(w))
                assert mean <= F(max(counts.values()), len(inputs))
                assert mean <= F(max(w) * largest_visit_count, sum(w))
                cases += 1
    return cases


def two_date_check():
    paths = [trajectory(n, 64) for n in range(1, 257)]
    for a, b in combinations((2, 7, 21, 34, 63), 2):
        for i in range(0, len(paths), 4):
            block = paths[i:i + 4]
            outputs = {(p[a], p[b]) for p in block}
            if len({p[a] for p in block}) == 1:
                assert len(outputs) == 1
            for p in block:
                good = [p[t] == 1 or (p[t] % 2 == 0 and p[t] <= 26) for t in (a, b)]
                assert (sum(good) >= 1) == (F(sum(good), 2) >= F(1, 2))


if __name__ == '__main__':
    two_date_check()
    print(f'Checked shared-date blocks, {phase_check()} phase shifts and {weighted_visit_check()} weighted menus')
