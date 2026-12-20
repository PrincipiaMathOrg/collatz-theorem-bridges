"""Small controls for the inverse-tree comparison. No hypothesis of a failed site."""
from fractions import Fraction


def step(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def strip(n):
    d = n + 1
    for p in (2, 3):
        while d % p == 0:
            d //= p
    return d


def ternary_order(n):
    k = 0
    while n % 3 == 0:
        k += 1
        n //= 3
    return k


def preimages(n):
    yield 2 * n, 0
    if n % 3 == 2:
        yield (2 * n - 1) // 3, 1


def tree_test(h, L, Z):
    x = 3 ** h * Z - 1
    layer = [(x, 3 ** h - 1, 0, Fraction(1))]
    checked = 0
    for v in range(1, L + 1):
        new = []
        for t, small, e, distortion in layer:
            assert t % 3 == small % 3
            for (y, parity), (r, p) in zip(preimages(t), preimages(small)):
                assert p == parity and step(y) == t and step(r) == small
                E = e + p
                D = distortion if p else distortion * Fraction(y + 1, y + 2)
                assert (y - r) * 3 ** E == 2 ** v * 3 ** h * (Z - 1)
                assert (y + 1) * 3 ** E == D * 2 ** v * (x + 1)
                assert ternary_order(r + 1) == ternary_order(y + 1)
                assert strip(y) >= Z
                if y % 2 == 0:
                    assert strip(y) > Z
                    assert D < 1
                checked += 1
                new.append((y, r, E, D))
        layer = new
    return checked


def main():
    paths = roots = 0
    for L in range(1, 16):
        d = 1
        while d <= 2 ** L:
            d *= 3
        for h in range(1, 7):
            u = (2 * 3 ** h).bit_length()
            # Solve 3^h Z = 1 mod 2^u and Z = 1 mod d.
            a = ((pow(3 ** h, -1, 2 ** u) - 1) * pow(d, -1, 2 ** u)) % (2 ** u)
            for j in range(2):
                Z = 1 + d * (a + j * 2 ** u)
                assert Z > 1 and Z % d == 1 and Z % 2 == 1
                x = 3 ** h * Z - 1
                paths += tree_test(h, L, Z)
                for _ in range(u):
                    assert x % 2 == 0
                    x = step(x)
                assert 0 < 2 * x < Z and strip(x) < Z
                roots += 1
    print(f"Inverse comparison passed for {roots} roots and {paths} path endpoints")


if __name__ == "__main__":
    main()

