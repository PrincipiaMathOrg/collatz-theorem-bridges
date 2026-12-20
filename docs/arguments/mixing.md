# Can a sparse set of common endpoints force one basin?

**Paper argument for review · 20 December 2026.** We adapt a three-index consistency test from the OpenAI BSD paper and the per-layer error estimate in Anthropic's Hilbert space construction. The deductions here are finite-dimensional. No BSD or invariant-subspace conjecture is assumed. The new arithmetic requirement is to certify sufficiently many common endpoints on a sequence of growing samples. Section 6 gives a small exact example and specifies how much can be missing.

## 1. Use one representative per interval

Use the shortcut $T$ and $f=\mathbf1_{\mathrm{ReachesOne}}$. Partition $[1,N]$ into $M$ successive intervals of equal integer length $L$, so $N=ML$. Let $a_i$ be **any one fixed choice** from interval $i$. Put $g_i=f(a_i)$, $p=M^{-1}\sum_i g_i$ and $v=p(1-p)$.

By [the adjacent-variation bound (2)](dilations.md), at most $O(N/\sqrt{\log N})$ intervals contain a change of $f$. For $L=o(\sqrt{\log N})$, the mean of $g$ differs from the full mean by $o(1)$, uniformly in the choices. This costs once, independently of how many times the chosen points are used. One may change the choices with $N$.

