# Choose a date and a residue at the selected scale

[One bit](../../cards/one-bit.md) · [Growing blocks of scales](changing-blocks.md) · [Class sampling](one-per-block.md) · [Formal goals](../targets.md)

**Open estimate.** For arbitrarily large $J$, partition the scales $1,\ldots,J$ into consecutive blocks $I$ of maximum length $o(\sqrt J)$. For each block choose one $j\in I$. Make the following choices at that scale.

1. Choose any one class modulo $Q=2^{o(j)}$ with $\ell=v_2(Q)=o(\sqrt j)$.
2. Choose **one shared date** $5j+u$ in shortcut steps, where $u$ is an integer of either sign with $|u|=o(\sqrt j)$.
3. Let $B'_j$ be the fraction of the positive class members through $2^j$ whose output at that date is odd. Optionally use one arbitrary representative from each full group of $o(\sqrt{j/(1+\log Q)})$ consecutive class members, with equal group sizes.

It would suffice for **both official steps** to prove

$$
 \frac1J\sum_I |I| B'_j\le\frac12+o(1).
 \tag{A}
$$

The choices can be made after looking at all candidate readings. Use the little-$o$ conditions uniformly as the selected scales tend to infinity. A finite initial set of scales is immaterial. The argument below is on paper and inherits the hypotheses of [the growing-block proof](changing-blocks.md). It gives no proof of (A).

**Larger date changes.** One can even drop $\ell=o(\sqrt j)$ and use the entire range $\log Q=o(j)$. Count the odd inputs $r$ in the first $\ell$ steps, which are common to the class. Replace the restriction on $u$ by

$$
 u-\mu\log 3\, (r-\ell/2)=o(\sqrt j),\qquad \mu=2/\log(4/3).
 \tag{1}
$$

A date adjusted for a large forced prefix can move by much more than $\sqrt j$. The adjustment accounts for the change in the predicted time to the minimum.

## 1. Reducing the sample to a rotated interval

Write $\nu_t(X)$ for the law of $T^t n$ from a positive uniform start through $\lfloor X\rfloor$. Put $b=\log 2$, $L=\log 3$, $R=2^j$. Let $s\in[0,L)$ represent $-ub$ modulo $L$. We claim that the entire empirical output law of the selected sample differs from

$$
 \nu_{5j}(Re^s)
 \tag{2}
$$

by $o(1)$ in total variation.

