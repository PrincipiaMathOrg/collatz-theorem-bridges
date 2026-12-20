"""Small graph controls for first connecting prices, plus three affine ray checks."""
from itertools import permutations, combinations


def component(graph, x):
    seen = {x}
    while True:
        other = seen | {v for a, b in graph for u, v in ((a, b), (b, a)) if u in seen}
        if other == seen:
            return seen
        seen = other


def anchored(edge, graph):
    a, b = edge
    first = component(graph, 0)
    last = component(graph, 3)
    return (a in first and b in last) or (a in last and b in first)


def advance(graph, order):
    graph = set(graph)
    assert 3 not in component(graph, 0)
    for edge in order:
        if 3 in component(graph | {edge}, 0):
            assert anchored(edge, graph)
            return edge, graph
        graph.add(edge)
    raise AssertionError('schedule never connects the terminals')


def graph_control():
    edges = [(0, 1), (1, 2), (2, 3), (0, 2), (1, 3)]
    issuers = edges[:3]
    tests = 0
    for first in permutations(edges):
        b, strict_v = advance(set(), first)
        for second in permutations(edges):
            a, strict = advance(strict_v, second)
            assert anchored(a, strict) and anchored(b, strict)
            assert 3 not in component(strict, 0)
            # The issuer list has its own path. In this abstract test
            # retain all distinct edges outside the strict sets.
            red = [e for e in issuers if e not in strict]
            for order in permutations(red):
                c, extended = advance(strict, order)
                assert all(anchored(e, extended) for e in (a, b, c))
                assert 3 not in component(extended, 0)
                for edge in (a, b, c):
                    assert 3 in component(extended | {edge}, 0)
                tests += 1
    # Two effective edges at the same price may be required in series.
    series = [(0, 1), (1, 3)]
    assert 3 in component(series, 0)
    assert not any(anchored(e, set()) for e in series)
    # A prescribed label can fail first without an anchoring path.
    # Let 0 and 1 be true, 2 and 3 false. Both price schedules use
    # (1,2) first, but its ends are isolated from the terminals.
    label = [True, True, False, False]
    assert label[1] != label[2] and not anchored((1, 2), set())
    return tests


def step(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def trace(x, slope, count):
    """y(k) = x + slope*k. Even slope fixes the next parity for every k."""
    yield x, slope
    for _ in range(count):
        assert slope % 2 == 0
        slope = slope // 2 * (3 if x % 2 else 1)
        x = step(x)
        yield x, slope


def arithmetic_control():
    # Identities of affine functions of r for d = 144r + 10.
    assert list(trace(10, 144, 4))[-1] == list(trace(1, 18, 1))[-1] == (2, 27)
    H = 196609
    slope = (1 << 179) * 3**18
    examples = [
        # source row, buyer intercept, offset, divisor
        (13417, 206583226539521531600812933003406772969393413616330730846302682, 14, 16),
        (14242, 5019418297229731614448962618473881305345289088458205102247898, 14, 16),
        (12558, 85190053502756453028007081822388877363449181511846418521144282, 30, 32),
    ]
    for row, b, offset, divisor in examples:
        n, rem = divmod(27 * b - offset, divisor)
        assert rem == 0 and 27 * slope % divisor == 0
        ns = 27 * slope // divisor
        assert b % 144 == 10 and slope % 144 == 0
        g = (ns & -ns).bit_length() - 1
        upper = list(trace(9 * b - 1, 9 * slope, 179))[-1]
        assert upper == list(trace(n, ns, g))[-1], row
        assert any(H * x <= b and H * w <= slope for x, w in trace(b, slope, 151)), row


if __name__ == '__main__':
    arithmetic_control()
    print(f'Checked {graph_control()} price orders, tie and label obstructions, and three affine rays')
