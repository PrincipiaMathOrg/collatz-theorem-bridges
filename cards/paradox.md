# Count odd departures instead of all paradoxical segments

**Goal** · S65. Separate sufficient counts for cycles and divergence, and one criterion for both.<br>
**Verdict** · The exact frequency law below is a paper deduction. Its desired upper bounds are open. A finite census of ordinary lengths does not give them.

## Why change the index?

A segment of length $j>0$ from $x>2$ with $q$ odd inputs is **paradoxical** if $3^q<2^j$ but $T^j x\ge x$. [Rozier and Terracol, Theorem 3.2 and Corollary 3.3](https://arxiv.org/pdf/2502.00948v5#page=9) show that a start never descending produces infinitely many such segments on its dyadic multiples. [`ParadoxicalSequences`, lines 128–198, 209–220](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FParadoxicalSequences.lean&raw=1) gives the corresponding Lean implication from finiteness.

[Weaver, paper 231, §4, Theorem 4](https://rstation.ai/problems/collatz/papers/231) already treats densities of **elapsed lengths** using a supremum over starts, an accumulated correction, and rotation. We retain one initial $n>2$ and vary the **number of odd departures** $q$. Both changes matter. Associate just one bit to $q$,

$$
 A_n(q)=1\quad\Longleftrightarrow\quad
 \text{some paradoxical segment from some }2^k n,\ k\ge0,\text{ has }q\text{ odd inputs}.
$$

The [one-candidate formula](../docs/arguments/paradox.md) decides this bit with no search over $k$ or over lengths. Write $\delta_n$ for its natural density in $q$.

## What suffices

| New target | Consequence |
|---|---|
| For each odd $n>2$, show $\delta_n<\log_2(1+1/(3n))$. | Both steps. Sparse exceptions in $q$ are permitted separately for every $n$. |
| For each odd $n>2$, show arbitrarily large $q$ have $A_n(q)=0$. | `NoNontrivialCycle`. At the least point of a nontrivial cycle all sufficiently late $q$ give one. |
| Along some $N\to\infty$, only $o(N)$ integers $2<n\le N$ have $\delta_n\ge\log_2(1+1/(3n))$. | `NoDivergentOrbit`. An unbounded orbit always passes this lower threshold. |
| At each $N$ choose $N$ distinct near-critical odd counts as below. For all but $o(N)$ starts in $(2,N]$, at least $N^{24/25}$ of those counts have bit zero. | `NoDivergentOrbit` by a **finite** test per scale. Neither limits for individual starts nor uniform cutoffs on their last low visit are needed. |

For the last test take any $N$ distinct $q\ge1$ with $2^{\lceil q\log_2 3\rceil}/3^q\le1+1/(3N)$. Irrational rotation supplies infinitely many choices. There is no cap on their sizes. A single arbitrary $q$ or a single descent of each start cannot replace the count in that test.

## Why a failure is visible

For a diverging orbit the frequency is exactly

$$
 \delta_n=\min\left(1,\sum_{i\ge0:T^i n\ \mathrm{odd}}
  \log_2(1+1/(3T^i n))\right).
$$

Its first odd input is at most $n$, so the stated lower bound has the required direction. For a bounded orbit the frequency is the fraction of odd departures in its eventual cycle whose **immediate output** is at least $n$. A nontrivial cycle minimum has frequency 1. A large start feeding that same cycle may have frequency zero. The two tests therefore detect different phenomena.

[Proof and finite-horizon extension](../docs/arguments/paradox.md) · [Exact dyadic checks](../checks/paradox.py) · [Single-clock alternative](entropy.md)

**Source control.** The search also found [Niu's withdrawn manuscript](https://arxiv.org/abs/2605.13886). The withdrawal cites overlap with the earlier census. No conclusion here relies on it.
