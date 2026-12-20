# One scale out of every fixed block suffices

[The parity test](../../cards/one-bit.md) · [Scale averaging](scale-average.md) · [Formal goals](../targets.md) · [Finite controls](../../checks/block_minimum.py)

**Sufficient estimate.** Let $B_j$ be the fraction of starts $1\le n\le 2^j$ with $T^{5j}n$ odd under the continuing shortcut map. For **any one fixed integer** $H\ge1$, it would suffice to prove

$$
 \liminf_{K\to\infty}\frac1K\sum_{k=0}^{K-1}\min_{1\le h\le H} B_{Hk+h}\le\frac12.
 \tag{B}
$$

Even choosing the lowest reading out of every thousand would work. Choices may depend on all the trajectories. The implication uses the same external synchronization and first-attainment laws as the [scale-average theorem](scale-average.md#1-precise-statement-and-inputs). The upper bound (B) is open. The [growing-block extension](changing-blocks.md) also works for blocks of length $o(\sqrt J)$ by using additional information on first arrivals along two different paths.

## More general sampling

At arbitrarily large $J$ choose weights $0\le w_j\le C$ with **fixed** $C$, total $J$ and

$$
 D_J=\max_{1\le t\le J}\left|\sum_{j=1}^t(w_j-1)\right|=o(\sqrt J).
$$

The proposed upper bound is $J^{-1}\sum_{j=1}^J w_j B_j\le1/2+o(1)$. For (B) give weight $H$ to each selected scale and zero to the others. More generally in each consecutive block of length $o(\sqrt J)$, uniformly over the partition, retain any fixed positive fraction or more. Redistribute the block's whole weight equally among its retained scales. The bounded weights prevent concentration on a negligible set of phases. The discrepancy condition prevents selecting only favorable long stretches of time.

## 1. Separate the bounded basins

Let $E$ be the invariant set of starts on unbounded orbits. It has natural density $d$ since membership is determined by the future of the minimum, and the limiting masses $p_m$ of all minima sum to one. The same holds for the basin of each cycle $C'$, of density $d_{C'}$.

