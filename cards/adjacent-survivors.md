# Can late mergers improve the square-root bound?

**Goal — both open steps.** Count pairs with different eventual outcomes inside the set of adjacent integers that failed to merge during their first $k$ shortcut steps. A saving by *any* fixed power of $k$ on that set would suffice. Improving the exponent for balanced mergers in the first $k$ steps is impossible under the sharp tail law below.

## The formal target

Write $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. Continue through $1$. Put $I_k=[2^k,2^{k+1})\cap\mathbb N$ and $f(x)=\mathbf1_{\{x\text{ reaches }1\}}$. [`collatz_of_adjChanges_sqrt_saving`, lines 26–33](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAdjacentSqrtSaving.lean&raw=1) proves both `NoNontrivialCycle` and `NoDivergentOrbit` if some $\delta>0$ and $C$ give, for all sufficiently large $k$,

$$
\#\{x\in I_k:f(x)\ne f(x+1)\}\le C\,2^k k^{-1/2-\delta}.
$$

Its use of positive lower densities for both colours is internal to the [formal implication, lines 31–55](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FReachesOneLowerDensity.lean&raw=1).

**Fewer tests on paper.** A [first-crossing argument](../docs/arguments/sparse-scales.md) needs the same saving only at $k=2^j$ for all large $j$. This proof also gives a logarithmic version and an extension to sparse menus of directed comparisons.

## What the papers give

Let $J_h(x)$ count odd inputs before step $h$. A balanced merger by $h$ means $T^h x=T^h(x+1)$ and $J_h(x)=J_h(x+1)$. Such pairs stay merged. Let $E_k$ be the remaining inputs in $I_k$.

In [Leen, *Exact rates in Collatz synchronization*, Theorem 7.2 and Proposition 9.2](https://doi.org/10.5281/zenodo.23268751), the absorption time $A$ of the fair-bit pair chain from a fixed nonabsorbed integer state $z$ satisfies

$$
\sqrt h\,\Pr_z(A>h)\longrightarrow 2h_{\rm cap}(z)/\sqrt\pi>0 .
$$

This gives **$|E_k|\sim\kappa\,2^k/\sqrt k$ for some $\kappa>0$**. Indeed $T^k(r+a2^k)=T^k(r)+3^{J_k(r)}a$, with unchanged first $k$ parities. Balanced merger is constant on each class modulo $2^k$, and the octave contains every class exactly once. [Petojević and Tamura, Corollary 11.12 and Proposition 12.3](https://arxiv.org/pdf/2611.39424v1) also give density-one eventual balanced merger at each fixed nonzero offset and a lower bound of order $h^{-1/2}$ on the chain's surviving fraction.

## The missing extension

A sufficient new result would give the following **conditional contraction on the actual integers**. For $x\in E_k$ form the two endpoints $X_x=T^kx$ and $Y_x=T^k(x+1)$. Let $S_0=E_k$. For $s\ge1$ keep in $S_s$ just the $x\in E_k$ for which the two lists

$$
(T^a X_x)_{0\le a\le sk}
\quad\text{and}\quad
(T^b Y_x)_{0\le b\le sk}
$$

are disjoint. A common value at *different* clocks suffices. Seek constants $0<\eta<1$, $\alpha>0$, $C<\infty$ such that for every sufficiently large $k$ and $0\le s<\lceil\log_2 k\rceil$,

$$
|S_{s+1}|\le(1-\eta)|S_s|+C k^{-\alpha}|E_k|.
$$

This holds for any family of deterministic pair processes in which a fixed fraction of the surviving pairs can be coupled at each stage up to the indicated additive error. The uniform contraction for Collatz is open. At $r=\lceil\log_2 k\rceil$, iteration gives

$$
|S_r|/|E_k|\le k^{\log_2(1-\eta)}+(C/\eta) k^{-\alpha}.
$$

All opposite-colour pairs survive every stage, since $f$ is invariant under $T$. The formal estimate follows with $\delta=\min(\alpha,-\log_2(1-\eta))$. The finite horizon is a proposed sufficient strengthening. Bounding the fraction of opposite-colour pairs in $E_k$ directly by $O(k^{-\delta})$ would already work.

## Where the transfer stops

[Leen, *Late synchronization*, Corollary 8.4](https://doi.org/10.5281/zenodo.23268753) gives $\Pr(A>yt\mid A>t)\to y^{-1/2}$ for uniform integer starts in $[N,2N)$, $t\to\infty$ and fixed $y\ge1$ with $2^{\lceil yt\rceil}/N\to0$. The condition fails at $t=k$ and $N=2^k$. The conditioned-history convergence in Theorem 7.2 above concerns fixed-length histories. Neither result supplies fresh fair bits after all $k$ source bits have been used. Even in the fair-bit model, a fixed multiple of the initial clock leaves a constant fraction of survivors.

The [small exact check](../checks/adjacent-survivors.py) counts $|E_{16}|=40\,295$ and successive disjoint populations $36\,979$, $32\,977$, $26\,162$, $19\,465$. This illustrates the denominator and the need for later stages. No uniform contraction follows. The first test for a proof is whether the fraction of pairs coupled in a block stays bounded away from zero while the remaining population still exceeds the error allowance.

[Source versions and search trail](../docs/sources/analytic.md)
