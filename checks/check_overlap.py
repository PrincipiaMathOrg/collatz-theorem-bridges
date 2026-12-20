"""Finite tests for docs/arguments/mixing.md. Python 3.10+, exact arithmetic.

The first crossing maps in the control are deliberately nested. No actual
basin membership or convergence of an infinite family is assumed.
"""

from fractions import Fraction as F
from itertools import product
from math import isqrt

M = 8
indices = range(M)
pairs = tuple(product(indices, repeat=2))


def matrix(entry):
    return tuple(tuple(F(entry(i, j)) for j in indices) for i in indices)


def matmul(U, V):
    return matrix(lambda i, j: sum(U[i][k] * V[k][j] for k in indices))


def transpose(U):
    return matrix(lambda i, j: U[j][i])


def stochastic(U):
    for B in U, transpose(U):
        for row in B:
            assert min(row) >= 0 and sum(row) == 1


def norm2(U):
    return sum(U[i][j] ** 2 for i, j in pairs)


def sqrt_exact(x):
    y = F(isqrt(x.numerator), isqrt(x.denominator))
    assert y * y == x
    return y


def affinity_stats(U):
    R = matrix(lambda i, j: sum(sqrt_exact(U[i][k] * U[j][k]) for k in indices))
    alpha = norm2(R) / M**2
    delta_sq = sum(
        (R[i][j] - R[i][k] * R[j][k]) ** 2
        for i, j, k in product(indices, repeat=3)
    ) / M**3
    return alpha, delta_sq


def min_overlap(U):
    return min(
        sum(min(U[i][k], U[j][k]) for k in indices)
        for i, j in pairs
    )


def shortcut(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def visited(x, steps):
    seen = {}
    for t in range(steps + 1):
        seen.setdefault(x, t)
        x = shortcut(x)
    return seen


def meet(x, y, steps=7):
    first, second = visited(x, steps), visited(y, steps)
    clocks = [(first[z], second[z], z) for z in first.keys() & second.keys()]
    return min(clocks, key=lambda item: (max(item[:2]), item)) if clocks else None


def contact_layers():
    anchors = [2 * i + 1 for i in indices]
    for bit in range(3):
        contacts, omitted, active = [], [], set()
        for i in indices:
            j = i ^ (1 << bit)
            if j < i:
                continue
            x, y = anchors[i], anchors[j]
            clock = meet(x, y)
            if clock is None:
                omitted.append((x, y))
            else:
                contacts.append((x, y, *clock))
                active.update((i, j))
        assert len(contacts) == (4, 4, 3)[bit]
        print(f"bit {bit} (x,y,s,t,z): {contacts}, omitted: {omitted}")

        def entry(i, j):
            if i in active:
                return F(1, 2) if j in (i, i ^ (1 << bit)) else 0
            return int(i == j)

        K = matrix(entry)
        stochastic(K)
        assert matmul(K, K) == K == transpose(K)
        assert norm2(K) > 1
        trial = matrix(lambda i, j: (7 * K[i][j] + int(i == j)) / 8)
        stochastic(trial)
        yield K, trial


def disagreement(U, g):
    return sum(U[i][j] for i, j in pairs if g[i] != g[j]) / M


def check():
    I = matrix(lambda i, j: int(i == j))
    P = A = I
    for K, trial in contact_layers():
        P = matmul(P, K)
        A = matmul(A, trial)
    stochastic(P)
    stochastic(A)
    theta = min_overlap(P)
    assert theta == F(3, 4)
    G = matmul(P, transpose(P))
    half = [1 if i < M // 2 else -1 for i in indices]
    # Eigenvalues 1, 1/4 and zeros by the two orthogonal rank-one terms.
    assert G == matrix(lambda i, j: (1 + F(1, 4) * half[i] * half[j]) / M)
    for k in indices:
        error = matrix(lambda i, j: G[i][j] - G[i][k] * G[j][k] / G[k][k])
        assert norm2(error) == F(4, 25)
    alpha, delta_sq = affinity_stats(P)
    assert (alpha, delta_sq) == (F(25, 32), F(49, 1024))
    assert affinity_stats(I) == (F(1, M), F(M - 1, M**2))

    # Every label assignment, whether or not invariant, tests the two bounds.
    rho = F(3, 8)
    for g in product((0, 1), repeat=M):
        p = F(sum(g), M)
        twice_v = 2 * p * (1 - p)
        dp, da = disagreement(P, g), disagreement(A, g)
        assert twice_v * theta <= dp <= da + twice_v * rho
        assert twice_v * (theta - rho) <= da
        assert (twice_v - dp) ** 2 <= 1 - alpha

    # Conditioning on two nested maps leaves a nontrivial common factor.
    fine = matrix(lambda i, j: F(int(i // 2 == j // 2), 2))
    coarse = matrix(lambda i, j: F(int(i // 4 == j // 4), 4))
    assert matmul(fine, coarse) == coarse
    assert min_overlap(coarse) == 0
    assert disagreement(coarse, half) == 0
    print(f"overlap {theta}, Gram residual 2/5, alpha {alpha}, Delta^2 {delta_sq}")
    print("All 256 binary assignments, identity and nested controls passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active")
    check()
