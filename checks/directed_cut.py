"""Exact controls for the directed S72 reduction. No asymptotic claim."""
from collections import defaultdict, deque
from itertools import product


def step(z):
    return z // 2 if z % 2 == 0 else (3 * z + 1) // 2


def small_queries():
    total = strict = 0
    for j in range(8, 19):
        for u in range(1 << (j - 8), 1 << (j - 7)):
            x = 256 * u + 1
            y = 3 * x
            for _ in range(8):
                x, y = step(x), step(y)
            assert (x, y) == (81 * u + 1, 243 * u + 2)
            height = 1
            good = True
            for _ in range(j - 8):
                height += (y % 2) - (x % 2)
                good = good and height > 0
                x, y = step(x), step(y)
            strict += int(good)
            total += 1
    for H in range(1, 11):
        base = 1 << (H - 1)
        r = (-pow(81, -1, base)) % base
        for m in range(1, 100):
            x = 81 * (base * m + r) + 1
            y = 3 * x - 1
            for _ in range(H - 1):
                assert x % 2 == 0 and y % 2 == 1
                x, y = step(x), step(y)
            assert y == 3 ** H * x - 1
    return total, strict


def gate_flow(components, arrows):
    """Components 0 and 2 are the source and target."""
    caps = defaultdict(lambda: defaultdict(int))
    free = len(components) + 1

    def arc(i, j, capacity):
        caps[i][j] += capacity

    for x, c in enumerate(components):
        arc(c, ("in", x), free)
        arc(("in", x), ("out", x), 1)
        arc(("out", x), c, free)
    for x, y in arrows:
        arc(("out", x), ("in", y), free)
    flow = 0
    while True:
        prev = {0: None}
        todo = deque([0])
        while todo:
            u = todo.popleft()
            for v, c in caps[u].items():
                if c and v not in prev:
                    prev[v] = u
                    todo.append(v)
        if 2 not in prev:
            return flow
        u = 2
        while u != 0:
            v = prev[u]
            caps[v][u] -= 1
            caps[u][v] += 1
            u = v
        flow += 1


def min_cover(sites, pairs):
    masks = [(1 << x) | (1 << y) for x, y in pairs]
    return min(a.bit_count() for a in range(1 << sites) if all(a & m for m in masks))


def brute(components, arrows):
    return min(min_cover(len(components), [(x, y) for x, y in arrows
                                           if colors[components[x]] and
                                           not colors[components[y]]])
               for colors in [(1, 0, 0), (1, 1, 0)])


def controls():
    components = [0, 0, 1, 1, 2, 2]
    test = [(0, 2), (1, 3), (2, 4), (3, 5), (4, 0), (5, 1), (3, 1), (0, 5)]
    count = 0
    for selector in product(range(2), repeat=len(test)):
        arrows = [a for a, chosen in zip(test, selector) if chosen]
        assert brute(components, arrows) == gate_flow(components, arrows)
        count += 1
    # All incoming arrows to the required target use one physical landing site.
    for m in range(2, 7):
        components = [0] * m + [1] * m + [2]
        arrows = [(i, m + i) for i in range(m)] + [(m + i, 2 * m) for i in range(m)]
        assert min_cover(len(components), arrows) == m
        assert gate_flow(components, arrows) == brute(components, arrows) == 1
    return count


if __name__ == "__main__":
    total, strict = small_queries()
    checks = controls()
    print(f"Directed cuts passed on {checks} graphs, {strict} strict queries out of {total}")
