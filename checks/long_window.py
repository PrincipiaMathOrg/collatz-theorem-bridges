"""Finite controls for the two incidence counts. No distributional assumption is tested."""
from collections import Counter
from math import isqrt


def visits(start, cutoff):
    """Record a finite injective prefix, including the initial state if low."""
    n = start
    seen = set()
    low = []
    for t in range(180):
        if n in seen:
            break
        seen.add(n)
        if n <= cutoff:
            low.append(t)
        n = n // 2 if n % 2 == 0 else (3 * n + 1) // 2
    return low


def check(low, J, H, num, den):
    # Synthetic positive rational slope num/den and an integer arrival band.
    A = isqrt(J)
    B = A + H
    multiplicity = Counter()
    overlap = False
    total = 0
    for j in range(J, 2 * J + 1):
        date = 5 * j
        band = [u for u in low if abs(den * u - num * j) <= den * B]
        multiplicity.update(band)
        total += len(band)
        arrivals = [s for s in range(date + 1)
                    if abs(den * (date - s) - num * j) <= den * A]
        # Vary the atom weights. Count each passing arrival only once.
        weight = {s: 1 + (s % 3) for s in arrivals}
        passing = set()
        for u in low:
            eligible = [s for s in arrivals if date <= s + u < date + H]
            assert len(eligible) <= H
            if eligible:
                assert u in band
                overlap |= bool(passing.intersection(eligible))
                passing.update(eligible)
        assert len(passing) <= len(band) * H
        assert sum(weight[s] for s in passing) <= len(band) * H * max(weight.values())
    cap = 1 + 2 * den * B // num
    assert max(multiplicity.values(), default=0) <= cap
    assert sum(multiplicity.values()) == total <= len(low) * cap
    return total, overlap


if __name__ == "__main__":
    cases = incidences = overlaps = 0
    for n in (7, 27, 97):
        for R in (2, 16, 100):
            low = visits(n, R)
            for J in (16, 36, 64, 100):
                for H in (1, 3, 9, 13):
                    for a, b in ((1, 5), (2, 7)):
                        count, overlap = check(low, J, H, a, b)
                        cases += 1
                        incidences += count
                        overlaps += int(overlap)
    assert overlaps and incidences
    print(f"{cases} window controls, {incidences} incidences, {overlaps} overlapping cases")
