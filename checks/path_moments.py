"""Exact controls for projecting the zero atom of certified path indicators."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def kernel(good, M, t):
    return sum((-1)**s * comb(good, s) * comb(M-good, r-s)
               for r in range(t+1) for s in range(r+1))


def fair_tests():
    count = 0
    for M in range(1, 33):
        for t in range(min(6, M)+1):
            D = sum(comb(M, r) for r in range(t+1))
            assert kernel(0, M, t) == D
            assert sum(comb(M, g)*kernel(g, M, t)**2
                       for g in range(M+1)) == 2**M * D
            # A common fair bit creates an all-zero atom of mass one half.
            copy_expectation = F(kernel(0, M, t)**2 + kernel(M, M, t)**2, 2)
            assert copy_expectation >= F(D**2, 2)
            if M % 2 == 0:
                balanced = kernel(M//2, M, t)
                assert balanced == sum((-1)**s * comb(M//2, s) for s in range(t//2+1))
            count += 1
    return count


def sparse_tests():
    count = 0
    p = [F(1, 3), F(1, 4), F(2, 3), F(3, 7), F(1, 2)]
    for M in range(1, 6):
        subsets = [s for r in range(M+1) for s in combinations(range(M), r)]
        for skip in range(1, 6):
            family = subsets[::skip]
            def K(x):
                return sum(prod(((p[i]-x[i])/(1-p[i]) for i in s), start=F(1))
                           for s in family)
            D = K([0]*M)
            expected = sum(K(x)**2 * prod(p[i] if a else 1-p[i] for i, a in enumerate(x))
                           for x in product([0, 1], repeat=M))
            assert expected == D
            # Arbitrary, very dependent law with support including zero.
            support = [[0]*M, [1]*M, [i % 2 for i in range(M)], [1]*M]
            assert sum(not any(x) for x in support)*D**2 <= sum(K(x)**2 for x in support)
            count += 1
    return count


def control_map():
    def step(n):
        return (3*n+5)//2 if n % 2 else n//2
    for n in range(1, 321):
        assert (step(n) % 5 == 0) == (n % 5 == 0)
    assert [step(n) for n in (1, 4, 2, 5, 10, 19, 31, 49, 76, 38)] == [
        4, 2, 1, 10, 5, 31, 49, 76, 38, 19]


if __name__ == '__main__':
    control_map()
    print(f'{fair_tests()} fair moment identities, {sparse_tests()} sparse weighted tests, 3x+5 control')
