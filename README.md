# Which general theorems could close a Collatz proof?

**[Ranked catalogue](catalog.md)** · [Exact Lean goals](docs/targets.md) · [All 72 targets and 16 combinations](data/atlas.tsv) · [Literature search](docs/search.md) · [Update format](docs/reporting.md)

This is a collection of **24 research leads** for the two open steps in Principia's Collatz project. Each entry identifies a theorem or a proof technique, what it actually gives, and the extra statement that would suffice. **No source we checked proves either open step in full.** The proposed extensions are paper arguments for review. We have not formalized them in Lean or run the challenge comparator.

The 19 December 2026 proof audit supplied the targets. The [crosswalk](data/atlas.tsv) identifies which ones we treated, including alternative routes to the same goal. The priorities here are a new judgment about what to try next. They favor general principles that change a missing estimate, carry through to a specific conclusion, and can be tested against a concrete obstruction.

## The first estimate to try

Use the shortcut map $T(n)=n/2$ on even inputs and $T(n)=(3n+1)/2$ on odd inputs. Keep iterating through $1,2$.

For arbitrarily large $j$, divide $1,\ldots,2^j$ into consecutive blocks of $\lfloor j^{1/3}\rfloor$ inputs. Pick **two shared times** $a_j,b_j\ge 5j$. Prove that all but a vanishing fraction of full blocks have **one** member $n$ and **one** time $t\in\{a_j,b_j\}$ such that

$$
 T^t n=1 \quad\text{or}\quad
 \bigl(T^t n\text{ is even and }T^t n\le j^{13/25}\bigr).
$$

**Why this would suffice.** Nearby starts usually merge before either date. A finite bound on weighted visits makes it rare to observe a low nonperiodic point at a shared date. A hypothetical extra cycle attracts a positive fraction of starts, yet fewer than half its phases are even. Taken together these facts would exclude both an unbounded orbit and a nontrivial cycle. Allowing all low outputs, with no parity restriction, would suffice for boundedness alone.

The [two-date argument](docs/arguments/observation-times.md) proves this implication and allows a changing sample and a distribution of dates. The [one-date proof](docs/arguments/one-per-block.md) explains the block size. A [summability test across scales](docs/arguments/long-window.md#a-summability-criterion-that-allows-sparse-good-scales) allows any date in a longer window with an extra first-arrival law. **The open estimate is how many blocks have such a witness.** A theorem putting the minimum of almost every trajectory below the cutoff at some unrestricted time leaves that estimate open.

## Six starting points

| Priority | General idea | What changes and what is left |
|---|---|---|
| 01 | [Sampling an orbit at chosen times](docs/arguments/observation-times.md) | The same test can address both steps. Prove the block estimate above or its weighted version. |
| 02 | [Directed separators](cards/directed-separator.md) | After pooling all traces, choose a cut and pay for one direction across it. Prove the required upper bound on the smallest cover of actual landing sites, with the stated distribution and merger inputs. |
| 03 | [Sampling one invariant proof tree](cards/crossing.md) | Two samples can be disjoint. With the natural-density input they can even use different scales. Prove lower bounds for opposite labels whose sum exceeds one, using the same rejected site. |
| 04 | [Rational fixed points of word segments](docs/arguments/rotated-cuts.md) | A denominator inequality [excludes an infinite family](docs/arguments/near-unit.md) near the critical multiplier. Even [one well-placed segment](docs/arguments/one-piece.md) can suffice, giving a [count at each relevant length and weight](docs/arguments/free-remainders.md). Extend the inequality or cover the remaining primitive words to exclude every extra cycle. |
| 05 | [Inverse paths with a terminal reward](cards/inverse.md) | A fixed-depth construction fails on arbitrarily large roots. Find a meeting that improves the actual cofactor or its tie breaker for every least failure. |
| 06 | [Polynomial thresholds and arbitrary parity masks](cards/boolean.md) | The sampling argument tolerates unstructured parity masks. Exhibit a positive-mass selector with vanishing relative failure, or prove the finite noise estimate. |

[All 24 entries](catalog.md) also include separate tests for boundedness and cycles, signed comparisons, gcd estimates with moving coefficients, and recurrence obstructions. To search by mathematical area, audit code or goal, download [atlas.html](atlas.html) and open it locally. Its filters work offline. Argument links open GitHub.

## What transferred from recent work

* [OpenAI's BSD rank manuscript, §12.7](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L55016-L55065) compares relative data through a third index. [Anthropic's Hilbert-space construction](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/Minimal/Tower.lean#L374-L399) controls errors on orthogonal blocks. The [combined argument](cards/mixing.md) gives a test for missing common endpoints. On $M$ representatives with a fraction $\theta$ of the final layer tested, $o(\theta M)$ missing pair certificates suffice. Proving that count is open.
* [OpenAI's higher abc result](docs/arguments/higher-abc.md) leaves an exceptional set. The entire candidate family can lie in one allowed exceptional polynomial. The entry gives the exact uniform inequality needed at increasing arity.
* The [source notes](docs/sources/bsd-digital.md) distinguish theorems in the papers, declarations in the Lean files and new deductions here. The [failed prime-square fit](cards/prime-square.md) illustrates why a direct appeal to elliptic curves fails.

## How to check or extend a result

1. Read the [formal implications](docs/targets.md) and the [source hashes](evidence/lean.tsv). `NoDivergentOrbit` means every individual trajectory is bounded. `NoNontrivialCycle` excludes every ordinary periodic point outside $\{1,2,4\}$.
2. Inspect the [search method](docs/search.md), [Mali query log](evidence/mali-queries.tsv), [paper records](docs/sources/general.md), and [lab records](docs/sources/bsd-digital.md). Searches were followed by reading the relevant statements and proof steps. Empty searches and failed extensions are retained.
3. With Python 3.11 or newer run `python checks/verify.py` from the repository root. The offline checks exercise finite examples, identities, links and catalogue consistency. They cannot certify a universal estimate or a Lean proof.
4. Use the [reporting guide](docs/reporting.md) to record a stronger theorem or a correction. Edit [the source table](data/bridges.tsv), then run `python checks/catalog.py` to regenerate the Markdown and HTML catalogues.

Research edition of 20 December 2026. [Earlier public proof atlas](https://principiamathorg.github.io/collatz-approach-rating/) · [Principia Collatz project](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5)
