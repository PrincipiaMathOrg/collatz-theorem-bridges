"""Exact controls for the last-exit theorem. No test asserts an orbit escapes."""


def step(n, offset=1):
    return (3*n + offset)//2 if n % 2 else n//2


def integer_bounds():
    assert (3 * 2**17 + 1)**306 <= 2**(17*306+485)
    assert 485**(20*485) < 2**(19*485) * (306**306 * 179**179)**20
    assert 16 * 2**4 > 3 * 3**4  # 16/3 > (3/2)^4
    assert 26 * (13*306-7*485)*21 > (30*21+5)*485
    assert 13*306-7*485 == 583


def finite_tails():
    # Truncate at an observed high point. A last exit of this finite path
    # may return after the truncation. Use only that path's remaining steps.
    total = 0
    seen = set()
    for start in range(1, 110):
        path = [start]
        for _ in range(100):
            path.append(step(path[-1]))
        for h in range(2, 11):
            size = 2**h
            if start > 3*size//2:
                continue
            for end in (i for i, v in enumerate(path) if v >= 2*size):
                records = {}
                for threshold in range(3*size//2+1, 2*size+1):
                    i = next(j for j in range(end-1, -1, -1) if path[j] < threshold)
                    n = path[i]
                    assert n % 2 == 1 and size <= n < 2*size
                    low = min(path[i+1:end+1])
                    assert n < threshold <= low
                    records.setdefault(n, set()).add(threshold)
                    assert len(records[n]) <= low - n
                assert sum(len(g) for g in records.values()) == size//2
                seen.add(h)
                total += 1
                break
    assert total and len(seen) >= 5
    return total


def prefix_control():
    alive = 0
    for h in range(2, 14):
        size = 1 << h
        words = set()
        for n in range(size, 2*size):
            x, p, word, live = n, 0, 0, True
            for i in range(1, h+1):
                word = 2*word + x % 2
                p += x % 2
                x = step(x)
                live = live and x >= n
                if live:
                    assert 2**(i+1) < 3**(p+1)
            alive += live
            words.add(word)
        assert len(words) == size
    cycle = [19, 31, 49, 76, 38]
    assert [step(v, 5) for v in cycle] == cycle[1:]+cycle[:1]
    return alive


if __name__ == "__main__":
    integer_bounds()
    print(f"{finite_tails()} finite threshold covers and {prefix_control()} live prefixes")
    print("Drift, entropy, contact horizon and four-exception inequalities passed")