[`AffineCriterion.reachesOneBool_both_pos_lower_density_of_not_collatz`](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FReachesOneLowerDensity.lean&raw=1) forces $v$ bounded below by a positive constant if either official step fails. Thus $v=o(1)$ along **one unbounded sequence** suffices for both steps and [full convergence](https://principia-math.com/api/collatz/file?path=Collatz%2FReduction.lean&raw=1). For another invariant binary mark the same argument rules out the simultaneous existence of positive witnesses of both colors via [`PowerSignedHart.mass_of_witness`](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerSignedBasin.lean&raw=1).

To certify a pair $(i,j)$, give finite nonnegative clocks $s,t$ with $T^s a_i=T^t a_j$. This works even when the common point has unknown fate. A derivation of equality for the very same predicate also suffices. Choosing different representatives at different occurrences of $i$ would need additional equality proofs.

## 2. Which steps from the two papers survive?

* [OpenAI, December 19 BSD paper, Theorems 1.1–1.3](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf) gives the rank identity $\operatorname{rank}E(\mathbb Q)=\operatorname{ord}_{s=1}L(E,s)$ for elliptic curves over $\mathbb Q$. The [October 7 low Selmer corank theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/exact-bsd-low-selmer-corank.pdf) also gives the leading coefficient when a prime $q$ has $q$-primary Selmer corank zero or one. The December rank equality leaves the general leading coefficient undetermined. For the [S14 modular projection proposal](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-8d38d895d4), a relation at $U_3$ supplies neither an elliptic curve with the required coefficients at all good primes nor a modularity theorem for the projected series. Neither BSD statement discharges that step.
* The usable argument is [§12.7, equation (12.10) and the common Gram space construction](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L55016-L55065). It compares a pair label $R_{ij}$ to $R_{ik}R_{jk}^*$ through a third index, averages over that index and uses the resulting low-rank approximation. The [Lean cocycle file, lines 29–45 and 199–231](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/BSD/RADCOM/C11/Frames/Cocycle.lean#L199-L231) imposes joint compatibility and restricts to a successful event. Our scalar labels in §4 are affinities, which may vanish. We must explicitly guard against vanishing labels. The proof below needs no exchangeability limit or tensor realization.
* [Claude, Anthropic, Theorem 1.1, Lemma 3.2 and §5](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/paper.pdf) constructs **one** bounded operator on complex $\ell^2$ whose only closed invariant subspaces are zero and the whole space. The forward operator $e_n\mapsto e_{Tn}$ on positive integers is bounded by $\sqrt2$ since each point has at most two preimages. Its span of $e_1,e_2$ is already a nonzero proper invariant subspace. Direct application therefore fails.
* The exact reusable estimate is the [Lean `splitting` induction](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/Minimal/Tower.lean#L374-L399). Errors in disjoint orthogonal blocks cost their maximum. Successive levels cost their sum. Section 3 gives a finite version for actual stochastic transitions. Section 6 shows a case where summing over individual blocks would lose the estimate.

## 3. Charge only the uncertified transition mass

Choose model layers $K_1,\ldots,K_r$ and actual trial layers $A_1,\ldots,A_r$, each a nonnegative doubly stochastic matrix on the same $M$ indices. Rows are transition laws. At layer $\ell$, both matrices are block diagonal for the same partition $\mathcal B_\ell$. Partitions may differ across layers. Let

$$
 P=K_1\cdots K_r,\qquad A=A_1\cdots A_r,\qquad
 \rho=\sum_{\ell=1}^r\max_{B\in\mathcal B_\ell}
 \|K_{\ell,B}-A_{\ell,B}\|_{2\to2},\qquad
 \varepsilon=\frac1M\sum_{\ell=1}^r\sum_{(i,j)\ \mathrm{uncertified\ at}\ \ell} A_{\ell,ij}.
$$

One can set $K_\ell=A_\ell$ throughout and use $\rho=0$. More generally all factors contract $\ell^2$ by Jensen and column sums. The squared norm on a direct sum is the sum of squared component norms, so each layer costs its maximum block error. Telescoping gives $\|P-A\|_{2\to2}\le\rho$.

Write $D(B)=M^{-1}\sum_{ij}B_{ij}\mathbf1_{g_i\ne g_j}$. With uniform inner product and $b=g-p$, stationarity gives
$D(B)=2v-2\langle b,Bb\rangle$ for a doubly stochastic $B$. A chain using $A_\ell$ stays uniform at each layer. If its endpoint labels differ it used an uncertified transition. The union bound gives

$$
 D(A)\le\varepsilon,\qquad D(P)\le\varepsilon+2v\rho. \tag{1}
$$

A layer can have many disjoint components and norm one off constants. What matters is how its rows overlap **after composition**.

## 4. Three ways to bound the opposite side

### A. An averaged consistency test with an explicit nonvanishing guard

For the model product $P$, set $u_i(z)=\sqrt{P_{iz}}$ and $R_{ij}=\langle u_i,u_j\rangle$ with ordinary Euclidean inner product. These are Hellinger affinities in $[0,1]$. With independent uniform indices, including repeats, put

$$
 \alpha=\mathbb E_{ij}R_{ij}^2,\qquad
 \Delta^2=\mathbb E_{ijk}(R_{ij}-R_{ik}R_{jk})^2.
$$

**Sufficient target.** For $L=o(\sqrt{\log N})$, $\limsup\rho<1$, it suffices that

$$
 \varepsilon=o(1),\qquad \Delta^2=o(\alpha). \tag{2}
$$

To see this, let $S=\mathbb E_i u_i u_i^\top$, so $S$ is positive semidefinite with trace one and $\operatorname{tr} S^2=\alpha$. Expanding the third-index defect gives

$$
 \Delta^2=\alpha-2\operatorname{tr}S^3+\mathbb E_k(u_k^\top S u_k)^2
 \ \ge\ \alpha-2\alpha^{3/2}+\alpha^2
 =\alpha(1-\sqrt\alpha)^2.
$$

Here the eigenvalue bound is $\operatorname{tr}S^3\le(\operatorname{tr}S^2)^{3/2}$ and the last term uses Jensen. For probability rows, Cauchy–Schwarz applied to $(u_i-u_j)(u_i+u_j)$ coordinatewise yields $\mathrm{TV}(P_i,P_j)\le\sqrt{1-R_{ij}^2}$. The average row is uniform. Replacing each row by the uniform law changes disagreement by at most $\mathbb E_{ij}\mathrm{TV}(P_i,P_j)$. Thus (1) implies

$$
 2v(1-\rho)\le \varepsilon+\sqrt{1-\alpha}
 \le \varepsilon+\sqrt{2\Delta/\sqrt{\alpha}}.
$$

This proves (2). A direct estimate $\alpha\to1$ works as well. The third-index form is useful only where it is easier to compute compositions than full row closeness. Conversely $\alpha\to1$ implies $\Delta\to0$ since $0\le R\le1$. This test can ignore an isolated $o(M)$ set of indices. For example $P=1\oplus J_{M-1}$, with $J_m$ the uniform averaging matrix, has $\alpha\to1$ but has a second singular value equal to one.

**Failure test.** For the identity matrix $R=I$, $\Delta^2=(M-1)/M^2\to0$ although every label is preserved. Here $\alpha=1/M$ and the ratio fails. Small absolute defect alone cannot work.

### B. A finite Gram calculation for a spectral bound

With $G=PP^\top$ use the rank-one matrix $Q^{(k)}_{ij}=G_{ik}G_{jk}/G_{kk}$ at any index $k$. All denominators are positive. If the mean over $k$ of $\|G-Q^{(k)}\|_F^2$ is at most $(1-\delta)^2$ with $0<\delta\le1$, some $k$ has residual norm at most $1-\delta$. The plane of the first two eigenvectors of $G$ meets the kernel of this rank-one matrix nontrivially. Testing the residual on a unit vector in the intersection gives $\sigma_2(P)^2\le 1-\delta$. Thus $D(P)\ge 2v(1-\sqrt{1-\delta})$. A positive denominator $1-\sqrt{1-\delta}-\rho$ with $\varepsilon=o(1-\sqrt{1-\delta}-\rho)$ suffices. Directly computing $\sigma_2$ can give a better bound.

### C. A row-overlap bound allowing a shrinking margin

The [Dobrushin coefficient, Gaubert–Qu, equation (2)](https://arxiv.org/pdf/1307.4649#page=1) is one minus the minimum row overlap $\beta_{ij}=\sum_z\min(P_{iz},P_{jz})$. Allow an exceptional fraction $\zeta$ of ordered pairs with $\beta_{ij}<\eta$, for $\eta>0$. Then

$$
 D(P)\ge \eta(2v-\zeta),\qquad
 2v(\eta-\rho)\le\varepsilon+\eta\zeta. \tag{3}
$$

Indeed, for opposite labels, the two row disagreement probabilities sum to at least the overlap. Sum this over opposite pairs with the uniform product measure. By stationarity, total transition mass from label zero to one equals the reverse mass, each $D(P)/2$. Hence the sum of the two disagreement probabilities over opposite pairs, weighted by $M^{-2}$, is exactly $D(P)$. This proves (3).

It suffices to construct $\eta>\rho$ with $\varepsilon+\eta\zeta=o(\eta-\rho)$. A density-one set of overlapping pairs can suffice even with a vanishing overlap and a disconnected exceptional component. This allows failures that the minimum overlap and second singular value tests cannot tolerate.

## 5. Why ordinary first-passage information does not give this

[Tao, Proposition 1.11](https://arxiv.org/pdf/1909.03562#page=8) compares two marginal first-passage laws for logarithmically distributed odd starts in adjacent scale ranges. Equal marginals permit the identity coupling, for which all three mixing tests can fail. It takes a joint construction to transfer label equality.

In particular let two averaging layers condition on endpoint maps $Y,Z$ on a common uniform sample. If $Z=h(Y)$ and $Z$ is nonconstant, the centered indicator of a nontrivial $Z$ fiber is fixed by both. Nested first crossings of a deterministic orbit have this feature when the lower crossing is a function of the higher landing, on the domain where both exist. For a general pair the normalized joint matrix with entries $\Pr(Y=y,Z=z)/\sqrt{\Pr(Y=y)\Pr(Z=z)}$ on the positive supports (pad missing singular values with zero when a support is a singleton) has second singular value equal to maximal correlation, by [Calmon et al., Theorem 1](https://arxiv.org/pdf/1704.00820#page=9). The same number is the norm off constants of the product of the two conditional expectations, by expressing each projection in the orthonormal basis of its normalized fiber indicators. Two nested observations leave norm one. Distinct clocks alone do not repair nesting.

## 6. A concrete family of tests on actual pairs

Take $M=2^q$ intervals. Give them distinct binary addresses $0,\ldots,M-1$ in any order. In each of the first $q-1$ layers average the pairs differing in just that address bit. In the final layer average a selected fraction $\theta>0$ of the top-bit pairs and leave the others unchanged. Use the **same** representative at each address in every layer.

After the first layers every model row is uniform on its half. Any two opposite-half rows have overlap $\theta$, and same-half rows coincide. Formula (3) uses $\eta=\theta$, $\zeta=0$. With the model itself as trial, each uncertified averaged pair costs exactly $1/M$. Therefore it is enough to give physical common endpoints for all but $o(\theta M)$ of the averaged pairs on a growing sequence, with no requirement on the omitted final pairs. An unresolved fraction $o(1)$ of the roughly $qM/2$ pairs would be too weak. The construction can instead use any order of disjoint paired layers for which (2) or (3) is verified. The quantitative tolerance is useful when a pair is costly to certify.

**Exact check.** On $[1,16]$ take $L=2$ and representatives $1,3,\ldots,15$ in increasing address order. Testing clocks separately up to seven shortcut steps certifies all four pairs at each lower bit and three of four pairs at the top bit. The fourth is left unchanged. Each model layer alone has norm one off constants. Their product has $\theta=3/4$, $\sigma_2(P)=1/2$ and $\|G-Q^{(k)}\|_F=2/5$ for every $k$. For the affinity test $\alpha=25/32$ and $\Delta^2=49/1024$.

Now replace every active two-point average $K$ by $(7K+I)/8$. This uses the same physical contacts, so $\varepsilon=0$. Each changed block costs $1/8$ in operator norm. The three layers cost $\rho=3/8<3/4$ by the splitting estimate, whereas summing over eleven blocks costs $11/8$. Formula (3) still forces a single label among these eight representatives. The [integer and rational check](../../checks/check_overlap.py) includes the clocks, Gram residual, affinities and controls. This example does not estimate the large-scale unresolved count.

**Remaining arithmetic work.** Find a scale-uniform assignment of representatives, pairings and clocks meeting the count above or a different schedule meeting (2) or (3). The density input supplies flexibility inside short intervals. It gives no merging estimate for the distant pairs used in the last layers.
