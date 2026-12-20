"""Small exact checks for the sparse-scale argument. No asymptotic rate is tested."""

from fractions import Fraction
from math import log2


def power(a, s):
    return Fraction(3**a, 2**s)


def slope_path(left, right, target):
    """Interpolate by 3 and 1/2 or their inverses, staying close to target."""
    a, s = left
    p, t = right
    if a > p or (a == p and s > t):
        return list(reversed(slope_path(right, left, target)))
    out = [left]
    while a < p or s != t:
        if s > t:
            s -= 1
        elif a < p and (s == t or power(a, s) <= target):
            a += 1
        else:
            s += 1
        out.append((a, s))
    return out


def local_checks(x, a, s, p, t):
    if a > p or s > t:
        return local_checks(x, p, t, a, s)
    v = x*3**a // 2**s
    w = x*3**p // 2**t
    if p == a:
        assert t == s+1 and w == v//2
        return [v-1] if v % 2 else []
    assert p == a+1 and t == s
    assert 3*v <= w <= 3*v+2
    assert (3*(2*v+1)+1)//2 == 3*v+2
    return [2*v, 3*v, 3*v+1]


def main():
    tested = late = latest = 0
    for n, k in ((11, 8), (13, 8)):
        target = Fraction(2**k, 2**n)
        p = int((n-k)/(2-log2(3)))  # approximate centre only
        for r in (Fraction(1), Fraction(7, 4)):
            t = 0
            while r*power(p, t) >= 2*target:
                t += 1
            next_r = r*power(p, t)/target
            assert 1 <= next_r < 2
            for j in range(2**n, 2**(n+1)):
                x = int(r*j)
                y, a, b = x, 0, 0
                for s in range(1, 13*n+1):
                    odd = y % 2
                    y = (3*y+1)//2 if odd else y//2
                    a += odd
                    b = (3*b if odd else b) + odd*2**(s-1)
                    if power(a, s) <= target:
                        break
                else:
                    continue
                tested += 1
                late += int(s > n)
                latest = max(latest, s)
                assert 2**s*y == 3**a*x+b
                assert target/2 < power(a, s) <= target
                assert 0 <= 2*b <= s*2**s
                positions = list(range(x*3**a // 2**s, y))
                path = slope_path((a, s), (p, t), target)
                assert path[0] == (a, s) and path[-1] == (p, t)
                for left, right in zip(path, path[1:]):
                    assert target/2 <= power(*left) <= 3*target
                    positions += local_checks(x, *left, *right)
                z = int(next_r * j * target)
                assert 0 <= z-x*3**p // 2**t <= 1
                positions.extend(range(x*3**p // 2**t, z))
                assert all(2**(k-2) <= v < 2**(k+6) for v in positions)
    assert (tested, late, latest) == (20480, 13159, 143)
    print(f"{late} crossings after the first n bits, latest at {latest}")
    print(f"First crossings, balanced slopes and adjacent test locations on {tested} inputs")


if __name__ == "__main__":
    main()
