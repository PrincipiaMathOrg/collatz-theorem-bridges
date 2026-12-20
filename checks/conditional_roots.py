"""Word counts and a conditional-density counterexample. Exact integers only."""
from collections import Counter
from fractions import Fraction as Q


def power_three(v):
    k = 0
    while 3**k < 2**v:
        k += 1
    return k


def offset(word, v):
    t = 0
    for i in range(v):
        t = 3*t if (word >> i) & 1 else t + 2**i
    return t


def max_test(v, data):
    for h in range(1, 10):
        counts = Counter(f % 3**h for f in data)
        # c=(1+sqrt(5))/4. Encode c^m=(a+b sqrt(5))/4^m.
        m = min(h, v)
        a, b = 1, 0
        for _ in range(m):
            a, b = a+5*b, a+b
        diff = 4**m*max(counts.values()) - a*2**v
        assert diff <= 0 or diff**2 <= 5*(b*2**v)**2
        words = [f for f in data[::2] if f % 3**h == 0]
        if v <= h:
            assert not words
        w = power_three(v)
        roots = {f // 3**h * pow(2**v, -1, 3**w) % 3**w for f in words}
        roots = {z for z in roots if z % 3}
        assert len(roots) <= len(words)
        if v == h+1:
            assert pow(2**v, -1, 3**w) in roots


def witness(Z, h):
    v = h+1
    w = power_three(v)
    y = 2**v * Z-2
    assert (y+1) % (3**w) == 0 and (y+1)//3**w < Z
    n = y//2
    for _ in range(h):
        assert n % 2
        n = (3*n+1)//2
    assert n == 3**h * Z-1
    return y, n


if __name__ == '__main__':
    total = 0
    for v in range(1, 15):
        data = [offset(word, v) for word in range(2**v)]
        max_test(v, data)
        total += len(data)
    for h in range(1, 31):
        q = 3**power_three(h+1)
        z = pow(2**(h+1), -1, q)
        witness(z if z % 2 else z+q, h)
    assert witness(17, 2) == (134, 152)
    assert Q(1, 2*3**(power_three(3)-1)) == Q(1, 6) > Q(1, 9)
    print(f'Checked {total} offsets, 126 depth/modulus pairs and 30 lifted witnesses')