At date $5j$ the odd fraction contributed by bounded trajectories tends to $\sum_{C'} d_{C'}r_{C'}$, where $r_{C'}$ is the odd fraction on that cycle. For each fixed cycle use [arrival by the late date](endpoint-tests.md#3-at-a-specified-date-including-s07) and [equal phase shares](endpoint-law.md#4-recover-equal-shares-on-a-fixed-cycle). Truncating to finitely many minima controls the tail. The limit survives bounded reweighting. The trivial cycle contributes half its basin mass. On every nontrivial cycle all odd inputs are at least 3, so multiplying ratios over one period gives $r_{C'}\ge\log 2/\log(10/3)>1/2$.

It remains to show that when $d>0$ the unbounded component contributes **strictly more** than $d/2$ in every subsequential limit of these weighted means.

## 2. How the unbounded fraction varies with the sampling interval

Assume $d>0$. Set $L=\log 3$ and let $f_j(s)$ be $1/d$ times the fraction of starts through $2^j e^s$ that belong to $E$ and have $T^{5j}n$ odd. On $0\le s\le L$ interpolate continuously between the integer sample sizes. This changes values by $O_d(2^{-j})$. The functions are uniformly bounded and Lipschitz, since adding one observation to a sample of size $N$ changes its fraction by at most $1/N$. The [factor-three comparison](endpoint-law.md#1-couple-nearby-starts) gives $f_j(L)-f_j(0)=O_d(j^{-1/2})$. Subtract a linear correction of this size to identify the endpoints, and use the same symbol for the corrected function on the circle of length $L$.

Each uniform limit along $j\to\infty$ is a continuous function $0\le f\le1$ with

$$
 0\le e^u f(s+u)-f(s)\le e^u-1\qquad(0\le u\le L).
 \tag{1}
$$

Indeed the numerator increases by at most the number of members of $E$ added to the sample, whose count through $X$ is $dX+o(X)$. For intervals passing the end of the circle, use the factor-three comparison also on $[L,2L]$. All errors are uniform on these fixed ranges of multipliers.

With $R$ the rotation $(Rf)(s)=f(s-4\log2)$ on this circle,

$$
 \|f_{j+1}-Rf_j\|_\infty=O_d(j^{-1/2}).
 \tag{2}
$$

Apply the doubling comparison five times, reducing the date by five and dividing the larger sample size by $2^5$. The resulting size is $2^j e^s/16$. Multiply by powers of 3 to move its log multiplier into $[0,L]$. The comparisons apply since the observed event is simply that the **output** is odd and belongs to $E$.

## 3. The profile seen at a typical scale

The corrected profiles have compact closure in the uniform norm by equicontinuity. Along any subsequence take a further one on which the probability measures

$$
 \rho_J=J^{-1}\sum_{j=1}^J\delta_{f_j},\qquad
 \lambda_J=J^{-1}\sum_{j=1}^J w_j\delta_{f_j}
$$

converge weakly to $\rho,\lambda$. Their limits satisfy (1) almost surely. By (2), testing against any continuous functional and reindexing gives $R_*\rho=\rho$. Since $4\log 2/\log 3$ is irrational, $\rho$ is invariant under all rotations by continuity. Also $\lambda\le C\rho$ by testing with nonnegative continuous functions.

Write $m(f)=\min_s f(s)$ and $\bar f=L^{-1}\int_0^L f(s)\,ds$. The minimum is rotation invariant and Lipschitz in the uniform norm. By (2) and summation by parts,

$$
 \left|J^{-1}\sum_{j\le J}(w_j-1)m(f_j)\right|
 \ll_d J^{-1}D_J\sum_{j\le J}j^{-1/2}=o(1).
$$

Thus $\mathbb E_\lambda m=\mathbb E_\rho m$. Rotation invariance gives $\mathbb E_\rho\bar f=\mathbb E_\rho f(0)$. By [scale averaging](scale-average.md) applied to the bounded test $\mathbf1_E\mathbf1_{\rm odd}$,

$$
 \mathbb E_\rho \bar f\ge \log_3 2.
$$

For this last inequality, an unbounded trajectory cannot repeat, hence eventually exceeds every fixed bound $A$. Each later odd step has multiplier at most $(3+1/A)/2$. Each even step halves. Positivity then forces a lower limiting odd fraction at least $\log 2/\log(3+1/A)$. Send $A$ to infinity, use nonnegativity to sum over the minima in $E$, and divide by $d$.

## 4. Equality would require selecting a phase of measure zero

Start the circle at any minimizing phase of $f$, where the value is $m$. Apply (1) first forward from the minimum, then forward to the next copy of it. For $0\le u\le L$,

$$
 f(u)\le \min\{1-(1-m)e^{-u},\ 3m e^{-u}\}.
$$

The two bounds cross at $\log(1+2m)$. Integration gives $\bar f\le\phi(m)=\log_3(1+2m)$. Since $\phi$ is increasing and strictly concave,

$$
 \phi(1/2)=\log_3 2\le \mathbb E_\rho\bar f
 \le\mathbb E_\rho\phi(m)\le\phi(\mathbb E_\rho m).
$$

If $\mathbb E_\lambda f(0)\le1/2$, then $\mathbb E_\rho m=\mathbb E_\lambda m\le1/2$, forcing equality throughout. Hence $m=1/2$ almost surely under $\rho$ and the displayed upper envelope is attained everywhere by continuity. Such a function has a **unique** minimizing phase. By rotation invariance its location has uniform distribution under $\rho$. In particular the event that 0 minimizes has measure zero, also under $\lambda$ since $\lambda\le C\rho$. But $\mathbb E_\lambda f(0)=\mathbb E_\lambda m$ forces 0 to minimize almost surely. This contradiction proves strictness.

The upper estimate therefore forces $d=0$ and all the limiting mass in the trivial basin. Apply [the fixed-class theorem at modulus one](../targets.md#reusable-formal-points-of-entry) to obtain both official steps. The argument gives no implication from occasional isolated low readings with unbounded gaps and no sampling control.

## 5. A weaker requirement than a fixed weight cap

The bound $w_j\le C$ may be replaced by the following overlap requirement, retaining nonnegative weights, the same total and the same discrepancy.

$$
 \liminf_{J\to\infty}\frac1J\sum_{j\le J}\min(1,w_j)>0.
$$

The contribution of any fixed initial segment still vanishes since its total weight is at most its length plus $D_J$. This suffices for the bounded-basin limit and for (1) to hold almost surely in both limiting laws. Take a further subsequence for which $J^{-1}\sum_{j\le J}\min(1,w_j)\delta_{f_j}$ converges weakly to a measure $\xi$. It has positive mass and is dominated by **both** $\rho$ and $\lambda$. By the same equality argument the event that 0 minimizes the profile would have $\rho$-measure zero and $\lambda$-measure one. No such $\xi$ can exist.

There is a sharp warning about the proof when that overlap vanishes. Rotate the envelope from §4 with $m=1/2$ by $R$ at every step. It satisfies (1) and (2) exactly and has mean $\log_3 2$. To check (1), the derivative of $e^s f(s)$ equals either $e^s$ or zero away from its corners, with continuous values there. Now choose one minimum reading from each block of length $H_J\to\infty$ with $H_J=o(\sqrt J)$, giving it the whole block's weight. The maximal discrepancy is at most $H_J$. The selected readings tend to $1/2$ since finite prefixes of an irrational rotation become dense uniformly in the initial phase. A final incomplete block can have unit weights. This example concerns the profile inequalities alone. The [two-path argument](changing-blocks.md) excludes it for actual escaping trajectories using additional results about first arrivals and reciprocal weights. This removes even the overlap assumption.
