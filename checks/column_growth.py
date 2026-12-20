"""Exact endpoint counts. These calculations certify no prediction error bound."""

from itertools import product


def endpoint(x, k, c=1):
    t = 0
    for _ in range(k):
        if x % 2:
            t += 1
            x = (3*x + c)//2
        else:
            x //= 2
    return t, x


def direct(k, c=1, a=0, d=1):
    return {endpoint(a+d*x, k, c) for x in range(1 << k)}


def extend(row):
    out = [set() for _ in range(len(row)+1)]
    for t, group in enumerate(row):
        g = 3**t
        for y in group:
            out[t].add((y + (y % 2)*g)//2)
            out[t+1].add((3*(y + (1-y % 2)*g)+1)//2)
    return out


def inverse_lengths(t):
    # Independent enumeration of the first legal length for every unit class.
    distances = {}
    step = 0
    mod = 3**t
    while len(distances) < 2*mod//3:
        step += 1
        assert step <= 6*t
        for seq in product((0, 1), repeat=step):
            if sum(seq) != t or not seq[-1]:
                continue
            residue = 0
            power = 1
            for i, odd in enumerate(seq, 1):
                if odd:
                    residue += power*pow(2, -i, mod)
                    power *= 3
            distances.setdefault(residue % mod, step)
    return distances


def main():
    sets = [{0}]
    rows = []
    lengths = {t: inverse_lengths(t) for t in range(1, 5)}
    assert sorted(lengths[1].values()) == [1, 2]
    for k in range(21):
        if k:
            sets = extend(sets)
        assert all(all(0 <= y < 3**t for y in s) for t, s in enumerate(sets))
        row = [len(s) for s in sets]
        rows.append(row)
        if k <= 11:
            forms = {(t, y) for t, s in enumerate(sets) for y in s}
            assert forms == direct(k)
            assert {(t, y % 3**t) for t, y in direct(k, 5)} == {
                (t, (5*y) % 3**t) for t, y in forms}
            for a, d, w in ((1, 1, 1), (7, 3, 1), (11, 5, 3)):
                projected = {endpoint(a + d*x, k) for x in range((1 << k)*w)}
                assert len(forms)*w <= len(projected) <= (a+d*w)*len(forms)
        for t, costs in lengths.items():
            if t <= k:
                assert sets[t] == {y for y, cost in costs.items() if cost <= k}
    for k, left in enumerate(rows):
        for h, right in enumerate(rows[:21-k]):
            for t, r in enumerate(left):
                for s, q in enumerate(right):
                    assert rows[k+h][t+s] >= r*q
    assert sum(rows[10]) == 438
    assert sum(rows[20]) == 246912
    assert max(rows[20]) == rows[20][12] == 57741
    print("N(10) = 438, N(20) = 246912, R(20,12) = 57741")
    print("All concatenations through depth 20, shortest inverse lengths t = 1..4")


if __name__ == "__main__":
    main()
