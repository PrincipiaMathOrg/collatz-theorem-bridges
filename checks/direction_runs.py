"""Negative control and finite identities for changes of comparison direction."""

from itertools import combinations, product


def normalize(form):
    a, b = form
    while a % 2 == 0:
        a, b = (3*a//2, (3*b+1)//2) if b % 2 else (a//2, b//2)
    return a, b


def restrict(form, m, r):
    a, b = form
    return normalize((a*m, a*r+b))


def main():
    forms = [normalize((8, r)) for r in (0, 2, 3)]
    assert forms == [(1, 0), (3, 1), (9, 4)]
    for left, right, parity in [(0, 1, 1), (1, 2, 0)]:
        assert restrict(forms[left], 2, parity) == restrict(forms[right], 2, parity)
        assert restrict(forms[left], 2, 1-parity) != restrict(forms[right], 2, 1-parity)
    tests = 0
    for d in (1, 5, 7):
        family = [(d*3**t, b) for t in range(4) for b in range(-3, 6)]
        for x, y in combinations(family, 2):
            for m in (1, 2, 3, 4, 6, 8, 10, 18, 24, 40, 48):
                assert any(restrict(x, m, r) != restrict(y, m, r) for r in range(m))
                tests += 1
    # Check the exact prefix endpoints on arbitrary labels, including negative intercepts.
    for p in (3, 5, 9, 15):
        for b in (-11, 0, 2, 27):
            label = [int(((n*n+5*n+4) % 13) < 6) for n in range(1000)]
            prefix = [0]
            for n in range(1, len(label)):
                term = ((n-b-1) % p == 0) - ((n-b) % p == 0)
                prefix.append(prefix[-1] + term*label[n])
            for s, t in combinations(range(10, 41), 2):
                direct = sum(label[p*v+b+1]-label[p*v+b] for v in range(s, t))
                assert direct == prefix[p*(t-1)+b+1]-prefix[p*s+b-1]
    for signs in product((-1, 0, 1), repeat=7):
        for wrong in (-1, 1):
            assert sum(map(abs, signs)) <= 2*signs.count(wrong) + abs(sum(signs))
    print(f"Periods: {tests} finite distinct-pair tests, two collapsing choices and signed counts passed.")


if __name__ == '__main__':
    main()
