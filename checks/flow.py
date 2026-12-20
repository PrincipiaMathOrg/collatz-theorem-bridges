"""Small exact flow and cut identities, with toy cycles, escapes and boundary terms."""
from collections import Counter, deque
from itertools import product


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def deficiency(pi, starts, step=T):
    diff = Counter()
    for x, w in pi.items():
        diff[x] -= w
        if step(x) > 2:
            diff[step(x)] += w
    return sum(max(0, d) for d in diff.values()) + sum(max(0, 1 - pi.get(x, 0)) for x in starts)


def incoming_checks():
    # Nonreturn roots 3,9,15. Roots 3 and 9 merge into a fixed cycle.
    def S(x):
        return {3: 4, 9: 4, 4: 4, 15: 2}[x]

    roots = [3, 9, 15]
    best = 10
    for w in product(range(4), repeat=4):
        val = deficiency(dict(zip(roots + [4], w)), roots, S)
        assert val >= 2
        best = min(best, val)
    assert best == 2
    # A cycle seed violates nonreturn, and the inequality can fail there.
    assert deficiency({4: 1}, [4], S) == 0
    # The destination 5 above the finite support must be charged.
    assert deficiency({3: 1}, [3]) == 1
    weights = Counter()
    for x in range(3, 120, 6):
        for _ in range(1000):
            if x <= 2:
                break
            weights[x] += 1
            x = T(x)
        else:
            raise AssertionError("finite control did not terminate")
    assert deficiency(weights, range(3, 120, 6)) == 0


def graph(N, M, costs):
    edges = [(0, i, 1) for i in range(1, N + 1)]
    edges += [(i, T(i), N) for i in range(1, M + 1) if T(i) <= M]
    edges += [(i, i + 1, costs[i - 1]) for i in range(1, N)]
    return edges


def flow(M, edges):
    cap = [Counter() for _ in range(M + 1)]
    for u, v, c in edges:
        cap[u][v] += c
        cap[v][u] += c
    answer = 0
    while True:
        pred = {0: None}
        queue = deque([0])
        while queue and 1 not in pred:
            v = queue.popleft()
            for w, c in cap[v].items():
                if c and w not in pred:
                    pred[w] = v
                    queue.append(w)
        if 1 not in pred:
            return answer
        path, w = [], 1
        while w != 0:
            path.append((pred[w], w))
            w = pred[w]
        amount = min(cap[u][v] for u, v in path)
        for u, v in path:
            cap[u][v] -= amount
            cap[v][u] += amount
        answer += amount


def cuts(N, M, costs):
    best = 0
    for mask in range(1 << (M - 1)):
        inside = [False, False] + [bool(mask >> i & 1) for i in range(M - 1)]
        if any(inside[v] != inside[T(v)] for v in range(1, M + 1) if T(v) <= M):
            continue
        defect = sum(inside[1:N + 1]) - sum(costs[i - 1] for i in range(1, N)
                                               if inside[i] != inside[i + 1])
        best = max(best, defect)
    return best


if __name__ == "__main__":
    incoming_checks()
    cases = 0
    for N in range(3, 11):
        for M in range(N, N + 3):
            for c in range(5):
                weights = [(i * c + c) % 4 for i in range(N - 1)]
                assert N - flow(M, graph(N, M, weights)) == cuts(N, M, weights)
                cases += 1
    print(f"Passed {cases} max-flow comparisons and 256 nonreturn control assignments")
