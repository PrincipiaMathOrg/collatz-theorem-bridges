"""Integer and rational controls for the scale-averaged late-bit test.

Small ranges only. Neither the upper bound in (P) nor a central limit theorem
is tested by these controls.
"""
from collections import Counter
from fractions import Fraction as F
from math import isqrt


def step(n, c=1):
    return (3*n+c)//2 if n % 2 else n//2


def advance(n, k, c=1):
    for _ in range(k):
        n = step(n, c)
    return n


def law(outcomes):
    data = Counter(outcomes)
    count = sum(data.values())
    return {x: F(n, count) for x, n in data.items()}


def push(dist, k):
    ans = Counter()
    for x, p in dist.items():
        ans[advance(x, k)] += p
    return dict(ans)


def mixture(rows):
    ans = Counter()
    for row in rows:
        for x, p in row.items():
            ans[x] += p/len(rows)
    return dict(ans)


def tv(p, q):
    return sum(abs(p.get(x, 0)-q.get(x, 0)) for x in p.keys() | q.keys())/2


def check_shift(J):
    scales = []
    errors = []
    for j in range(1, J+2):
        scales.append(law(advance(n, 5*j) for n in range(1, 2**j+1)))
    for j in range(1, J+1):
        delta = tv(scales[j], push(scales[j-1], 4))
        misses = sum(advance(2*x, 5*(j+1)) != advance(2*x-1, 5*(j+1))
                     for x in range(1, 2**j+1))
        assert delta <= F(misses, 2**(j+1))
        errors.append(delta)
    M = mixture(scales[:J])
    bound = (sum(errors)+tv(scales[0], scales[J]))/J
    assert tv(push(M, 4), M) <= bound
    for h in range(1, 13):
        assert tv(push(M, 4*h), M) <= h*bound
    return sum(errors) > 0


def check_count():
    # Model the jittered date origin floor(beta*j - z*sqrt(j)).
    # beta=1/5 and z in [-2,2] are rational test choices.
    checked = 0
    for J in (30, 91, 280, 700):
        for z in range(-2, 3):
            for W in (1, 3, isqrt(J)):
                roots = []
                for j in range(1, J+1):
                    r = isqrt(25*z*z*j)
                    # floor(-5*z*sqrt(j)) by directed rounding
                    v = r if z <= 0 else -(r + (r*r != 25*z*z*j))
                    roots.append((j+v)//5)
                counts = Counter(x+s for x in roots for s in range(W))
                assert sum(counts.values()) == J*W
                for u in range(min(roots)-1, max(roots)+W+1):
                    assert counts[u] == sum(u-W+1 <= x < u+1 for x in roots)
                checked += 1
    return checked


def check_parity():
    for c in (1, 5):
        for j in range(1, 13):
            words = set()
            count = 0
            for n in range(1, 2**j+1):
                word = 0
                for _ in range(j):
                    word = 2*word + n % 2
                    n = step(n, c)
                words.add(word)
                count += word % 2
            assert len(words) == 2**j and count == 2**(j-1)
    assert [advance(19, t, 5) for t in range(6)] == [19, 31, 49, 76, 38, 19]
    assert F(94, 149)-F(1, 2) == F(39, 298)
    for w in range(1, 30):
        for v in range(-40, 41):
            assert tv(law(range(w)), law(range(v, v+w))) == min(1, F(abs(v), w))


if __name__ == '__main__':
    check_parity()
    assert check_shift(12)
    print(f'Checked scale shifts, 24 parity grids, 2349 uniform shift pairs and {check_count()} date counts')
