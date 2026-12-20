# Source checks for the general principles

[Search process](../search.md) · [35 full PDF hashes](../../evidence/general-sources.tsv) · [53 additional source records](../../evidence/bsd-digital-sources.csv) · [Collatz declarations](../../evidence/lean.tsv)

Each entry below identifies a point where a hypothesis, error term or quantifier changed the proposed extension. The hash records identify downloaded files. For the Fingal-Surma supplement and Chuhadar’s paper, hash the named PDF **inside** the release archive. The [separate lab record](bsd-digital.md) includes source-level checks of recent OpenAI and Anthropic work. These records are a reproducibility aid. A file hash says nothing about correctness.

## First contacts, ballot counts and return clocks

* [Novgorodtsev on first contact, §§1–3](https://doi.org/10.5281/zenodo.25430695) fixes the source before contact. [Chuhadar on uniform ballot sparsity](https://doi.org/10.5281/zenodo.24915806) counts starts using the early parity bits. The [last-exit argument](../arguments/last-exit.md) uses the early count and asks for a bound on the total rise at the surviving starts. Fixing a start leaves its rise undetermined.
* [Novgorodtsev’s earlier contact manuscript](https://doi.org/10.5281/zenodo.25342743) supplies the arithmetic for a [fixed floor](../arguments/price-window.md). Merle’s two logarithm bounds and the earliest rejected preimage give [an additional window depending on the start](../arguments/growing-window.md). Both proofs rule out short repeats. Existence of one such repeat is still missing.

## Dynamics and invariant sampling

| Primary statement checked | What the argument uses and what it still needs |
|---|---|
| [Leen, *Exact rates in Collatz synchronization*, Lemma 2.2 and Theorem 2.11](https://doi.org/10.5281/zenodo.23268751) | The uniform offset dependence controls entire late trajectories after conditioning on low bits. [One witness per block](../arguments/one-per-block.md) uses equal-time merger. Two numbers having the same eventual fate would be too weak for the time-specific test. |
| [Petojević–Tamura, Definition 5.1, Proposition 12.13 and Theorem 12.40](https://arxiv.org/pdf/2611.39424v1) | The adjacent estimate suffices for the [full-interval return bound](../arguments/endpoint-law.md). The moving-class argument must also check how the denominator of a sparse sample enters the relative error. See [the discrepancy calculation](../arguments/discrepancy.md). |
| [Leen, *Brownian motion in Collatz orbits*, Theorems 1 and 2](https://doi.org/10.5281/zenodo.23269488) | Joint first attainment and the whole-orbit minimum law support [comparing a fixed path across scales](../arguments/long-window.md). Natural density also allows [two samplers at different scales](../../cards/crossing.md). The two-date implication itself uses neither this first-attainment law nor an assumption on the minimum. |
| [*The integer at a given date*, Theorem 2](https://principia-math.com/api/ws/files/77bc134d987f159f7080e0c998c1c0a2#page=2) | The [collision formula](../arguments/endpoint-tests.md#3-at-a-specified-date-including-s07) needs actual mass already on a cycle. An upper bound of $1/8$ at the central date leaves the required lower bound open. |
| [Assani, Theorems 4.1–4.2](https://arxiv.org/pdf/2208.11675v3#page=10) and [Assani, Ebbighausen and Hande, Theorems 2–3](https://arxiv.org/pdf/2208.11801#page=2) | The needed finite measure has full support. Its construction in one direction uses knowledge of the basins. The [finite flow version](../../cards/flow.md) asks for vanishing aggregate error on a selected sample. |
| [Rozier–Terracol, Theorem 3.2 and Corollary 3.3](https://arxiv.org/pdf/2502.00948v5#page=9) | A nondecreasing obstruction gives infinitely many paradoxical segments on dyadic lifts. The [frequency test](../../cards/paradox.md) instead counts by the number of odd departures and keeps the original odd part fixed. |

## Inverse paths and structured sets

* [Applegate–Lagarias, Theorems 3.1 and 4.1](https://arxiv.org/pdf/math/0103054#page=10), [Fingal-Surma, Theorem 3.4](https://doi.org/10.5281/zenodo.24880706), [Leen, Theorem 4](https://doi.org/10.5281/zenodo.23268828) and [Winkler, Theorems 1–2](https://doi.org/10.5281/zenodo.25106985) give four different types of inverse-path control. The [inverse card](../../cards/inverse.md) distinguishes fixed noncyclic targets, potential bounds, almost-everywhere speeds and counts at a prescribed terminal. An endpoint reward must be proved at the actual rejected root.
* [Sanders, Theorem 1.1](https://arxiv.org/pdf/1610.07092#page=2) gives an integer coset decomposition. [Carenini, Theorem 1.6 and §9](https://arxiv.org/pdf/2609.27951v1#page=4) supplies a sharper exponent through an equivariant argument. The [sparse sampling proof](../arguments/cosets.md) separates the conclusions available with each bound.
* [Inselmann, Theorem 2.18](https://arxiv.org/pdf/2402.03276v3), [rStation 345](https://rstation.ai/problems/collatz/papers/345) and [Batson–Spielman–Srivastava, Theorem 1.1](https://arxiv.org/pdf/0808.0163#page=2) enter at different points in [signed steering](../arguments/signed-steering.md). The first controls a prefix. The second supplies the paths. The third can sparsify the comparison energy but supplies no sign estimate for the cross term.

For further source checks see [analytical transfers](analytic.md), [terminal classes](terminal.md), [directed separation](directed-separator.md) and [cycle arithmetic](cycle-research.md).