First, the [two class comparisons](one-per-block.md#why-the-conclusion-survives-arbitrary-choices) give $\nu_p(X)$ within $o(1)$, where

$$
 X=3^r 2^{j-\ell},\qquad p=5j+u-\ell.
$$

Indeed, writing $Q=2^\ell d$ with $d$ odd, the forced steps leave a progression of odd difference $3^r d$. The logarithm of this difference is $O(\log Q)$ and the list has $M=2^j/Q+O(1)$ members. The cited [Leen estimate, Lemma 2.2 and Theorem 2.11](https://doi.org/10.5281/zenodo.23268751) couples its elements to each translate through that difference by $\lfloor(\log_2 M)/2\rfloor$ steps up to error $O(\sqrt{(1+\log Q)/j}+M^{-1/2})$. This time precedes $p$ even under (1). The fraction of groups with variation is bounded by this error times the group size, plus the negligible end effect. The conclusion is uniform over the choice of representatives.

For $\ell,|u|=o(\sqrt j)$ there is a short proof of the rest. Use [the doubling and tripling comparisons](endpoint-law.md#1-couple-nearby-starts) $\ell$ and $r$ times respectively to replace $(X,p)$ by $(R,5j+u)$. Each doubling adds a step and each removal of a factor of three leaves the date unchanged. Then remove one positive date shift by dividing the sample size by two, or remove one negative shift by doubling it. After each step multiply or divide by three if needed to keep the size in $[R,3R)$. The final size is $Re^s$. Every comparison costs $O(j^{-1/2})$, since the intermediate log sizes are $j\log 2+o(j)$ and all dates are $5j+o(j)$. The total error tends to zero.

## 2. A general comparison for larger changes

For (1) we prove the following lemma. Suppose $X,Y\to\infty$, $\log Y/\log X\to1$, and the two integer dates $p,q$ satisfy

$$
 \frac{p-\mu\log X}{\sqrt{\log X}}\to+\infty,\qquad
 q-p-\mu\log(Y/X)=o(\sqrt{\log X}),\qquad
 \operatorname{dist}\bigl(\log(Y/X)-(q-p)b,L\mathbb Z\bigr)=o(1).
$$

Then $\|\nu_p(X)-\nu_q(Y)\|_{\rm TV}\to0$. To apply this with the preceding $X,p$, take $Y=Re^s$, $q=5j$. The second expression becomes $\mu L(r-\ell/2)-u-\mu s$ since $\mu b-1=\mu L/2$. The third vanishes because $s+ub-rL\in L\mathbb Z$. This proves the claimed transfer to (2) once we establish the lemma.

**Proof of the lemma.** Fix a large integer $N$. On the interval $X<n\le3X$ sample with probability proportional to $1/n$. Label a start by its first value $v$ in $[1,N]$ under the shortcut map and use a separate symbol for no visit. Use the analogous sample at $Y$.

For each $v$ the corresponding set $A_v$ is invariant under the ordinary map above $N$. An odd start above $N$ first goes to a larger even number and then to its shortcut successor. Every member of $A_v$ enters $[1,N]$. Thus [Leen, *Brownian motion in Collatz orbits*, Theorem 2](https://doi.org/10.5281/zenodo.23269488) gives a natural density $d_v$ and a Gaussian law for the **shortcut** first entrance time $\tau$ on that cell. By partial summation, in either shell the mass of the cell tends to $d_v$. For $d_v>0$ its conditional clock has the standard normal limit after centering at $\mu\log X$ and dividing by $\sigma\sqrt{\log X}$, or using $Y$ respectively, with [the same $\sigma$](scale-average.md#1-precise-statement-and-inputs). The limiting mass of no visit is $\sum_{m>N}p_m$ by the whole-orbit minimum law.

The [shell shift proof](changing-blocks.md#4-matching-the-two-arrival-times-in-a-logarithmic-shell) applies to these clocks. Before $\lfloor(\log_2 X)/2\rfloor$ steps all values from the shell exceed $N$ for sufficiently large $X$. Thus adjacent merger by then preserves both the cell and its clock, and doubling adds one to the first entrance time. Comparing the doubled shell with the original via tripling gives a one-step shift cost $O_{N,v}((\log X)^{-1/2})$ in conditional total variation. The same holds at $Y$.

For each fixed positive-mass cell, the two conditional clock laws can now be coupled with $\tau_Y-\tau_X=q-p$ except on probability $o(1)$. Indeed the common quantile coupling gives that equality up to $o(\sqrt{\log X})$ almost surely by the first two scale and clock conditions. Smooth both laws by the same uniform interval of length $\lfloor\epsilon\sqrt{\log X}\rfloor$. Their total variation distance after alignment tends to zero by the interval overlap estimate, and smoothing costs $O_{N,v}(\epsilon)$ by the shift bound. Let $\epsilon\downarrow0$, then couple the unsmoothed clocks by their common mass. The two shell samples can first match the finitely many cell labels up to $o(1)$, then use these couplings and sample starts conditional on the clocks. Both observed dates follow entrance with probability tending to one on each matched cell. Hence the two outputs coincide there up to vanishing error.

There is also phase agreement. Before the first entrance the trajectory is injective, since any repetition would prevent that entrance. By [the finite prefix weight bound](endpoint-tests.md#a-single-low-observation-with-an-improved-cutoff),

$$
 0\le c(n)=\sum_{i<\tau,\ T^i n\ {\rm odd}}\log(1+1/(3T^i n))
 \ll N^{-1/20}.
$$

The exact product of step ratios gives $\log(n/X)\equiv\log v+\tau_X b-c(n)-\log X\bmod L$. Compare the corresponding expression at $Y$. The last condition of the lemma shows that the two phases in $[0,L)$ are within $O(N^{-1/20})+o(1)$ on the circle. For a shell sampled with weights $1/n$, the unconditional phase tends to uniform on $[0,L]$. Thus replacing circle distance by ordinary distance only adds an exceptional probability $O(N^{-1/20})+o(1)$ from the seam.

Finally weight each shell sample by $e^{\log(n/X)}=n/X$, or by $n/Y$ respectively. These weights are bounded by three and differ by $O(N^{-1/20})+o(1)$ off the exceptional sets. For any event in the output, the weighted shell expectation at $X$ equals

$$
 \frac{3\nu_p(3X)-\nu_p(X)}{L} + o(1)
 =\frac{2\nu_p(X)}{L}+o(1)
$$

evaluated on that event, uniformly, by tripling and the shell normalization. The same holds at $Y$. The coupling bounds the total variation error by $O(\sum_{m>N}p_m+N^{-1/20})+o(1)$ for fixed $N$. Sending $N$ to infinity proves the lemma.

## 3. Why the original contradiction still applies

Under a positive density $d$ of unbounded starts, their contribution to (2)'s odd fraction is $d f_j(s)+o(1)$, bounded below by $d\min f_j-o(1)$ using the [profiles](block-minimum.md#2-how-the-unbounded-fraction-varies-with-the-sampling-interval). The bounded basins give the same limiting contribution as before, since $\log(Re^s)=\log R+O(1)$, the date is still late and the fixed cycle phases equalize. Thus (A) forces exactly the [extremal profile](changing-blocks.md#1-what-equality-would-require) excluded by the two-path argument. The resulting unit density of the trivial basin implies both steps.

The proof also works with any nonnegative weights $w_j$ totaling $J$ such that

$$
 \sum_{t<J}\frac{1}{\sqrt t}\left|\sum_{j\le t}(w_j-1)\right|=o(J).
$$

This is the summation-by-parts error bound for the minima, whose successive differences are $O(j^{-1/2})$. It implies that every fixed initial segment receives $o(J)$ weight. For one selected scale per block of maximum length $M_J=o(\sqrt J)$, the sum is at most $2M_J\sqrt J=o(J)$.

## 4. Why each scale needs a common date

On the true loop $1,2$ with a uniform initial phase, either of two consecutive dates has odd probability $1/2$. Choosing the date separately for each input gives zero. More pointedly, the shortcut with odd branch $(3n+5)/2$ has the cycle $19,31,49,76,38$. On its uniform phases either fixed date gives $3/5$ odd, while choosing the better of two consecutive dates per input gives $2/5$, since only two phases are odd at both. This crosses the decisive threshold in a system with a nontrivial cycle. It rules out moving the date choice inside the input average in the phase argument. It does not assert a counterexample to Collatz.
