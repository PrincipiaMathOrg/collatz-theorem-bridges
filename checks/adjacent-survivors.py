"""A small exact definition check for the adjacent-survivors card.

Sizes of finite sets are evidence only. There is no conjectured bound
on the first successful clock of a single trajectory in this check.
"""


def step(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def endpoint(n, k):
    odds = 0
    for _ in range(k):
        odds += n % 2
        n = step(n)
    return n, odds


def counts(k):
    r = (k - 1).bit_length()  # ceil(log2(k))
    survivors = [0] * (r + 1)
    m = 1 << k
    first = endpoint(m, k)
    for x in range(m, 2 * m):
        second = endpoint(x + 1, k)
        if first != second:
            survivors[0] += 1
            a, b = first[0], second[0]
            left, right = {a}, {b}
            # These are full post-prefix trajectories. Test asynchronous
            # intersection by retaining all earlier entries on both sides.
            for s in range(1, r + 1):
                for _ in range(k):
                    a, b = step(a), step(b)
                    left.add(a)
                    right.add(b)
                if not left.isdisjoint(right):
                    break
                survivors[s] += 1
        first = second
    return survivors


if __name__ == "__main__":
    print("k |E_k| |S_1| ... |S_ceil(log2 k)|")
    for k in (4, 8, 12, 16):
        print(k, *counts(k))
