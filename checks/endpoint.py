"""Exact finite controls for the uniform endpoint estimates. Python standard library."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product


def T(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def push(masses, step=T):
    target = Counter()
    for x, m in masses.items():
        target[step(x)] += m
    return target


def tv(a, b):
    assert sum(a.values()) == sum(b.values())
    return sum(abs(a[i] - b[i]) for i in a.keys() | b.keys()) / 2


def law(row):
    return Counter({v: Q(c, len(row)) for v, c in Counter(row).items()})


def real_couplings():
    checks = 0
    for j in range(2, 10):
        R = 2 ** j
        row = list(range(1, 3 * R + 1))
        for _ in range(5 * j + 1):
            nxt = [T(n) for n in row]
            p = law(row[:R])
            mismatch = sum(x != y for x, y in zip(row, row[1:]))
            # Pair 2a with 2a−1. The odd output is T^t(3a−1).
            assert nxt[1:2 * R:2] == row[:R]
            assert nxt[:2 * R:2] == row[1::3]
            assert tv(p, law(nxt[:2 * R])) <= Q(mismatch, R)
            assert tv(p, law(row)) <= Q(2 * mismatch, R)
            row = nxt
            checks += 1
    return checks


def finite_laws():
    # All functions on four points. Includes cycles and nonempty transient tails.
    count = occupation = 0
    states = range(4)
    base = Counter({i: Q(i + 1, 10) for i in states})
    for graph in product(states, repeat=4):
        step = graph.__getitem__
        err = tv(base, push(base, step))
        for mask in range(1, 16):
            target = {i for i in states if mask >> i & 1}
            mass = sum(base[i] for i in target)
            layer = set(target)
            seen = set(target)
            for k in range(1, 6):
                layer = {i for i in states if step(i) in layer}
                if layer & seen:
                    break
                seen.update(layer)
                assert mass <= Q(1, k + 1) + err
                count += 1
            for H in (3, 5):
                def visits(x):
                    for _ in range(H):
                        yield int(x in target)
                        x = step(x)

                J = max(sum(visits(x)) for x in states)
                V = [sum(Q(H - i, H) * v for i, v in enumerate(visits(x)))
                     for x in states]
                for x in states:
                    assert 0 <= V[x] <= J
                    assert V[x] - V[step(x)] == int(x in target) - Q(sum(visits(step(x))), H)
                assert mass <= Q(J, H) + J * err
                occupation += 1
    return count, occupation


def finite_lists():
    # Any finite directed cycle entirely in this sample would have to include 1.
    for j in range(2, 25):
        R = 1
        while (R + 1) ** 25 <= j ** 13:
            R += 1
        sites = {1} | set(range(2, R + 1, 2))
        for x in sites:
            seen = set()
            while x in sites and x not in seen:
                seen.add(x)
                x = T(x)
            if x in sites:
                assert x in (1, 2)
    assert 13 * 19 * 2 < 25 * 20
    assert 125 ** 51 < 2 ** 50 * 64 ** 51
    # At t=0 an arbitrary no-return set need not have small mass.
    assert len({n for n in range(1, 601) if n % 6 == 3}) == 100


if __name__ == "__main__":
    periods = real_couplings()
    bounds, occupations = finite_laws()
    finite_lists()
    print(f"Passed {periods} shortcut couplings, {bounds} nonreturn and "
          f"{occupations} finite occupation tests")
