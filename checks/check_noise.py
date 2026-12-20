"""Exact finite controls for docs/arguments/noise.md. Python 3.10+.

Compare modulated carry counts to direct enumeration, verify the empty-run
accounting in both orientations, and enumerate the bucket-noise law.
These finite checks say nothing about limits or basin membership.
"""

from collections import Counter
from itertools import product


def positions(mask):
    return {i for i in range(mask.bit_length()) if mask & (1 << i)}


def signed_sum(h, b, n, m, prefix, left, right):
    counts = [1] * h
    for r in range(n + b):
        a, a2 = (left >> r) & 1, ((right << b) >> r) & 1
        bits = (0, 1) if r < n - m else ((prefix >> (r + m - n)) & 1,)
        nxt = [0] * h
        for c, count in enumerate(counts):
            for u in bits:
                sign = 1 - 2 * ((a2 & c) ^ ((a ^ a2) & u))
                nxt[(c + h * u) // 2] += sign * count
        counts = nxt
    return sum(counts)


def direct(h, b, n, m, prefix, left, right):
    lo = prefix << (n - m)
    numerator = 0
    for z in range(lo, lo + (1 << (n - m))):
        for c in range(h):
            y = (h * z + c) >> b
            exponent = (left & z).bit_count() + (right & y).bit_count()
            numerator += 1 - 2 * (exponent % 2)
    return numerator


def verify_runs(F, extra, left, right, L, d):
    F = {x for x in F if x < L} | {L}
    U = {x for x in extra - F if x < L}
    gap_sum = distance_sum = 0
    paid = set()
    for r in U:
        assert (r in left) != (r in right)
        end = min(x for x in F | U if x > r)
        assert all(x not in left | right for x in range(r + 1, end))
        block = set(range(r, end))
        assert not paid & block
        paid.update(block)
        gap_sum += end - r - 1
        distance_sum += min(x for x in F if x > r) - r
    assert distance_sum <= d * (gap_sum + len(U))
    return gap_sum


def check_modulated():
    cases = 0
    for n, h, b, m, prefix, d in ((4, 3, 1, 1, 1, 1), (5, 3, 2, 1, 0, 2),
                                   (5, 9, 3, 2, 2, 1), (6, 9, 4, 2, 1, 1)):
        offsets = [x for x in range(1 << n) if x.bit_count() <= d]
        for center in range(1 << n):
            for a, z in product(offsets, repeat=2):
                left, right = center ^ a, center ^ z
                num = signed_sum(h, b, n, m, prefix, left, right)
                assert num == direct(h, b, n, m, prefix, left, right)
                L = n - m
                A, B = positions(left), positions(right << b)
                row = verify_runs(A | positions(center << b), positions(z << b),
                                  A, B, L, d)
                col = verify_runs(positions(center) | B, positions(a), A, B, L, d)
                # After squaring, gamma**(2*k) = (1 - 1/h**2)**k.
                for k in (row, col):
                    assert num**2 * (h * h)**k <= (h << L)**2 * (h * h - 1)**k
                cases += 1
    return cases


def check_buckets():
    # X is uniform conditional on the buckets, z and J by the fair signs.
    # Enumerate the resulting flip law without having to enumerate X again.
    for q in (2, 3, 4):
        n = 5
        frequencies = Counter()
        for choices in product(range(q), repeat=n):
            for j in range(q):
                mask = sum(1 << i for i, v in enumerate(choices) if v == j)
                frequencies[mask] += 1
        for mask in range(1 << n):
            assert frequencies[mask] == q * (q - 1)**(n - mask.bit_count())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active")
    print(f"{check_modulated()} signed sums and two-sided empty-run bounds passed")
    check_buckets()
    print("Five-variable bucket laws passed for 2, 3 and 4 buckets")
