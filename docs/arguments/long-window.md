# One observation in a long window across many scales

[Two arbitrary dates](observation-times.md) · [Sampling one block](one-per-block.md) · [Finite counting control](../../checks/long_window.py)

**What changes.** A single observation may be chosen anywhere in a long interval. In exchange, the coverage estimate must hold on enough different scales. The proof follows one hypothetical escaping path from its fixed minimum. Too many successful scales would force that path to visit a small interval too many times.

**Status.** This is a paper implication using the external laws and the finite visit bound below. The required coverage has no proof here.

## The sufficient estimate

For arbitrarily large integers $J$, choose integers $H\ge1$ and real $R\ge2$, common throughout $J\le j\le2J$, such that

$$
 H R^{19/20}=o(J).
 \tag{1}
$$

At each scale take the positive starts up to $2^j$, grouped in consecutive full blocks of $L_j=o(\sqrt j)$ members. A block passes if it contains one start $n$ and one shortcut date $t$ satisfying

$$
 5j\le t<5j+H,\qquad T^t n\le R .
 \tag{2}
$$

Choose $n$ and $t$ separately for each block. **Show that on at least $\delta J$ scales, for a fixed $\delta>0$, all but a vanishing fraction of the blocks pass.** The vanishing error must be uniform on those scales.

* This estimate implies `NoDivergentOrbit`.
* To imply **both** open steps, accept only values in $\{1,2\}\cup\{y\le R:2^{a_J}\mid y\}$ with integers $a_J\to\infty$. This eventually misses every member of any fixed nontrivial cycle. Requiring evenness alone need not miss a cycle during a long window.

