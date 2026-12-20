"""Check price tie rules and simultaneous attainability on small directed menus."""
from itertools import product

LOW, HIGH = 4, 7
INF = 99


def key(i, price):
    return (price, 2 if price == LOW else 0, i)


def factors(v):
    if v % 3 == 0 or v % 2048 == 0:
        return 257
    e = (v & -v).bit_length() - 1
    return 65537 if e <= 3 else 2 ** (19 - e) + 1


def threshold(v):
    return 4608 * factors(v) * v


def x02():
    D, M, K = 3 ** 42, 3 ** 83, 2 ** 40
    v0 = (D - 5 + 17 * 2 ** 20) * pow(2 ** 87, -1, D * M) % (D * M)
    assert v0 > 0 and v0 % 2187 == 1989 and v0 % 9 == 0 and v0 % 27 != 0
    q0, rem = divmod(2 ** 20 * (2 ** 67 * v0 - 17) + 5, D)
    assert not rem and q0 % M == 1
    assert threshold(v0) < q0 and 4608 * 257 * D * M < 2 ** 87 * M
    for a, e in zip((4, 6, 8, 10), (2, 1, 1, 3)):
        F = 2 ** (19 - a) + 1
        assert F % (3 ** e) == 0 and F % (3 ** (e + 1)) != 0
    assert K * (4608 * 32769 - 1) > 2 ** 67


def tier_pairs():
    assert len({factors(2 ** i) for i in range(12)}) == 9
    for a in (4, 6, 8, 10):
        for w in (1, 5, 7, 11, 13):
            v = 257 * (2 ** a) * w
            u = factors(v) * (2 ** a) * w
            assert u > v and u % 3 == 0 and threshold(v) == threshold(u)
            assert threshold(v) % 9 == 0


def pair_menus():
    prices = range(LOW, HIGH + 1)
    anchors = [(0, 0, 0), (LOW, 1, 0), (LOW, 3, 0), (5, 3, 0),
               (6, 3, 0), (HIGH, 1, 0), (HIGH, 3, 0)]
    trials = 0
    for a, b, ab, ba in product(anchors + [None], anchors + [None], *([range(2)] * 2)):
        def first(anchor):
            return min((r for r in prices if anchor is not None and anchor < key(1, r)),
                       default=INF)

        def cap(n):
            return n if n <= HIGH else INF

        left, right = first(a), first(b)
        guess = (min(left, cap(right + 1) if ab else INF),
                 min(right, left if ba else INF))
        legal = []
        for x, y in product([*prices, INF], repeat=2):
            if x < INF and not (x >= left or (ab and key(2, y) < key(1, x))):
                continue
            if y < INF and not (y >= right or (ba and key(1, x) < key(2, y))):
                continue
            legal.append((x, y))
        assert guess in legal
        assert all(guess[0] <= x and guess[1] <= y for x, y in legal)
        trials += 1
    return trials


def menus():
    # Vertices 1 and 2 are flexible. Vertex 3 is a physical request at 5.
    arcs = [(x, y) for x in (1, 2, 3) for y in (0, 1, 2, 3) if x != y]
    choices = list(product(range(LOW, HIGH + 1), repeat=2))
    trials = 0
    for mask in range(1 << len(arcs)):
        enabled = [arc for i, arc in enumerate(arcs) if mask & (1 << i)]
        schedules = []
        for p, q in choices:
            keys = [(0, 0, 0), key(1, p), key(2, q), (5, 3, 0)]
            live = {0}
            for x in sorted((1, 2, 3), key=keys.__getitem__):
                if any(x == a and b in live and keys[b] < keys[x] for a, b in enabled):
                    live.add(x)
            schedules.append(({x: keys[x] for x in live}, p, q))
        via_separate = {x for table, _, _ in schedules for x in table}
        best = {x: min(tab[x] for tab, _, _ in schedules if x in tab)
                for x in via_separate}
        assert any(tab == best for tab, _, _ in schedules)
        if set(enabled) == {(1, 3), (3, 1)}:
            # Each is individually earlier for one local choice. Neither has a root.
            assert key(1, LOW) < (5, 3, 0) < key(1, HIGH)
            assert via_separate == {0}
        trials += 1
    return trials


if __name__ == '__main__':
    tier_pairs()
    x02()
    print(f'Checked 20 threshold ties, {pair_menus()} price menus, {menus()} rooted graphs')
