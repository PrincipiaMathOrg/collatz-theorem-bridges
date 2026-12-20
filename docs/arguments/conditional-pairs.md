# Expansion from conditional pairs of inputs

[One-premise reduction](../../cards/one-premise.md) · [Comparison with common endpoints](../../cards/mixing.md) · [Finite controls](../../checks/one_premise.py)

**Status.** Paper reduction. A sparse collection of conditional implications would suffice for `Win` on the Later branch, including the unbounded prices left by the one-premise reduction. No estimate giving that collection for all the sites is known here.

## What counts as a certificate?

Fix one site and one retained price $w$. Use $P=$ [`Derive`, lines 23–44](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedCrossing.lean&raw=1). A certificate at target $v$ with assumptions $a,b$ is a finite deduction of $v$ after adding $a,b$ to the ordinary starting set of this one derivation. It proves

$$
 P(a)\land P(b)\ \Longrightarrow\ P(v).
$$

Neither premise needs to be established in isolation. If both are true, substitute their actual proofs at the leaves. Each join still needs odd $r<w$ and both of its inputs. The [reduced arrows](../../cards/one-premise.md) can be used throughout because they remain valid under added assumptions.

A practical way of obtaining many pairs uses one common intermediate join. For $r<w$ odd, collect all neighbor positions whose single assumption yields $r$, and separately those yielding $3r$. If $J(r)$ as a single assumption yields $v$, every cross pair of distinct positions is certified. The deduction after $J(r)$ may itself employ earlier joins. Such products can be combined, with each position pair counted only once.

## An inequality a failed site forces

Place the integers $1,\ldots,M$ at the vertices of any $d$-regular undirected multigraph. Loops and repeated neighbors are permitted. Keep $d$ positions at each vertex. Let $\gamma>0$ be a lower bound on the spectral gap of its **normalized** Laplacian. At target $v$ build a simple graph $H_v$ on the $d$ positions. Mark a pair as an edge only if the two corresponding input labels have the certificate above. Put $c_v=\alpha(H_v)/d$, using the independence number.

Write $p$ for the fraction of true labels and $F$ for the false vertices, $q=1-p$. If $v\in F$, the positions of its true neighbors form an independent set in $H_v$. Thus

$$
 \gamma p q\ \le\ \frac{\#\{\text{edges crossing the two colors}\}}{Md}
 \ \le\ \frac1M\sum_{v\in F} c_v
 \ \le\ \rho q+\frac1M\sum_v(c_v-\rho)_+ .
 \tag{1}
$$

Count a crossing edge once at the false end, retaining multiplicity. The lower bound is the Rayleigh inequality for the centered true indicator, whose squared norm under uniform measure is $pq$. The mean energy of this indicator is the displayed crossing fraction. The last bound holds for every $\rho\ge0$.

Under a failed `Win`, $P(1)$ holds and $P(m)$ fails. Both colors have positive lower density by [`predecessor_progression_lower_density`, lines 555–585](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1) at modulus 1. Indeed each seed has an odd iterate prime to 3, obtained by taking the first odd step and stripping powers of two. Shortcut invariance and halving give ordinary invariance. Every predecessor of that iterate has the same label.

**Sufficient estimate.** At each fixed site take any unbounded sequence of $M$ with gap bounded below. Prove $\sum_v c_v=o(M)$. Formula (1) then contradicts the two lower bounds. The sequence, placement and graph may depend on the site.

**Finite variant with errors.** If actual derivations certify a fraction $a$ of the vertices, and a fraction $b>0$ individually lead to an output or $J(w)$ under a single added assumption, then $p\ge a,\ q\ge b$ under failure. Thus it even suffices at one scale to have

$$
 \frac1M\sum_v(c_v-\rho)_+ < b(\gamma a-\rho).
$$

The two sets must refer to the same site. This version needs no density theorem.

## A sparse prescribed collection

Take $M=n^2$. Use the [Margulis graph, Hoory–Linial–Wigderson, Construction 8.1 and Theorem 8.2](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/HLW06/hlw06.pdf#page=65) on $(\mathbb Z/n)^2$. Its eight moves send $(x,y)$ to $(x\pm2y,y)$, $(x\pm(2y+1),y)$, $(x,y\pm2x)$ and $(x,y\pm(2x+1))$. The cited upper bound on the nonconstant adjacency eigenvalues is $5\sqrt2<8$. Add eight stay-put moves and take every walk of length $t\ge1$ as a neighbor position, with $d=16^t$. The lazy operator has nonnegative eigenvalues, so the normalized gap of its power is at least $(8-5\sqrt2)/16>0$. Any uniform positive gap for the original family suffices.

Take $t\to\infty$ as slowly as desired. Partition the positions at each target into groups of size $s\mid d$, $s\to\infty$. Test pairs **only within each group**. Show that the total number $U$ of uncertified tested pairs is $o(Mds)$. This meets the sufficient estimate above.

Indeed, if an independent set has $k$ members in a group, all $\binom{k}{2}$ such pairs are missing. Thus $k\le1+\sqrt{2U_{\rm group}}$. Sum over groups and targets and apply Cauchy–Schwarz to obtain

$$
 M^{-1}\sum_v c_v\le 1/s + \sqrt{2U/(Mds)}.
$$

For example choose $t$ to be the least positive integer with $16^t\ge\log M$ and $s=4^t$. This requests $O(M(\log M)^{3/2})$ triples, with the fraction of all neighbor pairs tested tending to zero. The expansion theorem supplies the graph for free. The open part is to certify the required proportion of the **actual** triples by legal deductions.

## What does not transfer

[Zhu–Chugg, §III.A–B and Theorem 2](https://hal.usc.edu/chugg/docs/pubs/zhu2007bounds.pdf#page=3) connect stopping sets to expansion in bipartite Tanner graphs. There a check with one erased coordinate can recover that coordinate. The implication $A\land B\Rightarrow C$ is directed. For instance $A=C=1,B=0$ is allowed, even though a symmetric single-erasure rule would attempt to recover $B$ from the others. This is why (1) uses the independence number specifically at the output.

Even checking one incident pair at each target can fail. On the complete graph on six vertices with three labels of each color, give every false vertex a pair containing a false neighbor. At every true vertex pick an arbitrary pair. Every implication is respected. There is no contradiction despite excellent expansion. What matters is how large a set of true neighbors **could simultaneously evade the certified pairs**.

Mali's search `"PowerPairedUnit"` located [the Later split](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-08871a406e#n-08871a406e). The query `"S46" transport` found [the earlier-premise comparison](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-c3a31eb570#n-c3a31eb570). The searches for directed expansion and stopping sets did not supply this implication. The graph papers above were checked directly.