For example $H=\lfloor\sqrt J\rfloor$ and $R=J^{13/25}$ give $H R^{19/20}\le J^{497/500}$. Or use $H=1$ with $R=J$. The single-scale union bound in [the menu test](observation-times.md#if-only-one-hit-is-available-among-many-dates) needs $H R^{19/20}=o(\sqrt J)$.

One may use a different single residue class modulo $Q_j=2^{o(j)}$ on each scale. Write $\ell_j=v_2(Q_j)$. Require $\ell_j=O(\sqrt J+H)$, and take $L_j=o(\sqrt{j/(1+\log Q_j)})$ consecutive **class members** per block. Take all rates uniformly as $J$ grows. In the full sample put $Q_j=1$ and $\ell_j=0$.

## First put the observations on a full interval

By the [block and progression comparisons](one-per-block.md#why-the-conclusion-survives-arbitrary-choices), the pass fraction differs by $o(1)$ from the probability of the corresponding observation for a uniform start $z$ through

$$
 X_j=3^{r_j}2^{j-\ell_j},\qquad t_j=5j-\ell_j
$$

with dates $[t_j,t_j+H)$. Here $r_j$ counts odd inputs on the first $\ell_j$ common steps of the class. Equal endpoints at the early merger time give equality at **every** subsequent date, so no factor $H$ multiplies the comparison error. Both $\log X_j\asymp J$ and $\log X_j=j\log 2+O(\ell_j)$ hold.

## A fixed minimum explains a positive fraction of starts

Use [David Leen, *Brownian motion in Collatz orbits*, pp. 1–2, Theorem 1 and Corollary 1.1](https://doi.org/10.5281/zenodo.23269488). For the shortcut map the whole-orbit minimum $m(z)$ has limiting masses $p_m$ summing to one. With $\tau(z)$ its first attainment time and $\mu=2/\log(4/3)$, for every fixed $m$ and real $b$,

$$
 \lim_{X\to\infty}
 \Pr_{2\le z\le X}\{m(z)=m,\ \tau(z)\le \mu\log z+b\sigma\sqrt{\log z}\}
 =p_m\Phi(b).
$$

Here $\sigma^2=2(\log 3)^2/(\log(4/3))^3$ and $\Phi$ is the standard normal distribution function. The omitted start 1 costs $O(1/X)$. If $p_m>0$, a fixed positive fraction of the sample has minimum $m$ and

$$
 |\tau-\mu\log X_j|\le C\sqrt J.
 \tag{3}
$$

Indeed take the difference at $b=1$ and $b=-1$ and discard $z<X_j e^{-\sqrt J}$. This argument is uniform for the scales in the band because their smallest $X_j$ tends to infinity.

An unbounded orbit would give positive lower density of unbounded starts by the [boundedness criterion](../targets.md#reusable-formal-points-of-entry). A nontrivial cycle would give positive lower density to its own basin by the [predecessor theorem](endpoint-tests.md#2-a-freely-chosen-time-for-full-convergence). Each property is determined by the future of the minimum. Since the minimum law has total mass one, in either case some **fixed** $m$ of positive mass has the specified property.

Put $\beta=5-\mu\log 2>0$. For starts in (3),

$$
 t_j-\tau=\beta j+O(\sqrt J+H).
$$

By (1) the error is $o(J)$. If the fixed $m$ leads to a nontrivial cycle, every such start is already on it by the window for large $J$. These starts contradict near-total coverage for the restricted list. This settles the cycle implication.

## Count visits on one escaping path

Now suppose the future of $m$ is unbounded. Every good scale has a fixed positive fraction of starts satisfying (3) with this minimum **and** passing (2) after the clock shift. For each such start a low visit $u$ on the single path from $m$ satisfies

$$
 T^u m\le R,\qquad |u-\beta j|\le C'(\sqrt J+H).
$$

Let $V_j$ count the distinct such visit times in this band. In particular $V_j\ge1$. There is a second lower bound. For every integer $s\ge0$,

$$
 \Pr(m(z)=m,\ \tau(z)=s)\le\Pr(T^s z=m)\ll J^{-1/2}
$$

by the [uniform singleton bound](endpoint-law.md#main-inequalities), since $m$ is nonperiodic. Each fixed $u$ can serve at most $H$ possible values of $s$ on scale $j$, from $t_j\le s+u<t_j+H$. Thus $V_j\gg \max(1,\sqrt J/H)$. This step matters when $H<\sqrt J$.

On the other hand, every visit $u$ can serve only $O(\sqrt J+H)$ scales because $\beta>0$. The entire escaping path visits $[1,R]$ at most $O(R^{19/20})$ times by [`SummableOrbitWeights.bounded`, lines 61–65](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FSummableOrbitWeights.lean&raw=1) and its [finite-prefix application](endpoint-tests.md#a-single-low-observation-with-an-improved-cutoff). Summing over the good scales gives

$$
 \delta J\max(1,\sqrt J/H)
 \ll \sum_{j\ \mathrm{good}} V_j
 \ll (\sqrt J+H) R^{19/20}.
$$

Divide by $\max(1,\sqrt J/H)$ to get $J\ll H R^{19/20}$, contradicting (1).

## A summability criterion that allows sparse good scales

There is a more general way to pay for the successful scales. Take disjoint dyadic bands $J=2^b$, $J\le j<2J$. In each band let $G_b$ count scales on which almost every block passes, with a uniform error tending to zero as $b$ grows. Take common bounds $1\le H_b\le C_0 J$ and $R_b\ge 2$ in that band. The sampling hypotheses above still apply, including $\ell_j=o(j)$ and $\ell_j=O(\sqrt J+H_b)$. Replace (1) and the positive proportion of scales by the single divergence condition

$$
 \sum_b \frac{G_b}{H_b R_b^{19/20}}=\infty .
 \tag{4}
$$

This suffices for boundedness, and for both steps with the same restriction on the accepted values. Indeed, even when $H_b$ is comparable to $J$, the **beginning** of the window satisfies $t_j-\tau=\beta j+O(\sqrt J+\ell_j)$ on (3). Thus all the witnessed visits on the escaping path lie in $[cJ,CJ]$ for fixed $c>0$ and $C<\infty$. Count only those visits and repeat the two bounds for $V_j$. One obtains

$$
 \frac{G_b}{H_b R_b^{19/20}}
 \ll \frac{\#\{cJ\le u\le CJ:T^u m\le R_b\}}{R_b^{19/20}}
 \le \sum_{cJ\le u\le CJ} (T^u m)^{-19/20}.
$$

The intervals $[c2^b,C2^b]$ have bounded overlap. The right side is summable in $b$ by the uniform bound on all finite partial sums along **this one path**. This contradicts (4). For cycles the earlier argument only needs unbounded good scales and the stated growing divisibility filter.

For example, if $H_b=1$ and $G_b\gg J$ in every large band, $R_b=(J\log J)^{20/19}$ works by divergence of the harmonic series. Another option is $G_b\gg J/b$, $H_b=1$ and $R_b=J^{20/19}$. The sizes of the thresholds are less important than the summability test. It links different experiments to one obstruction even if none of them individually forces a contradiction.

## Why a positive fraction of blocks is insufficient here

A positive fraction of **scales** works because all those scales have to account for the same path. A positive fraction of **blocks** on each scale could be supplied entirely by the known basin of 1. Indeed that basin has positive lower density, so $p_1>0$. Formula (3) already puts a positive fraction on the trivial cycle before the window. The same sampling comparisons carry that fraction to the blocks. No estimate on a hypothetical unbounded basin follows from that observation.

The [finite control](../../checks/long_window.py) checks the two counts for visit times, first arrivals and scales. It tests the counting argument only. It supplies no distribution law or missing coverage estimate.
