# Is one late parity bit per starting value enough?

**Goal** · Both official steps. A different way to use the parity imbalance behind S27 and the clock in S07.<br>
**Status** · Paper implication under the two external inputs in [the proof](../docs/arguments/scale-average.md#1-precise-statement-and-inputs). The upper estimate in (P) remains open.

## One number to bound

At scale $j$ sample a positive integer $n$ uniformly through $2^j$. Iterate the shortcut $T$ for exactly $5j$ steps, continuing around $1,2$. Record a single bit, the parity of the result. Put

$$
 B_j=2^{-j}\#\{1\le n\le2^j:T^{5j}n\text{ is odd}\}.
$$

It would suffice to prove

$$
 \boxed{\displaystyle \liminf_{J\to\infty}\frac{1}{J}\sum_{j=1}^J B_j\ \le\ \frac12 .}
 \tag{P}
$$

The direction is an **upper** bound. The scales have equal weight even though the number of starts doubles with $j$. An estimate only along a sparse subsequence of individual $B_j$ does not establish (P). The bound needs no information about the size of the odd output or whether it ever returns.

**A weaker test.** [One scale from each consecutive block of $H$ scales](../docs/arguments/block-minimum.md) suffices for any one fixed $H$. Take the lowest reading in each block, then average these minima. The threshold is still $1/2$. This is compatible with thinning the starting values within each scale as described below.

**Even growing blocks work.** For arbitrarily large $J$, partition the scales $1,\ldots,J$ into consecutive blocks $I$ of lengths at most $\lfloor J^{1/3}\rfloor$. Prove

$$
 \frac1J\sum_I |I|\min_{j\in I}B_j\le\frac12+o(1).
$$

More generally the largest block can be $o(\sqrt J)$. The [proof](../docs/arguments/changing-blocks.md) uses two populations hitting the same minimum. Their arrival times can usually be matched, while their logarithmic starting positions are separated. This excludes an extreme case left open by the fixed-block argument alone. The estimate itself is open. One can additionally [choose a shared date and a residue class](../docs/arguments/choose-date.md) at each retained scale. This permits a date shift $o(\sqrt j)$ in either direction and has a version with larger shifts compensating for a forced prefix.

## Why this would prove Collatz

By the [scale averaging argument](../docs/arguments/scale-average.md), the left-hand averages before taking the lower limit equal

$$
 \sum_m p_m\,\frac1{D_J}\sum_{u=0}^{D_J-1}\mathbf1_{\{T^u m\text{ odd}\}}+o(1),
 \qquad D_J=\left\lfloor\left(5-\frac{2\log2}{\log(4/3)}\right)J\right\rfloor ,
$$

where $p_m$ is the natural density of starts whose entire orbit has minimum $m$. This is the substantive transfer. It uses adjacent coalescence and the joint first-attainment law. It does **not** treat late parities as independent.

The minimum 1 contributes a limiting fraction $1/2$. Any other minimum $m$ of positive mass never reaches 1. In [`NonConvergentOddDensitySharp.odd_density`, lines 29–31](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FNonConvergentOddDensitySharp.lean&raw=1) take the initial cutoff zero. It gives **one fixed offset** $i$ after which every prefix of length $k$ contains at least $94k/149$ odd departures. Discarding the fixed prefix costs at most $i/D_J$ for this $m$. By nonnegativity, first sum on any finite set and then enlarge it. Thus

$$
 \liminf_{J\to\infty}J^{-1}\sum_{j\le J}B_j
 \ \ge\ \tfrac12+\tfrac{39}{298}(1-p_1).
 \tag{2}
$$

For the qualitative implication there is an elementary substitute. Along a failed orbit every odd input is at least 3, so $1\le T^k m\le m(10/3)^{u_k}2^{-k}$ with $u_k$ odd departures. It gives $\liminf u_k/k\ge \log 2/\log(10/3)>1/2$.

Either version forces $p_1=1$ under (P). Apply [`ProgressionDensity.progression_class_iff_collatz` at modulus one](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1) and then [`open_steps_of_collatz`](https://principia-math.com/api/collatz/file?path=Collatz%2FReduction.lean&raw=1). Conversely if all starts reach 1 the averages tend to $1/2$. The inequality in (2) is on the **opposite** side from (P).

## Flexibility and a negative control

* The [proof](../docs/arguments/scale-average.md) permits sample size $2^{bj}$ and time $aj$ for **any one** pair of positive integers $a,b$ with $a/b>2\log 2/\log(4/3)$. One may also record the output a fixed number of steps later, since this shifts each long average on the right by only a bounded number of terms.
* One arbitrary representative per full block of $o(\sqrt j)$ consecutive starts gives the same estimate. The [adjacent-merger argument](../docs/arguments/one-per-block.md#why-the-conclusion-survives-arbitrary-choices) with $Q=1$ changes each mean by $o(1)$. The representatives can be chosen after looking at the trajectories. In particular it suffices to bound the fraction of blocks with **all** outputs odd, averaged over scales, by $1/2+o(1)$ on the required subsequence.
* At time $j-1$ exactly half the outputs are odd. The parity-word bijection also holds for the odd branch $(3n+5)/2$, which has the extra cycle $19,31,49,76,38$. Each prefix of length $k$ lifts to the two next parities since adding $2^k$ to a start shifts its $k$-th output by the odd integer $3^r$, where $r$ counts earlier odd departures and can be zero. This control tests the proposed use of early unbiased bits. It says nothing against (P) for the actual map.
* S27 asks for a strict valuation bias on each accelerated orbit. [L217](https://principiamathorg.github.io/collatz-approach-rating/#record/L217) uses geometrically weighted starts and a complete time history at each horizon. Here the sample is uniform and only the last bit is counted. S07 uses **two** uniform starts and a central-time collision. A central date in (P) would invalidate the positive time margin used in this proof.

## Where to look next

Mali's query `"average" "odd" "late" Collatz` returned L217. `"Leen" "histogram"` returned [the modulated local law, Theorem A](https://doi.org/10.5281/zenodo.23252397). The latter blocks a naive Gaussian replacement. [Leen's joint limit, Theorem 1](https://doi.org/10.5281/zenodo.23269488) and [synchronization, Theorem 2.11](https://doi.org/10.5281/zenodo.23268751) instead permit smoothing after averaging over scales. To go further, one needs cancellation for the signed bit $2\mathbf1_{\rm odd}-1$ **beyond** the first $j$ independent bits of the same input. A formula that replaces the remaining input by fresh fair digits would assume this cancellation.

[Counting controls](../checks/scale_average.py) · [Alternative using low observations](../docs/arguments/observation-times.md)
