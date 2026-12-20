"""Exact integer lifting checks. Finite tests of the equivalence, with no frequency inference."""


def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def decisions(n, count):
    y = n
    j = 0
    results = {}
    for q in range(1, count + 1):
        while not y % 2:
            y = T(y)
            j += 1
        y = T(y)
        j += 1
        a = (3 ** q).bit_length()
        k = max(0, a - j)
        assert (y >= n * 2 ** k) == (y >= n and 2 ** a * n <= 2 ** j * y)
        assert 3 ** q * (3 * n + 1) <= 3 * 2 ** j * y
        results[q] = (k, y >= n * 2 ** k)
    return results


def search(n, count, cap):
    yes = set()
    for k in range(cap + 1):
        x = n * 2 ** k
        y, s, q = x, 0, 0
        while q <= count:
            q += y % 2
            s += 1
            y = T(y)
            if 0 < q <= count and 3 ** q < 2 ** s and y >= x:
                yes.add(q)
    return yes


if __name__ == "__main__":
    count = 24
    positives = cases = 0
    for n in range(3, 201):
        bits = decisions(n, count)
        observed = search(n, count, max(k for k, _ in bits.values()) + 2)
        assert observed == {q for q, (_, a) in bits.items() if a}
        positives += len(observed)
        cases += count
    assert positives > 0
    assert 24 * 20 > 19 * 25
    print(f"Checked {cases} odd-count decisions including {positives} positive events")
