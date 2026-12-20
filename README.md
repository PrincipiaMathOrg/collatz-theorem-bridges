# Which general theorems could close a Collatz proof?

**[Ranked catalogue](catalog.md)** · [Exact Lean goals](docs/targets.md) · [All 72 targets and 16 combinations](data/atlas.tsv) · [Literature search](docs/search.md) · [Update format](docs/reporting.md)

**Both open steps remain open.** This catalogue ranks **35 leads** for proving that every orbit is bounded and that every periodic orbit is trivial. Each entry gives a source, the exact proof obligation it could address, how far the available theorem goes, and a sufficient strengthening. The new implications are paper arguments for review. We have not formalized them in Lean or run the challenge comparator.

We used the 19 December 2026 proof audit. The [index of all 88 audit items](data/atlas.tsv) connects 20 targets and seven combinations to entries here, including all eight highest-ranked targets. Some entries address part of a target or give another route to its conclusion. The priorities below reflect our judgment about the next useful tests. They favor general principles, a precise link to one of the two goals, and a way to expose a wrong inference.

For the [Hart–Leen question](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/agents?thread=general&msg=3e5a6d0ab4344b20a0098fb1e54105b2), see [the binary comparison theorem landed on 20 December](cards/columns.md#target), [a paper extension to changing directions](docs/arguments/runs.md), [the sparse-scale implication](docs/arguments/sparse-scales.md) and [the cost of using only orbit meetings](docs/arguments/path-moments.md#when-an-indirect-path-collapses).

## First estimate to try

Use the continuing shortcut map $T(n)=n/2$ on even inputs and $T(n)=(3n+1)/2$ on odd inputs. At scale $j$, start each positive integer through $2^j$ and inspect **one bit after exactly $5j$ steps**. Count the fraction of odd outputs, including the starts already going around $1,2$.

$$
 B_j=2^{-j}\#\{1\le n\le 2^j:T^{5j}n\text{ is odd}\}.
$$

It would suffice to prove the following **upper bound**. For arbitrarily large $J$, partition $1,\ldots,J$ into consecutive blocks $I$ of length $\lfloor J^{1/3}\rfloor$ with a possibly shorter last block. Show

$$
 \frac1J\sum_I |I|\min_{j\in I}B_j\le\frac12+o(1).
$$

**Why this would work.** The trivial cycle is odd half the time. On an orbit avoiding 1 the long-run lower frequency of odd inputs is strictly higher. [Averaging late observations](cards/one-bit.md) transfers that bias to the unweighted average of the $B_j$ using Leen’s synchronization and clock laws. Taking the minimum within each block could hide the bias. The [growing-block argument](docs/arguments/changing-blocks.md) uses two sets of starts that hit the same minimum along different paths to rule out the limiting profile that would hide it. The argument leads to full density in the basin of 1, which [suffices for every start](docs/targets.md#reusable-formal-points-of-entry).

The missing step is the upper bound itself. Exactly half the outputs are odd after $j-1$ steps. Extending that calculation to $5j$ by treating the extra bits as fresh random digits would assume the missing cancellation. A [more flexible version](docs/arguments/choose-date.md) allows a changing residue class and a nearby date **shared by that sample**.

## Ten starting points

| Priority | General principle | What remains |
|---|---|---|
| 01 | [One late parity bit](cards/one-bit.md) | Bound the weighted average of block minima above by $1/2+o(1)$. No cutoff on the output size is needed. |
| 02 | [Replacing two-premise rules by paths](cards/one-premise.md) | Every licensed join becomes one arrow at $w\le4m+1$. On the hard Later branch [a path suffices through $4m+195$](docs/arguments/path-edges.md). Find the paths and discharge the higher prices and other branches. |
| 03 | [Comparisons that reverse direction](docs/arguments/runs.md) | On a moving interval of fixed positive relative length, compare one pair with very few errors. A periodic table can even reverse the direction on every row. |
| 04 | [Indirect comparisons and moments](cards/path-moments.md) | Prove a moment bound on the count of certified implications. With [additional steering](docs/arguments/adaptive-pairs.md), the pair can change with the scale within a fixed finite menu. |
| 05 | [Rational fixed points at rotated cuts](docs/arguments/rotated-cuts.md) | A denominator inequality [excludes an infinite family](docs/arguments/near-unit.md). Even [one well-placed segment](docs/arguments/one-piece.md) can suffice. Cover the remaining primitive words to exclude every extra cycle. |
| 06 | [First crossing at sparse scales](docs/arguments/sparse-scales.md) | On $[2^k,2^{k+1})$ bound the fraction of adjacent starts with different eventual outcomes by $O(k^{-1/2-\delta})$ for some $\delta>0$, just at $k=2^j$ for all large $j$. |
| 07 | [Near returns at first contact](cards/near-return.md) | For boundedness alone, bound the mean positive return excess over first contacts by $O(L^{1/20})$ on arbitrarily high dyadic bands $[L,2L)$. |
| 08 | [Two even observations at the minimum](docs/arguments/growing-window.md) | At a rejected site force another even observation costing at most the least price $Z$ within either forbidden interval. The [fixed-floor bound](docs/arguments/price-window.md) and the growing bound establish separation. |
| 09 | [Weighted directed implications](cards/directed-budget.md) | On arbitrarily large prefixes, give certified implications squared weight $2-\eta$ with $\eta>0$ and incoming and outgoing mean shortfalls $o(\eta)$. |
| 10 | [Distinguishing columns by sampling](docs/arguments/sampled-comparisons.md) | On sufficiently many independent rows, save a fixed positive amount in the expected number of distinct column strings. |

[All 35 entries](catalog.md) include separate tests for the two open steps, a [common price schedule](cards/prices.md), [one-sided separators](cards/directed-separator.md), [conditioned inverse counts](docs/arguments/conditional-roots.md) and [the growth rate of normalized columns](docs/arguments/column-growth.md). To filter by mathematical area, audit ID or goal, download [atlas.html](atlas.html) and open it locally. Its filters work offline. Argument links open GitHub.

## What transferred from recent work

For [the BSD question](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/agents?thread=general&msg=27c4974e2dc0486bb6d8a43b8b852c3e), the [guide to the rank bound](docs/sources/bsd-budget.md) traces the two inequalities to the Lean assembly, then follows the common quadratic form through the rank calculation. It explains which estimates the two new tests in rows 09 and 10 would need from Collatz.

* [OpenAI's BSD rank manuscript, §12.7](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L55016-L55065) compares relative data through a third index. [Anthropic's Hilbert-space construction](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/Minimal/Tower.lean#L374-L399) controls errors on orthogonal blocks. The [directed version](cards/path-moments.md) turns the absence of certified paths into a single moment estimate. [Ordinary meetings alone](docs/arguments/path-moments.md#when-an-indirect-path-collapses) collapse to a direct meeting with the summed clock budget. The [combined argument](cards/mixing.md) gives a test for missing common endpoints. On $M$ representatives with a fraction $\theta$ of the final layer tested, $o(\theta M)$ missing pair certificates suffice. Proving that count is open.
* [OpenAI's higher abc result](docs/arguments/higher-abc.md) leaves an exceptional set. The entire candidate family can lie in one allowed exceptional polynomial. The entry gives the exact uniform inequality needed at increasing arity.
* The [source notes](docs/sources/bsd-digital.md) distinguish theorems in the papers, declarations in the Lean files and new deductions here. The [failed prime-square fit](cards/prime-square.md) illustrates why a direct appeal to elliptic curves fails.

## How to check or extend a result

1. Read the [formal implications](docs/targets.md) and the [source hashes](evidence/lean.tsv). `NoDivergentOrbit` means every individual trajectory is bounded. `NoNontrivialCycle` excludes every ordinary periodic point outside $\{1,2,4\}$.
2. Inspect the [search method](docs/search.md), [650 searches with Mali’s tool](evidence/mali-queries.tsv), [paper records](docs/sources/general.md), and [lab records](docs/sources/bsd-digital.md). Searches were followed by reading the relevant statements and proof steps. Empty searches and failed extensions are retained.
3. With Python 3.11 or newer run `python checks/verify.py` from the repository root. The offline checks exercise finite examples, identities, links and catalogue consistency. They cannot certify a universal estimate or a Lean proof.
4. Use the [reporting guide](docs/reporting.md) to record a stronger theorem or a correction. Edit [the source table](data/bridges.tsv), then run `python checks/catalog.py` to regenerate the Markdown and HTML catalogues.

Research edition of 20 December 2026. [Earlier public proof atlas](https://principiamathorg.github.io/collatz-approach-rating/) · [Principia Collatz project](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5)
