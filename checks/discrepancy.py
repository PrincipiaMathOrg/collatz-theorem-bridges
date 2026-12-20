"""Small integer controls for the sampling and first-arrival arguments.

No asymptotic inequality or Collatz conjecture is verified by these examples.
"""

from itertools import product


def advance(n, steps):
    odd = 0
    for _ in range(steps):
        if n % 2:
            n = 3 * n + 1
            odd += 1
        n //= 2
    return n, odd


def balanced(n, offset, steps):
    return advance(n, steps) == advance(n + offset, steps)


def cylinders():
    """Check the actual conditioned parity histories and full-period counts."""
    runs = 0
    even_step_obstruction = False
    for q in (1, 2, 3, 4, 6, 7, 8, 12, 15, 20, 24):
        low = (q & -q).bit_length() - 1
        for first in range(1, q + 1):
            head, odd = advance(first, low)
            step = 3**odd * (q >> low)
            assert step % 2 == 1
            t = 5
            period = 1 << t
            assert len({(head + i * step) % period for i in range(period)}) == period
            if q % 2 == 0:
                assert len({(first + i * q) % period for i in range(period)}) < period
                even_step_obstruction = True
            for h in (1, 2, 5):
                for i in range(period + h):
                    assert advance(first + i * q, low) == (head + i * step, odd)
                observed = [
                    balanced(first + i * q, h * q, low + t) for i in range(period)
                ]
                expected = [balanced(n, h * step, t) for n in range(1, period + 1)]
                assert sum(observed) == sum(expected)
                for i, merged in enumerate(observed):
                    assert merged == expected[(head + i * step - 1) % period]
                runs += 1
    assert even_step_obstruction
    return runs


def weights():
    """Check prefix summation and block averaging for arbitrary Boolean labels."""
    runs = 0
    for size in range(1, 7):
        for bits in product((0, 1), repeat=size):
            variation = sum(abs(x - y) for x, y in zip(bits, bits[1:]))
            # Raw nonnegative weights. Scale the centered identity by their sum.
            for raw in product((0, 1, 2), repeat=size):
                total = sum(raw)
                if not total:
                    continue
                prefix = 0
                maximum = 0
                by_parts = 0
                for i, weight in enumerate(raw):
                    prefix += size * weight - total
                    maximum = max(maximum, abs(prefix))
                    if i + 1 < size:
                        by_parts += prefix * (bits[i] - bits[i + 1])
                centered = sum((size * a - total) * b for a, b in zip(raw, bits))
                assert prefix == 0 and centered == by_parts
                assert abs(centered) <= maximum * variation
                pair_total = 2 * sum(bits) * (size - sum(bits))
                assert abs(centered) <= max(raw) * pair_total
                runs += 1
    return runs


def suffix_inputs():
    """Check the two possible appended odd inputs, including even targets."""
    count = 0
    for w in range(2, 151):
        if w % 3 == 0:
            continue
        e, other = [j for j in range(2, 14) if (2**j * w) % 9 == 4]
        assert other == e + 6
        for j in (e, other):
            a = (2**j * w - 1) // 3
            assert a > w and a % 6 == 1
            assert advance(a, 1) == (2 ** (j - 1) * w, 1)
            assert advance(a, j) == (w, 1)
            count += 1
    return count


if __name__ == "__main__":
    print(cylinders(), "complete progression periods")
    print(weights(), "exact weighting identities")
    print(suffix_inputs(), "admissible predecessor constructions")
