# Three ways an output histogram could finish a proof

[Overview](../../cards/entropy.md) · [Uniform return and phase estimates](endpoint-law.md)

Use $\mu=\mu_t(N)$ and $p_y=\mu(\{y\})$ as in the uniform estimates. A finite shortcut orbit is bounded in the ordinary convention too, since skipped states are twice the subsequent shortcut output. A repeated shortcut state gives a periodic tail. Write $\mathcal U$ for the starts on unbounded orbits. Membership in $\mathcal U$ is unchanged by iteration.

## 1. Divergence without classifying cycles

Every $y\in\mathcal U$ is nonperiodic, so $p_y\le C/\sqrt{\log N}$ at **every** time. Thus for any set $B_N$,

$$
 \frac{\#(\mathcal U\cap[1,N])}{N}=\mu(\mathcal U)
 \le 1-\mu(B_N)+C|B_N|/\sqrt{\log N}.
$$

In particular concentration on $o(\sqrt{\log N})$ states along one sequence proves upper natural density one for bounded starts. Alternatively

$$
 H(\mu)=\sum_{p_y>0}p_y\log(1/p_y)
 \ \ge\ \mu(\mathcal U)(\tfrac12\log\log N-\log C).
$$

Either zero-density conclusion feeds [`MazurConsequences`, lines 9–12](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FMazurConsequences.lean&raw=1). No upper bound on the **sizes** of the selected states appears.

### A single low observation, with an improved cutoff

[`SummableOrbitWeights.bounded`, lines 61–68](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FSummableOrbitWeights.lean&raw=1) gives a uniform bound $1200003$ on each finite sum of $(T^{i+1}x)^{-19/20}$ on an injective path starting at an odd $x$. The theorem allows any nonnegative weights with $w_i^{20}(T^{i+1}x)^{19}\le1$. Starting at an even input only adds its initial halving chain and the first odd input, costing at most $\sum_{a\ge0}2^{-19a/20}$.

Let $\mathcal D$ be **all nonperiodic points**, including transients of bounded paths. Take $g(y)=1_{\mathcal D}(y)y^{-19/20}$. The uniform sum bound applies for all horizons. On an eventually periodic orbit truncate just **before** its first periodic point. The retained finite prefix is injective, and the lemma only needs injectivity on the finite interval. An orbit starting on a cycle contributes zero. This is why we use `bounded` rather than its infinite-path corollary. [The occupation estimate (3a)](endpoint-law.md#3-a-bound-for-sets-visited-a-few-times) gives, for $t\ge\tfrac12\log_2 N$,

$$
 \Pr(Y\le R,\ Y\in\mathcal D)\ll R^{19/20}/\sqrt{\log N}.
$$

Thus **one common time** with $\Pr(Y\le R)=1-o(1)$ and $R=o((\log N)^{10/19})$ suffices. For instance at $N=2^j$ take $t=5j$ and $R=j^{13/25}$, since $(13/25)(19/20)=247/500<1/2$. The time can even vary with the scale within the allowed range. This does not follow from a bound on the minimum of the first $5j$ iterates. The minimum usually occurs at different dates for different starts.

[`PairedDistortion.moment_count`, lines 368–380](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FPairedDistortion.lean&raw=1) would already give an exponent $0.51$ by bounding visits below $2^k$ by $(32/25)(125/64)^k$. The summable weight improves the permissible cutoff. Another sufficient construction counts [many observations on each individual trajectory](../../cards/return-occupation.md).

### A single test for both steps

Suppose $C_N$ contains $1-o(1)$ of the output mass and either $|C_N|=o(\sqrt{\log N})$ or $C_N\subseteq[1,R]$ with $R=o((\log N)^{10/19})$ at the time allowed above. Suppose also that the directed graph of shortcuts **inside** $C_N$ has no complete nontrivial cycle. This last condition has a finite check. The set may change with $N$.

All nonperiodic outputs then have mass $o(1)$ by the preceding estimates, so divergence is impossible. If a fixed nontrivial cycle $C$ existed, its basin would have positive lower density by the predecessor argument below. Its observed endpoints are on $C$ except for transient mass $o(1)$. By equal phase shares each point of $C$ would have mass bounded below by a positive constant for all sufficiently late sample scales. Omitting even one point from $C_N$ would contradict its stated coverage. This proves both steps.

There is also a shorter way to handle a missing phase, without equal phase shares. If the cycle has length $l$ and basin density bounded below by $\eta>0$, some $z$ on it has $p_z\ge\eta/l-o(1)$. For $0\le h<l$, the doubling comparison in [§1](endpoint-law.md#1-couple-nearby-starts) iterates to $\mu_t(N)=T_*^h\mu_t(2^hN)+O_l((\log N)^{-1/2})$ in total variation. At each doubling use the same residue period $2^{\lfloor(\log_2 N)/2\rfloor}$ and time at least $t$. The larger sample contains the original one, so $\mu_t(2^hN)(\{z\})\ge 2^{-h}p_z$. Choose $h$ taking $z$ to the omitted point. Its mass at the original scale is at least $2^{-h}\eta/l-o(1)$, a contradiction. Both the omitted point and $z$ may vary with the sample.

For example at $N=2^j$, $t=5j$ it would suffice to show

$$
 \Pr\bigl(Y=1\ \text{or}\ (Y\text{ even and }Y\le j^{13/25})\bigr)\longrightarrow1
$$

along one unbounded subsequence. The list cannot contain another whole cycle because repeated even steps strictly decrease. The bound is a **target**. No estimate proving the displayed limit is known here.

## 2. A freely chosen time for full convergence

There is no positive shortcut fixed point. The only cycle of length two is $1,2$. Indeed the two equal parity words of length two have no positive fixed point, and the mixed words give 1 and 2 by solving their affine equations.

For an atom of period at most a fixed $L$, [equal phase shares](endpoint-law.md) bound its mass by $1/l+o(1)$ where $l$ is its least period. For larger periods the bound $3/L+O(1/\sqrt{\log N})$ suffices, and for nonperiodic points the mass tends uniformly to zero. Consequently a moving atom of mass at least $1/2-o(1)$ has to be one of 1 and 2, and the other has the same mass up to $o(1)$. This forces the fraction of starts reaching 1 to approach 1 along the sequence. Apply [`ProgressionDensity.progression_class_iff_collatz` at modulus 1](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1). For two independent starts the equality probability is $\sum_y p_y^2\le\max_y p_y$, so a lower bound $1/2-o(1)$ on collisions works too.

For cycles alone, if a nontrivial cycle $C$ exists, it gets positive lower basin density by [`predecessor_progression_lower_density`, lines 555–585](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1). Pick an odd member prime to 3. Every cycle has an odd input, its odd step leaves a nonmultiple of 3, and this persists. Ordinary predecessors of the chosen odd member visit it under the shortcut as well. For each finite population take $t$ so large that every member of this basin in the population is on $C$. Then $\max_{y>2}p_y$ is bounded below by a fixed positive constant depending on $C$. This proves the stated supremum test. An ordinary nontrivial periodic orbit would give a nontrivial shortcut cycle by keeping its odd states and the prescribed halvings.

## 3. At a specified date, including S07

Now use the extra [Leen input, Theorem 1 and Corollary 1.1](https://doi.org/10.5281/zenodo.23269488). At $N=2^j$ let $t$ be either $\lfloor2j/(2-\log_2 3)\rfloor$ (central) or $5j$ (late), and set $a=1/2$ or $1$, respectively. For each cycle $C$ let $d_C$ be the natural density of its eventual basin. Then

$$
 \mu_t(N)(C)\to a\,d_C .
$$

**Proof.** The minimum $m$ of the whole positive orbit exists whether or not the orbit converges. Its limiting distribution is a probability distribution. For each fixed $m$ the joint law of that minimum and its first-attainment time gives a fraction $a$ of its limiting mass by $t$, unchanged by adding any fixed integer to $t$. The centering uses $\log n$. Replacing it by $\log N$ in the central limit costs $o(1)$ in probability after division by $\sqrt{\log N}$, since $\log(N/n)$ is tight. For a minimum whose forward orbit reaches $C$, arriving by $t$ minus the fixed travel time from $m$ to $C$ suffices. Conversely if already on $C$ by $t$, the whole-orbit minimum was attained by $t+|C|$, since all future states appear in that many steps. Sum on a fixed finite list of minima and use the vanishing tail. This also establishes $d_C$ by summing the appropriate minimum masses.

[Formula (4)](endpoint-law.md#5-consequence-for-all-fixed-moments) now gives for fixed $p>1$

$$
 \sum_y p_y^p\to a^p\sum_C d_C^p |C|^{1-p}.
$$

For bounded periods there are only finitely many cycles, and the longer ones contribute at most $L^{1-p}$ beyond length $L$. This recovers the central formula in [*The integer at a given Collatz date*, Theorem 2](https://principia-math.com/api/ws/files/77bc134d987f159f7080e0c998c1c0a2#page=2) by a separate route.

At the central clock, a single mass $1/4-o(1)$ forces the trivial cycle to have density one, using the phase and long-period bounds. Equivalently, the collision threshold $1/8$ can be reached only if $\sum_C d_C^2/|C|=1/2$. Since $\sum_C d_C\le1$ and all cycles have length at least two, equality requires one basin of density 1 and period two. At the late clock the same thresholds are $1/2$ and $1/2$. The **upper** limits follow from the input laws. The corresponding **lower** estimates are the open problems.

For the cycle-only test at $5j$, a nontrivial cycle of positive basin density would contribute a fixed positive atom. For the divergence-only test, the finite-cycle part of the late law would cover all but arbitrarily small mass if all starts were bounded. The small-support assertion therefore isolates a genuinely different question from saturation on the one trivial cycle.
