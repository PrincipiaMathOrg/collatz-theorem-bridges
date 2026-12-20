"""Finite controls for equal clocks with displaced phases, using exact ratios."""
from fractions import Fraction as Q


def step(x):
    return x // 2 if x % 2 == 0 else (3*x + 1) // 2


def to_target(n, r, limit):
    """Stop at the first visit to r. Return the path and exp(c(n))."""
    path = [n]
    factor = Q(1)
    while path[-1] != r:
        x = path[-1]
        assert len(path) <= limit and x > r
        if x % 2:
            factor *= Q(3*x + 1, 3*x)
        path.append(step(x))
    return path, factor


def check_pair(r):
    h = next(h for h in range(3, 9) if 2**h*r % 9 == 4)
    q = (2**h*r - 1) // 3
    assert q > r and q % 6 == 1
    # The two paths pass 64r and 64q respectively before or at arrival there.
    x, y = 64*q + 21, 64*q
    px, cx = to_target(x, r, h + 6)
    py, cy = to_target(y, r, h + 6)
    assert 64*r in px and 64*q in py
    assert len(px) == len(py) == h + 7
    assert cx**10 < cy == Q(3*q + 1, 3*q)
    assert Q(x, y) == cy/cx

    # Both inputs lie in the same shell. Put the rising edge between them.
    R = 1 << (y.bit_length() - 1)
    edge = Q(x+y, 2)
    assert R < y < edge < x <= 3*R
    # Test the log-circle arc (edge, 2*edge) modulo multiplication by 3.
    assert edge < x < 2*edge < 3*y < 3*edge


if __name__ == '__main__':
    targets = [r for r in range(5, 1000, 2) if r % 3]
    for r in targets:
        check_pair(r)
    print(f'Checked {len(targets)} equal-clock pairs with displaced phases')
